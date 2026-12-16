# Maintaining the collection

[Home](../README.md) / Maintenance

Reviewed: 2026-12-08 UTC. The website section was added on 2026-12-09.

Keep source links current, repair stale guidance, and add skills that help with
real voice engineering work. A review should produce a change only when there is
useful new evidence. Stars alone are not a reason to add an entry, and a review
with nothing new needs no date-only commit.

## What to review

| Source | Look for | Update when |
| --- | --- | --- |
| Original skill repositories in the catalogs | Renamed skills, changed instructions, new references, scripts, license or ownership changes | The selected skill changes or a new skill fills a useful gap. |
| Provider documentation and release notes | API/SDK migrations, deprecations, model availability, turn behavior, limits | A documented change affects an instruction, example, or architecture decision here. |
| Voice frameworks and models | Releases, maintenance status, new integrations, model-card terms | An entry's description or qualification needs correction. |
| Community discussions | Repeated failure reports, useful new tools, overlooked workflows | A lead can be verified from the original project. |

Resolve the relevant library in Context7 and query the specific feature being
checked. Open the canonical page behind the result. Indexes can lag a release or
return an older SDK example; compare the installed or cited version with the
current reference. If Context7 has no relevant source, use official documentation
directly and record the fallback. Never infer a provider's publication date from
the date you fetched a page.

## Review an update

1. Check local changes, the configured remote, and remote branch state. Preserve
   concurrent work. Confirm the target repository and branch before pushing.
2. Compare the new source with the last observed commit or review record. Read the
   changed instruction and its supporting material. Check whether a reference has
   moved, a default changed, or a model name become an alias for different behavior.
3. Write the smallest useful correction in original prose. Link the claim to its
   exact primary source. Quote only short passages when the precise wording matters;
   label comparisons and design recommendations as engineering judgment.
4. For a new skill, verify the original owner and actual skill path. Prefer a direct
   default-branch link. Avoid plugin mirrors, duplicate names presented as new work,
   generic skills with a voice keyword, and unfinished examples presented as ready.
5. Before copying or refreshing files, inspect their redistribution terms and any
   nested notices. Preserve complete skill folders and record every copied file in
   `sources.json`. Update a snapshot deliberately at an immutable commit. Linking a
   useful source does not require bundling it.
6. Update the affected page's review date and source metadata in `sources.json`,
   `linked-skills.json`, or `resources.json`, as appropriate. Leave unrelated star
   observations and snapshot dates intact. If an upstream URL moves, update its
   primary link while retaining the historical commit as evidence. Then record
   the change as a new version; see [Releases](#releases).
7. Read the final diff for accuracy, readable navigation, executable examples,
   private data, and unintended scope changes. Do not run installers, embedded
   telemetry commands, paid model requests, or example calls as part of research.

Keep the engineering handbook substantive as it grows. Turn taking, audio
frontends, recognition, synthesis, tools, telephony, and operations each need
direct navigation and practical guidance. A new source link does not replace a
worked case, failure analysis, or test worksheet. Keep a skill's required guides
inside its folder so installing it preserves those instructions. Check diagrams
against the revised state and event contracts, and keep each figure's alt text
and `<desc>` in step with the drawing.

Keep every original skill and troubleshooting topic one click from the README.
Use a concrete call to connect the diagrams, the skill finder and the tests.
The [learning path](getting-started.md#where-next) and [problem map](common-problems.md)
live in the guides. Show bundled sources separately from linked examples, then
list each provider and author once in the expandable A to Z directory. Link
nonzero counts to their respective catalog sections. Check the tables on a
phone as well as at GitHub reading width.

Figures follow [diagram style](diagram-style.md): one hand-written SVG per idea,
readable at README width, with a `<title>`, a `<desc>` and a plain-text explanation
beside it. Match the figure to the problem: a timeline for concurrent work, a call
tree for routing, an audio cutaway for echo. Review changed pages at their rendered
reading width. Synthetic traces must say that their values are illustrative, not
measurements or targets.

## How upkeep works

Most upkeep is automatic, and AI is spent only when something really changed.

- **Weekly check.** Every Monday a workflow runs `scripts/check_upstream.py`. It
  batches one GitHub query for every indexed repository, then compares content
  hashes of the tracked files. A repository whose head moved but whose tracked
  files did not change is not drift. It also flags renamed, archived or
  relicensed repositories, changed docs-hosted skills, new `SKILL.md` files that
  are not indexed (candidates only, at most five listed per repository so one
  busy repository cannot hide the rest), pages whose dated Checked, Reviewed or
  as-of line near the top is past its review window (90 days for the landscape
  page, 180 for the rest; a page with no such line is not checked) and broken
  external links. Results go to
  one standing issue labeled `upstream-drift`, titled "Upstream changes", which
  the workflow updates in place and closes when nothing is left to report.
- **Manual PR review.** A maintainer or administrator can open **Actions →
  pr-review → Run workflow**, choose the default branch and enter an open
  pull request number. This is an optional paid Claude review. Opening a PR,
  pushing commits or applying a label never requests one. The workflow skips
  review if the API key is absent. It reads the default branch and a saved
  copy of the diff and posts a comment on the selected PR. Claude has no
  shell and cannot approve, merge or push. Verification and the site build
  continue to run automatically on pull requests.
- **What a maintainer decides.** Whether to merge pull requests from outside
  contributors, whether a candidate skill belongs in the collection, and every
  reply to a person. The review comment is input, not a decision.
- **Mechanical update pull requests.** `python scripts/check_upstream.py --out
  report.md --apply` re-copies changed vendored files, re-pins a linked
  repository whose manifests changed and refreshes docs-hosted hashes. Empty
  files, placeholder pages and HTML responses require manual review and keep
  their previous hashes. Read the `purpose` and `concerns` text of each changed
  entry it lists. Only changes to hashes, pins and dates in the JSON records may merge
  without reading, with `verify` green. `--apply` does not update prose: after
  a vendored re-copy, bring the snapshot links in `docs/catalog.md` and
  `THIRD_PARTY_NOTICES.md` and any changed skill description into line; the
  verifier fails until the links match. Any pull request that re-copies vendored
  files under `skills/` needs its diff read by a maintainer before merge: those
  files are new upstream content that ships to every installer, so check scripts,
  hooks, install commands and URLs as you would for an outside pull request.
- **Candidate skills.** A candidate is a `SKILL.md` that appeared upstream since
  the last review and is neither indexed nor excluded. Index the ones that
  belong, record an `excluded_manifests` entry for a voice-related one you
  reject (so the reason is kept), and then run `python
  scripts/check_upstream.py --out report.md --ack-candidates`. That records a
  `candidates_reviewed_head` on each repository that had candidates, and the
  next report lists only skills added after it. Unrelated skills in a
  multi-domain repository need no individual exclusion. A re-pin by `--apply`
  never acknowledges candidates: they stay listed until you do.
- **Repository settings (check once, in the GitHub UI).** Turn off "Allow GitHub
  Actions to create and approve pull requests", so a workflow token can never
  approve a pull request. Protect `main` by requiring the verify check and
  blocking force pushes and deletion. Only a maintainer merges outside pull
  requests.
- **Quarterly refresh.** Prices and products in [the landscape](landscape.md)
  change quickly. Once a quarter, re-check them against the vendors' own pages.
  The records behind that page live in `data/`: `landscape.json` (products),
  `landscape-market-changes.json` (market changes) and `cost_model.json` (inputs
  to the cost comparison). Edit the data first, then bring the page into line.
  The page generator is not part of this repository.

## The website

The guides are also published at <https://robstrayer.github.io/voice-agent-skills/>,
so each one is a page of its own that a search engine can index and a post can
link to. Nothing is written twice. `scripts/build_site.py` renders the README,
the guides, the changelog, the original skills and their reference guides as
they are, and [`site/pages.json`](../site/pages.json) lists which files become
pages, their names in the menu, and the one-line description a search result
shows.

- **Publishing.** The `pages` workflow builds the site on every pull request
  and publishes it on every push to `main`. Publishing needs GitHub Pages set
  to deploy from GitHub Actions (Settings, Pages, Source). Until that is set
  the workflow still builds the site and says it was not published.
- **A new guide.** Add it to `site/pages.json`, or to `not_published` there if
  it is for maintainers only. The build fails until it is in one of the two.
  Keep its description to 160 characters. A description can use `{products}`,
  `{resources}`, `{skills}`, `{original}`, `{bundled}`, `{linked}` and
  `{providers}`; the build fills them from the guides' own headline counts.
- **Links.** A link to another page becomes a link on the site. A link to
  anything else in the repo, such as a script, a bundled provider skill or a
  review record, goes to that file on GitHub. The build fails on a link or an
  `#anchor` that leads nowhere.
- **Preview.** Run `pip install -r site/requirements.txt`, then
  `python scripts/build_site.py` and `python -m http.server -d _site`.
- **Link previews.** [`site/static/social-card.png`](../site/static/social-card.png)
  is the image a shared page shows. It is a copy of the repository's social
  preview (Settings, General, Social preview), so replace both together.
- **Look.** [`site/static/site.css`](../site/static/site.css) holds the whole
  design. It follows the reader's light or dark setting and uses the colours in
  the [diagram style guide](diagram-style.md). Headings use Bricolage Grotesque,
  kept in `site/static/fonts/` with its license; body text uses the reader's
  own system font. The site loads nothing from another server.
- **Page options.** In `site/pages.json`, `"wide": true` gives a table-heavy
  page the full width. `"filter"` adds one filter box that searches every
  table on the page, and its value is the prompt in the box; a link can carry
  a filter, as in `more-skills/?filter=telnyx`. `"layout"` picks a page style:
  `problems` sets apart the "What happens", "Why" and "What works" parts of
  each problem, and `glossary` puts each term on its own line. `home.actions`
  lists the buttons under the banner on the first page.
- **What the site adds to a guide.** A link beside each heading, a copy button
  on each code block, "On this page", previous and next links, search across
  page names, headings and individual skills, and a filter box above any other table of twelve
  or more rows. The site leaves out what would repeat these: the
  `Home / Page` line, an `On this page:` line and a `## Contents` list. Search,
  filters and copy buttons come from [`site/static/site.js`](../site/static/site.js);
  every page reads in full without it.

## Review dates and maintainer files

- **Review dates.** Each reference guide states when it was last reviewed near its top. When the weekly upstream run or a review changes a guide's facts, update that line in the same pull request; a guide more than 90 days past its date is due for a review. Dates inside SKILL.md bodies are part of the skill text and change only when that text is reviewed.
- **Maintainer files.** These are records for maintainers, not guides for readers, and are not published on the website: [documentation review](documentation-review.md), the dated [reviews](reviews/) (one file per review day), [diagram style](diagram-style.md) and this page. [research.md](research.md) is published because guides cite it.
- **Legal citations.** eCFR, Federal Register and some state statute sites block automated link checks (403, 429 or a redirect to a bot check), so the weekly link check accepts them without proving them. Once a quarter, open every legal link in `voice-phone-compliance` and `voice-agent-security` by hand and record the date in that quarter's review file. A timeout from one network is not proof a link is dead; recheck from another before you change it.

## Releases

The collection has one version number. It is the `version` in both plugin
manifests (`plugins/voice-foundations/plugin.json` and
`plugins/voice-foundations/.claude-plugin/plugin.json`) and the newest section
of [CHANGELOG.md](../CHANGELOG.md). The verifier fails if the three disagree.

A review that changes what a reader or an installed skill gets ends with a new
version, in the same pull request as the change:

1. Choose the number. Raise the last part for corrections and routine upstream
   syncs (1.3.0 to 1.3.1), the middle part when skills, providers, guides or
   figures are added (1.3.0 to 1.4.0), and the first part only when installed
   skills are renamed or removed.
2. Set it in both plugin manifests, in the `version` of each provider entry in
   `.claude-plugin/marketplace.json`, and update the Codex `release_notes` in
   `plugin.json`. A pinned version keeps existing installs on their cached copy
   until it changes, so anything changed under `plugins/voice-foundations/`
   needs a new version to reach them.
3. Update the title and visible version in [the badge](../assets/badges/version.svg).
   Match the README badge's alt text and `?v=X.Y.Z` to the new version so
   GitHub loads a fresh image. The verifier checks all four values.
4. Add a section at the top of `CHANGELOG.md` headed `## vX.Y.Z (YYYY-MM-DD)`.
   Write it for a reader who has not seen the pull request: what is new, what
   was corrected, and anything they should do.

When the pull request merges, the `release` workflow tags that commit and
publishes the changelog section as the GitHub release. It does nothing if the
version already has a release, so a merge that does not change the version
publishes nothing. If a release is missing, run the workflow by hand from the
Actions tab. The README's version badge opens the latest published release.

Release tags are lightweight tags made by the release workflow on the merge commit. A badge or docs-only commit that lands after a tag is not part of that release; the next release picks it up.

## Checks before publication

Run from the repository root:

```sh
python scripts/verify.py
python scripts/test_verify.py
python scripts/test_check_upstream.py
git diff --check
```

If a guide, the README or `site/` changed, also build the website. The `pages`
workflow does this on every pull request:

```sh
pip install -r site/requirements.txt
python scripts/build_site.py
python scripts/test_build_site.py
```

The verifier checks snapshot hashes and retained licenses, skill names and local
Markdown paths, source records, Python syntax, and a bounded set of credential
patterns. It also checks the numbers that are repeated by hand: headline counts
in the README, the catalogs, the skill-tier figure and its alt text, the copied
file count and snapshot links in the notices, the per-provider and per-task
counts in the linked index, the README's skill and troubleshooting links,
provider sources, examples, task totals and A to Z counts, the
per-category product counts on the landscape page, the counts in the research
notes, and the version in the changelog and plugin manifests. It compares three
pages with their data: the landscape's status, open-source and MCP labels per
category, the resource library's star counts and archived notes, and the cost
model's references to landscape records. It also checks that every link to a heading,
such as `more-skills.md#telnyx`, still has a heading to land on. Its regression
check must reject tampered source content. The verify
check runs on every pull request and must pass before merging. Review new links
against the live original sources; a local link check cannot prove that an
external API or skill still works.

Inspect the changed text for credentials, private account data, local usernames,
internal URLs, recordings, and copied project instructions. Pattern matching is
only part of that review. Keep private research artifacts outside the repository.

Land validated, task-owned changes through a pull request from a topic branch
based on reconciled `origin/main`, with the verify check passing. Preserve
unrelated branches and edits. Reconcile a concurrent remote update before opening
the pull request; never force-push over other work. After the merge, read back the
remote commit. Record any unverified source or blocked operation precisely.
