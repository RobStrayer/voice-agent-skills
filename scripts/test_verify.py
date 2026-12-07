"""Regression check: reject source tampering, long descriptions, mirror links, and accidental secrets."""
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from verify import ROOT, verify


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
        tiers.write_text(original_tiers.replace(' linked skills', ' linked skill entries', 1), encoding='utf-8')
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
        row = next(line for line in original_more.splitlines() if line.startswith('| [Vapi](#vapi) | '))
        stale = row.rsplit(' | ', 1)[0] + ' | 999 |'
        more.write_text(original_more.replace(row, stale, 1), encoding='utf-8')
        try:
            verify(copy)
        except AssertionError as error:
            assert 'provider table count is stale: Vapi' in str(error), error
            print('PASS: provider table counts that drift from their sections are rejected.')
        else:
            raise AssertionError('Stale provider table count was accepted')
        more.write_text(original_more, encoding='utf-8')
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
