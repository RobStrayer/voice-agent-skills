# Changelog

What changed in each release, newest first. Each section is published as the
notes of the GitHub release with the same version. The dated
[review records](docs/reviews/) give the sources behind each change and say
what a review could not check.

## v1.6.0 (2026-12-15)

- **Read the provider errata before you copy code.** A new [errata page](docs/errata.md) lists what is out of date or unsafe in the bundled provider copies, which stay byte-identical to upstream: OpenAI speech and transcription models that shut down on January 6 and February 26, 2027, ConversationRelay's current message types and signature check, PCI and consent rules for Twilio recordings and outbound calls, token minting and safe rendering for ElevenLabs, and more. The verifier now fails if a copied file names a retiring model without a note, or once a shutdown date passes.
- **Check a call before you dial.** `voice-phone-compliance` adds a [pre-dial gate](plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md#pre-dial-check) that fails closed on missing written consent for AI-voice sales calls, do-not-call hits, calling hours in the recipient's time zone, a missing opening disclosure or a missing right-party check.
- **Safer data capture.** The read-back checker rejects negated answers ("don't use 415…"), and `--stdin` keeps caller data out of shell history.
- **Truer costs.** The cost estimator counts started minutes per call from a sample of call lengths, and rejects profiles that would divide by zero. The [per-minute comparison](docs/landscape.md#what-it-costs-per-minute) now runs $0.017 to $0.116 with SIP-trunk telephony and the current OpenAI and Retell prices.
- **Start faster.** A [quickstart](docs/quickstart.md) and an offline [booking starter](examples/booking-starter/) with tests, more sample prompts in the README, and ten new [glossary](docs/glossary.md) terms.
- **Phone details.** SIP final responses, carrier billing increments, codecs and DTMF, NAT, LiveKit cold and warm transfers, answering-machine detection, echo on the phone path, preemptive generation and the Pipecat Twilio serializer.
- **Maintainers.** Skill trigger cases in `evals/triggers.json`, safer site builds (no script-running HTML, no deleting a folder that isn't a build), `llms.txt` on the website, upstream fetches that never carry a token across hosts, and tighter workflow credentials.

Update the plugin to get the new skill text and scripts. See the [December 15 review](docs/reviews/2026-12-15.md) for sources and what was not changed.

## v1.5.1 (2026-12-15)

- **Follow one booking call.** The [README](README.md) shows how the agent hears a time, saves an appointment and starts to confirm it. See how to test what the caller actually heard.
- **Choose a stack.** Every Yes branch now goes right and every No branch goes down. Jump directly to any of the 13 original skills or [20 troubleshooting topics](README.md#troubleshoot-by-symptom).
- **Find a provider.** Browse [six bundled collections](README.md#provider-skills) and eight groups of linked skills. The expandable A to Z directory shows separate counts and links for all 67 providers and authors.

The installed skills and provider snapshots are unchanged. No reinstall is needed.

## v1.5.0 (2026-12-14)

- **Find a skill by name.** Search the [website](https://robstrayer.github.io/voice-agent-skills/) for a provider, task or skill name. Results open the matching catalog entry, including optional skills inside closed sections.
- **Test and improve agents.** The [LiveKit bundle](docs/catalog.md#livekit) adds evaluation writing, result review and scheduled improvements. The [Cartesia bundle](docs/catalog.md#cartesia) adds testing, metrics, tool endpoints, event webhooks and migration from ElevenLabs. Update the provider plugins to get the new files. The 13 foundation skills are unchanged.
- **Check before merging a PolyAI branch.** The current ADK instructions say a merge into `main` goes directly to live callers. Review the branch first.
- **Follow the evidence from a failed call.** The [handbook](docs/handbook.md#04-operate-and-verify) shows how to distinguish a scoring mistake from a booking failure.
- **Provider updates.** The [linked index](docs/more-skills.md) adds Telnyx migration planning and Google CXAS intent routing, follows Bluejay’s renamed setup guide and drops a Bolna placeholder. The weekly check now flags empty, placeholder and HTML responses for review.
- **Install from GitHub.** The installation diagram now distinguishes this repository’s plugin catalogs from public directory listings.
- **Maintainers.** Use Actions → pr-review → Run workflow to request an optional Claude review. Verification and site builds still run automatically.

See the [December 14 review](docs/reviews/2026-12-14.md) for sources and test limits.

## v1.4.0 (2026-12-09)

The guides are now also a website, so each one is a page of its own that a
search engine can index and a post can link to. The skills are the same as in
v1.3.0.

### New

- **Website.** <https://robstrayer.github.io/voice-agent-skills/> has 43 pages:
  the README as the overview, twelve guides, this changelog, the 13 original
  skills and their 16 reference guides. Each page has its own title and
  description, and every heading keeps the anchor it has on GitHub, so a link
  such as `landscape/#what-it-costs-per-minute` works.
- **Built from the same files.** `scripts/build_site.py` renders the Markdown
  as it is, so there is no second copy to keep in step. Links to things that
  are not pages, such as scripts, bundled provider skills and review records,
  go to GitHub. The `pages` workflow builds the site on every pull request and
  publishes it on every push to `main`. The
  [maintenance guide](docs/maintenance.md#the-website) says how to add a page.
- **Each skill page shows how to install that skill**, with the one-line
  command and a link to the other ways.
- **Search and filters.** The search box finds any page or heading. The
  provider landscape, resource library, skill catalog and linked-skills index
  each have one filter box that hides every row that does not match, so
  typing a provider or a task narrows 390 linked skills to the few that fit. A
  link can carry the filter, as in `more-skills/?filter=telnyx`.
- **Easier to read.** Text keeps a readable line length while tables and
  figures use the full width. Every page lists its sections, every heading has
  a link, code blocks have a copy button, and each page ends with the previous
  and next page. The common problems page sets apart what happens, why, and
  what works; the glossary puts each term on its own line. The site follows
  your light or dark setting and loads nothing from another server.

### Checks

- The site build fails on a link to a missing file, page or heading, on a
  guide that `site/pages.json` does not mention, and on a page description too
  long for a search result. `scripts/test_build_site.py` checks that it does.

### What to do

- **Maintainers of a fork:** the `pages` workflow publishes only when GitHub
  Pages is set to deploy from GitHub Actions (Settings, Pages, Source). Until
  then it builds the site and reports that it was not published.

## v1.3.0 (2026-12-08)

Three weeks of upkeep since v1.2.0: two upstream syncs, a refresh of the guides
and the provider landscape, redrawn figures, cleaner provider lists, and a
consistency pass over every page. The plugin manifests carried the number 1.2.1
from December 7, which was never published; its changes are part of this
release.

**In numbers:** 33 bundled provider skills (was 27), 390 linked skills from 64
providers (was 359 from 61), 212 landscape products (was 200). The 13 original
skills are the same set, with updated guidance.

### New

- **Six more Cartesia skills are bundled.** `cartesia-agents`,
  `cartesia-agents-intake` and `cartesia-agents-prompting` cover building,
  briefing and prompting Cartesia Managed Agents; `cartesia-agents-tools`,
  `cartesia-agents-knowledge-base` and `cartesia-agents-multilingual` cover
  their tools, knowledge bases and languages.
- **Four providers join the linked index:** Zoom, Cognigy, Kore.ai and
  Speechify. More skills were added for Plivo, Bolna, Sarvam AI, Telnyx,
  Bluejay, Vapi, Fish Audio, Roark, Hookdeck, Google, AWS, AssemblyAI and
  Azure (now linked from `microsoft/voice-agent`).
- **Twelve products join the provider landscape,** among them Twilio Agent
  Connect, Plivo Voice AI Agents, speech-to-text from Rime, xAI, NVIDIA and
  Meta, and text-to-speech from Soniox, xAI, Gradium and Kyutai. The page now
  has a table of upcoming shutdown and price dates rebuilt from vendor pages.
- **A changelog and automatic releases.** This file is new. Merging a version
  bump now publishes the GitHub release, and the README shows the version.
- **More automatic checks.** The verifier now compares the provider tables,
  the landscape's row labels, the resource library's star counts and the cost
  model with their data files, checks that links to headings land on one, and
  checks that the version and this file agree.

### Updated guidance in the original skills

- **Phone compliance:** the FCC stop-request rules are in force (since
  November 25, 2026); Colorado and Idaho AI-disclosure laws are described from
  their session laws; the EU Article 50(2) grace period has ended.
- **Security:** references moved to the 2026 OWASP Top 10 for LLM
  Applications; five Pipecat and LiveKit security advisories are worked in as
  cases; US SIM-change and port-out rules are covered.
- **Call reliability and data capture:** Twilio Media Streams can now send
  keypad tones into a call.
- **Speech pipeline and turn-taking:** AssemblyAI-STT-3.7, the February 1,
  2027 retirement of Universal-3.5 Pro Realtime, and Silero VAD v6.3.
- **Cost model:** the low-cost cascade is about $0.018 a minute (was $0.015)
  and the managed-platform floor is $0.05 (was $0.04).

### Easier to scan

- **README:** "Skills by provider" is a table that lists every provider with
  two or more skills, largest first, with a total for each category. Bolna
  (17 skills), Hookdeck (9) and Sarvam AI (7) were missing from the old list.
- **Linked skills index:** "Find your provider" is seven A to Z rows where it
  was a 64-row table, and each task now links to its section.
- **Provider landscape:** a table of the nine categories, with what each
  covers and how many products it compares, replaces a run of links.
- **Skill catalog:** the original skills table drops a column that repeated
  the same text thirteen times.
- **Figures:** four architecture figures and the README banner were redrawn.
  The "Level up" figure now shows all thirteen original skills.

### Fixed

- **The thirteenth skill was missing in places.** `voice-data-capture` is now
  in the "Level up" figure, the getting-started guide's list of failures and
  skills, the Claude marketplace description and `SECURITY.md`.
- **Provider landscape:** Stream Agents and Higgs TTS 3 are recorded as
  renamed; Amazon Chime SDK SIP Media Application is labeled deprecated;
  Mistral Voice Agents API and Rime Prism show that their MCP server is
  vendor-wide; Voiceflow is no longer listed as publishing no per-minute
  price.
- **Resource library:** MLX-Audio's star count (8,273) and the archived status
  of Future AGI's Simulate SDK match their records.
- **Skill catalog:** Cartesia's speech-to-text is named "Ink STT", and the
  OpenAI section notes the scheduled removal of the models its skills use.
- **Linked skills index:** the history covers the November 16 refresh, the
  vendor-status note adds the Ultravox and Daily acquisitions, and two skills
  with unpinned installs are named under "Use with care".
- **Original skills:** the EU AI Act's Article 50 is described as in force
  since August 2, 2026; check dates in the phone-compliance and data-capture
  skills match their guides; a spelling-alphabet note about "X-ray" is
  corrected.
- **Guides:** counts in the install guide and research notes are current
  (twelve `compatibility` fields, 46 skill headers, 33 bundled skills, 108
  files); the walkthrough says "cascade" throughout; the documentation review
  points at Cartesia Managed Agents.
- **Contributing:** `CONTRIBUTING.md` says where original skills and provider
  copies each go, and lists all three checks that CI runs.
- **Figures:** text no longer touches the card edges in the landscape and
  use-case figures when a wider font is substituted.

### Removed

- **SLNG** left the linked index: its site served a domain-parking page on
  December 7, 2026. The docs-hosted Bluejay skill was removed after its URL
  returned 404; Bluejay's repository skills remain.
- ElevenLabs' new `migration` skill is not bundled; it is recorded as an
  exclusion with the reason.

Sources and limits: reviews of [November 30](docs/reviews/2026-11-30.md),
[December 7](docs/reviews/2026-12-07.md) and
[December 8](docs/reviews/2026-12-08.md).

## v1.2.0 (2026-11-16)

- **Provider landscape:** 200 products in nine categories (was 184). Sixteen
  were added, among them Mistral Voice Agents API, Genesys Cloud Virtual
  Agent, Cresta AI Agent and Cloudflare Agents SDK (Voice).
- **Skills:** 359 linked skills from 61 providers (was 344) and refreshed
  copies of the ElevenLabs, LiveKit and Cartesia collections. Cartesia retired
  its `cartesia-line` skill upstream, so it was removed here.
- **Compliance and sources:** California AB 1609 is cited from its chaptered
  text. Hume EVI and Octave TTS moved to shut down after November 13, 2026.
  The mid-tier cost example moved to `gpt-6-luna`.
- **Figures and install paths:** four architecture figures in light and dark,
  and install paths for Hermes Agent, Cursor, GitHub Copilot, Gemini CLI and
  Windsurf.
- **Upkeep:** a live Clones badge, and verifier checks for the counts that
  are repeated by hand.

Sources and limits: reviews of [October 30](docs/reviews/2026-10-30.md) and
[November 16](docs/reviews/2026-11-16.md).

Earlier changes are in the [review records](docs/reviews/) and the commit
history; they were not published as releases.
