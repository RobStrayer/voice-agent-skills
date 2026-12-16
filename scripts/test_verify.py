"""Regression check: reject source tampering, long descriptions, mirror links, and accidental secrets."""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
import release_notes
from verify import ROOT, check_errata, check_release, verify



def check_frontmatter_yaml_cases(copy):
    """S2 (Critic r2, PR #33): every SKILL.md frontmatter must be valid YAML."""
    from verify import check_frontmatter_yaml, parse_frontmatter_yaml
    assert check_frontmatter_yaml(copy, set()) == [], 'a SKILL.md frontmatter does not parse'
    skill = copy / 'plugins/voice-foundations/skills/voice-latency-audit/SKILL.md'
    good = skill.read_text(encoding='utf-8')
    lines = good.split('\n')
    end = lines.index('---', 1)
    desc = next(i for i in range(1, end) if lines[i].startswith('description: '))
    value = lines[desc][len('description: '):]
    if value[:1] in ('"', "'"):
        value = value[1:-1]
    bad_cases = {
        'unquoted ": " in the description': 'description: ' + value.replace('why a voice agent', 'why a voice agent is laggy: long pauses and why a voice agent', 1) if ': ' not in value else 'description: laggy: long pauses',
        'unterminated double quote': 'description: "' + value,
        'tab indentation': lines[desc] + '\nmetadata:\n\tauthor: x',
        'text after a quoted string': 'description: "Find out why a voice agent is slow." extra. Use when it lags.',
        'duplicate key': lines[desc] + '\n' + lines[desc],
        'not a mapping': '- just a list item',
    }
    bad_cases['unquoted ": " in the description'] = 'description: Find out why a voice agent feels slow or laggy: long pauses before it answers. Use when users say the agent is slow.'
    for label, replacement in bad_cases.items():
        lines2 = lines[:desc] + replacement.split('\n') + lines[desc + 1:]
        skill.write_text('\n'.join(lines2), encoding='utf-8')
        try:
            check_frontmatter_yaml(copy, set())
            verify(copy)
        except AssertionError as error:
            assert 'frontmatter is not valid YAML' in str(error), (label, error)
        else:
            raise AssertionError('invalid frontmatter was accepted: ' + label)
    skill.write_text(good, encoding='utf-8')
    for ok in ('name: a\ndescription: "quoted: colon is fine"\n', "name: a\ndescription: 'it''s fine: yes'\n",
               'name: a\ndescription: >\n  folded: text\n', 'name: a\nmetadata: {"x": ["y"]}\n'):
        assert isinstance(parse_frontmatter_yaml(ok), dict), ok
    # a copied skill that fails is reported, not rejected, so it can be recorded as errata
    vend = sorted((copy / 'skills').rglob('SKILL.md'))[0]
    vend_good = vend.read_text(encoding='utf-8')
    vend.write_text(vend_good.replace('\ndescription: ', '\ndescription: broken: colon ', 1) if not vend_good.split('\n')[2].startswith(('description: "', "description: '", 'description: >')) else vend_good.replace('\ndescription: ', '\ndescription: "unterminated ', 1), encoding='utf-8')
    failures = check_frontmatter_yaml(copy, set())
    assert len(failures) == 1 and vend.relative_to(copy).as_posix() in failures[0], failures
    vend.write_text(vend_good, encoding='utf-8')
    verify(copy)
    print('PASS: invalid SKILL.md frontmatter is rejected (unquoted ": ", unterminated quote, tab, trailing text, duplicate key, non-mapping); a copied skill that fails is reported for errata.')


def tracked_files(root):
    sources = json.loads((root / 'sources.json').read_text(encoding='utf-8'))
    return {item['copied_path'] for source in sources['collections'] if source['decision'] == 'vendored'
            for item in source['copied_files']}


def check_errata_cases(copy):
    """Copied files can't be edited, so errata.json must cover every retiring model they name."""
    from datetime import date
    tracked = tracked_files(copy)
    errata_file = copy / 'errata.json'
    original_errata = errata_file.read_text(encoding='utf-8')
    check_errata(copy, tracked, today=date(2026, 12, 15))
    errata = json.loads(original_errata)
    errata['entries'] = [e for e in errata['entries'] if not e['anchor'].startswith('openai-speech')]
    errata_file.write_text(json.dumps(errata), encoding='utf-8')
    try:
        check_errata(copy, tracked, today=date(2026, 12, 15))
    except AssertionError as error:
        assert 'gpt-4o-mini-tts-2025-12-15' in str(error) or 'tts-1' in str(error), error
        print('PASS: a copied file that names a retiring model without an errata note is rejected.')
    else:
        raise AssertionError('Uncovered retiring model was accepted')
    errata_file.write_text(original_errata, encoding='utf-8')
    try:
        check_errata(copy, tracked, today=date(2027, 1, 6))
    except AssertionError as error:
        assert 'shut down on 2027-01-06' in str(error), error
        print('PASS: a shutdown date that has passed fails until the errata are updated.')
    else:
        raise AssertionError('Passed shutdown date was accepted')
    warnings = check_errata(copy, tracked, today=date(2026, 12, 20))
    assert any('2027-01-06' in w for w in warnings), warnings
    errata = json.loads(original_errata)
    errata['entries'][0]['anchor'] = 'no-such-heading'
    errata_file.write_text(json.dumps(errata), encoding='utf-8')
    try:
        check_errata(copy, tracked, today=date(2026, 12, 15))
    except AssertionError as error:
        assert 'no heading' in str(error), error
        print('PASS: an errata entry must point at a heading on the errata page.')
    else:
        raise AssertionError('Missing errata heading was accepted')
    errata_file.write_text(original_errata, encoding='utf-8')


def check_plugin_link_cases(copy):
    """A relative link from a foundations skill to a file outside the plugin folder is rejected."""
    skill = copy / 'plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md'
    original = skill.read_text(encoding='utf-8')
    skill.write_text(original + '\n[outside](../../../../examples/README.md)\n', encoding='utf-8')
    try:
        verify(copy)
    except AssertionError as error:
        assert 'leaves the plugin folder' in str(error), error
        print('PASS: a plugin link that leaves the plugin folder is rejected.')
    else:
        raise AssertionError('A plugin link outside the plugin folder was accepted')
    skill.write_text(original, encoding='utf-8')


def check_trigger_cases(copy):
    """A skill description that never says when to use it is rejected."""
    skill = copy / 'plugins/voice-foundations/skills/voice-latency-audit/SKILL.md'
    original = skill.read_text(encoding='utf-8')
    skill.write_text(original.replace('Use when users say', 'When users say', 1).replace(', and for latency', ', or for latency', 1), encoding='utf-8')
    try:
        verify(copy)
    except AssertionError as error:
        assert 'Use when' in str(error), error
        print('PASS: an original skill description must say when to use it.')
    else:
        raise AssertionError('Description without "Use when" was accepted')
    skill.write_text(original, encoding='utf-8')
    triggers = copy / 'evals/triggers.json'
    original_triggers = triggers.read_text(encoding='utf-8')
    data = json.loads(original_triggers)
    data['cases'] = [c for c in data['cases'] if c['expect'] != 'voice-media-debugging']
    triggers.write_text(json.dumps(data), encoding='utf-8')
    try:
        verify(copy)
    except AssertionError as error:
        assert 'voice-media-debugging' in str(error), error
        print('PASS: every original skill needs trigger cases.')
    else:
        raise AssertionError('Skill without trigger cases was accepted')
    triggers.write_text(original_triggers, encoding='utf-8')



def check_windows_checkout_keeps_vendored_bytes():
    """A Windows checkout (core.autocrlf=true or core.eol=crlf) must keep every file hashed in
    sources.json byte-identical to its git blob, so verify's sha256 check passes there too."""
    if not (ROOT / '.git').exists() or shutil.which('git') is None:
        print('SKIP: not a git checkout; cannot test Windows line-ending checkout.')
        return
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull)
    paths = sorted(tracked_files(ROOT))
    with TemporaryDirectory() as directory:
        for label, settings in (('core.autocrlf=true', ['core.autocrlf=true']),
                                ('core.eol=crlf', ['core.autocrlf=false', 'core.eol=crlf'])):
            clone = Path(directory) / label.split('.')[1].split('=')[0]
            command = ['git']
            for setting in settings:
                command += ['-c', setting]
            subprocess.run(command + ['clone', '-q', '--no-local', str(ROOT), str(clone)],
                           check=True, env=env, capture_output=True)
            # Test the files as they are in this working tree, including uncommitted .gitattributes.
            shutil.copytree(ROOT, clone, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns('.git', '__pycache__'))
            # Fresh checkout under those settings: drop the files so git writes them again.
            for path in paths:
                (clone / path).unlink()
            subprocess.run(['git', '-C', str(clone)] + command[1:] + ['checkout', '-q', 'HEAD', '--', '.'],
                           check=True, env=env, capture_output=True)
            changed = [path for path in paths
                       if (clone / path).read_bytes() != subprocess.run(
                           ['git', '-C', str(clone), 'cat-file', 'blob', 'HEAD:' + path],
                           check=True, env=env, capture_output=True).stdout]
            assert not changed, (f'{label} checkout changed {len(changed)} hashed files '
                                 f'(CRLF conversion?): {changed[:3]}')
            result = subprocess.run([os.sys.executable, 'scripts/verify.py'], cwd=clone, env=env,
                                    capture_output=True, text=True)
            assert result.returncode == 0, (label, result.stderr[-500:])
            print(f'PASS: a {label} checkout keeps all {len(paths)} hashed files identical and verify passes.')


if __name__ == '__main__':
    with TemporaryDirectory() as directory:
        copy = Path(directory) / 'collection'
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('.git', '__pycache__'))
        verify(copy)
        sample = copy / 'skills/livekit/building-livekit-agents/SKILL.md'
        original = sample.read_bytes()
        sample.write_bytes(original + b'\nUnrecorded upstream change\n')
        try:
            verify(copy)
        except AssertionError:
            print('PASS: unrecorded upstream content changes are rejected.')
        else:
            raise AssertionError('Tampered upstream content was accepted')
        sample.write_bytes(original)
        skill = copy / 'plugins/voice-foundations/skills/voice-turn-taking/SKILL.md'
        original_skill = skill.read_bytes()
        skill.write_bytes(original_skill.replace(b'\ndescription: ', b'\ndescription: ' + b'x' * 1025 + b' ', 1))
        try:
            verify(copy)
        except AssertionError as error:
            assert 'over 1,024 characters' in str(error), error
            print('PASS: skill descriptions over 1,024 characters are rejected.')
        else:
            raise AssertionError('Over-long skill description was accepted')
        skill.write_bytes(original_skill)
        header_line = next(line for line in original_skill.split(b'\n') if line.startswith(b'description: '))
        skill.write_bytes(original_skill.replace(header_line, b'description: # TODO', 1))
        try:
            verify(copy)
        except AssertionError as error:
            assert 'Description empty' in str(error), error
            print('PASS: a description that YAML reads as empty (only a comment) is rejected.')
        else:
            raise AssertionError('Comment-only skill description was accepted')
        skill.write_bytes(original_skill.replace(header_line, header_line + b' # see <notes>', 1))
        verify(copy)
        print('PASS: a trailing YAML comment is not counted as part of a description.')
        skill.write_bytes(original_skill)
        index = copy / 'linked-skills.json'
        original_index = index.read_bytes()
        changed = json.loads(original_index)
        changed['skills'][0]['url'] = 'https://example.invalid/mirror/SKILL.md'
        index.write_text(json.dumps(changed), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert changed['skills'][0]['name'] in str(error), error
            print('PASS: linked skills must retain their original source URL.')
        else:
            raise AssertionError('Mirror source URL was accepted')
        index.write_bytes(original_index)
        changed = json.loads(original_index)
        changed['docs_hosted_skills'][0]['url'] = 'https://github.com/example/mirror/blob/main/SKILL.md'
        index.write_text(json.dumps(changed), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert changed['docs_hosted_skills'][0]['name'] in str(error), error
            print('PASS: docs-hosted skills must stay on the vendor documentation host.')
        else:
            raise AssertionError('GitHub mirror of a docs-hosted skill was accepted')
        index.write_bytes(original_index)
        changed = json.loads(original_index)
        changed['verification']['current_branch_manifest_hash_matches'] -= 1
        index.write_text(json.dumps(changed), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'Stale verification counter' in str(error), error
            print('PASS: stale manifest-verification counts are rejected.')
        else:
            raise AssertionError('Stale verification count was accepted')
        index.write_bytes(original_index)
        lsvg = copy / 'assets/diagrams/provider-landscape.svg'
        orig_lsvg = lsvg.read_bytes()
        lsvg.write_bytes(orig_lsvg.replace(b'The guide covers ', b'The guide covers 9', 1))  # any count, so the test survives new products
        try:
            verify(copy)
        except AssertionError as error:
            assert 'provider-landscape.svg product count' in str(error), error
            print('PASS: drifted landscape SVG product counts are rejected.')
        else:
            raise AssertionError('Drifted landscape SVG product count was accepted')
        lsvg.write_bytes(orig_lsvg)
        tiers = copy / 'assets/diagrams/skill-architecture.svg'
        original_tiers = tiers.read_text(encoding='utf-8')
        # A correct headline can hide stale subtotals inside the drawing.
        tiers.write_text(original_tiers.replace(' GitHub repo skills', '0 GitHub repo skills', 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'skill-architecture.svg counts' in str(error), error
            print('PASS: skill-tier figure counts that drift from the indexes are rejected.')
        else:
            raise AssertionError('Drifted skill-tier figure count was accepted')
        tiers.write_text(original_tiers, encoding='utf-8')
        more = copy / 'docs/more-skills.md'
        original_more = more.read_text(encoding='utf-8')
        chip = next(part for part in original_more.split(' · ') if part.startswith('[Vapi](#vapi)&nbsp;`'))
        more.write_text(original_more.replace(chip, '[Vapi](#vapi)&nbsp;`999`', 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'provider table count is stale: Vapi' in str(error), error
            print('PASS: provider table counts that drift from their sections are rejected.')
        else:
            raise AssertionError('Stale provider table count was accepted')
        more.write_text(original_more.replace('\n### Vapi\n', '\n### Vapi voice\n', 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'no heading for' in str(error), error
            print('PASS: a renamed heading that breaks links to it is rejected.')
        else:
            raise AssertionError('A link to a heading that no longer exists was accepted')
        more.write_text(original_more, encoding='utf-8')
        front = copy / 'README.md'
        original_front = front.read_text(encoding='utf-8')
        row = next(line for line in original_front.splitlines() if line.startswith('| Bolna |'))
        task = next(line for line in original_front.splitlines() if line.startswith('| [Build a hosted agent]'))
        for changed, message in (
                (original_front.replace(row, row.rsplit(' | ', 1)[0] + ' | 999 |'), 'provider count is stale: Bolna'),
                (original_front.replace(row, ''), 'directory must list every provider'),
                (original_front.replace(row, row + '\n' + row), 'directory must list every provider'),
                (original_front.replace('#bolna)', '#vapi)'), 'wrong directory counts or links: Bolna'),
                (original_front.replace(' bundled](docs/catalog.md#twilio)', ' linked](docs/catalog.md#twilio)'),
                 'wrong directory counts or links: Twilio'),
                (re.sub(r'\[\d+ skills?\]\(docs/catalog.md#cartesia\)', '[999 skills](docs/catalog.md#cartesia)', original_front),
                 'bundled skill count is stale: Cartesia'),
                (original_front.replace('github.com/cartesia-ai/skills', 'github.com/openai/skills'),
                 'wrong provider source: Cartesia'),
                (original_front.replace(task, task.rsplit(' | ', 1)[0] + ' | 999 |'), 'linked task count is stale'),
                (original_front.replace('[Plivo](docs/more-skills.md#plivo)', '[Vapi](docs/more-skills.md#vapi)'),
                 'wrong provider example'),
                (original_front.replace('[voice-turn-taking]', '[voice-data-capture]'), 'skill finder must link'),
                (original_front.replace('#3-phone-plumbing)', '#11-interruptions-and-barge-in)'), 'troubleshooting links')):
            assert changed != original_front, f'Update the README test fixture for {message}'
            front.write_text(changed, encoding='utf-8')
            try:
                verify(copy)
            except AssertionError as error:
                assert message in str(error), error
            else:
                raise AssertionError(f'Bad README was accepted: {message}')
        print('PASS: README navigation, examples, counts and provider directory coverage are checked.')
        front.write_text(original_front, encoding='utf-8')
        guide = copy / 'docs/landscape.md'
        original_guide = guide.read_text(encoding='utf-8')
        row = next(line for line in original_guide.splitlines() if line.startswith('| [A. '))
        guide.write_text(original_guide.replace(row, row.rsplit(' | ', 1)[0] + ' | 999 |', 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'category table does not match' in str(error), error
            print('PASS: landscape category counts that drift from the data are rejected.')
        else:
            raise AssertionError('Stale landscape category count was accepted')
        guide.write_text(original_guide, encoding='utf-8')
        guide.write_text(original_guide.replace('*(deprecated; closed', '*(closed', 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'status label is not one of the six' in str(error), error
            print('PASS: a landscape status label outside the six documented ones is rejected.')
        else:
            raise AssertionError('Unknown landscape status label was accepted')
        guide.write_text(original_guide.replace('](https://mcp.rime.ai) (vendor-wide) |',
                                                '](https://mcp.rime.ai) |', 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'rows and data/landscape.json disagree' in str(error), error
            print('PASS: landscape row labels that drift from the data are rejected.')
        else:
            raise AssertionError('Landscape row label drift was accepted')
        guide.write_text(original_guide, encoding='utf-8')
        costs = copy / 'data/cost_model.json'
        original_costs = costs.read_text(encoding='utf-8')
        costs.write_text(original_costs.replace('"entry": "openai-gpt-6"', '"entry": "openai-small-tiers"', 1),
                         encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'openai-small-tiers has no price row for gpt-6-luna' in str(error), error
            print('PASS: a cost-model line that points at the wrong landscape record is rejected.')
        else:
            raise AssertionError('Cost-model line with the wrong landscape record was accepted')
        costs.write_text(original_costs, encoding='utf-8')
        library = copy / 'docs/resources.md'
        original_library = library.read_text(encoding='utf-8')
        library.write_text(original_library.replace('| 8,273 |', '| 7,964 |', 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'star count for Neywa-Labs/mlx-audio' in str(error), error
            print('PASS: a resource star count that differs from resources.json is rejected.')
        else:
            raise AssertionError('Stale resource star count was accepted')
        library.write_text(original_library, encoding='utf-8')
        log = copy / 'CHANGELOG.md'
        original_log = log.read_text(encoding='utf-8')
        log.write_text(original_log.replace('\n## v', '\n## v9', 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'CHANGELOG.md must start with a section for the plugin version' in str(error), error
            print('PASS: a changelog whose newest version differs from the plugin version is rejected.')
        else:
            raise AssertionError('Changelog and plugin version mismatch was accepted')
        log.write_text(original_log, encoding='utf-8')
        version = release_notes.main(copy, ['--version'])
        # Badges are maintained separately, so a version badge that lags the release is accepted.
        badge = copy / 'assets/badges/version.svg'
        original_badge = badge.read_text(encoding='utf-8')
        badge.write_text(original_badge.replace(f'v{version}', 'v0.0.0'), encoding='utf-8')
        check_release(copy)
        badge.write_text(original_badge, encoding='utf-8')
        print('PASS: a version badge that lags the release is accepted; badges are maintained separately.')
        notes = release_notes.main(copy)
        assert original_log.count(notes) == 1 and '\n## v' not in notes and f'## v{version} (' in original_log
        newest = original_log.index('\n', original_log.index('\n## v') + 1)
        log.write_text(original_log[:newest] + '\n\nSee [a guide](docs/usage.md).' + original_log[newest:],
                       encoding='utf-8')
        published = release_notes.main(copy, ['--base', 'https://example.test/blob/v0/'])
        assert '](docs/' not in published and '](https://example.test/blob/v0/docs/usage.md)' in published
        log.write_text(original_log, encoding='utf-8')
        print('PASS: release notes are the newest changelog section and nothing else, with absolute links.')
        notices = copy / 'THIRD_PARTY_NOTICES.md'
        original_notices = notices.read_text(encoding='utf-8')
        pinned = json.loads((copy / 'sources.json').read_text(encoding='utf-8'))['collections'][0]['sha']
        notices.write_text(original_notices.replace(pinned, '0' * 40, 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'Recorded snapshot link is stale' in str(error), error
            print('PASS: snapshot links that lag the recorded commit are rejected.')
        else:
            raise AssertionError('Stale snapshot link was accepted')
        notices.write_text(original_notices, encoding='utf-8')
        figure = copy / 'assets/diagrams/hero.svg'
        original_figure = figure.read_bytes()
        figure.write_bytes(original_figure.replace(b'<title', b'<image href="https://example.invalid/a.png"/><title', 1))
        try:
            verify(copy)
        except AssertionError as error:
            assert 'external resource' in str(error), error
            print('PASS: figures that load external resources are rejected.')
        else:
            raise AssertionError('Figure with an external resource was accepted')
        figure.write_bytes(original_figure)
        (copy / 'accidental-secret.txt').write_text('ghp_' + 'A' * 32, encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'Credential or private-path pattern' in str(error), error
            print('PASS: accidental credential patterns are rejected without printing values.')
        else:
            raise AssertionError('Credential pattern was accepted')
        for sample in ('sk_' + 'a1' * 24, 'SK' + 'f0' * 16):
            (copy / 'accidental-secret.txt').write_text('key = ' + sample, encoding='utf-8')
            try:
                verify(copy)
            except AssertionError as error:
                assert 'Credential or private-path pattern' in str(error) and sample not in str(error), error
            else:
                raise AssertionError('Provider key pattern was accepted: ' + sample[:3])
        print('PASS: ElevenLabs and Twilio API key patterns are rejected too.')

        (copy / 'accidental-secret.txt').unlink()
        check_errata_cases(copy)
        check_trigger_cases(copy)
        check_plugin_link_cases(copy)
        check_frontmatter_yaml_cases(copy)
        check_windows_checkout_keeps_vendored_bytes()
