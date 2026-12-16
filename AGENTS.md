# Working in this repo

Instructions for coding agents (Codex, Claude Code, Cursor and others) that change this repository.

- **Never edit `skills/<provider>/`.** Those files are byte-identical copies pinned in `sources.json`. Put fixes in [docs/errata.md](docs/errata.md) and [errata.json](errata.json); refresh copies only through `scripts/check_upstream.py`.
- **Original skills** live in `plugins/voice-foundations/skills/`. A new or renamed skill needs trigger cases in [evals/triggers.json](evals/triggers.json) and a description that says when to use it.
- **The website is built from these files.** A new page under `docs/` needs an entry in [site/pages.json](site/pages.json). Skill lists, versions, install commands and model names on the site come from the same Markdown, so keep them in step.
- **Before you push**, run:

  ```sh
  python3 scripts/verify.py
  python3 scripts/test_verify.py
  python3 scripts/test_check_upstream.py
  python3 scripts/build_site.py --out /tmp/site && python3 scripts/test_build_site.py
  ```

  and the `--selftest` of every script you touched (see [CONTRIBUTING.md](CONTRIBUTING.md)).
- **Prices and model names** need a source link and the date you checked them.
- Don't commit secrets, call recordings, transcripts or local paths; `verify.py` rejects common key patterns.
