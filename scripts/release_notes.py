"""Print the newest CHANGELOG.md section. The release workflow publishes it as the GitHub release notes.

    python scripts/release_notes.py            # the notes
    python scripts/release_notes.py --version  # the version alone, such as 1.3.0
    python scripts/release_notes.py --base URL # the notes, with relative links made absolute under URL
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def newest(changelog: str):
    """Return (version, date, notes) for the first "## vX.Y.Z (YYYY-MM-DD)" section."""
    match = re.search(r'^## v(\d+\.\d+\.\d+) \((\d{4}-\d{2}-\d{2})\)[ \t]*\n(.*?)(?=^## |\Z)', changelog, re.M | re.S)
    assert match, 'CHANGELOG.md has no section headed "## vX.Y.Z (YYYY-MM-DD)"'
    notes = match[3].strip()
    assert notes, f'CHANGELOG.md section v{match[1]} is empty'
    return match[1], match[2], notes


def main(root=ROOT, arguments=()):
    version, _, notes = newest((root / 'CHANGELOG.md').read_text(encoding='utf-8'))
    plugin = json.loads((root / 'plugins/voice-foundations/plugin.json').read_text(encoding='utf-8'))['version']
    assert version == plugin, f'CHANGELOG.md starts with v{version} but the plugin manifests say {plugin}'
    arguments = list(arguments)
    if arguments == ['--version']:
        return version
    if arguments[:1] == ['--base']:
        # A release page is not in the repository tree, so a relative link would not resolve there.
        return re.sub(r'\]\((?!https?://|#)([^)\s]+)\)', lambda link: f']({arguments[1]}{link[1]})', notes)
    return notes


if __name__ == '__main__':
    print(main(arguments=sys.argv[1:]))
