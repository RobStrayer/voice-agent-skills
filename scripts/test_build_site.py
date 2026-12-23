"""Regression check for the website build: the real repo builds, and broken input is rejected."""
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from build_site import ROOT, BuildError, build, relative_url, shorten


def rejected(copy: Path, out: Path, expected: str) -> None:
    try:
        build(copy, out)
    except BuildError as error:
        assert expected in str(error), error
    else:
        raise AssertionError(f'The build accepted input that should fail with: {expected}')


if __name__ == '__main__':
    assert relative_url('', 'landscape/') == 'landscape/'
    assert relative_url('landscape/', '') == '../'
    assert relative_url('landscape/', 'landscape/') == './'
    assert relative_url('skills/voice-turn-taking/', 'assets/diagrams/hero.svg') == '../../assets/diagrams/hero.svg'
    assert shorten('One. Two. ' + 'x' * 200) == 'One. Two.'
    assert len(shorten('word ' * 80)) <= 160 and shorten('word ' * 80).endswith('…')
    print('PASS: links between pages are relative, and long descriptions are cut at a sentence.')

    with TemporaryDirectory() as directory:
        copy, out = Path(directory) / 'collection', Path(directory) / 'site'
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('.git', '__pycache__', '_site', 'node_modules'))
        config = json.loads((copy / 'site/pages.json').read_text(encoding='utf-8'))
        result = build(copy, out, 'https://example.test/docs')
        home = (out / 'index.html').read_text(encoding='utf-8')
        landscape = (out / 'landscape/index.html').read_text(encoding='utf-8')
        skill = (out / 'skills/voice-turn-taking/index.html').read_text(encoding='utf-8')
        assert '<title>Provider landscape | Voice Agent Skills</title>' in landscape
        assert '<link rel="canonical" href="https://example.test/docs/landscape/">' in landscape
        assert 'id="what-it-costs-per-minute"' in landscape, 'headings must keep the anchors GitHub gives them'
        assert 'badgen.net' not in home and 'img.shields.io' not in home, 'the README badge row belongs to GitHub only'
        assert 'href="skills/voice-turn-taking/"' in home and 'href="getting-started/"' in home
        assert f"https://github.com/{config['repository']}/blob/main/LICENSE" in home
        assert 'npx skills add RobStrayer/voice-agent-skills --skill voice-turn-taking' in skill
        assert 'href="turn-taking-guide/"' in skill, 'a skill links to its reference guide on the site'
        assert '\nname: voice-turn-taking' not in skill, 'front matter must not be printed'
        sitemap = (out / 'sitemap.xml').read_text(encoding='utf-8')
        assert sitemap.count('<url>') == result['pages'] and '<loc>https://example.test/docs/</loc>' in sitemap
        missing = (out / '404.html').read_text(encoding='utf-8')
        assert 'noindex' in missing and 'href="https://example.test/docs/landscape/"' in missing
        print(f"PASS: the repo builds into {result['pages']} pages with titles, canonical links and a sitemap.")

        problems = (out / 'common-problems/index.html').read_text(encoding='utf-8')
        reference = (out / 'skills/voice-turn-taking/turn-taking-guide/index.html').read_text(encoding='utf-8')
        index = json.loads((out / 'static/search.json').read_text(encoding='utf-8'))
        assert ['Provider landscape', 'What it costs per minute', 'landscape/#what-it-costs-per-minute'] in index
        entries = [row for row in index if row[2].startswith(('catalog/#skill-', 'more-skills/#skill-'))]
        sources = json.loads((copy / 'sources.json').read_text(encoding='utf-8'))
        linked = json.loads((copy / 'linked-skills.json').read_text(encoding='utf-8'))
        bundled = sum(group.get('vendored_skill_count', 0) for group in sources['collections'])
        assert len(entries) == bundled + len(linked['skills']) + len(linked['docs_hosted_skills'])
        assert len({row[2] for row in entries}) == len(entries), 'skill search addresses must be unique'
        catalogs = {name: (out / name / 'index.html').read_text(encoding='utf-8')
                    for name in ('catalog', 'more-skills')}
        for _, name, address, _ in entries:
            page, anchor = address.split('/#')
            assert catalogs[page].count(f'id="{anchor}"') == 1, name
        assert any(name == 'telnyx-migration' and 'calling' in task for _, name, _, task in entries)
        assert any(name == 'cartesia-agents-testing' and 'rollback' in task for _, name, _, task in entries)
        print(f'PASS: {len(entries)} provider skills have distinct search results and matching anchors.')
        assert '<p class="actions"><a class="button primary" href="usage/">' in home
        assert '<a class="anchor" href="#what-it-costs-per-minute"' in landscape, 'each section heading carries a link'
        assert 'data-filter="' in landscape and '<nav class="neighbours"' in landscape
        assert 'On this page:</strong>' not in landscape and 'id="contents"' not in reference, \
            'the site lists sections itself, so a guide\'s own list is left out'
        assert 'href="#contents"' not in reference
        assert problems.count('data-label="what-happens"') == 20 and problems.count('<p class="refs">') == 20
        # On a phone a table of three or more columns becomes one card per row, so its cells name their column.
        assert '<div class="table-wrap stack"><table role="table">' in landscape
        assert '<td role="cell" data-label="What it covers:">' in landscape
        assert 'class="table-wrap stack"' not in home, 'the README tables have their own phone layout'
        assert '<div class="table-wrap"><table>' in catalogs['more-skills'], 'two columns fit a phone as they are'
        assert (out / 'static/site.js').is_file() and (out / 'static/fonts/OFL.txt').is_file()
        assert 'https://fonts.' not in home and '<script src="http' not in home, 'pages load nothing from another server'
        print(f'PASS: search index of {len(index)} entries, section links, filters and page layouts are built.')

        guide = copy / 'docs/getting-started.md'
        original = guide.read_text(encoding='utf-8')
        guide.write_text(original + '\n[A file that is not there](no-such-file.md)\n', encoding='utf-8')
        rejected(copy, out, 'not a file in this repo')
        print('PASS: a link to a file that does not exist is rejected.')

        guide.write_text(original + '\n[A heading that is not there](landscape.md#no-such-heading)\n', encoding='utf-8')
        rejected(copy, out, 'has no matching heading')
        guide.write_text(original, encoding='utf-8')
        print('PASS: a link to a heading that does not exist is rejected.')

        guide.write_text(original + '\n```mermaid\nflowchart LR\n    A --> B\n```\n', encoding='utf-8')
        rejected(copy, out, 'Mermaid')
        guide.write_text(original, encoding='utf-8')
        print('PASS: a Mermaid block, which the site would print as code, is rejected.')

        stray = copy / 'docs/unlisted.md'
        stray.write_text('# Unlisted\n', encoding='utf-8')
        rejected(copy, out, 'neither a page nor under "not_published"')
        stray.unlink()
        print('PASS: a new guide that site/pages.json does not mention is rejected.')

        pages = copy / 'site/pages.json'
        saved = pages.read_text(encoding='utf-8')
        config['groups'][0]['pages'][0]['description'] = 'x' * 161
        pages.write_text(json.dumps(config), encoding='utf-8')
        rejected(copy, out, 'description is 161 characters')
        pages.write_text(saved, encoding='utf-8')
        print('PASS: a page description too long for search results is rejected.')
