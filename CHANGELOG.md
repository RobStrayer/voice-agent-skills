# Changelog

What changed in each release, newest first. Each section is published as the
notes of the GitHub release with the same version. The dated
[review records](docs/reviews/) give the sources behind each change and say
what a review could not check.

## v2.1.0 (2026-12-29)

- **Some states ban artificial-voice sales calls at any hour.** The [phone compliance guide](plugins/voice-foundations/skills/voice-phone-compliance/references/legal-requirements-guide.md#state-telemarketing-laws) listed only calling hours for Maine. Maine also bans sales calls with an automated or artificial voice to homes and mobiles without prior written consent, and Washington bans unsolicited ones from automatic dialing and announcing devices. The guide adds Kentucky (no calls before 10 a.m.), North Carolina's new caller ID rule, and limits in California, Rhode Island and South Dakota. The safe default window now starts at 10 a.m. Whether these bans cover a live AI agent is untested, so ask counsel.
- **Security updates to install.** The [agent security guide](plugins/voice-foundations/skills/voice-agent-security/references/security-guide.md) adds LiveKit server 1.14.0, Twilio's Voice JavaScript SDK 2.19.1 and the Node.js `ws` package. It also corrects how long LiveKit Cloud blocks a removed caller (10 minutes), when it records calls, and what Twilio's Turn Detection may handle.
- **Prices and products that moved.** 27 rows of the [landscape](docs/landscape.md) are corrected. Bolna's 4-cent rate includes the phone line only for calls in India. Dasha now sells pay as you go at $0.08 a minute. Ten products, including LiveKit, have an official MCP server that acts on your account.
- **New dates to plan for.** Five are added to [upcoming dates](docs/landscape.md#upcoming-dates), and Retell AI's GPT-4.1 date is corrected: agents still on it are switched on April 10, 2027, with limited capacity from January 14.
- **Two linked skills added, for 436.** One [moves OpenAI text to speech to Fish Audio](docs/more-skills.md#fish-audio) before OpenAI's January 6 shutdown. The other [tunes ai-coustics speech detection](docs/more-skills.md#ai-coustics) on your own recordings. The notes on 27 skills whose files changed were checked again.
- **Corrected guides.** [Data capture](plugins/voice-foundations/skills/voice-data-capture/references/recognition-aids.md) (vocabulary limits for Azure, Google and Speechmatics), [call reliability](plugins/voice-foundations/skills/voice-call-reliability/references/telephony-guide.md) (a LiveKit transfer can drop the caller after 15 seconds), [turn taking](plugins/voice-foundations/skills/voice-turn-taking/references/turn-taking-guide.md), [audio](plugins/voice-foundations/skills/voice-audio-frontends/references/audio-frontends-guide.md) and [latency](plugins/voice-foundations/skills/voice-latency-audit/SKILL.md).
- **Provider updates.** Four [Cartesia](docs/catalog.md#cartesia) skills are re-copied from upstream.

Update the `voice-foundations` plugin and the Cartesia provider plugin to get the corrected files.

See the [December 29 review](docs/reviews/2026-12-29.md) for sources and test limits.

## v2.0.0 (2026-12-23)

The first number changes because this release removes a plugin you may have
installed. The 13 original skills keep their names.

- **The OpenAI speech plugin is gone.** OpenAI marks its skills repository as deprecated and shuts down the speech and transcription models those two skills use on January 6 and February 26, 2027. If you installed `voice-openai-speech`, uninstall it and read [what to use instead](docs/usage.md#openai-speech-and-transcription-model-deprecations).
- **More skills to choose from.** The [linked index](docs/more-skills.md) grows from 391 to 434 skills and from 64 to 70 providers. New: [Vonage](docs/more-skills.md#vonage), [Phonic](docs/more-skills.md#phonic), [DIDWW](docs/more-skills.md#didww), [Wavix](docs/more-skills.md#wavix), [Vobiz](docs/more-skills.md#vobiz) and [Fonoster](docs/more-skills.md#fonoster), with more from Bland AI, Hookdeck, Inworld, Gradium and others. DIDWW's skills connect a phone number to OpenAI Realtime, GPT-Live and Grok.
- **Every product row checked again.** The [landscape](docs/landscape.md) covers 241 products: 32 are new and three were removed. Prices, model names and closing dates were compared with the vendors' own pages. Azure Communication Services no longer gives phone numbers to new customers and closes in September 2028.
- **Calling hours by state.** The [phone compliance guide](plugins/voice-foundations/skills/voice-phone-compliance/references/legal-requirements-guide.md) replaces one combined window with a table by state, and covers Pennsylvania's new law and Colorado's final AI rules, which take effect on January 14, 2027.
- **Corrected guides.** [Agent security](plugins/voice-foundations/skills/voice-agent-security/references/security-guide.md) (ElevenLabs keeps conversations with no time limit until you set one), [data capture](plugins/voice-foundations/skills/voice-data-capture/references/recognition-aids.md), [turn taking](plugins/voice-foundations/skills/voice-turn-taking/references/turn-taking-guide.md) and [stack selection](plugins/voice-foundations/skills/voice-stack-selection/references/architecture-guide.md).
- **Read tables on a phone.** The website shows each table row as a card on a small screen. Diagrams that appeared as code are now figures, including [where the audio goes](plugins/voice-foundations/skills/voice-stack-selection/references/architecture-guide.md) in a direct or relayed call.
- **Provider updates.** The [LiveKit](docs/catalog.md#livekit) and [Cartesia](docs/catalog.md#cartesia) bundles are re-copied from upstream: eight files changed and one is new. The [resource library](docs/resources.md) swaps two examples that no longer work.
- **Maintainers.** The weekly check reports files a provider adds to a bundled skill, which it missed before.

Update the `voice-foundations` plugin and the LiveKit and Cartesia provider plugins to get the corrected files. A version 1.6.0 was published on December 16 and withdrawn the same day. If you installed it, update to this one.

See the [December 23 review](docs/reviews/2026-12-23.md) for sources and test limits.

## v1.5.2 (2026-12-17)

- **Corrected skill guides.** Six foundation skills now match the vendor pages read on December 17: [turn taking](plugins/voice-foundations/skills/voice-turn-taking/references/turn-taking-guide.md) (LiveKit's multimodal turn detector and its shorter default delays), [speech pipeline](plugins/voice-foundations/skills/voice-speech-pipeline/references/speech-pipeline-guide.md) (AssemblyAI no longer names a default streaming model), [data capture](plugins/voice-foundations/skills/voice-data-capture/references/recognition-aids.md) (keyterm limits for ElevenLabs, AssemblyAI and Cartesia, and Twilio's keypad message), [agent security](plugins/voice-foundations/skills/voice-agent-security/references/security-guide.md), [phone compliance](plugins/voice-foundations/skills/voice-phone-compliance/references/legal-requirements-guide.md) and [media debugging](plugins/voice-foundations/skills/voice-media-debugging/SKILL.md).
- **Check before you rely on Chatterbox.** Its README now says the project was retired in August 2026 and is no longer maintained. The [landscape](docs/landscape.md#open-text-to-speech-models-you-run-yourself) and [resources](docs/resources.md) pages say so, and Resemble AI's hosted speech API is marked status unverified because Resemble's own pages disagree about whether it is still sold.
- **Prices and dates that moved.** The [landscape](docs/landscape.md) updates Retell AI's top rate, Bolna's pay-as-you-go rates, Twilio SIP origination, Inworld TTS-2 and several model rows. The Soniox and Google Cloud retirement dates both moved later. About 165 of the 212 rows were not re-read.
- **Provider updates.** The [ElevenLabs](docs/catalog.md#elevenlabs), [Cartesia](docs/catalog.md#cartesia) and [Twilio](docs/catalog.md#twilio) bundles are re-copied from upstream: eleven files changed.
- **Current host names.** The [usage notes](docs/usage.md) list Grok Build (formerly Cursor), Google Antigravity and Devin Desktop (formerly Windsurf) with their skill folders. The getting-started guide separates OpenAI Realtime and Gemini Live from GPT-Live, which hands reasoning to a backend you choose.
- **Read on a phone.** The Copy button no longer covers the first line of a code block on touch screens, and figures say they can be tapped to enlarge. The Codex install command now fits its box in the skills figure.

Update the `voice-foundations` plugin and the ElevenLabs, Cartesia and Twilio provider plugins to get the corrected files.

See the [December 17 review](docs/reviews/2026-12-17.md) for sources and test limits.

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
