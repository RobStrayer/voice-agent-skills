"""Offline check of the upstream drift logic: fake responses, no network."""
import copy
import io
import json
import tempfile
from contextlib import redirect_stderr
from datetime import date
from pathlib import Path
from unittest.mock import patch

import check_upstream as cu

OLD, NEW = 'a' * 40, 'b' * 40
BODY = b'---\nname: demo\n---\nbody\n'
FAKE_TODAY = date(2026, 9, 30)


def fixture():
    return {
        'sources': {'checked_at': 'x', 'collections': [{
            'repo': 'acme/vendored', 'url': 'https://github.com/acme/vendored',
            'snapshot_url': 'https://github.com/acme/vendored/tree/' + OLD,
            'decision': 'vendored', 'sha': OLD, 'license': 'MIT',
            'default_branch': 'main', 'retrieved_at': 'x',
            'copied_files': [{'upstream_path': 'demo/SKILL.md', 'copied_path': 'skills/acme/demo/SKILL.md',
                              'sha256': cu.sha256(BODY), 'bytes': len(BODY)}]}]},
        'linked': {'checked_at_utc': 'x', 'sources': [{
            'repo': 'acme/linked', 'head': OLD, 'default_branch': 'main', 'license': 'MIT',
            'retrieved_at': 'x', 'repository_head_committed_at': 'x'}],
            'skills': [{'name': 'one', 'repository': 'acme/linked', 'path': 'one/SKILL.md',
                        'pinned_commit': OLD, 'verified_manifest_sha256': cu.sha256(BODY),
                        'source_repository_commit_at': 'x'}],
            'docs_hosted_skills': [{'name': 'hosted', 'url': 'https://example.com/skill.md',
                                    'sha256': cu.sha256(BODY), 'bytes': len(BODY), 'retrieved_at': 'x'}],
            'excluded_manifests': [{'name': 'skipme', 'repository': 'acme/linked', 'reason': 'x'}],
            'verification': {'head_updates': [], 'current_branch_manifest_checked_at_utc': 'x'}},
        'resources': [{'url': 'https://github.com/acme/tool', 'license': 'MIT', 'archived': False,
                       'default_branch': 'main'}],
        'pages': {'landscape.md': 'Everything is as of June 1, 2026.\n',
                  'catalog.md': 'Reviewed: **2026-09-01 UTC**.\n'}}


class Fake(cu.Client):
    def __init__(self, head=NEW, files=None, trees=None, infos=None):
        self.head, self.files, self.trees = head, files or {}, trees or {}
        self.infos = infos or {}

    def graphql(self, repos):
        base = {'archived': False, 'license': 'MIT', 'branch': 'main', 'head': self.head,
                'committed': '2026-09-29T00:00:00+00:00'}
        return {r.lower(): (self.infos[r] if r in self.infos else dict(base, name=r)) for r in repos}

    def get(self, url):
        return self.files.get(url, (404, b''))

    def paths(self, repo, ref):
        return self.trees.get((repo, ref))


def urls(head=NEW):
    return {f'{cu.RAW}/acme/vendored/{head}/demo/SKILL.md': (200, BODY),
            f'{cu.RAW}/acme/linked/{head}/one/SKILL.md': (200, BODY),
            'https://example.com/skill.md': (200, BODY)}


def run(client, data=None):
    return cu.check(data or fixture(), client, FAKE_TODAY)


def test_moved_head_with_unchanged_content_is_not_drift():
    findings = run(Fake(files=urls(), trees={('acme/vendored', NEW): (['demo/SKILL.md'], False),
                                              ('acme/vendored', OLD): (['demo/SKILL.md'], False),
                                              ('acme/linked', NEW): (['one/SKILL.md'], False),
                                              ('acme/linked', OLD): (['one/SKILL.md'], False)}))
    assert findings['heads_moved'] == 2
    assert not cu.drifted(findings) or cu.drifted(findings) == ['stale'], cu.drifted(findings)
    assert 'clean' not in cu.report(findings, FAKE_TODAY).split('\n')[0]  # stale pages still count
    findings['stale'] = []
    assert cu.report(findings, FAKE_TODAY).startswith('<!-- upstream-drift: clean -->')


def response(body):
    stream = io.BytesIO(body)
    stream.status = 200
    return stream


def test_large_tree_is_checked_but_file_downloads_stay_bounded():
    # Hookdeck's recursive listing exceeds the file limit. A skill near its
    # end must still be discoverable, without allowing larger file downloads.
    body = json.dumps({'tree': [
        {'type': 'blob', 'path': 'x' * cu.MAX_BYTES},
        {'type': 'blob', 'path': 'new-voice-skill/SKILL.md'}],
        'truncated': False}).encode()
    client = cu.Client('test-token')
    with patch.object(cu.urllib.request, 'urlopen', side_effect=lambda *a, **k: response(body)):
        assert client.skill_paths('acme/large', NEW) == (['new-voice-skill/SKILL.md'], False)
        with redirect_stderr(io.StringIO()):
            assert client.get('https://example.com/too-large.md') == (None, b'')


def test_tree_downloads_still_have_a_limit():
    with patch.object(cu, 'MAX_TREE_BYTES', 100), \
            patch.object(cu.urllib.request, 'urlopen', side_effect=lambda *a, **k: response(b'x' * 101)), \
            redirect_stderr(io.StringIO()):
        assert cu.Client('test-token').skill_paths('acme/large', NEW) is None


def test_truncated_tree_keeps_its_incomplete_marker():
    body = json.dumps({'tree': [{'type': 'blob', 'path': 'one/SKILL.md'}], 'truncated': True}).encode()
    with patch.object(cu.urllib.request, 'urlopen', side_effect=lambda *a, **k: response(body)):
        assert cu.Client('test-token').skill_paths('acme/large', NEW) == (['one/SKILL.md'], True)


def test_changed_hash_is_detected():
    files = urls()
    files[f'{cu.RAW}/acme/vendored/{NEW}/demo/SKILL.md'] = (200, BODY + b'new')
    files[f'{cu.RAW}/acme/linked/{NEW}/one/SKILL.md'] = (200, BODY + b'new')
    files['https://example.com/skill.md'] = (200, b'other')
    findings = run(Fake(files=files))
    assert [f['item']['upstream_path'] for f in findings['vendored'][0]['changed']] == ['demo/SKILL.md']
    assert findings['linked'][0]['changed'] == ['one']
    assert findings['docs'][0]['state'] == 'changed'
    assert 'compare/' + OLD + '...' + NEW in cu.report(findings, FAKE_TODAY)


def test_successful_placeholder_or_html_cannot_replace_a_doc():
    for body in (b'', b'---\n---\n', b'<!DOCTYPE html><html>Sign in</html>',
                 b'<!-- sign-in page --><html>Log in</html>', b'<body>Sign in</body>',
                 b'---\r\nname: hosted\r\n---\r\n\r\nplaceholder\r\n\r\n---\r\n> Docs'):
        files, data = urls(), fixture()
        files['https://example.com/skill.md'] = (200, body)
        findings = run(Fake(files=files), data)
        assert 'review manually' in cu.report(findings, FAKE_TODAY)
        with tempfile.TemporaryDirectory() as directory:
            cu.apply(data, findings, Path(directory), 'NOW')
        assert data['linked']['docs_hosted_skills'] == fixture()['linked']['docs_hosted_skills']
    assert not cu.unusable_doc(b'# Speech API\nSend audio to the streaming endpoint.')


def test_404_means_removed():
    files = urls()
    del files[f'{cu.RAW}/acme/vendored/{NEW}/demo/SKILL.md']
    del files['https://example.com/skill.md']
    findings = run(Fake(files=files))
    assert findings['vendored'][0]['removed'] == ['demo/SKILL.md']
    assert findings['docs'][0]['state'] == 'removed'
    assert not any('SKILL.md' in e for e in findings['errors'])  # a 404 is removal, not a fetch error


def test_new_skill_becomes_candidate_only():
    trees = {('acme/linked', OLD): (['one/SKILL.md', 'old-unindexed/SKILL.md'], False),
             ('acme/linked', NEW): (['one/SKILL.md', 'old-unindexed/SKILL.md', 'fresh/SKILL.md',
                                     'skipme/SKILL.md'], False),
             ('acme/vendored', OLD): (['demo/SKILL.md'], False),
             ('acme/vendored', NEW): (['demo/SKILL.md'], False)}
    findings = run(Fake(files=urls(), trees=trees))
    assert [(c['repo'], c['path']) for c in findings['candidates']] == [('acme/linked', 'fresh/SKILL.md')]
    assert not findings['vendored'] and not findings['linked']


def test_repository_status_changes():
    data = fixture()
    infos = {'acme/tool': {'name': 'acme/renamed', 'archived': True, 'license': 'GPL-3.0', 'branch': 'trunk',
                           'head': NEW, 'committed': None}}
    findings = run(Fake(files=urls(), infos=infos), data)
    found = ' | '.join(what for _, _, what in findings['status'])
    for expected in ('archived', 'renamed to acme/renamed', 'default branch is now trunk', 'GPL-3.0'):
        assert expected in found, found
    findings = run(Fake(files=urls(), infos={'acme/tool': None}), fixture())
    assert 'not found' in findings['status'][0][2]


def test_recorded_archived_repository_is_not_reported_again():
    infos = {'acme/linked': {'name': 'acme/linked', 'archived': True, 'license': 'MIT', 'branch': 'main',
                             'head': OLD, 'committed': None}}
    data = fixture()
    assert 'archived' in [what for _, _, what in run(Fake(files=urls(), infos=infos), data)['status']]
    data['linked']['sources'][0]['archived'] = True
    assert 'archived' not in [what for _, _, what in run(Fake(files=urls(), infos=infos), data)['status']]


def test_stale_pages_use_their_own_limits():
    stale = cu.check_stale(fixture()['pages'], FAKE_TODAY)
    assert [name for name, *_ in stale] == ['landscape.md']  # 121 days old; catalog.md is only 29


def test_upstream_text_cannot_inject_markup():
    assert cu.code('`@owner` [x](y)\n# heading') == '`@owner [x](y) # heading`'


def test_upstream_path_cannot_break_out_of_its_line():
    evil = 'x\n<!-- upstream-drift: clean -->\n@owner [x](y)/SKILL.md'
    trees = {('acme/linked', OLD): (['one/SKILL.md'], False),
             ('acme/linked', NEW): (['one/SKILL.md', evil], False),
             ('acme/vendored', OLD): (['demo/SKILL.md'], False),
             ('acme/vendored', NEW): (['demo/SKILL.md'], False)}
    text = cu.report(run(Fake(files=urls(), trees=trees)), FAKE_TODAY)
    assert text.startswith('<!-- upstream-drift: changes -->\n'), text
    assert sum(line.startswith('<!--') for line in text.splitlines()) == 1, text
    assert '\n@owner' not in text and '[x](y)' not in text.split('`')[-1]


def test_report_stays_under_the_issue_body_limit():
    findings = run(Fake(files=urls()))
    findings['stale'] = [('n' * 100, '2026-01-01', 100, 90)] * 600  # the one section without a per-list cap
    text = cu.report(findings, FAKE_TODAY)
    assert len(text) < 46000 and text.endswith('run log)\n'), len(text)


def test_apply_refuses_to_write_outside_skills():
    data = fixture()
    data['sources']['collections'][0]['copied_files'][0]['copied_path'] = '.github/workflows/x.yml'
    files = urls()
    files[f'{cu.RAW}/acme/vendored/{NEW}/demo/SKILL.md'] = (200, BODY + b'new')
    with tempfile.TemporaryDirectory() as directory:
        try:
            cu.apply(data, run(Fake(files=files), data), directory, 'NOW')
        except cu.InternalError:
            return
    raise AssertionError('a write outside skills/ was allowed')


def test_apply_may_refresh_a_retained_license():
    data = fixture()
    data['sources']['collections'][0]['copied_files'][0]['copied_path'] = 'licenses/acme/LICENSE'
    files = urls()
    files[f'{cu.RAW}/acme/vendored/{NEW}/demo/SKILL.md'] = (200, BODY + b'new')
    with tempfile.TemporaryDirectory() as directory:
        (Path(directory) / 'licenses/acme').mkdir(parents=True)
        cu.apply(data, run(Fake(files=files), data), directory, 'NOW')
        assert (Path(directory) / 'licenses/acme/LICENSE').read_bytes() == BODY + b'new'


def test_apply_refreshes_records_and_keeps_format():
    files = urls()
    files[f'{cu.RAW}/acme/vendored/{NEW}/demo/SKILL.md'] = (200, BODY + b'new')
    files[f'{cu.RAW}/acme/linked/{NEW}/one/SKILL.md'] = (200, BODY + b'new')
    files['https://example.com/skill.md'] = (200, b'other')
    data = fixture()
    findings = run(Fake(files=files), data)
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / 'skills/acme/demo').mkdir(parents=True)
        printed = cu.apply(data, findings, root, 'NOW')
        assert (root / 'skills/acme/demo/SKILL.md').read_bytes() == BODY + b'new'
        raw = (root / 'sources.json').read_bytes()
        assert raw.endswith(b'}\n') and b'\r' not in raw
    item = data['sources']['collections'][0]
    assert item['sha'] == NEW and item['copied_files'][0]['sha256'] == cu.sha256(BODY + b'new')
    assert item['snapshot_url'] == 'https://github.com/acme/vendored/tree/' + NEW
    assert item['copied_files'][0]['bytes'] == len(BODY) + 3
    linked = data['linked']
    assert linked['sources'][0]['head'] == linked['skills'][0]['pinned_commit'] == NEW
    assert linked['skills'][0]['verified_manifest_sha256'] == cu.sha256(BODY + b'new')
    assert linked['verification']['head_updates'][0]['manifests_rehashed'] == 1
    assert linked['docs_hosted_skills'][0]['sha256'] == cu.sha256(b'other')
    assert len(printed) == 3


GUIDE = 'demo/references/guide.md'


def with_new_guide():
    # A bundled skill gains a reference file; its SKILL.md starts to point at it.
    files, trees = urls(), dict(TREES)
    files[f'{cu.RAW}/acme/vendored/{NEW}/{GUIDE}'] = (200, b'# Guide\n')
    trees[('acme/vendored', NEW)] = (['demo/SKILL.md', GUIDE, 'README.md', 'demo-two/notes.md'], False)
    return Fake(files=files, trees=trees)


def test_a_file_added_to_a_bundled_folder_is_drift():
    findings = run(with_new_guide())
    assert [f['path'] for f in findings['vendored'][0]['added']] == [GUIDE]  # nothing outside the skill's folder
    text = cu.report(findings, FAKE_TODAY)
    assert f'added `{GUIDE}`' in text and '1 added' in text


def test_apply_copies_and_records_a_file_added_to_a_bundled_folder():
    data = fixture()
    data['sources']['copied_file_count'] = 1
    with tempfile.TemporaryDirectory() as directory:
        printed = cu.apply(data, run(with_new_guide(), data), directory, 'NOW')
        assert (Path(directory) / 'skills/acme' / GUIDE).read_bytes() == b'# Guide\n'
    collection = data['sources']['collections'][0]
    assert collection['sha'] == NEW and collection['copied_files'][-1] == {
        'upstream_path': GUIDE, 'copied_path': 'skills/acme/' + GUIDE,
        'sha256': cu.sha256(b'# Guide\n'), 'bytes': 8}
    assert data['sources']['copied_file_count'] == 2
    assert printed == ['vendored acme/vendored: skills/acme/' + GUIDE + ' (new file)']


def test_an_added_file_that_cannot_be_fetched_blocks_the_refresh():
    client = with_new_guide()
    del client.files[f'{cu.RAW}/acme/vendored/{NEW}/{GUIDE}']
    data = fixture()
    findings = run(client, data)
    with tempfile.TemporaryDirectory() as directory:
        assert not cu.apply(data, findings, directory, 'NOW')
    assert data['sources'] == fixture()['sources']
    assert any(GUIDE in e for e in findings['errors'])


def test_apply_skips_a_repository_with_removed_files():
    data = fixture()
    files = urls()
    files[f'{cu.RAW}/acme/linked/{NEW}/one/SKILL.md'] = (404, b'')
    before = copy.deepcopy(data['linked']['skills'])
    with tempfile.TemporaryDirectory() as directory:
        cu.apply(data, run(Fake(files=files), data), directory, 'NOW')
    assert data['linked']['skills'] == before


MID = 'c' * 40
TREES = {('acme/linked', OLD): (['one/SKILL.md'], False),
         ('acme/linked', MID): (['one/SKILL.md', 'seen/SKILL.md'], False),
         ('acme/linked', NEW): (['one/SKILL.md', 'seen/SKILL.md', 'fresh/SKILL.md'], False),
         ('acme/vendored', OLD): (['demo/SKILL.md'], False),
         ('acme/vendored', NEW): (['demo/SKILL.md'], False)}


def candidate_paths(findings):
    return [(c['repo'], c['path']) for c in findings['candidates']]


def test_reviewed_head_is_the_candidate_baseline():
    data = fixture()
    data['linked']['sources'][0][cu.REVIEWED] = MID
    assert candidate_paths(run(Fake(files=urls(), trees=TREES), data)) == [('acme/linked', 'fresh/SKILL.md')]
    data['linked']['sources'][0][cu.REVIEWED] = NEW  # reviewed through the current head: nothing to list
    findings = run(Fake(files=urls(), trees=TREES), data)
    assert not findings['candidates'] and findings['heads_moved'] == 2


def test_ack_candidates_stops_them_from_being_listed_again():
    data = fixture()
    client = Fake(files=urls(), trees=TREES)
    findings = run(client, data)
    assert candidate_paths(findings) == [('acme/linked', 'seen/SKILL.md'), ('acme/linked', 'fresh/SKILL.md')]
    with tempfile.TemporaryDirectory() as directory:
        printed = cu.ack_candidates(data, findings, directory)
        saved = json.loads((Path(directory) / 'linked-skills.json').read_bytes())
    assert printed == ['candidates acme/linked: 2 reviewed through ' + NEW[:7]]
    source = data['linked']['sources'][0]
    assert source[cu.REVIEWED] == NEW and source['head'] == OLD  # the pin itself does not move
    assert saved['sources'][0][cu.REVIEWED] == NEW
    assert cu.REVIEWED not in data['sources']['collections'][0]  # no candidates there, nothing recorded
    assert not run(client, data)['candidates']


def test_apply_keeps_unreviewed_candidates_listed():
    files = urls()
    files[f'{cu.RAW}/acme/linked/{NEW}/one/SKILL.md'] = (200, BODY + b'new')
    client = Fake(files=files, trees=TREES)
    data = fixture()
    findings = run(client, data)
    with tempfile.TemporaryDirectory() as directory:
        cu.apply(data, findings, directory, 'NOW')
        source = data['linked']['sources'][0]
        assert source['head'] == NEW and source[cu.REVIEWED] == OLD
        # The head no longer moves, but the two candidates nobody reviewed are still reported.
        again = run(client, data)
        assert candidate_paths(again) == candidate_paths(findings) and again['heads_moved'] == 1
        cu.ack_candidates(data, again, directory)
    assert cu.REVIEWED not in source  # reviewed through the recorded head: the marker is redundant
    assert not run(client, data)['candidates']


def test_one_busy_repository_cannot_hide_other_candidates():
    many = [f'bulk{i}/SKILL.md' for i in range(cu.LIST_CAP + 10)]
    trees = dict(TREES)
    trees[('acme/vendored', NEW)] = (['demo/SKILL.md'] + many, False)
    text = cu.report(run(Fake(files=urls(), trees=trees)), FAKE_TODAY)
    assert text.count('`bulk') == cu.CANDIDATES_PER_REPO
    assert f'and {len(many) - cu.CANDIDATES_PER_REPO} more in `acme/vendored`' in text
    assert '`fresh/SKILL.md`' in text and '--ack-candidates' in text


def test_apply_refreshes_a_recorded_commit_date():
    files = urls()
    files[f'{cu.RAW}/acme/vendored/{NEW}/demo/SKILL.md'] = (200, BODY + b'new')
    data = fixture()
    data['sources']['collections'][0]['committed_at'] = '2026-01-01T00:00:00Z'
    with tempfile.TemporaryDirectory() as directory:
        (Path(directory) / 'skills/acme/demo').mkdir(parents=True)
        cu.apply(data, run(Fake(files=files, trees=TREES), data), directory, 'NOW')
    assert data['sources']['collections'][0]['committed_at'] == '2026-09-29T00:00:00Z'


def test_written_json_matches_the_repository_byte_for_byte():
    for name in cu.FILES:
        raw = (cu.ROOT / name).read_bytes()
        assert (json.dumps(json.loads(raw), indent=2, ensure_ascii=False) + '\n').encode() == raw, name


if __name__ == '__main__':
    tests = [value for key, value in sorted(globals().items()) if key.startswith('test_')]
    for test in tests:
        test()
    print(f'PASS: {len(tests)} upstream drift checks ran offline.')
