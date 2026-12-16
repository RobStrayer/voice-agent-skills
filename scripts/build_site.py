#!/usr/bin/env python3
"""Build the website from the Markdown in this repo.

The README, the guides in docs/, the changelog and the original skills are
rendered as they are; nothing is copied or rewritten by hand. site/pages.json
says which files become pages and how the menu is grouped. A link to a file
that is not a page (a script, a bundled provider skill, a review record) goes
to that file on GitHub.

    pip install -r site/requirements.txt
    python scripts/build_site.py            # writes _site/
    python -m http.server -d _site          # preview at http://localhost:8000

The build fails on a link to a file that does not exist, and on a link in the
finished site that points at a missing page, image or heading.
"""
import argparse
import fnmatch
import hashlib
import html
import json
import posixpath
import re
import shutil
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote

from markdown_it import MarkdownIt
from markdown_it.token import Token

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify import frontmatter_text, slug_of  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
IMAGES = {'.svg', '.png', '.jpg', '.jpeg', '.gif', '.webp'}
DESCRIPTION_LIMIT = 160


class BuildError(Exception):
    pass


@dataclass
class Page:
    source: str            # path in the repo, such as docs/landscape.md
    url: str               # path on the site, such as landscape/ ('' is the home page)
    label: str             # name in the menu
    description: str = ''
    title: str = ''        # the page's heading; read from the Markdown when empty
    kind: str = 'guide'    # home, guide, skill or reference
    wide: bool = False     # table-heavy page: wider column, no side table of contents
    skill: str = ''        # for skill and reference pages, the skill's name
    layout: str = ''       # optional page style from site/pages.json: problems or glossary
    filter: str = ''       # optional prompt for one filter box that searches every table on the page
    body: str = ''
    headings: list = field(default_factory=list)  # (level, anchor, text) for every h2 and h3
    skill_links: list = field(default_factory=list)  # (source label, name, anchor, task)


def read_counts(root: Path) -> dict:
    """Counts for page descriptions, read from the headline each guide already carries."""
    def find(path, pattern):
        match = re.search(pattern, (root / path).read_text(encoding='utf-8'))
        if not match:
            raise BuildError(f'{path}: could not find the count matching {pattern!r}')
        return match.groups()

    skills, original, bundled = find(
        'docs/catalog.md',
        r'\*\*(\d+) skills in this repo\*\* · \*\*(\d+) original foundations\*\* · \*\*(\d+) provider skills\*\*')
    linked, providers = find('docs/more-skills.md', r'\*\*(\d+) linked skills\*\*.*\*\*(\d+) providers\*\*')
    return {
        'skills': skills, 'original': original, 'bundled': bundled, 'linked': linked, 'providers': providers,
        'products': find('docs/landscape.md', r'compares (\d+) voice agent products')[0],
        'resources': find('docs/resources.md', r'\*\*(\d+) projects\*\*')[0],
    }


def shorten(text: str, limit: int = DESCRIPTION_LIMIT) -> str:
    """Cut text to whole sentences that fit the limit, or to whole words if the first one does not."""
    text = ' '.join(text.split())
    if len(text) <= limit:
        return text
    kept = ''
    for sentence in re.split(r'(?<=[.!?]) ', text):
        if len(kept) + len(sentence) + 1 > limit:
            break
        kept = f'{kept} {sentence}'.strip()
    if kept:
        return kept
    return text[:limit - 1].rsplit(' ', 1)[0].rstrip(',;:') + '…'


def split_frontmatter(text: str):
    match = re.match(r'---\n(.*?)\n---\n', text, re.S)
    return (match[1], text[match.end():]) if match else ('', text)


def load_pages(root: Path, config: dict) -> tuple:
    """Return the pages in menu order and the menu itself."""
    counts = read_counts(root)
    home = config['home']
    pages = [Page(home['source'], '', home['label'], home['description'], home['title'], 'home')]
    menu = [('', [pages[0]])]
    for group in config['groups']:
        members = []
        for entry in group['pages']:
            url = Path(entry['source']).stem.lower() + '/'
            members.append(Page(entry['source'], url, entry['label'], entry['description'].format(**counts),
                                entry.get('title', ''), wide=entry.get('wide', False),
                                layout=entry.get('layout', ''), filter=entry.get('filter', '')))
        pages += members
        menu.append((group['label'], members))

    skills = []
    skills_root = root / config['skills']['root']
    for skill_file in sorted(skills_root.glob('*/SKILL.md')):
        name = skill_file.parent.name
        header, _ = split_frontmatter(skill_file.read_text(encoding='utf-8'))
        skill = Page(skill_file.relative_to(root).as_posix(), f'skills/{name}/', name,
                     shorten(frontmatter_text(header, 'description')), kind='skill', skill=name)
        skills.append(skill)
        pages.append(skill)
        for reference in sorted(skill_file.parent.glob('references/*.md')):
            pages.append(Page(reference.relative_to(root).as_posix(), f'skills/{name}/{reference.stem}/',
                              reference.stem, kind='reference', skill=name))
    menu.append((config['skills']['label'], skills))

    for page in pages:
        if not (root / page.source).is_file():
            raise BuildError(f'site/pages.json lists {page.source}, which does not exist')
        if len(page.description) > DESCRIPTION_LIMIT:
            raise BuildError(f'{page.source}: description is {len(page.description)} characters; '
                             f'search results cut it at about {DESCRIPTION_LIMIT}')
    listed = {page.source for page in pages}
    hidden = config['not_published']
    for guide in sorted(root.glob('docs/**/*.md')):
        relative = guide.relative_to(root).as_posix()
        if relative not in listed and not any(fnmatch.fnmatch(relative, pattern) for pattern in hidden):
            raise BuildError(f'{relative} is neither a page nor under "not_published" in site/pages.json')
    return pages, menu


def relative_url(from_url: str, to_path: str) -> str:
    """A link from the page at from_url to a path on the site, so the site works under any address."""
    result = posixpath.relpath(to_path or '.', from_url or '.')
    if to_path.endswith('/') or not to_path:
        return './' if result == '.' else result + '/'
    return result


def catalog_entries(root: Path, source: str, tokens: list) -> dict:
    """Key the search data by the original link, even when the table only says 'Python'."""
    if source == 'docs/more-skills.md':
        linked = json.loads((root / 'linked-skills.json').read_text(encoding='utf-8'))
        return {item['url']: (item['provider'], item['name'], kind, item['purpose'])
                for kind, items in [('linked', linked['skills']), ('docs', linked['docs_hosted_skills'])]
                for item in items}
    if source == 'docs/catalog.md':
        # Provider tables have three cells: source, task, local snapshot.
        entries, cells, provider = {}, [], ''
        for index, token in enumerate(tokens):
            if token.type == 'heading_open' and token.tag == 'h2':
                provider = tokens[index + 1].content
            elif token.type == 'tr_open':
                cells = []
            elif token.type == 'td_open':
                cells.append(tokens[index + 1])
            elif token.type == 'tr_close' and len(cells) == 3:
                name, task, snapshot = cells
                if not any(c.type == 'link_open' and c.attrGet('href').startswith('../skills/')
                           for c in snapshot.children):
                    continue
                link = next((c for c in name.children if c.type == 'link_open'), None)
                if not link:
                    raise BuildError(f'{source}: no original link for {name.content}')
                href = link.attrGet('href')
                entries[href] = (provider, href.split('/')[-2], 'bundled', task.content)
        return entries
    return {}


def mark_skill(page: Page, link: Token, entry: tuple) -> None:
    provider, name, kind, task = entry
    anchor = slug_of(f'skill-{kind}-{provider}-{name}')
    link.attrSet('id', anchor)
    link.attrSet('data-skill', name)
    page.skill_links.append((f'{provider} · {kind}', name, anchor, task))


class Site:
    def __init__(self, root: Path, config: dict, base_url: str):
        self.root, self.config = root, config
        self.base_url = base_url.rstrip('/') + '/'
        self.pages, self.menu = load_pages(root, config)
        self.by_source = {page.source: page for page in self.pages}
        self.copied = set()
        self.repo_url = f"https://github.com/{config['repository']}"
        self.own_link = re.compile(
            re.escape(self.repo_url) + r'/(?:blob|tree)/' + re.escape(config['branch']) + r'/([^#?]+)(#.*)?$', re.I)
        self.markdown = MarkdownIt('commonmark').enable(['table', 'strikethrough'])

    # Links

    def github(self, target: str, fragment: str = '') -> str:
        kind = 'tree' if (self.root / target).is_dir() else 'blob'
        return f"{self.repo_url}/{kind}/{self.config['branch']}/{quote(target)}{fragment}"

    def resolve(self, page: Page, link: str, image: bool = False) -> str:
        own = self.own_link.match(link)
        if own and unquote(own[1]).rstrip('/') in self.by_source:
            return relative_url(page.url, self.by_source[unquote(own[1]).rstrip('/')].url) + (own[2] or '')
        if re.match(r'[a-z][a-z0-9+.-]*:|//|#', link, re.I) or not link:
            return link
        path, mark, fragment = link.partition('#')
        fragment = mark + fragment
        target = posixpath.normpath(posixpath.join(posixpath.dirname(page.source), unquote(path)))
        if target.startswith('..') or not (self.root / target).exists():
            raise BuildError(f'{page.source}: link to {link!r}, which is not a file in this repo')
        if target in self.by_source:
            return relative_url(page.url, self.by_source[target].url) + fragment
        if image and Path(target).suffix.lower() in IMAGES:
            self.copied.add(target)
            return relative_url(page.url, target)
        return self.github(target, fragment)

    def rewrite_html(self, page: Page, text: str) -> str:
        def swap(match):
            return f'{match[1]}="{html.escape(self.resolve(page, html.unescape(match[2]), match[1] == "src"))}"'
        return re.sub(r'\b(href|src)="([^"]*)"', swap, text)

    # Markdown

    def render(self, page: Page) -> None:
        text = (self.root / page.source).read_text(encoding='utf-8')
        header, text = split_frontmatter(text)
        if page.kind == 'home':
            # The badge row is for GitHub; the site has its own header.
            text = re.sub(r'<p align="center">.*?</p>\n', '', text, count=1, flags=re.S)
            # The README's title is for GitHub; the site header already shows the name.
            text = re.sub(r'\A# [^\n]+\n+', '', text, count=1)
        else:
            # The "Home / This page" line under a guide's title repeats the site's menu.
            text = re.sub(r'^\[Home\]\([^)\n]*\) / .*\n\n', '', text, count=1, flags=re.M)
        tokens = self.markdown.parse(text)
        unsafe_html(page.source, tokens)
        seen = Counter()
        entries = catalog_entries(self.root, page.source, tokens)
        for index, token in enumerate(tokens):
            if token.type == 'heading_open':
                inline = tokens[index + 1]
                slug = slug_of(re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', inline.content))
                token.attrSet('id', f'{slug}-{seen[slug]}' if seen[slug] else slug)
                seen[slug] += 1
                plain = ''.join(child.content for child in inline.children if child.type in ('text', 'code_inline'))
                anchor = token.attrGet('id')
                if token.tag == 'h1' and not page.title:
                    page.title = plain
                elif token.tag in ('h2', 'h3'):
                    page.headings.append((int(token.tag[1]), anchor, plain))
                    link = Token('html_inline', '', 0)
                    link.content = (f' <a class="anchor" href="#{anchor}" '
                                    f'aria-label="Link to this section: {html.escape(plain)}">#</a>')
                    inline.children.append(link)
            elif token.type == 'html_block':
                token.content = self.rewrite_html(page, token.content)
            elif token.type == 'inline':
                for child in token.children:
                    if child.type == 'link_open':
                        href = child.attrGet('href')
                        if href in entries:
                            mark_skill(page, child, entries.pop(href))
                        child.attrSet('href', self.resolve(page, href))
                    elif child.type == 'image':
                        child.attrSet('src', self.resolve(page, child.attrGet('src'), image=True))
                        child.attrSet('loading', 'lazy')
                    elif child.type == 'html_inline':
                        child.content = self.rewrite_html(page, child.content)
        if entries:
            raise BuildError(f'{page.source}: missing skill link {next(iter(entries))}')
        if not page.title:
            raise BuildError(f'{page.source}: no "# " heading and no title in site/pages.json')
        if page.kind == 'reference':
            page.label = page.title
            first = next((tokens[i + 1].content for i, token in enumerate(tokens)
                          if token.type == 'paragraph_open' and not tokens[i + 1].content.startswith(('[', '!'))), '')
            first = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', first)
            page.description = shorten(re.sub(r'[*`_]', '', first))
        body = self.markdown.renderer.render(tokens, self.markdown.options, {})
        body = body.replace('<table>', '<div class="table-wrap"><table>').replace('</table>', '</table></div>')
        # A figure on its own line opens at full size, which is how a phone reader zooms in.
        body = re.sub(r'<p>(<img src="([^"]+)"[^>]*>)</p>', r'<p><a class="figure" href="\2">\1</a></p>', body)
        if page.layout:
            # "**What works.** ..." and "**Barge-in.** ..." open with a label the page style sets apart.
            body = re.sub(r'<p><strong>([^<]{2,60})\.</strong>',
                          lambda m: (f'<p class="labelled" data-label="{slug_of(m[1])}"><strong>{m[1]}'
                                     '<span class="visually-hidden">.</span></strong>'), body)
            # "Skills: ... Sources: ..." is one paragraph in the guide; here each list gets its own line.
            body = re.sub(r'<p>(<strong>Skills?:</strong>.*?)</p>',
                          lambda m: '<p class="refs">' + m[1].replace('\n<strong>', '<br>\n<strong>') + '</p>',
                          body, flags=re.S)
        # One <section> per "## " heading, so styles and the reading position can follow sections.
        parts = re.split(r'(?=<h2[ >])', body)
        if all(part.count('<details') == part.count('</details>') for part in parts):
            body = parts[0] + ''.join(f'<section>\n{part}</section>\n' for part in parts[1:])
        # The site lists a page's sections itself, so the list a guide carries for GitHub readers goes.
        body = re.sub(r'<section>\n<h2 id="contents".*?</section>\n', '', body, count=1, flags=re.S)
        body = re.sub(r'<p><strong>On this page:</strong>.*?</p>\n', '', body, count=1, flags=re.S)
        page.headings = [heading for heading in page.headings if heading[1] != 'contents']
        if page.kind == 'home':
            body = re.sub(r'(<p><a class="figure".*?</p>\n)', lambda m: m[1] + self.home_actions(page), body, count=1)
        if page.kind == 'skill':
            body = self.skill_intro(page, frontmatter_text(header, 'description')).join(body.split('</h1>', 1)) \
                if '</h1>' in body else body
        page.body = body

    def home_actions(self, page: Page) -> str:
        links = []
        for index, action in enumerate(self.config['home']['actions']):
            target = action.get('href') or relative_url(page.url, self.by_source[action['source']].url)
            links.append(f'<a class="button{"" if index else " primary"}" href="{html.escape(target)}">'
                         f'{html.escape(action["label"])}</a>')
        return '<p class="actions">' + ''.join(links) + '</p>\n'

    def neighbours(self, page: Page, to) -> str:
        """Previous and next links, following the menu order of the guides."""
        order = [member for _, members in self.menu for member in members]
        if page not in order:
            return ''
        index, cells = order.index(page), []
        for step, word in ((-1, 'Previous'), (1, 'Next')):
            if 0 <= index + step < len(order):
                other = order[index + step]
                name = other.title if other.kind != 'home' else other.label
                cells.append(f'<a class="{word.lower()}" href="{to(other.url)}"><span>{word}</span>'
                             f'{html.escape(name)}</a>')
        return '<nav class="neighbours" aria-label="Previous and next page">' + ''.join(cells) + '</nav>'

    def search_index(self) -> str:
        """Search rows use [source, display name, address, optional search terms]."""
        rows = []
        for page in self.pages:
            title = page.title if page.kind != 'home' else page.label
            rows.append([title, '', page.url, f'{page.label} {page.description}'])
            rows += [[title, text, f'{page.url}#{anchor}'] for _, anchor, text in page.headings]
            rows += [[label, name, f'{page.url}#{anchor}', task]
                     for label, name, anchor, task in page.skill_links]
        return json.dumps(rows, ensure_ascii=False, separators=(',', ':'))

    def skill_intro(self, page: Page, description: str) -> str:
        usage = relative_url(page.url, self.by_source['docs/usage.md'].url)
        repository = html.escape(self.config['repository'])
        return (
            '</h1>\n<aside class="skill-card">\n'
            f'<p class="lead">{html.escape(description)}</p>\n'
            '<p>This is a skill: instructions a coding agent loads when a task calls for it. '
            'The page shows them as the agent reads them.</p>\n'
            f'<pre><code>npx skills add {repository} --skill {html.escape(page.skill)}</code></pre>\n'
            f'<p><a href="{usage}">Other ways to install</a>, including the Claude Code and Codex plugins.</p>\n'
            '</aside>\n')

    # Page shell

    def nav(self, current: Page, to) -> str:
        parts = []
        for label, members in self.menu:
            items = ''.join(
                '<li><a href="{}"{}>{}</a></li>'.format(
                    to(member.url),
                    ' aria-current="page"' if member is current else (
                        ' class="within"' if current.kind == 'reference' and member.skill == current.skill else ''),
                    html.escape(member.label))
                for member in members)
            if not label:
                parts.append(f'<ul>{items}</ul>')
            elif members and members[0].kind == 'skill':
                is_open = ' open' if current.kind in ('skill', 'reference') else ''
                parts.append(f'<details{is_open}><summary>{html.escape(label)}</summary><ul>{items}</ul></details>')
            else:
                parts.append(f'<h2>{html.escape(label)}</h2><ul>{items}</ul>')
        return '\n'.join(parts)

    def structured_data(self, page: Page, url: str) -> str:
        site = {'@type': 'WebSite', 'name': self.config['name'], 'url': self.base_url}
        if page.kind == 'home':
            data = dict(site, description=page.description)
        else:
            data = {'@type': 'TechArticle', 'headline': page.title, 'description': page.description, 'url': url,
                    'author': {'@type': 'Person', 'name': self.config['author']}, 'isPartOf': site,
                    'license': 'https://opensource.org/license/mit'}
        return json.dumps({'@context': 'https://schema.org', **data}, ensure_ascii=False).replace('</', '<\\/')

    def shell(self, page: Page, style: str, version: str, absolute: bool = False) -> str:
        """Wrap a page body in the site's header, menu and footer."""
        def to(path):
            return self.base_url + path if absolute else relative_url(page.url, path)

        url = self.base_url + page.url
        found = page.kind != 'missing'
        name = html.escape(self.config['name'])
        title = page.title if page.kind == 'home' else f"{page.title} | {self.config['name']}"
        verification = self.config.get('google_site_verification')
        contents = bar = ''
        tops = [(anchor, text) for level, anchor, text in page.headings if level == 2]
        if len(tops) >= 3:
            links = ''.join(f'<li><a href="#{anchor}">{html.escape(text)}</a></li>' for anchor, text in tops)
            contents = f'<nav class="contents" aria-label="On this page"><h2>On this page</h2><ul>{links}</ul></nav>'
            bar = (f'<details class="contents-bar"><summary>On this page</summary>'
                   f'<nav aria-label="On this page"><ul>{links}</ul></nav></details>')
        layout = f' layout-{page.layout}' if page.layout else ''
        page_filter = f' data-filter="{html.escape(page.filter)}"' if page.filter else ''
        source = f"{self.repo_url}/blob/{self.config['branch']}/{quote(page.source)}"
        heading = f'<h1 class="visually-hidden">{name}</h1>\n' if page.kind == 'home' else ''
        return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(page.description)}">
{f'<link rel="canonical" href="{html.escape(url)}">' if found else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="{'website' if page.kind == 'home' else 'article'}">
<meta property="og:site_name" content="{name}">
<meta property="og:title" content="{html.escape(page.title)}">
<meta property="og:description" content="{html.escape(page.description)}">
{f'<meta property="og:url" content="{html.escape(url)}">' if found else ''}
<meta property="og:image" content="{self.base_url}static/social-card.png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
{f'<meta name="google-site-verification" content="{html.escape(verification)}">' if verification else ''}
<link rel="icon" href="{to('static/favicon.svg')}" type="image/svg+xml">
<link rel="preload" href="{to('static/fonts/bricolage-grotesque-latin-wght.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{to('static/site.css')}?v={style}">
<script>document.documentElement.classList.add('js')</script>
<script src="{to('static/site.js')}?v={style}" defer></script>
{f'<script type="application/ld+json">{self.structured_data(page, url)}</script>' if found else ''}
</head>
<body class="{page.kind}{' wide' if page.wide else ''}{layout}"{page_filter}>
<a class="skip" href="#content">Skip to content</a>
<header class="top">
<a class="brand" href="{to('')}">
<svg viewBox="0 0 66 24" width="66" height="24" aria-hidden="true"><g class="listen"><rect x="0" y="9" width="3" height="6" rx="1.5"/><rect x="6" y="4" width="3" height="16" rx="1.5"/><rect x="12" y="7" width="3" height="10" rx="1.5"/><rect x="18" y="10" width="3" height="4" rx="1.5"/></g><g class="think"><circle cx="27.5" cy="12" r="1.8"/><circle cx="33" cy="12" r="1.8"/><circle cx="38.5" cy="12" r="1.8"/></g><g class="speak"><rect x="45" y="10" width="3" height="4" rx="1.5"/><rect x="51" y="6" width="3" height="12" rx="1.5"/><rect x="57" y="2" width="3" height="20" rx="1.5"/><rect x="63" y="8" width="3" height="8" rx="1.5"/></g></svg>
<span>{name}</span></a>
<form class="search" role="search" data-root="{to('')}" data-index="{to('static/search.json')}?v={style}">
<input type="search" name="q" placeholder="Search guides and skills" aria-label="Search guides and skills" aria-controls="search-results" aria-describedby="search-help" autocomplete="off" spellcheck="false">
<span id="search-help" class="visually-hidden">Use the arrow keys to browse results and Escape to close.</span>
<span class="visually-hidden" role="status"></span>
<ul class="results" id="search-results" hidden></ul>
</form>
<nav class="top-links" aria-label="Project">
<a class="menu-link" href="#menu">Menu</a>
<a href="{to(self.by_source['docs/usage.md'].url)}">Install</a>
<a href="{self.repo_url}">GitHub<span class="version"> v{html.escape(version)}</span></a>
</nav>
</header>
<div class="layout">
<main id="content">
{bar}
<article>
{heading}{page.body}
</article>
{contents}
{self.neighbours(page, to) if found else ''}
<footer>
<p>{name} is free and MIT licensed. <a href="{to(self.by_source['docs/usage.md'].url)}">Install the skills</a>, or <a href="{self.repo_url}">star the repo on GitHub</a> so others can find it.</p>
{f'<p>This page is built from <a href="{source}"><code>{html.escape(page.source)}</code></a>. Found a mistake? <a href="{self.repo_url}/issues/new">Open an issue</a>.</p>' if found else ''}
</footer>
</main>
<nav class="menu" id="menu" aria-label="Pages">
{self.nav(page, to)}
</nav>
</div>
</body>
</html>
'''

    # Output

    def build(self, out: Path) -> None:
        if out.exists():
            safe_to_replace(out, self.root)
            shutil.rmtree(out)
        for page in self.pages:
            self.render(page)
        shutil.copytree(self.root / 'site/static', out / 'static')
        (out / 'static/search.json').write_text(self.search_index(), encoding='utf-8')
        style = hashlib.sha256(b''.join(
            (out / 'static' / name).read_bytes() for name in ('site.css', 'site.js', 'search.json'))).hexdigest()[:8]
        manifest = json.loads((self.root / 'plugins/voice-foundations/plugin.json').read_text(encoding='utf-8'))
        for page in self.pages:
            target = out / page.url / 'index.html'
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(self.shell(page, style, manifest['version']), encoding='utf-8')
        for image in sorted(self.copied):
            (out / image).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(self.root / image, out / image)
        missing = Page('', '', '', 'There is no page at this address.', 'Page not found', kind='missing')
        missing.body = ('<h1>Page not found</h1>\n<p>There is no page at this address. '
                        f'Go to the <a href="{self.base_url}">overview</a>, or pick a page from the menu.</p>')
        # A missing page can be asked for at any depth, so its links are full addresses.
        (out / '404.html').write_text(self.shell(missing, style, manifest['version'], absolute=True), encoding='utf-8')
        (out / 'sitemap.xml').write_text(self.sitemap(), encoding='utf-8')
        (out / 'llms.txt').write_text(self.llms(manifest), encoding='utf-8')

    def llms(self, manifest: dict) -> str:
        '''A plain index of every page for language-model tools (https://llmstxt.org).'''
        lines = ['# Voice Agent Skills', '', '> ' + manifest.get('description', '').strip(), '',
                 f"Version {manifest['version']}. Sitemap: {self.base_url}sitemap.xml", '', '## Pages', '']
        for page in self.pages:
            title = page.title or page.label
            lines.append(f'- [{title}]({self.base_url}{page.url})' + (f': {page.description}' if page.description else ''))
        return '\n'.join(lines) + '\n'

    def last_changed(self, source: str) -> str:
        try:
            done = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', source], cwd=self.root,
                                  capture_output=True, text=True, timeout=30)
        except (OSError, subprocess.SubprocessError):
            return ''
        return done.stdout.strip() if done.returncode == 0 else ''

    def sitemap(self) -> str:
        rows = []
        for page in self.pages:
            changed = self.last_changed(page.source)
            rows.append(f'<url><loc>{html.escape(self.base_url + page.url)}</loc>'
                        + (f'<lastmod>{changed}</lastmod>' if changed else '') + '</url>')
        return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + '\n'.join(rows) + '\n</urlset>\n')


# Raw HTML is allowed for layout (the README badge row, <details>), but nothing that runs code.
UNSAFE_HTML = re.compile(r'<\s*/?\s*(?:script|iframe|object|embed|form|base|meta|link|style)\b'
                         r'|\son[a-z]+\s*=|javascript:|vbscript:|data:text/html', re.I)


def unsafe_html(source: str, tokens) -> None:
    for token in tokens:
        parts = [token] + list(token.children or [])
        for part in parts:
            if part.type in ('html_block', 'html_inline') and UNSAFE_HTML.search(part.content):
                raise BuildError(f'{source}: raw HTML that can run code is not allowed: {part.content.strip()[:80]}')


def safe_to_replace(out: Path, root: Path) -> None:
    '''Only delete a folder that is empty or holds an earlier build of this site.'''
    out, root = out.resolve(), root.resolve()
    if out in (root, Path.home().resolve(), Path(out.anchor)) or out in root.parents or (out / '.git').exists():
        raise BuildError(f'refusing to delete {out}: it is not a site output folder')
    if any(out.iterdir()) and not ((out / '404.html').is_file() and (out / 'sitemap.xml').is_file()):
        raise BuildError(f'refusing to delete {out}: it is not empty and holds no earlier build')


class Anchors(HTMLParser):
    """Collect what a built page links to and the anchors it offers."""

    def __init__(self):
        super().__init__()
        self.ids, self.links = set(), []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ('id', 'name'):
            if attrs.get(key) and (key == 'id' or tag == 'a'):
                self.ids.add(attrs[key])
        for key in ('href', 'src'):
            if attrs.get(key) is not None:
                self.links.append(attrs[key])


def check_output(out: Path, base_url: str) -> int:
    """Every link inside the built site must reach a file, and every #anchor a heading."""
    parsed, out = {}, out.resolve()
    for path in sorted(out.rglob('*.html')):
        parser = Anchors()
        parser.feed(path.read_text(encoding='utf-8'))
        parsed[path] = parser
    problems, checked = [], 0
    for path, parser in parsed.items():
        for link in parser.links:
            if link.startswith(base_url):
                link = posixpath.relpath(out.as_posix() + '/' + link[len(base_url):], path.parent.as_posix()) + (
                    '/' if link.endswith('/') else '')
            elif re.match(r'[a-z][a-z0-9+.-]*:|//', link, re.I):
                continue
            target, _, fragment = link.partition('#')
            target = target.split('?')[0]
            file = (path.parent / unquote(target)).resolve() if target else path
            if file.is_dir():
                file = file / 'index.html'
            checked += 1
            if not file.is_file():
                problems.append(f'{path.relative_to(out)}: {link} leads nowhere')
            elif fragment and file in parsed and unquote(fragment) not in parsed[file].ids:
                problems.append(f'{path.relative_to(out)}: {link} has no matching heading')
    if problems:
        raise BuildError('Broken links in the built site:\n  ' + '\n  '.join(problems))
    return checked


def build(root: Path = ROOT, out: Path = None, base_url: str = '') -> dict:
    config = json.loads((root / 'site/pages.json').read_text(encoding='utf-8'))
    site = Site(root, config, base_url or config['base_url'])
    out = out or root / '_site'
    site.build(out)
    return {'pages': len(site.pages), 'images': len(site.copied), 'links': check_output(out, site.base_url), 'out': out}


def main(arguments=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--out', type=Path, default=ROOT / '_site', help='folder to write (default: _site)')
    parser.add_argument('--base-url', default='', help='address the site is served from (default: site/pages.json)')
    options = parser.parse_args(arguments)
    try:
        result = build(ROOT, options.out, options.base_url)
    except BuildError as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1
    print(f"PASS: {result['pages']} pages and {result['images']} images written to {result['out']}; "
          f"{result['links']} internal links checked.")
    return 0


if __name__ == '__main__':
    sys.exit(main())
