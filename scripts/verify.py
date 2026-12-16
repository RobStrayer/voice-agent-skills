"""Verify the collection without dependencies, network access, or provider calls."""
import ast
import hashlib
import json
import re
import xml.etree.ElementTree as ElementTree
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]

# These checks catch common leaks; a human review still covers private prose/data.
SENSITIVE = [re.compile(pattern) for pattern in (
    r'gh[pousr]_[A-Za-z0-9]{20,}',
    r'github_pat_[A-Za-z0-9_]{30,}',
    r'sk-[A-Za-z0-9_-]{24,}',
    r'\bsk_[a-f0-9]{48}\b',  # ElevenLabs API key
    r'\bSK[a-f0-9]{32}\b',  # Twilio API key SID
    r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
    r'(?:C:[/\\]Users[/\\]|/Users/)[A-Za-z0-9][^/\\\s]*[/\\]',
)]


def inside(relative):
    path = (ROOT / relative).resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError(f"Path escapes repository: {relative}")
    return path


def strip_comment(value):
    """Drop a YAML comment from a plain scalar: '#' at its start or after a space or tab."""
    if value.startswith('#'):
        return ''
    match = re.search(r'[ \t]#', value)
    return value[:match.start()].rstrip() if match else value


def unquote_scalar(text):
    """Return a quoted scalar's content; whatever follows the closing quote is a comment."""
    quote, out, index = text[0], [], 1
    while index < len(text):
        char = text[index]
        if char == quote and quote == "'" and text[index + 1:index + 2] == "'":
            out.append("'")
            index += 2
        elif char == '\\' and quote == '"' and text[index + 1:index + 2] == '"':
            out.append('"')
            index += 2
        elif char == quote:
            return ''.join(out)
        else:
            out.append(char)
            index += 1
    return text


def frontmatter_text(header, key):
    """Return a top-level frontmatter string: plain, quoted, or a | or > block.

    Comments count as YAML counts them: `description: # TODO` is empty, and a
    trailing comment is not part of a plain or quoted value. Inside a block
    scalar, '#' is content.
    """
    lines = header.splitlines()
    for index, line in enumerate(lines):
        match = re.match(re.escape(key) + r':(?:[ \t]+(.*))?$', line)
        if not match:
            continue
        first, rest = (match[1] or '').strip(), []
        for follow in lines[index + 1:]:
            if follow.strip() and not follow[0].isspace():
                break
            rest.append(follow.strip())
        if re.fullmatch(r'[|>](?:[1-9]?[+-]?|[+-][1-9])(?:[ \t]+#.*)?', first):
            if first[0] == '|':
                return '\n'.join(rest).strip()
            return ' '.join(part for part in rest if part)
        if first[:1] in ('"', "'"):
            return unquote_scalar(' '.join(part for part in [first] + rest if part))
        parts = [strip_comment(first)] + [strip_comment(part) for part in rest if not part.startswith('#')]
        return ' '.join(part for part in parts if part)
    return ''


def heading_slugs(text: str) -> set:
    """Anchors GitHub gives a Markdown page: one per heading, plus explicit <a id> targets."""
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    seen, slugs = Counter(), set(re.findall(r'<a\s+(?:id|name)="([^"]+)"', text))
    for heading in re.findall(r'^#{1,6}[ \t]+(.*?)[ \t]*#*[ \t]*$', text, re.M):
        heading = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', heading)
        slug = re.sub(r'[^\w\- ]', '', heading.strip().lower()).replace(' ', '-')
        slugs.add(f'{slug}-{seen[slug]}' if seen[slug] else slug)
        seen[slug] += 1
    return slugs


def slug_of(heading: str) -> str:
    return re.sub(r'[^\w\- ]', '', heading.strip().lower()).replace(' ', '-')


CHIP = r'\[(\*\*)?([^\]*]+)\*{0,2}\]\(([^)#]*)#([^)]+)\)&nbsp;`(\d+)`'


def check_provider_table(more_doc: str, urls: set) -> dict:
    """The "Find your provider" and "Choose a task" tables must match the skills linked in each section.

    Returns {group heading: {provider heading: linked skill count}}.
    """
    groups = {}
    for group in re.split(r'^## ', more_doc, flags=re.M)[1:]:
        for section in re.split(r'^### ', group, flags=re.M)[1:]:
            total = len({url for url in re.findall(r'\]\((https?://[^)\s]+)\)', section) if url in urls})
            if total:
                groups.setdefault(group.splitlines()[0].strip(), {})[section.splitlines()[0].strip()] = total
    counts = {name: total for members in groups.values() for name, total in members.items()}
    assert sum(len(members) for members in groups.values()) == len(counts), (
        'docs/more-skills.md has two provider sections with the same name')
    assert sum(counts.values()) == len(urls), 'docs/more-skills.md does not link every indexed skill exactly once'
    finder = more_doc.split('## Find your provider', 1)[1].split('\n## ', 1)[0]
    listed = [(name, anchor, total) for _, name, _, anchor, total in re.findall(CHIP, finder)]
    assert len(listed) == len({name for name, _, _ in listed}) and {name for name, _, _ in listed} == set(counts), (
        'docs/more-skills.md provider table does not list the same providers as its sections')
    assert [name.lower() for name, _, _ in listed] == sorted(name.lower() for name in counts), (
        'docs/more-skills.md provider table is not in A to Z order')
    for name, anchor, total in listed:
        assert anchor == slug_of(name), f'docs/more-skills.md provider table link is wrong: {name}'
        assert int(total) == counts[name], f'docs/more-skills.md provider table count is stale: {name}'
    assert f'**{len(counts)} providers**' in more_doc, (
        f'docs/more-skills.md provider count does not match its sections ({len(counts)})')
    tasks = more_doc.split('## Choose a task', 1)[1].split('\n## ', 1)[0]
    rows = re.findall(r'^\| \[[^\]]+\]\(#([^)]+)\) \| (\[[^|]+) \| (\d+) \|$', tasks, re.M)
    by_anchor = {slug_of(group): members for group, members in groups.items()}
    assert {anchor for anchor, _, _ in rows} == set(by_anchor), (
        'docs/more-skills.md task table does not have one row for each group of providers')
    for anchor, providers, total in rows:
        names = re.findall(r'\[([^\]]+)\]\(#[^)]+\)', providers)
        assert sorted(names) == sorted(by_anchor[anchor]), (
            'docs/more-skills.md task table does not list the providers in its section: ' + anchor)
        assert int(total) == sum(by_anchor[anchor].values()), (
            'docs/more-skills.md task table count is stale: ' + names[0])
    return groups


def check_readme_providers(readme_doc: str, groups: dict, bundled: dict, sources: dict) -> None:
    """Cross-check the front page against the snapshots and the linked index, including singletons."""
    linked = {name: total for members in groups.values() for name, total in members.items()}
    assert f'from {len(linked)} providers and authors' in readme_doc, (
        f'README.md provider count does not match docs/more-skills.md ({len(linked)})')
    section = readme_doc.split('## Provider skills\n', 1)[1].split('\n## ', 1)[0]
    snapshots, tasks = section.split('### Skills by provider\n', 1)
    tasks, directory = tasks.split('<details>', 1)

    upstream = {s['provider']: s['url'] for s in sources['collections'] if s['decision'] == 'vendored'}
    collections = re.findall(r'^\| \[([^]]+)\]\(([^)]+)\) \| [^|]+ \| \[(\d+) skills?\]\(docs/catalog\.md#([^)]+)\) \|$',
                             snapshots, re.M)
    assert [row[3] for row in collections] == sorted(bundled), (
        'README.md must list each bundled collection once in alphabetical order')
    for name, url, count, anchor in collections:
        assert slug_of(name) == anchor and url == upstream[anchor], f'README.md wrong provider source: {name}'
        assert int(count) == bundled[anchor], f'README.md bundled skill count is stale: {name}'

    by_anchor = {slug_of(group): members for group, members in groups.items()}
    rows = re.findall(r'^\| \[[^]]+\]\(docs/more-skills\.md#([^)]+)\) \| (.+) \| (\d+) \|$', tasks, re.M)
    assert sorted(row[0] for row in rows) == sorted(by_anchor), 'README.md needs one row per linked skill group'
    for anchor, examples, total in rows:
        members = by_anchor[anchor]
        assert int(total) == sum(members.values()), f'README.md linked task count is stale: {anchor}'
        for example in examples.split(' · '):
            match = re.fullmatch(r'\[([^]]+)\]\(docs/more-skills\.md#([^)]+)\)', example)
            assert match and match[1] in members and match[2] == slug_of(match[1]), (
                f'README.md wrong provider example for {anchor}: {example}')

    names = set(linked) | {row[0] for row in collections}
    assert f'All {len(names)} providers and authors' in directory, 'README.md directory size is stale'
    entries = [table_cells(line) for line in directory.splitlines() if line.startswith('| ')][2:]
    assert [cells[0] for cells in entries] == sorted(names, key=str.casefold), (
        'README.md directory must list every provider and author once in alphabetical order')
    for name, links, total in entries:
        anchor = slug_of(name)
        local, remote = bundled.get(anchor, 0), linked.get(name, 0)
        expected = []
        if local:
            expected.append(f'[{local} bundled](docs/catalog.md#{anchor})')
        if remote:
            expected.append(f'[{remote} linked](docs/more-skills.md#{anchor})')
        assert links == ' · '.join(expected), f'README.md wrong directory counts or links: {name}'
        assert total == str(local + remote), f'README.md provider count is stale: {name}'


def check_published_counts(root: Path, skill_total: int, repo_linked: int, docs_linked: int, resource_total: int,
                           original_total: int) -> int:
    landscape = json.loads((root / 'data/landscape.json').read_text(encoding='utf-8'))
    assert isinstance(landscape, list) and landscape, 'data/landscape.json must be a non-empty list'
    product_total = len(landscape)
    landscape_doc = (root / 'docs/landscape.md').read_text(encoding='utf-8')
    assert f'compares {product_total} voice agent products' in landscape_doc, (
        f'docs/landscape.md headline count does not match data/landscape.json ({product_total})'
    )
    by_category = Counter(product['category'] for product in landscape)
    category_rows = re.findall(r'^\| \[([A-Z])\. [^\]]+\]\(#[^)]+\) \| .+ \| (\d+) \|$', landscape_doc, re.M)
    assert {letter: int(total) for letter, total in category_rows} == dict(by_category), (
        'docs/landscape.md category table does not match data/landscape.json: ' + str(dict(sorted(by_category.items())))
    )
    check_landscape_rows(landscape_doc, landscape)
    check_cost_model(json.loads((root / 'data/cost_model.json').read_text(encoding='utf-8')), landscape)
    landscape_svg = (root / 'assets/diagrams/provider-landscape.svg').read_text(encoding='utf-8')
    assert f'covers {product_total} products' in landscape_svg, (
        f'assets/diagrams/provider-landscape.svg product count does not match data/landscape.json ({product_total})'
    )
    catalog_doc = (root / 'docs/catalog.md').read_text(encoding='utf-8')
    assert f'**{skill_total} skills in this repo**' in catalog_doc, (
        f'docs/catalog.md bundled skill count does not match sources.json ({skill_total})'
    )
    more_doc = (root / 'docs/more-skills.md').read_text(encoding='utf-8')
    linked_total = repo_linked + docs_linked
    assert f'**{linked_total} linked skills**' in more_doc, (
        f'docs/more-skills.md linked skill count does not match linked-skills.json ({linked_total})'
    )
    readme_doc = (root / 'README.md').read_text(encoding='utf-8')
    assert f'{linked_total} linked skills' in readme_doc and f'{resource_total} runtime resources' in readme_doc, (
        'README.md headline counts do not match linked-skills.json / resources.json'
    )
    assert f'compare {product_total} products' in readme_doc, 'README.md product count is stale'
    provider_total = skill_total - original_total
    assert f'{original_total} original skills · {provider_total} bundled provider skills' in readme_doc, (
        'README.md bundled skill counts do not match sources.json'
    )
    assert f'**{original_total} original foundations** · **{provider_total} provider skills**' in catalog_doc, (
        'docs/catalog.md original and provider skill counts do not match sources.json'
    )
    # The same three numbers are repeated in the skill-tier figure and its alt text.
    tiers = f'{provider_total} bundled vendor snapshot'
    figure = (root / 'assets/diagrams/skill-architecture.svg').read_text(encoding='utf-8')
    assert (tiers in figure and f'{linked_total} linked skills' in figure
            and f'{repo_linked} GitHub repo skills + {docs_linked} vendor docs skills' in figure
            and f'· {provider_total} SKILLS' in figure and f'· {linked_total} SKILLS' in figure), (
        'assets/diagrams/skill-architecture.svg counts do not match the indexes'
    )
    usage_doc = (root / 'docs/usage.md').read_text(encoding='utf-8')
    assert f'{provider_total} bundled vendor snapshots, and {linked_total} linked ecosystem skills' in usage_doc, (
        'docs/usage.md figure alt text counts do not match the indexes'
    )
    notices = (root / 'THIRD_PARTY_NOTICES.md').read_text(encoding='utf-8')
    sources = json.loads((root / 'sources.json').read_text(encoding='utf-8'))
    assert f"each of the {sources['copied_file_count']} copied files" in notices, (
        'THIRD_PARTY_NOTICES.md copied file count does not match sources.json'
    )
    research_doc = (root / 'docs/research.md').read_text(encoding='utf-8')
    assert (f'| {provider_total} skills from ' in research_doc
            and f"plus {sources['copied_file_count']} licensed files" in research_doc
            and f'| {linked_total} skills: {repo_linked} from ' in research_doc
            and f'and {docs_linked} on vendor documentation sites' in research_doc), (
        'docs/research.md "What is included" counts do not match the indexes'
    )
    for source in sources['collections']:
        if source['decision'] == 'vendored':
            snapshot = source['url'] + '/tree/' + source['sha']
            assert snapshot in notices and snapshot in catalog_doc, (
                'Recorded snapshot link is stale in THIRD_PARTY_NOTICES.md or docs/catalog.md: ' + source['repo']
            )
    return product_total


STATUS_LABELS = (('acquired', 'acquired'), ('renamed', 'renamed'), ('deprecated', 'deprecated'),
                 ('shut down', 'shut-down'), ('dormant', 'dormant'), ('status unverified', 'unverified'))
OPEN_SOURCE_LABELS = {'yes': 'Yes', 'partial': 'Partly', 'no': 'No', 'unverified': 'Unverified'}
MCP_LABELS = {'official-hosted': 'Official, hosted', 'official-local': 'Official, local', 'docs-only': 'Docs only',
              'community-only': 'Community only', 'none-found': 'None found', 'none': 'None found',
              'unverified': 'Not checked', 'not-covered': 'Not checked'}


def table_cells(row: str) -> list:
    return [cell.strip() for cell in re.split(r'(?<!\\)\|', row.strip().strip('|'))]


def check_landscape_rows(landscape_doc: str, landscape: list) -> None:
    """Each category's product rows carry the same labels as its records.

    Page names are shortened by hand, so rows are compared with records as
    counts per category: status label, open-source word and MCP label.
    """
    page, category = Counter(), None
    for line in landscape_doc.splitlines():
        heading = re.match(r'## ([A-Z])\. ', line)
        if heading or line.startswith('## '):
            category = heading[1] if heading else None
        if not category or not line.startswith('| ['):
            continue
        cells = table_cells(line)
        assert len(cells) == 5, 'docs/landscape.md product row needs five columns: ' + cells[0]
        label = re.search(r'\)\s*\*\(([^)]*)\)\*$', cells[0])
        status = 'active'
        if label:
            status = next((value for prefix, value in STATUS_LABELS if label[1].startswith(prefix)), None)
            assert status, 'docs/landscape.md status label is not one of the six in "How to read": ' + cells[0]
        page[category, 'status', status] += 1
        page[category, 'open source', re.match(r'\w+', cells[3])[0]] += 1
        page[category, 'MCP', re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', cells[4])] += 1
    data = Counter()
    for product in landscape:
        category, vendor_wide = product['category'], product.get('mcp_vendor_level')
        mcp = MCP_LABELS[product['mcp_server']]
        assert not (vendor_wide and mcp in ('None found', 'Not checked')), (
            product['id'] + ': mcp_vendor_level is set but no server is recorded')
        data[category, 'status', product['status']] += 1
        data[category, 'open source', OPEN_SOURCE_LABELS[product['open_source']]] += 1
        data[category, 'MCP', mcp + (' (vendor-wide)' if vendor_wide else '')] += 1
    differences = sorted((page - data).items()) + sorted((data - page).items())
    assert page == data, (
        'docs/landscape.md rows and data/landscape.json disagree (category, column, label): ' + str(differences))


def check_cost_model(cost_model, landscape: list) -> None:
    """Every cost-model line names a landscape record, and that record has a price row for the item."""
    records = {product['id']: ' | '.join(row['item'] for row in product.get('pricing_details') or [])
               for product in landscape}
    stack = [cost_model]
    while stack:
        node = stack.pop()
        stack.extend(node.values() if isinstance(node, dict) else node if isinstance(node, list) else ())
        if not isinstance(node, dict) or 'entry' not in node or node['entry'].startswith('('):
            continue
        assert node['entry'] in records, 'data/cost_model.json names an unknown landscape record: ' + node['entry']
        item = re.split(r' \(|,', node.get('item', ''))[0]
        assert item in records[node['entry']], (
            f"data/cost_model.json: {node['entry']} has no price row for {item}")


def check_resource_rows(resource_catalog: str, resources: list) -> None:
    """Each resource's table row shows its recorded star count and says when the repository is archived."""
    rows = [line for line in resource_catalog.splitlines() if line.startswith('| [')]
    for item in resources:
        matches = [row for row in rows if f"]({item['url']}) |" in row]
        assert len(matches) == 1, 'docs/resources.md needs one table row for ' + item['name']
        stars = re.match(r'[\d,]+', table_cells(matches[0])[2])
        assert stars and int(stars[0].replace(',', '')) == item['stars'], (
            f"docs/resources.md star count for {item['name']} does not match resources.json ({item['stars']:,})")
        assert not item.get('archived') or 'archived' in matches[0], (
            f"docs/resources.md row for {item['name']} must say the repository is archived")


def model_pattern(model: str):
    """A model name as a whole token: gpt-4o matches gpt-4o but not gpt-4o-mini or gpt-4.1."""
    return re.compile(r'(?<![\w.-])' + re.escape(model) + r'(?![\w-]|\.\d)')


def check_errata(root: Path, tracked: set, today=None) -> list:
    """Copied files stay byte-identical, so fixes live in docs/errata.md. Every copied file
    that names a model with a shutdown date needs a note there, and a passed shutdown date
    fails until the note is updated. Returns warnings for dates coming up soon."""
    today = today or datetime.now().date()
    errata = json.loads((root / 'errata.json').read_text(encoding='utf-8'))
    page = root / errata['page']
    slugs = heading_slugs(page.read_text(encoding='utf-8'))
    covered = {}
    for entry in errata['entries']:
        assert entry['anchor'] in slugs, f"errata.json: no heading #{entry['anchor']} in {errata['page']}"
        for file in entry['files']:
            assert file in tracked, f'errata.json: {file} is not a copied upstream file in sources.json'
            covered.setdefault(file, set()).update(entry['models'])
    warnings = []
    for item in errata['deprecations']:
        shutdown = datetime.strptime(item['shutdown'], '%Y-%m-%d').date()
        names = ', '.join(item['models'])
        if shutdown <= today and not item['past']:
            raise AssertionError(f'errata.json: {names} shut down on {shutdown}; update {errata["page"]} '
                                 'for the removal and set "past": true')
        if not item['past'] and (shutdown - today).days <= errata['warn_days']:
            warnings.append(f'{names} shut down on {shutdown} ({(shutdown - today).days} days)')
        for model in item['models']:
            pattern = model_pattern(model)
            for file in sorted(tracked):
                if pattern.search((root / file).read_text(encoding='utf-8', errors='replace')):
                    assert model in covered.get(file, set()), (
                        f'{file} names {model} (shutdown {shutdown}) but errata.json has no note for it')
    return warnings


class FrontmatterError(ValueError):
    """A SKILL.md frontmatter block that a YAML parser would reject."""


def _yaml_strip_comment(text):
    quote = None
    for i, ch in enumerate(text):
        if quote == '"':
            if ch == '"':
                quote = None
        elif quote == "'":
            if ch == "'":
                quote = None
        elif ch in '"\'':
            if i == 0 or text[i - 1] in ' \t:,[{':
                quote = ch
        elif ch == '#' and (i == 0 or text[i - 1] in ' \t'):
            return text[:i].rstrip()
    return text.rstrip()


def _yaml_quoted(text, quote):
    i, out = 1, []
    while i < len(text):
        ch = text[i]
        if quote == "'" and ch == "'":
            if text[i + 1:i + 2] == "'":
                out.append("'")
                i += 2
                continue
            return ''.join(out), text[i + 1:]
        if quote == '"' and ch == '\\':
            nxt = text[i + 1:i + 2]
            escapes = {'0': '\0', 'a': '\a', 'b': '\b', 't': '\t', 'n': '\n', 'v': '\v',
                       'f': '\f', 'r': '\r', 'e': '\x1b', ' ': ' ', '"': '"', '/': '/',
                       '\\': '\\', 'N': '\x85', '_': '\xa0'}
            if nxt in escapes:
                out.append(escapes[nxt])
                i += 2
                continue
            if nxt in ('x', 'u', 'U'):
                width = {'x': 2, 'u': 4, 'U': 8}[nxt]
                digits = text[i + 2:i + 2 + width]
                if len(digits) != width or not re.fullmatch(r'[0-9A-Fa-f]+', digits):
                    raise FrontmatterError('bad escape in double-quoted string')
                out.append(chr(int(digits, 16)))
                i += 2 + width
                continue
            raise FrontmatterError('unknown escape in double-quoted string')
        if quote == '"' and ch == '"':
            return ''.join(out), text[i + 1:]
        out.append(ch)
        i += 1
    raise FrontmatterError('unterminated quoted string')


def _yaml_plain_ok(text, flow):
    if not text:
        return
    if text[0] in ',[]{}#&*!|>\'"%@' + chr(96):
        raise FrontmatterError(f'plain value cannot start with {text[0]!r}')
    if text[0] in '-?:' and (len(text) == 1 or text[1] in ' \t'):
        raise FrontmatterError(f'plain value cannot start with {text[0]!r} followed by a space')
    if re.search(r':([ \t]|$)', text):
        raise FrontmatterError('plain value contains ": " (quote the value)')
    if re.search(r'[ \t]#', text):
        raise FrontmatterError('plain value contains " #"')
    if flow and re.search(r'[,\[\]{}]', text):
        raise FrontmatterError('plain value in a flow collection contains a flow character')


class _Flow:
    def __init__(self, text):
        self.s, self.i = text, 0

    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in ' \t':
            self.i += 1

    def value(self):
        self.ws()
        if self.i >= len(self.s):
            return None
        ch = self.s[self.i]
        if ch == '{':
            return self.mapping()
        if ch == '[':
            return self.sequence()
        if ch in '"\'':
            value, rest = _yaml_quoted(self.s[self.i:], ch)
            self.i = len(self.s) - len(rest)
            return value
        start = self.i
        while self.i < len(self.s) and self.s[self.i] not in ',]}':
            if self.s[self.i] == ':' and (self.i + 1 >= len(self.s) or self.s[self.i + 1] in ' \t,]}'):
                break
            self.i += 1
        text = self.s[start:self.i].strip()
        _yaml_plain_ok(text, True)
        return text if text else None

    def key(self):
        value = self.value()
        self.ws()
        if self.i >= len(self.s) or self.s[self.i] != ':':
            raise FrontmatterError('flow mapping entry without ":"')
        self.i += 1
        return value

    def mapping(self):
        self.i += 1
        out = {}
        self.ws()
        if self.i < len(self.s) and self.s[self.i] == '}':
            self.i += 1
            return out
        while True:
            key = self.key()
            out[str(key)] = self.value()
            self.ws()
            if self.i >= len(self.s):
                raise FrontmatterError('unterminated flow mapping')
            ch = self.s[self.i]
            self.i += 1
            if ch == '}':
                return out
            if ch != ',':
                raise FrontmatterError('expected "," or "}" in flow mapping')
            self.ws()
            if self.i < len(self.s) and self.s[self.i] == '}':
                self.i += 1
                return out

    def sequence(self):
        self.i += 1
        out = []
        self.ws()
        if self.i < len(self.s) and self.s[self.i] == ']':
            self.i += 1
            return out
        while True:
            out.append(self.value())
            self.ws()
            if self.i >= len(self.s):
                raise FrontmatterError('unterminated flow sequence')
            ch = self.s[self.i]
            self.i += 1
            if ch == ']':
                return out
            if ch != ',':
                raise FrontmatterError('expected "," or "]" in flow sequence')
            self.ws()
            if self.i < len(self.s) and self.s[self.i] == ']':
                self.i += 1
                return out


def _yaml_value(text):
    text = text.strip()
    if not text:
        return None
    if text[0] in '"\'':
        value, rest = _yaml_quoted(text, text[0])
        rest = rest.strip()
        if rest and not rest.startswith('#'):
            raise FrontmatterError('text after a quoted string')
        return value
    if text[0] in '{[':
        flow = _Flow(text)
        value = flow.value()
        rest = flow.s[flow.i:].strip()
        if rest and not rest.startswith('#'):
            raise FrontmatterError('text after a flow collection')
        return value
    text = _yaml_strip_comment(text)
    _yaml_plain_ok(text, False)
    return text


def parse_frontmatter_yaml(header):
    """Parse the YAML subset used by SKILL.md frontmatter, strictly.

    Supports block mappings nested by spaces, plain, single- and double-quoted
    scalars, literal (|) and folded (>) blocks, flow mappings and sequences on
    one line, and comments. Anything else, and any construct YAML rejects (such
    as an unquoted ": " in a plain value), raises FrontmatterError. Standard
    library only, so verify.py needs no extra install.
    """
    raw = header.replace('\r\n', '\n').split('\n')
    lines = []
    for number, line in enumerate(raw, 2):
        if '\t' in line[:len(line) - len(line.lstrip(' \t'))]:
            raise FrontmatterError(f'line {number}: tab in indentation')
        lines.append((number, line))
    pos = 0

    def skip_blank():
        nonlocal pos
        while pos < len(lines):
            s = lines[pos][1].strip()
            if s and not s.startswith('#'):
                return
            pos += 1

    def indent_of(line):
        return len(line) - len(line.lstrip(' '))

    def block_scalar(parent_indent, style):
        nonlocal pos
        body, block_indent = [], None
        while pos < len(lines):
            number, line = lines[pos]
            if line.strip() and indent_of(line) <= parent_indent:
                break
            if line.strip():
                ind = indent_of(line)
                if block_indent is None:
                    block_indent = ind
                if ind < block_indent:
                    break
            body.append(line)
            pos += 1
        while body and not body[-1].strip():
            body.pop()
        return '\n'.join(body)

    def mapping(indent):
        nonlocal pos
        out = {}
        while True:
            skip_blank()
            if pos >= len(lines):
                return out
            number, line = lines[pos]
            ind = indent_of(line)
            if ind < indent:
                return out
            if ind > indent:
                raise FrontmatterError(f'line {number}: bad indentation of a mapping entry')
            content = line.strip()
            if content.startswith('- ') or content == '-':
                raise FrontmatterError(f'line {number}: sequence entry where a mapping key is expected')
            m = re.match(r'''(?:"((?:[^"\\]|\\.)*)"|'((?:[^']|'')*)'|([^:#]*?))[ \t]*:(?:[ \t]+(.*)|[ \t]*$)''', content)
            if not m:
                raise FrontmatterError(f'line {number}: not a "key: value" mapping entry')
            key = m[1] if m[1] is not None else (m[2].replace("''", "'") if m[2] is not None else m[3].strip())
            if not key:
                raise FrontmatterError(f'line {number}: empty key')
            if key in out:
                raise FrontmatterError(f'line {number}: duplicate key {key!r}')
            value = (m[4] or '').strip()
            pos += 1
            if re.fullmatch(r'[|>](?:[1-9]?[+-]?|[+-][1-9])(?:[ \t]+#.*)?', value):
                out[key] = block_scalar(indent, value[0])
                continue
            if value and not value.startswith('#'):
                try:
                    out[key] = _yaml_value(value)
                except FrontmatterError as error:
                    raise FrontmatterError(f'line {number}: {error}') from None
                continue
            skip_blank()
            if pos < len(lines) and lines[pos][1].strip() and indent_of(lines[pos][1]) > indent:
                out[key] = mapping(indent_of(lines[pos][1]))
            else:
                out[key] = None

    skip_blank()
    if pos >= len(lines):
        raise FrontmatterError('empty frontmatter')
    result = mapping(indent_of(lines[pos][1]))
    skip_blank()
    if pos < len(lines):
        raise FrontmatterError(f'line {lines[pos][0]}: unexpected content')
    return result


def check_frontmatter_yaml(root: Path, originals: set) -> list:
    """Every SKILL.md frontmatter must parse as YAML and be a mapping.

    verify.py reads frontmatter line by line, so a value that no YAML parser
    accepts (an unquoted ": " in a plain description, for example) would pass
    here while a host that loads the skill with a YAML parser skips it.
    Copied skills/<provider>/ files are never edited; a copied file that fails
    is reported in the returned list so it can be recorded as errata.
    """
    originals_dir = root / 'plugins/voice-foundations/skills'
    paths = sorted((root / 'skills').rglob('SKILL.md')) + sorted(originals_dir.rglob('SKILL.md'))
    vendored_failures = []
    for path in paths:
        text = path.read_text(encoding='utf-8')
        match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)', text, re.S)
        rel = path.relative_to(root).as_posix()
        try:
            assert match, 'missing frontmatter'
            data = parse_frontmatter_yaml(match[1])
            assert isinstance(data, dict), 'frontmatter is not a mapping'
        except (AssertionError, FrontmatterError) as error:
            if not path.is_relative_to(originals_dir):
                vendored_failures.append(f'{rel}: {error}')
                continue
            raise AssertionError(f'{rel}: frontmatter is not valid YAML: {error}') from None
    return vendored_failures


def check_triggers(root: Path, originals: set) -> None:
    """Each original skill has trigger cases and a description that says when to use it."""
    cases = json.loads((root / 'evals/triggers.json').read_text(encoding='utf-8'))['cases']
    names = {Path(folder).name for folder in originals}
    counts = Counter(case['expect'] for case in cases)
    assert set(counts) <= names | {'none'}, f'evals/triggers.json names unknown skills: {sorted(set(counts) - names - {"none"})}'
    assert counts['none'] >= 3, 'evals/triggers.json needs at least three prompts that should load no skill'
    for name in sorted(names):
        assert counts[name] >= 4, f'evals/triggers.json needs at least four prompts for {name}'
        header = (root / 'plugins/voice-foundations/skills' / name / 'SKILL.md').read_text(encoding='utf-8')
        description = frontmatter_text(header.split('\n---', 1)[0], 'description')
        assert re.search(r'\bUse (?:when|for)\b', description), f'{name}: description must say "Use when" or "Use for"'
        assert len(description) <= 600, f'{name}: description over 600 characters ({len(description)})'


def check_plugin_links(root: Path) -> None:
    """Installed plugin copies hold only plugins/voice-foundations, so relative links must stay inside it."""
    base = (root / 'plugins/voice-foundations').resolve()
    for md in sorted(base.rglob('*.md')):
        for target in re.findall(r'\]\(([^)\s]+)\)', md.read_text(encoding='utf-8')):
            if re.match(r'[a-z][a-z0-9+.-]*:|#|/', target, re.I):
                continue
            resolved = (md.parent / unquote(target.split('#')[0])).resolve()
            assert resolved == base or base in resolved.parents, (
                f'{md.relative_to(root)}: {target} leaves the plugin folder and breaks in installed copies; '
                'use an absolute GitHub URL')


def check_release(root: Path) -> None:
    """One version for the collection: both plugin manifests and the newest CHANGELOG.md section agree."""
    folder = root / 'plugins/voice-foundations'
    version = json.loads((folder / 'plugin.json').read_text(encoding='utf-8'))['version']
    assert re.fullmatch(r'\d+\.\d+\.\d+', version), 'Plugin version must be MAJOR.MINOR.PATCH'
    assert json.loads((folder / '.claude-plugin/plugin.json').read_text(encoding='utf-8'))['version'] == version, (
        'The two voice-foundations plugin manifests have different versions')
    sections = re.findall(r'^## v(\d+\.\d+\.\d+) \((\d{4}-\d{2}-\d{2})\)$',
                          (root / 'CHANGELOG.md').read_text(encoding='utf-8'), re.M)
    assert sections and sections[0][0] == version, (
        f'CHANGELOG.md must start with a section for the plugin version: ## v{version} (YYYY-MM-DD)')
    assert sections == sorted(sections, key=lambda item: [int(part) for part in item[0].split('.')], reverse=True), (
        'CHANGELOG.md sections must run from the newest version to the oldest')
    assert len({number for number, _ in sections}) == len(sections), 'CHANGELOG.md has a version twice'
    for _, day in sections:
        datetime.strptime(day, '%Y-%m-%d')

    marketplace = json.loads((root / '.claude-plugin/marketplace.json').read_text(encoding='utf-8'))
    for plugin in marketplace['plugins']:
        if plugin.get('source') == './':
            assert plugin.get('version') == version, (
                f"{plugin['name']} in .claude-plugin/marketplace.json must carry version {version}")

    # The version badge and its README line are left to the maintainer (Robert, Dec 15, 2026),
    # so the release check no longer requires them to match the plugin version.


def verify(root=ROOT):
    # root is injected only for the isolated negative checks below.
    global ROOT
    previous, ROOT = ROOT, root.resolve()
    try:
        sources = json.loads((ROOT / 'sources.json').read_text(encoding='utf-8'))
        catalog = (ROOT / 'docs/catalog.md').read_text(encoding='utf-8')
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        tracked = set()
        for source in sources['collections']:
            if source['decision'] != 'vendored':
                continue
            assert re.fullmatch(r'[0-9a-f]{40}', source['sha']), source['repo']
            assert re.fullmatch(r'[0-9a-f]{40}', source.get('candidates_reviewed_head', source['sha'])), source['repo']
            assert source.get('snapshot_url') in (None, source['url'] + '/tree/' + source['sha']), source['repo']
            assert source['license'], source['repo']
            copied_paths = {item['copied_path'] for item in source['copied_files']}
            license_paths = ({'skills/openai/speech/LICENSE.txt',
                              'skills/openai/transcribe/LICENSE.txt'}
                             if source['provider'] == 'openai'
                             else {'licenses/' + source['provider'] + '/LICENSE'})
            assert license_paths <= copied_paths, 'Missing retained license: ' + source['repo']
            assert source['live_url'] == source['url'] + '/tree/' + source['default_branch']
            assert f'](skills/{source["provider"]}/' not in readme, 'Provider README links must use original sources'
            for item in source['copied_files']:
                path = inside(item['copied_path'])
                data = path.read_bytes()
                assert hashlib.sha256(data).hexdigest() == item['sha256'], path
                assert len(data) == item['bytes'], path
                assert item['copied_path'] not in tracked, path
                tracked.add(item['copied_path'])
                if item['upstream_path'].endswith('/SKILL.md') or item['upstream_path'] == 'SKILL.md':
                    original = source['url'] + '/blob/' + source['default_branch'] + '/' + item['upstream_path']
                    assert original in catalog, 'Missing original source: ' + original
        names = set()
        originals_dir = ROOT / 'plugins/voice-foundations/skills'
        skills = sorted((ROOT / 'skills').rglob('SKILL.md')) + sorted(originals_dir.rglob('SKILL.md'))
        for path in skills:
            text = path.read_text(encoding='utf-8')
            match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)', text, re.S)
            assert match, f'Missing frontmatter: {path}'
            header = match[1]
            name_match = re.search(r'^name:\s*([^\r\n]+)', header, re.M)
            assert name_match, path
            name = name_match[1].strip().strip('\"\'')
            assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name), path
            assert len(name) <= 64 and name == path.parent.name, path
            assert name not in names, f'Duplicate skill name: {name}'
            names.add(name)
            # Agent Skills spec: 1 to 1,024 characters. Anthropic's skill rules also bar
            # XML tags in the description and "anthropic" or "claude" in the name.
            description = frontmatter_text(header, 'description')
            assert 0 < len(description) <= 1024, f'Description empty or over 1,024 characters: {path}'
            assert not re.search(r'[<>]', description), f'Angle bracket in description: {path}'
            assert not re.search(r'anthropic|claude', name), f'Reserved word in skill name: {path}'
            if not path.is_relative_to(originals_dir):
                for member in path.parent.rglob('*'):
                    if member.is_file():
                        assert member.relative_to(ROOT).as_posix() in tracked, (
                            f'{member.relative_to(ROOT).as_posix()}: file in a vendored folder is not tracked by git; '
                            'git add it or remove it')
        assert len(skills) == sources['skill_count'], 'Skill count mismatch'
        assert len(tracked) == sources['copied_file_count'], 'Copied count mismatch'
        for warning in check_errata(ROOT, tracked):
            if ROOT == previous:  # the real repo, not a test copy
                print('WARNING: ' + warning)
        originals = {p.parent.relative_to(ROOT).as_posix()
                     for p in originals_dir.rglob('SKILL.md')}
        assert originals == set(sources['original_skills']), 'Original skill index mismatch'
        check_triggers(ROOT, originals)
        for failure in check_frontmatter_yaml(ROOT, originals):
            # Copied files stay byte-identical to sources.json: report, never edit.
            print('VENDORED FRONTMATTER NOT VALID YAML (record as errata): ' + failure)
        check_plugin_links(ROOT)
        finder = readme.split('## Find a skill for the job', 1)[1].split('\n## ', 1)[0]
        listed = re.findall(r'\[(voice-[^]]+)\]\((plugins/voice-foundations/skills/[^/]+)/SKILL.md\)', finder)
        assert sorted(listed) == sorted((Path(folder).name, folder) for folder in originals), (
            'README.md skill finder must link each original skill once by its install name')
        problems = (ROOT / 'docs/common-problems.md').read_text(encoding='utf-8')
        topics = re.findall(r'^## (\d+\. .+)$', problems, re.M)
        jump_links = re.findall(r'\]\(docs/common-problems\.md#([^)]+)\)', readme)
        assert f'covers {len(topics)} problems' in readme and sorted(jump_links) == sorted(map(slug_of, topics)), (
            'README.md troubleshooting links must cover each numbered problem once')
        linked = json.loads((ROOT / 'linked-skills.json').read_text(encoding='utf-8'))
        linked_catalog = (ROOT / 'docs/more-skills.md').read_text(encoding='utf-8')
        origins = {item['repo']: item for item in linked['sources']}
        assert len(origins) == len(linked['sources']) == linked['source_repository_count']
        entries = linked['skills']
        assert len(entries) == len({item['url'] for item in entries}) == linked['selected_skill_count']
        for key in ('current_branch_manifest_count', 'current_branch_manifest_http_200',
                    'current_branch_manifest_hash_matches'):
            assert linked['verification'][key] == len(entries), 'Stale verification counter: ' + key
        assert dict(Counter(item['repository'] for item in entries)) == linked['counts_by_repository']
        assert dict(Counter(item['selection'] for item in entries)) == linked['counts_by_selection']
        for source in origins.values():
            assert re.fullmatch(r'[0-9a-f]{40}', source['head']), source['repo']
            assert re.fullmatch(r'[0-9a-f]{40}', source.get('candidates_reviewed_head', source['head'])), source['repo']
            assert isinstance(source['stars'], int) and source['stars'] >= 0, source['repo']
            datetime.fromisoformat(source['retrieved_at'].replace('Z', '+00:00'))
            assert source['license_status'], source['repo']
            if source['license_path']:
                assert source['license_url'] == ('https://github.com/' + source['repo'] +
                       '/blob/' + source['default_branch'] + '/' + source['license_path'])
        for item in entries:
            source = origins[item['repository']]
            assert item['default_branch'] == source['default_branch'], item['name']
            assert item['pinned_commit'] == source['head'], item['name']
            assert item['path'] == 'SKILL.md' or item['path'].endswith('/SKILL.md'), item['name']
            assert item['selection'] in linked['selection_definitions'], item['name']
            original = ('https://github.com/' + item['repository'] + '/blob/' +
                        source['default_branch'] + '/' + item['path'])
            assert item['url'] == original and original in linked_catalog, item['name']
            assert re.fullmatch(r'[0-9a-f]{64}', item['verified_manifest_sha256']), item['name']
            assert item['purpose'] and item['dependencies'] and item['concerns'], item['name']
        # Docs-hosted skills have no commit: the vendor's own https file, pinned by sha256 and retrieval time.
        docs = linked['docs_hosted_skills']
        assert len(docs) == len({item['name'] for item in docs}) == len({item['url'] for item in docs}) \
            == linked['docs_hosted_skill_count'], 'Docs-hosted count mismatch'
        for key in ('docs_hosted_count', 'docs_hosted_http_200', 'docs_hosted_digest_matches'):
            assert linked['verification'][key] == len(docs), 'Stale verification counter: ' + key
        assert dict(Counter(item['selection'] for item in docs)) == linked['docs_hosted_counts_by_selection']
        for item in docs:
            url = urlsplit(item['url'])
            assert url.scheme == 'https' and url.hostname == item['host'], item['name']
            assert not re.search(r'(?:^|\.)github(?:usercontent)?\.com$', url.hostname), item['name']
            assert re.fullmatch(r'[0-9a-f]{64}', item['sha256']), item['name']
            assert isinstance(item['bytes'], int) and item['bytes'] > 0, item['name']
            datetime.fromisoformat(item['retrieved_at'].replace('Z', '+00:00'))
            assert item['selection'] in linked['selection_definitions'], item['name']
            assert item['purpose'] and item['dependencies'] and item['concerns'], item['name']
            assert item['url'] in linked_catalog, 'Missing docs-hosted link: ' + item['name']
        resources = json.loads((ROOT / 'resources.json').read_text(encoding='utf-8'))
        resource_catalog = (ROOT / 'docs/resources.md').read_text(encoding='utf-8')
        assert len(resources) == len({item['name'] for item in resources}), 'Duplicate resource'
        for item in resources:
            assert isinstance(item['stars'], int) and item['stars'] >= 0, item['name']
            assert re.fullmatch(r'[0-9a-f]{40}', item['commit']), item['name']
            assert item['metadata_source'] and item['retrieved_at'], item['name']
            assert item['url'] in resource_catalog, 'Missing resource link: ' + item['name']
        check_resource_rows(resource_catalog, resources)
        for path in ROOT.rglob('*.py'):
            if '.git' not in path.parts:
                ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
        for path in ROOT.rglob('*'):
            if not path.is_file() or {'.git', '__pycache__', 'node_modules'} & set(path.parts):
                continue
            assert not (path.name == '.env' or
                        path.name.startswith('.env.') and path.name != '.env.example' or
                        path.name in {'id_rsa', 'id_ed25519'}), 'Private file: ' + str(path)
            try:
                content = path.read_text(encoding='utf-8')
            except UnicodeDecodeError:
                continue
            assert not any(pattern.search(content) for pattern in SENSITIVE), \
                'Credential or private-path pattern in: ' + str(path)
        # Figures render through <img> on GitHub: parseable, titled, and self-contained.
        for path in ROOT.rglob('*.svg'):
            relative = path.relative_to(ROOT).as_posix()
            if '.git' in path.parts or relative in tracked:
                continue
            figure = ElementTree.parse(path).getroot()
            assert figure.find('{http://www.w3.org/2000/svg}title') is not None, 'SVG without <title>: ' + relative
            assert not re.search(r'''<script|@import|(?:href|src)\s*=\s*["']https?:|url\(\s*["']?https?:''',
                                 path.read_text(encoding='utf-8')), 'SVG loads an external resource: ' + relative
        anchors = {}
        for path in ROOT.rglob('*.md'):
            if '.git' in path.parts:
                continue
            text = path.read_text(encoding='utf-8')
            text = re.sub(r'```.*?```', '', text, flags=re.S)
            for target in re.findall(r'!?\[[^\]\n]*\]\(([^\s)]+)(?:\s+[^)]*)?\)', text):
                target = target.strip('<>')
                url = urlsplit(target)
                if url.scheme:
                    continue
                local = (path.parent / unquote(url.path)).resolve()
                assert local.is_relative_to(ROOT) and local.exists(), f'{path}: {target}'
                if url.fragment and local.suffix == '.md':
                    if local not in anchors:
                        anchors[local] = heading_slugs(local.read_text(encoding='utf-8'))
                    assert unquote(url.fragment) in anchors[local], f'{path}: no heading for {target}'
        groups = check_provider_table(linked_catalog, {item['url'] for item in entries} | {item['url'] for item in docs})
        bundled = Counter(path.relative_to(ROOT / 'skills').parts[0] for path in (ROOT / 'skills').rglob('SKILL.md'))
        check_readme_providers(readme, groups, bundled, sources)
        for name, anchor, total in re.findall(r'\[([^\]]+)\]\(#([^)]+)\)&nbsp;`(\d+)`', catalog):
            assert int(total) == bundled.get(anchor), f'docs/catalog.md provider skill count is stale: {name}'
        check_release(ROOT)
        product_count = check_published_counts(ROOT, len(skills), len(entries), len(docs), len(resources),
                                               len(originals))
        print(f'PASS: {len(skills)} skills, {len(tracked)} upstream files, '
              f'{len(entries)} linked skills, {len(docs)} docs-hosted skills, {len(resources)} resources, '
              f'{product_count} landscape products; names, descriptions, provenance, licenses, syntax, '
              'figures, published counts, local paths, and bounded credential patterns checked.')
    finally:
        ROOT = previous


if __name__ == '__main__':
    verify()
