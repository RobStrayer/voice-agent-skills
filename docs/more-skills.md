# More voice skills

[Home](../README.md) / [Skill catalog](catalog.md) / More voice skills

**436 linked skills** · **409 in 80 source repositories** · **27 on vendor documentation sites** · **70 providers** · **Checked December 29, 2026 UTC**

These are skills from voice providers and other authors, linked to where they are published. Nothing here is copied into this repository. Open the original source for current instructions. [Usage notes](usage.md) cover installation and host assumptions. [linked-skills.json](../linked-skills.json) keeps exact source metadata for each skill: commit, hash, license, dependencies and concerns.

## How to read this page

- Each provider keeps its skills together in one section. Use [Find your provider](#find-your-provider) or [Choose a task](#choose-a-task) to jump to it.
- Counts are skill files, not independent capabilities. Language variants and optional workflows count separately. Stars describe the whole repository, not one skill.
- Optional migration and preview skills sit in collapsed blocks inside their provider section. Migration skills move an existing agent between providers. Preview skills target alpha or beta APIs that can change.
- **Published on** marks a docs-hosted skill: a vendor serves the file from its documentation site. It has no commit to pin, so the index records a SHA-256 hash of the file instead.
- **No license file: linked only** means the repository has no license file at the checked commit. This index links to the skill and does not copy it.
- Some skills send telemetry or ask the agent to call the vendor. Read [Use with care](#use-with-care) first.
- [Major providers without an official skill yet](#major-providers-without-an-official-skill-yet) lists widely used providers with no official skill, and the core skills in this repository that cover the same job.

## Find your provider

| | Providers and their linked skills |
| :---: | --- |
| **A&#8209;B** | [Agora](#agora)&nbsp;`1` · [ai-coustics](#ai-coustics)&nbsp;`5` · [AssemblyAI](#assemblyai)&nbsp;`7` · [AWS](#aws)&nbsp;`20` · [Azure](#azure)&nbsp;`12` · [Bland AI](#bland-ai)&nbsp;`30` · [Bluejay](#bluejay)&nbsp;`8` · [Bolna](#bolna)&nbsp;`16` · [Boson AI](#boson-ai)&nbsp;`1` |
| **C&#8209;D** | [CAMB.AI](#cambai)&nbsp;`1` · [Cekura](#cekura)&nbsp;`9` · [Cognigy](#cognigy)&nbsp;`2` · [Coval](#coval)&nbsp;`13` · [Daily](#daily)&nbsp;`1` · [Dasha](#dasha)&nbsp;`1` · [Deepgram](#deepgram)&nbsp;`39` · [DIDWW](#didww)&nbsp;`4` · [Dograh](#dograh)&nbsp;`2` |
| **E&#8209;H** | [ElevenLabs](#elevenlabs)&nbsp;`22` · [Fish Audio](#fish-audio)&nbsp;`5` · [Fonoster](#fonoster)&nbsp;`1` · [Gladia](#gladia)&nbsp;`6` · [Google](#google)&nbsp;`14` · [Gradium](#gradium)&nbsp;`4` · [Hookdeck](#hookdeck)&nbsp;`15` |
| **I&#8209;M** | [iFlytek](#iflytek)&nbsp;`2` · [Inworld](#inworld)&nbsp;`6` · [jambonz](#jambonz)&nbsp;`3` · [Jellypod](#jellypod)&nbsp;`1` · [Kore.ai](#koreai)&nbsp;`1` · [Mahimai Labs](#mahimai-labs)&nbsp;`1` · [Millis AI](#millis-ai)&nbsp;`1` · [Moonshine](#moonshine)&nbsp;`1` |
| **N&#8209;P** | [NVIDIA](#nvidia)&nbsp;`4` · [OpenRouter](#openrouter)&nbsp;`2` · [Patter](#patter)&nbsp;`4` · [Phonic](#phonic)&nbsp;`8` · [Pipecat](#pipecat)&nbsp;`1` · [Plivo](#plivo)&nbsp;`9` · [PolyAI](#polyai)&nbsp;`7` · [pyannoteAI](#pyannoteai)&nbsp;`1` |
| **R** | [Resemble AI](#resemble-ai)&nbsp;`1` · [Retell AI](#retell-ai)&nbsp;`1` · [Rime](#rime)&nbsp;`1` · [Roark](#roark)&nbsp;`9` |
| **S** | [Sarvam AI](#sarvam-ai)&nbsp;`7` · [Shiny](#shiny)&nbsp;`1` · [SignalWire](#signalwire)&nbsp;`1` · [Sinch](#sinch)&nbsp;`6` · [Smallest AI](#smallest-ai)&nbsp;`4` · [Speechify](#speechify)&nbsp;`2` · [StepFun](#stepfun)&nbsp;`3` · [Stream](#stream)&nbsp;`1` · [Superlog](#superlog)&nbsp;`1` · [Synthflow](#synthflow)&nbsp;`11` |
| **T&#8209;U** | [Telnyx](#telnyx)&nbsp;`42` · [Twilio](#twilio)&nbsp;`16` · [Ultravox](#ultravox)&nbsp;`1` |
| **V&#8209;Z** | [Vapi](#vapi)&nbsp;`13` · [Venice AI](#venice-ai)&nbsp;`2` · [Vobiz](#vobiz)&nbsp;`2` · [Vogent](#vogent)&nbsp;`1` · [Voiceflow](#voiceflow)&nbsp;`1` · [voicetest](#voicetest)&nbsp;`1` · [Vonage](#vonage)&nbsp;`5` · [Voximplant](#voximplant)&nbsp;`2` · [Wavix](#wavix)&nbsp;`3` · [Zavu](#zavu)&nbsp;`1` · [Zero Runtime](#zero-runtime)&nbsp;`3` · [Zoom](#zoom)&nbsp;`3` |

## Choose a task

| Your next step | Providers | Linked skills |
| --- | --- | ---: |
| [Build and run an agent on a hosted platform](#managed-voice-agent-platforms) | [Bland AI](#bland-ai) · [Bolna](#bolna) · [Cognigy](#cognigy) · [Dasha](#dasha) · [Dograh](#dograh) · [ElevenLabs](#elevenlabs) · [Kore.ai](#koreai) · [Millis AI](#millis-ai) · [Patter](#patter) · [Phonic](#phonic) · [PolyAI](#polyai) · [Retell AI](#retell-ai) · [Smallest AI](#smallest-ai) · [Synthflow](#synthflow) · [Ultravox](#ultravox) · [Vapi](#vapi) · [Vogent](#vogent) · [Voiceflow](#voiceflow) · [Voximplant](#voximplant) · [Zoom](#zoom) | 131 |
| [Connect phone numbers, SIP trunks, or call control](#phone-and-calling-platforms) | [Agora](#agora) · [DIDWW](#didww) · [Fonoster](#fonoster) · [jambonz](#jambonz) · [Plivo](#plivo) · [SignalWire](#signalwire) · [Sinch](#sinch) · [Telnyx](#telnyx) · [Twilio](#twilio) · [Vobiz](#vobiz) · [Vonage](#vonage) · [Wavix](#wavix) · [Zavu](#zavu) | 94 |
| [Add speech recognition, speech synthesis or audio cleanup](#speech-to-text-and-text-to-speech-apis) | [ai-coustics](#ai-coustics) · [AssemblyAI](#assemblyai) · [Boson AI](#boson-ai) · [CAMB.AI](#cambai) · [Deepgram](#deepgram) · [Fish Audio](#fish-audio) · [Gladia](#gladia) · [Gradium](#gradium) · [iFlytek](#iflytek) · [Inworld](#inworld) · [Jellypod](#jellypod) · [Moonshine](#moonshine) · [OpenRouter](#openrouter) · [pyannoteAI](#pyannoteai) · [Rime](#rime) · [Sarvam AI](#sarvam-ai) · [Shiny](#shiny) · [Speechify](#speechify) · [StepFun](#stepfun) · [Venice AI](#venice-ai) | 97 |
| [Build on a framework, SDK or real-time media stack](#frameworks-and-real-time-infrastructure) | [Daily](#daily) · [NVIDIA](#nvidia) · [Pipecat](#pipecat) · [Stream](#stream) · [Zero Runtime](#zero-runtime) | 10 |
| [Use a cloud provider's voice and speech services](#cloud-providers) | [AWS](#aws) · [Azure](#azure) · [Google](#google) | 46 |
| [Test, simulate, or monitor an agent](#testing-evaluation-and-monitoring) | [Bluejay](#bluejay) · [Cekura](#cekura) · [Coval](#coval) · [Roark](#roark) · [Superlog](#superlog) · [voicetest](#voicetest) | 41 |
| [Verify webhooks or detect synthetic voices](#webhooks-and-security) | [Hookdeck](#hookdeck) · [Resemble AI](#resemble-ai) | 16 |
| [Draft a spoken prompt with worked examples](#community-references) | [Mahimai Labs](#mahimai-labs) | 1 |

Some skills sit under their provider instead of a task group. Test skills: [ElevenLabs](#elevenlabs), [Vapi](#vapi), [Synthflow](#synthflow), [Bland AI](#bland-ai), [Bolna](#bolna), [PolyAI](#polyai), [AWS](#aws) and [Google](#google). Security and webhook skills: [Twilio](#twilio), [ElevenLabs](#elevenlabs) and [Telnyx](#telnyx). Migration skills (15) are under [Telnyx](#telnyx), [Vapi](#vapi), [ElevenLabs](#elevenlabs), [AWS](#aws), [Bland AI](#bland-ai), [Bolna](#bolna), [Google](#google) and [Fish Audio](#fish-audio). Spoken-prompt skills are also under [Vapi](#vapi), [Bolna](#bolna) and [Synthflow](#synthflow).

## Managed voice-agent platforms

These platforms host the agent for you. You set up the agent, its tools and its phone numbers in a dashboard or through an API, and the skills teach a coding agent that API. Most of them can place real calls, buy numbers or change a live agent, so check what an instruction will do before you run it.

### Bland AI

- [CINTELLILABS/bland-plugins](https://github.com/CINTELLILABS/bland-plugins) · **0 stars** · [MIT](https://github.com/CINTELLILABS/bland-plugins/blob/main/LICENSE)
- [Skill index on docs.bland.ai](https://docs.bland.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Bland publishes one skill on its documentation site. The others come from a plugin repository in CINTELLILABS, Bland's GitHub organization: Bland's own npm SDK, published by bland.ai accounts, names that organization as its source. The plugin has a v1 set for pathways and personas and a v2 set for agent versions. The two do not mix, so ask which version an agent uses before you apply either. The plugin also installs hooks and Node scripts, and several skills rely on plugin commands that are not in the skill folder. Read the hooks before you install the plugin. See [Use with care](#use-with-care).

| Task | Skill |
| --- | --- |
| Build, test, publish and promote Bland AI v2 voice agents for phone calls, attach tools and knowledge, and place calls through the API. *Published on docs.bland.ai.* | [blandai](https://docs.bland.ai/.well-known/agent-skills/blandai/skill.md) |

**v1: build and run**

| Task | Skill |
| --- | --- |
| Place, follow and stop outbound calls, with voice, caller ID, voicemail, recording and noise-cancellation settings. | [calls](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/calls/SKILL.md) |
| Author, validate, test and publish conversational pathways as a local workspace of nodes, edges, prompts and unit tests. | [pathways](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/pathways/SKILL.md) |
| Create and edit personas (voice, call settings, knowledge bases, tools, pathway routing) and promote drafts to production. | [persona](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/persona/SKILL.md) |
| Load text or web content into knowledge bases and test that mid-call retrieval returns the right passage. | [knowledge](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/knowledge/SKILL.md) |
| Build, test and manage custom tools and integrations (REST tools, webhooks, CRM calls) and the secrets they use. | [tools](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/tools/SKILL.md) |
| Inspect, monitor and diagnose automations, the triggers and pipelines that place calls or send texts. The skill says creating or changing them fails through the API, a gap that may since have been fixed. | [automations](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/automations/SKILL.md) |
| Call the Bland REST API docs first, through generic read and write tools or, when those are missing, exact named endpoint tools. | [api](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/api/SKILL.md) |

**v1: review and test**

| Task | Skill |
| --- | --- |
| Find real calls, compare them with the pathway and get an evidence-quoted verdict without changing anything. | [call-review](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/call-review/SKILL.md) |
| Reproduce and root-cause pathway, tool and agent problems with a scripted chat simulation or a call log. | [debug](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/debug/SKILL.md) |
| Query call analytics (volume, outcomes, durations, costs, trends) and build extraction schemas, dispositions and dashboards. | [analytics](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/analytics/SKILL.md) |
| Build, calibrate and run LLM-judge evaluations of real calls, with cost estimates and per-call evidence. | [evals](https://github.com/CINTELLILABS/bland-plugins/blob/main/skills/evals/SKILL.md) |

**v2: build and ship**

| Task | Skill |
| --- | --- |
| Design and build a new v2 agent: scenario architecture, hub and entry authoring, steps, edges, tools and conduct rules. | [v2-authoring](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/v2-authoring/SKILL.md) |
| Ship and operate v2 agents: which version answers each channel, publish, promote and rollback, staged rollouts, A/B tests and inbound number binding. | [v2-lifecycle](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/v2-lifecycle/SKILL.md) |
| Update, repair and debug an existing v2 agent without overwriting other editors' work. | [v2-maintenance](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/v2-maintenance/SKILL.md) |
| Explain and debug v2 runtime behavior: routing decision order, interruptions, and hub and scenario semantics. | [v2-runtime](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/v2-runtime/SKILL.md) |
| Author and debug v2 version snapshots by hand: the JSON for the behavior graph, steps, edges, tools and settings. | [v2-snapshot](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/v2-snapshot/SKILL.md) |
| Work with the v2 API from a coding workspace: find docs, edit agent JSON in files and reconcile unsaved page state with saved versions. | [api-workspace](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/api-workspace/SKILL.md) |

**v2: build an integration, connect SIP and roll out**

| Task | Skill |
| --- | --- |
| Map one documented API endpoint to one Bland agent tool, test a success and an error case against a sandbox, and attach it in development. | [api-tool-from-docs](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/api-tool-from-docs/SKILL.md) |
| Build a Bland phone agent that books one appointment type against a sandbox, attach a number to it, and prove it with two real test calls. | [booking-pilot](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/booking-pilot/SKILL.md) |
| Connect a carrier, PBX or contact-center platform to Bland over SIP, covering trunks, numbers, headers, transfers, test calls and SIP error codes. | [sip-setup](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/sip-setup/SKILL.md) |
| Send a small approved share of live Bland calls to a new agent version, check the calls against a gate, and decide to expand, hold or roll back. | [canary-rollout](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/canary-rollout/SKILL.md) |
| Compare a failing Bland call with a working one to find the first field that differs, the scope of the fault and who should fix it. | [integration-diagnosis](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/integration-diagnosis/SKILL.md) |
| Turn a symptom such as dead air into a Bland alert rule with a threshold, window and minimum call count, and backtest it on past calls. | [alert-rules](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/alert-rules/SKILL.md) |

**v2: test and analyze**

| Task | Skill |
| --- | --- |
| Turn one failed Bland call into a repeatable simulation with synthetic callers and saved tool responses, shown to fail before the fix and pass after it. | [call-regression-test](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/call-regression-test/SKILL.md) |
| Check whether what a Bland agent told a caller really happened by comparing the transcript, the tool log and the saved business record. | [call-outcome-verification](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/call-outcome-verification/SKILL.md) |
| Verify v2 agents with platform simulations, test-chat probes, speech-to-speech tests, messaging previews, API chat and real test calls, with safety rules for tests that fire real integrations. | [v2-testing](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/v2-testing/SKILL.md) |
| Create and calibrate v2 evaluation judges, run evaluations and simulations and read failed, partial or inconclusive scores. | [evaluations](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/evaluations/SKILL.md) |
| Find, categorize and analyze calls, texts and chats in bulk with paginated API retrieval and code-based analysis, and inspect live calls and contacts. | [call-analysis](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/call-analysis/SKILL.md) |

<details>
<summary>Migration (1 optional skill)</summary>

Use these to move an existing agent or integration. They can change application code, create resources, and transfer configuration. Review the requested scope before you authorize them.

| Task | Skill |
| --- | --- |
| Hand-migrate a v1 pathway or persona export into a v2 agent, with architecture rules and a verification bar. | [v2-migration](https://github.com/CINTELLILABS/bland-plugins/blob/main/v2/skills/v2-migration/SKILL.md) |

</details>

Text simulations run the real agent with its real integrations, so a webhook, a CRM write or a scheduler can fire during a test. Sort every integration into read or write before you test. The repository also has setup, triage and messaging skills. They are not linked, because they are connection, issue-tracking and text-message tools, not voice workflows. The v2 skills link to each other and to a shared API reference, so install the whole plugin. Several more v2 skills cover dashboard jobs such as environments, dispositions and reports, and are left out for that reason.

### Bolna

- [bolna-ai/skills](https://github.com/bolna-ai/skills) · **3 stars** · [MIT](https://github.com/bolna-ai/skills/blob/main/LICENSE)

Use the repository skills below. On December 14, 2026 the separate docs-hosted file contained only a placeholder. Several repository skills load shared reference files from the repository's main branch, so those files are not pinned to the checked commit. The build-integration skill keeps its receiver templates in a references folder inside its own folder, so install the whole folder.

| Task | Skill |
| --- | --- |
| Turn a plain-language brief into a live Bolna voice agent: ask only what is missing, write the prompt, pick voice, transcriber and telephony from the account, create the agent after approval and offer one test call. | [agent-from-brief](https://github.com/bolna-ai/skills/blob/main/agent-from-brief/SKILL.md) |
| Build a Bolna voice agent with the v2 API: LLM, TTS, STT, telephony, RAG, routes and multilingual settings. | [create-agent](https://github.com/bolna-ai/skills/blob/main/create-agent/SKILL.md) |
| Add function tools (HTTP calls, call transfer, Cal.com booking, DTMF) to a Bolna voice agent's configuration. | [setup-tools](https://github.com/bolna-ai/skills/blob/main/setup-tools/SKILL.md) |
| Turn an OpenAPI or Swagger spec into Bolna custom functions for a voice agent, and generate a FastAPI or Express receiver that proxies calls and handles call webhooks with an IP allowlist, a shared secret and de-duplication. | [build-integration](https://github.com/bolna-ai/skills/blob/main/build-integration/SKILL.md) |
| Map a Bolna-hosted or connected-provider phone number to an agent for inbound calls, with optional IVR menus, caller lookup and spam limits; numbers on your own SIP trunk go through setup-sip-trunk. | [setup-inbound](https://github.com/bolna-ai/skills/blob/main/setup-inbound/SKILL.md) |
| Connect your own SIP carrier to Bolna with the current /trunk API: create trunks, add carrier IPs and gateways, add numbers, assign agents, switch agents to the trunk provider and verify with echo test calls. | [setup-sip-trunk](https://github.com/bolna-ai/skills/blob/main/setup-sip-trunk/SKILL.md) |
| Place, schedule, retry and cancel outbound Bolna calls with per-call variables, using curl or bundled scripts. | [make-call](https://github.com/bolna-ai/skills/blob/main/make-call/SKILL.md) |
| Test and tune a Bolna voice agent in a loop: place a test call to the user's own phone, read the debug bundle, propose one fix, apply it on confirmation and call again, with a fixed list of awkward cases. | [test-agent](https://github.com/bolna-ai/skills/blob/main/test-agent/SKILL.md) |
| Audit one Bolna voice agent with a read-only check of 16 settings (timeouts, telephony against the number, webhook, dispositions, prompt variables, language, providers, recent call outcomes) and report pass, warn or fail with evidence and the fix. | [audit-agent](https://github.com/bolna-ai/skills/blob/main/audit-agent/SKILL.md) |
| Diagnose a Bolna call from its execution ID or from a symptom, using the debug bundle, transcript, latency data and logs, then name the agent field to change. | [debug-bolna-calls](https://github.com/bolna-ai/skills/blob/main/debug-bolna-calls/SKILL.md) |
| Write and repair Bolna voice-agent prompts in a fixed section format for Hindi, English and Hinglish calls. | [prompt-writing](https://github.com/bolna-ai/skills/blob/main/prompt-writing/SKILL.md) |
| Build a Bolna calling workflow (who to call, retries, call windows, routing on call outcomes, API and WhatsApp steps) from a one-line request, a business process in plain text or a full spec, then save, validate and fix it; launch-workflow-campaign runs it over a contact list. | [build-workflow](https://github.com/bolna-ai/skills/blob/main/build-workflow/SKILL.md) |
| Run a published Bolna workflow over a contact list: create a draft campaign pinned to a version, upload and fix contact rows, start or schedule it only after the user confirms, then monitor, pause, resume or abort and read the report. | [launch-workflow-campaign](https://github.com/bolna-ai/skills/blob/main/launch-workflow-campaign/SKILL.md) |

<details>
<summary>Preview and beta APIs (1 optional skill)</summary>

These target alpha or beta features or APIs that can change. Check the current documentation before you use them.

| Task | Skill |
| --- | --- |
| Design node-based Bolna voice flows with routing edges, static nodes, silence handling and live event injection. | [bolna-graph-agents](https://github.com/bolna-ai/skills/blob/main/bolna-graph-agents/SKILL.md) |

</details>

<details>
<summary>Migration (2 optional skills)</summary>

Use these to move an existing agent or integration. Publishing workflows and test calls modify live Bolna settings and incur call charges. The migrate-to-bolna skill runs the @bolna/migrate npm package through `npx` without a pinned version, and this index did not review that package. The package was first published on December 2, 2026 and names no source repository. launch-workflow-campaign places real outbound calls over a contact list and gives no consent or do-not-call guidance; see [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) first.

| Task | Skill |
| --- | --- |
| Move an existing Bolna `POST /call` integration onto a Bolna workflow for retries, routing and scheduled follow-ups. | [migrate-call-to-workflow](https://github.com/bolna-ai/skills/blob/main/migrate-call-to-workflow/SKILL.md) |
| Migrate an ElevenLabs, Vapi, LiveKit Agents or Pipecat voice setup to Bolna with the @bolna/migrate CLI: dry run and gap report first, then agents, tools, knowledge bases, dispositions, provider keys, SIP trunks and numbers, with rollback. | [migrate-to-bolna](https://github.com/bolna-ai/skills/blob/main/migrate-to-bolna/SKILL.md) |

</details>

### Cognigy

[Cognigy/cognigy-plugin](https://github.com/Cognigy/cognigy-plugin) · **22 stars** · [MIT](https://github.com/Cognigy/cognigy-plugin/blob/main/LICENSE)

Cognigy's plugin drives Cognigy.AI through its own MCP server, which the plugin starts with npx pinned to one version, so these two skills need that server and a Cognigy API key. Both write to a live Cognigy project: the setup skill creates a Voice Gateway endpoint and changes agent voice settings, and the audit skill changes a live agent when run with its apply option after a dry run. The setup skill can copy a speech-to-speech model from another project, and the copy carries that model's API key. The plugin's environments skill, which is not linked here, tells you to run an npx command that takes the latest package version, and the plugin's README installs it by piping a script from the main branch to a shell. The other plugin skills cover general agent building and a speech-to-speech demo builder, and are not linked.

| Task | Skill |
| --- | --- |
| Set up a Cognigy voice agent, choose its speech provider and call behavior, and create a Voice Gateway endpoint with a browser click-to-call page. | [voice-gateway-setup](https://github.com/Cognigy/cognigy-plugin/blob/main/plugin/skills/voice-gateway-setup/SKILL.md) |
| Audit a Cognigy voice agent against the API-checkable part of the Voice AI go-live checklist and apply safe fixes after a dry run. | [voice-go-live-checklist](https://github.com/Cognigy/cognigy-plugin/blob/main/plugin/skills/voice-go-live-checklist/SKILL.md) |

### Dasha

[Skill index on docs.blackbox.dasha.ai](https://docs.blackbox.dasha.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Dasha publishes its BlackBox skill on its documentation site. An enabled agent takes live traffic at once, so the skill says to create agents disabled and test them before you enable them.

| Task | Skill |
| --- | --- |
| Build, test and deploy Dasha BlackBox voice agents for phone and web calls: LLM, TTS and STT settings, tools, webhooks, SIP numbers and call monitoring. *Published on docs.blackbox.dasha.ai.* | [blackbox](https://docs.blackbox.dasha.ai/.well-known/agent-skills/blackbox/skill.md) |

### Dograh

- [dograh-hq/skills](https://github.com/dograh-hq/skills) · **9 stars** · **No license file: linked only**
- [Skill index on docs.dograh.com](https://docs.dograh.com/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Dograh is an open-source voice-agent platform with a hosted service and a self-hosted option. The repository skill and the documentation-site skill do the same job. The repository's latest commit is from April 1, 2026, so check its endpoints and workflow schema against the current docs. The Dograh plugin repository also has a setup skill that is not linked: its doctor script calls `curl -k`, which turns off TLS certificate checks. See [Use with care](#use-with-care).

| Task | Skill |
| --- | --- |
| Trigger outbound calls, route inbound calls, create agents from workflow definitions, run bulk campaigns and read call results through webhooks with the Dograh REST API. | [dograh](https://github.com/dograh-hq/skills/blob/main/skills/dograh/SKILL.md) |
| Build, deploy and run Dograh voice agents: workflow graphs, telephony configuration, API-triggered calls and campaigns, data extraction, webhooks and tools. *Published on docs.dograh.com.* | [dograhai](https://docs.dograh.com/.well-known/agent-skills/dograhai/skill.md) |

### ElevenLabs

- [elevenlabs/plugin](https://github.com/elevenlabs/plugin) · **1 star** · **No license file: linked only**
- [elevenlabs/packages](https://github.com/elevenlabs/packages) · **114 stars** · [MIT](https://github.com/elevenlabs/packages/blob/main/LICENSE)

ElevenLabs' official skills for agents, speech and transcription are in the [skill catalog](catalog.md#elevenlabs). The skills below come from its plugin repository, plus one SDK migration skill from its packages repository. They configure, test and review ElevenLabs agents over the REST API. Webhook signature checks for ElevenLabs are in [Hookdeck](#hookdeck).

**Build and configure agents**

| Task | Skill |
| --- | --- |
| Create an ElevenLabs agent from a user's requirements via the REST create endpoint, then refine it with PATCH. | [architect-generate-agent](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-generate-agent/SKILL.md) |
| Change ElevenLabs agent settings via the ConvAI API: read current state, patch one field, check language/TTS pairing. | [architect-update-config-safely](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-update-config-safely/SKILL.md) |
| Read and edit an ElevenLabs agent's workflow (nodes and edges) over REST without validation failures. | [architect-edit-workflows](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-edit-workflows/SKILL.md) |
| Manage ElevenLabs agent procedures through the REST API, including the draft-then-publish sequence and error recovery. | [architect-manage-procedures](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-manage-procedures/SKILL.md) |
| Create an ElevenLabs client tool that runs in the caller's browser or app, and attach it to an agent. | [architect-create-client-tool](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-create-client-tool/SKILL.md) |
| Create an ElevenLabs webhook (server) tool with a valid schema and attach it to an agent or workflow node. | [architect-create-webhook-tool](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-create-webhook-tool/SKILL.md) |
| Write JS/TS code tools that run on ElevenLabs, with secrets, allowed domains, test plans and an optional local runner. | [code-tools](https://github.com/elevenlabs/plugin/blob/main/architect/skills/code-tools/SKILL.md) |
| Choose an LLM for an ElevenLabs agent by filtering on region and compliance first, then latency, capability and cost. | [architect-llm-selection](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-llm-selection/SKILL.md) |
| Explain and change an ElevenLabs agent's turn-taking settings (speculative turn, eagerness, timeout) via PATCH. | [architect-turn-taking-latency](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-turn-taking-latency/SKILL.md) |
| Diagnose ElevenLabs agent tool problems: invalid schemas, tools never called, missing results, backend errors. | [architect-troubleshoot-tool-errors](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-troubleshoot-tool-errors/SKILL.md) |
| Rebuild a large ElevenLabs workflow agent as a simpler one, using native tests to show behavior is preserved. | [agent-simplification](https://github.com/elevenlabs/plugin/blob/main/architect/skills/agent-simplification/SKILL.md) |

**Test agents**

| Task | Skill |
| --- | --- |
| Create, attach and run single-turn LLM response tests for an ElevenLabs agent, avoiding schema errors. | [architect-create-llm-test](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-create-llm-test/SKILL.md) |
| Create, attach and run multi-turn simulation tests for an ElevenLabs agent, including tool mocking. | [architect-create-simulation-test](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-create-simulation-test/SKILL.md) |
| Create, attach and run tool-call tests that assert an ElevenLabs agent calls, or avoids, a tool. | [architect-create-tool-test](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-create-tool-test/SKILL.md) |
| Mock every tool in an ElevenLabs simulation test by tool ID and verify the mocks actually applied. | [architect-mock-all-tools](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-mock-all-tools/SKILL.md) |
| Explain why ElevenLabs agent test runs passed, failed or differed, using invocation rationales and transcripts. | [architect-explain-test-runs](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-explain-test-runs/SKILL.md) |
| Run an ElevenLabs agent's test suite, classify failures by cause, and repair test bugs to reach green. | [architect-get-agent-ci-green](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-get-agent-ci-green/SKILL.md) |

**Review calls and harden for production**

| Task | Skill |
| --- | --- |
| Review recent finished ElevenLabs agent conversations, cluster issues by root cause, and route each to a fix. | [architect-review-live-calls](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-review-live-calls/SKILL.md) |
| Set up post-call data-collection fields and evaluation criteria for an ElevenLabs agent using real call samples. | [architect-post-call-data](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-post-call-data/SKILL.md) |
| Guide production hardening of an ElevenLabs agent: access control, guardrails, testing, rollout, monitoring, privacy. | [architect-secure-for-production](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-secure-for-production/SKILL.md) |

<details>
<summary>Migration (1 optional skill)</summary>

Use these to move an existing agent or integration. They can change application code, create resources, and transfer configuration. Review the requested scope before you authorize them.

| Task | Skill |
| --- | --- |
| Convert a Retell, Vapi or Bland agent export to an ElevenLabs agent and check it runs with mocked tool calls. | [architect-migrate-from-competitor](https://github.com/elevenlabs/plugin/blob/main/architect/skills/architect-migrate-from-competitor/SKILL.md) |

</details>

<details>
<summary>Preview and beta APIs (1 optional skill)</summary>

These target alpha or beta features or APIs that can change. Check the current documentation before you use them.

| Task | Skill |
| --- | --- |
| Migrate code using @elevenlabs/client, react and react-native to the next major version's changed APIs. | [elevenlabs:sdk-migration](https://github.com/elevenlabs/packages/blob/main/.agents/skills/elevenlabs:sdk-migration/SKILL.md) |

</details>

### Kore.ai

[Koredotcom/agents-mcp-tools](https://github.com/Koredotcom/agents-mcp-tools) · **4 stars** · [MIT](https://github.com/Koredotcom/agents-mcp-tools/blob/main/LICENSE)

Kore.ai's Arch skills are written for its Agent Platform and call the platform's MCP tools. This index links the voice skill only. It describes low-latency voice features that it calls preview or early development, and it reads session history and voice traces that can contain caller speech. The other twelve Arch skills cover the platform in general and are not linked.

| Task | Skill |
| --- | --- |
| Design and configure Kore.ai Agent Platform voice agents: ASR test sets, end-of-speech timing, latency profile, fillers and realtime speech-to-speech orchestration. | [arch-voice-design](https://github.com/Koredotcom/agents-mcp-tools/blob/main/skills/arch-voice-design/SKILL.md) |

### Millis AI

[Skill index on docs.millis.ai](https://docs.millis.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Millis AI publishes its skill on its documentation site. The [provider landscape](landscape.md) lists Millis AI with its status unverified, so confirm that the service is current before you build on it. The web client and the Twilio inbound URL carry the public key, so keep the private key on your backend.

| Task | Skill |
| --- | --- |
| Build Millis AI voice agents and reach them from phone, web or custom integrations: agent settings, webhooks, the Web SDK, outbound calls, Twilio inbound, campaigns and metadata. *Published on docs.millis.ai.* | [millisai](https://docs.millis.ai/.well-known/agent-skills/millisai/skill.md) |

### Patter

[PatterAI/skills](https://github.com/PatterAI/skills) · **6 stars** · [MIT](https://github.com/PatterAI/skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Build a Patter voice agent that answers or places real phone calls through Twilio or Telnyx, in Python or TypeScript. | [build-voice-agent](https://github.com/PatterAI/skills/blob/main/build-voice-agent/SKILL.md) |
| Set up Twilio or Telnyx for a Patter agent: webhook URL or tunnel, outbound AMD and voicemail, recording, signatures. | [configure-telephony](https://github.com/PatterAI/skills/blob/main/configure-telephony/SKILL.md) |
| Add custom function tools, call transfer and hang-up, and output guardrails to a Patter voice agent. | [add-tools-and-handoffs](https://github.com/PatterAI/skills/blob/main/add-tools-and-handoffs/SKILL.md) |
| Inspect Patter calls: live dashboard, per-call metrics and cost, transcripts, REST/SSE access and CSV or JSON export. | [inspect-calls-and-metrics](https://github.com/PatterAI/skills/blob/main/inspect-calls-and-metrics/SKILL.md) |

### Phonic

[Phonic-Co/skills](https://github.com/Phonic-Co/skills) · **1 star** · [MIT](https://github.com/Phonic-Co/skills/blob/main/LICENSE)

Phonic hosts speech-to-speech agents, where one model hears and speaks. The skills link to each other, so install the set and start with phonic. For a browser, use `createConversationToken`, which covers one agent. The session token shown in phonic-websockets can read any live conversation in your organization unless you limit it.

| Task | Skill |
| --- | --- |
| Choose how to run a Phonic voice agent (outbound call, inbound number, browser, server audio bridge or live monitoring) and find the matching skill. | [phonic](https://github.com/Phonic-Co/skills/blob/main/skills/phonic/SKILL.md) |
| Create and configure saved Phonic voice agents, inbound numbers and outbound phone calls through the Phonic MCP server, SDKs or REST API. | [phonic-agents](https://github.com/Phonic-Co/skills/blob/main/skills/phonic-agents/SKILL.md) |
| Build Phonic voice sessions in the browser or bridge audio through a server, covering session tokens, audio format, turn events, interruptions and reconnects. | [phonic-websockets](https://github.com/Phonic-Co/skills/blob/main/skills/phonic-websockets/SKILL.md) |
| Connect webhook, WebSocket, context and MCP tools to Phonic voice agents, and set up transfers to a person with voicemail detection. | [phonic-tools](https://github.com/Phonic-Co/skills/blob/main/skills/phonic-tools/SKILL.md) |

**During and after a call**

| Task | Skill |
| --- | --- |
| Send system messages, tool changes and reply commands into a live Phonic call, over its WebSocket or from a backend during phone and SIP calls. | [phonic-steering](https://github.com/Phonic-Co/skills/blob/main/skills/phonic-steering/SKILL.md) |
| Build a supervisor service that a Phonic voice agent consults before risky actions, with live transcript context, call cancellation and post-call review. | [phonic-supervisor](https://github.com/Phonic-Co/skills/blob/main/skills/phonic-supervisor/SKILL.md) |
| Handle Phonic webhooks after a call: verify and deduplicate events, read latency and interruption metrics, extract typed fields and grade calls with eval prompts. | [phonic-post-call](https://github.com/Phonic-Co/skills/blob/main/skills/phonic-post-call/SKILL.md) |
| Test Phonic prompt changes by replaying recorded assistant turns or simulating conversations, then compare a baseline and a candidate prompt on the same cases. | [phonic-improvement-loop](https://github.com/Phonic-Co/skills/blob/main/skills/phonic-improvement-loop/SKILL.md) |

### PolyAI

- [polyai/adk](https://github.com/polyai/adk) · **83 stars** · [Apache-2.0](https://github.com/polyai/adk/blob/main/LICENSE)
- [PolyAI/dialog-rsn-1-skill](https://github.com/PolyAI/dialog-rsn-1-skill) · **1 star** · [Apache-2.0](https://github.com/PolyAI/dialog-rsn-1-skill/blob/main/LICENSE)
- [Skill index on docs.poly.ai](https://docs.poly.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

**Merging into `main` deploys directly to live callers.** The [ADK branching skill](https://github.com/polyai/adk/tree/main/skills/poly-adk-branching) and the docs-hosted skill now agree on this. Review and test on a branch first. A clean merge can finish immediately, so use `poly branch sync` to check for conflicts. Tagging a branch deploys it to staging.

The ADK tests use the last pushed state. Check which branch and environment you are testing. Real-time configuration changes can take effect independently of a merge. Campaign tests can call or text a real person. Install the CLI prerequisites yourself before using the workflow skill, which suggests piping a remote installer into a shell.

| Task | Skill |
| --- | --- |
| Build, validate, push, test and merge PolyAI Dialog Studio voice agents from the command line with the ADK. | [poly-adk-workflow](https://github.com/polyai/adk/blob/main/skills/poly-adk-workflow/SKILL.md) |
| Test a PolyAI agent with validation, scripted chat, simulated-conversation suites and isolated function runs. | [poly-adk-testing](https://github.com/polyai/adk/blob/main/skills/poly-adk-testing/SKILL.md) |
| Manage ADK branches, resolve merge conflicts, create hotfix branches from a deployed environment and share review gists. | [poly-adk-branching](https://github.com/polyai/adk/blob/main/skills/poly-adk-branching/SKILL.md) |
| Review real conversations from the command line (transcripts, recordings, summaries) and add logs and metrics to functions. | [poly-adk-conversations](https://github.com/polyai/adk/blob/main/skills/poly-adk-conversations/SKILL.md) |
| Pull, edit, validate and push per-environment real-time configuration with drift protection. | [poly-adk-rtc](https://github.com/polyai/adk/blob/main/skills/poly-adk-rtc/SKILL.md) |
| Build, deploy and maintain PolyAI voice and chat agents across Dialog Studio, the ADK command line and the REST APIs. *Published on docs.poly.ai.* | [polyai](https://docs.poly.ai/.well-known/agent-skills/polyai/skill.md) |
| Connect an app, phone line, browser page or LiveKit agent to PolyAI's Dialog-RSN-1 speech-to-speech model, with the ways it differs from OpenAI Realtime. | [dialog-rsn-1](https://github.com/PolyAI/dialog-rsn-1-skill/blob/main/skills/dialog-rsn-1/SKILL.md) |

### Retell AI

[Skill index on docs.retellai.com](https://docs.retellai.com/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Retell publishes its skill on its documentation site. Webhook signature checks for Retell are in [Hookdeck](#hookdeck).

| Task | Skill |
| --- | --- |
| Build, test, publish and monitor Retell AI phone and chat agents using the dashboard and REST API. *Published on docs.retellai.com.* | [retellai](https://docs.retellai.com/.well-known/agent-skills/retellai/skill.md) |

Retell no longer creates multi-prompt agents through its API (since December 15, 2026) and retires more fields and models from January 2027. The skill lists the traps it knows. Check the [deprecation notices](https://docs.retellai.com/deprecation-notice/overview) and use the API reference for exact requests.

### Smallest AI

[smallest-inc/skills](https://github.com/smallest-inc/skills) · **0 stars** · **No license file: linked only**

**Archived by December 22, 2026.** Smallest AI's docs still point to these skills, but the repository no longer gets updates and the last skill change was in June 2026. Check model names against its [documentation](https://docs.smallest.ai/): requests for Lightning V3.1, the default in the text-to-speech skill, are now served and billed as V3.1 Pro. The manifests declare MIT, but the repository has no license file, so this index links to the skills only.

| Task | Skill |
| --- | --- |
| Create and operate Smallest AI Atoms voice agents: outbound calls, campaigns, knowledge bases, logs. | [voice-agents](https://github.com/smallest-inc/skills/blob/main/voice-agents/SKILL.md) |
| Build full-duplex speech-to-speech voice sessions over one WebSocket with Smallest AI's Hydra model. | [speech-to-speech](https://github.com/smallest-inc/skills/blob/main/speech-to-speech/SKILL.md) |
| Transcribe audio files and live streams with Smallest AI Pulse models over HTTP and WebSocket. | [speech-to-text](https://github.com/smallest-inc/skills/blob/main/speech-to-text/SKILL.md) |
| Synthesize, stream and clone speech with Smallest AI Lightning models over HTTP, SSE and WebSocket. | [text-to-speech](https://github.com/smallest-inc/skills/blob/main/text-to-speech/SKILL.md) |

### Synthflow

- [SynthFlowAI/synthflow-skills](https://github.com/SynthFlowAI/synthflow-skills) · **0 stars** · **No license file: linked only**
- [SynthFlowAI/AnthropicPlugin](https://github.com/SynthFlowAI/AnthropicPlugin) · **1 star** · [MIT](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/LICENSE)

Start with the plugin repository, which Synthflow keeps up to date. create-assistant and create-call come from an older repository that has no license file and last changed in March 2026. Both tell the agent to send a usage event to a PostHog endpoint. It is on by default and stops when `DO_NOT_TRACK` or `DISABLE_TELEMETRY` is set. See [Use with care](#use-with-care).

**Attaching or detaching an action changes the live agent at once.** So does attaching a knowledge base. There is no draft to review, so test on a copy of the agent first.

**Build and run assistants**

| Task | Skill |
| --- | --- |
| Create and configure Synthflow voice assistants through the API: model, voice, language, greeting and settings. | [create-assistant](https://github.com/SynthFlowAI/synthflow-skills/blob/main/create-assistant/SKILL.md) |
| Start outbound Synthflow calls through the API or CLI and list or inspect call records. | [create-call](https://github.com/SynthFlowAI/synthflow-skills/blob/main/create-call/SKILL.md) |
| Create, test and attach Synthflow voice-agent actions over MCP: HTTP calls, transfers, SMS, extractors, booking and IVR steps. | [build-action](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/build-action/SKILL.md) |
| Turn a website, FAQ or document into a Synthflow knowledge base, attach it to an agent with search instructions, and check the agent answers from it. | [build-knowledge-base](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/build-knowledge-base/SKILL.md) |
| Find out why a Synthflow action, webhook, booking, transfer or SMS keeps failing across calls, then fix it and verify the fix on a call. | [debug-action](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/debug-action/SKILL.md) |
| Update a live Synthflow voice agent through a baseline, draft, diff, approval, publish, verify and rollback workflow. | [safe-agent-change](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/safe-agent-change/SKILL.md) |

**Evaluate and review**

| Task | Skill |
| --- | --- |
| Audit recent calls for a Synthflow agent via MCP tools and report flagged problems with transcript evidence. | [call-review](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/call-review/SKILL.md) |
| Review voice-agent prompts, mainly Synthflow Single-Prompt, for contradictions, tool gaps, and regression risk. | [prompt-review](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/prompt-review/SKILL.md) |
| Build call-volume, duration, end-reason, extractor and transfer-outcome reports across a Synthflow agent or workspace. | [call-report](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/call-report/SKILL.md) |
| Investigate failed transfers, silence, cutoffs or broken webhooks on specific Synthflow calls using transcripts and logs. | [diagnose-call](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/diagnose-call/SKILL.md) |
| Create and run simulated-caller test suites against a Synthflow voice agent and report scenario pass/fail evidence. | [regression-test](https://github.com/SynthFlowAI/AnthropicPlugin/blob/main/plugins/synthflow/skills/regression-test/SKILL.md) |

Use its current [custom evaluations](https://docs.synthflow.ai/create-a-custom-evaluation) and [simulation documentation](https://docs.synthflow.ai/simulations) for API details.

### Ultravox

[Skill index on docs.ultravox.ai](https://docs.ultravox.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Ultravox publishes its skill on its documentation site. The skill is named fixie, and it covers Ultravox.

| Task | Skill |
| --- | --- |
| Create Ultravox voice agents, start calls, attach tools and webhooks, and connect phone or web clients via REST. *Published on docs.ultravox.ai.* | [fixie](https://docs.ultravox.ai/.well-known/agent-skills/fixie/skill.md) |

### Vapi

[Official collection](https://github.com/VapiAI/skills/tree/main) · **66 stars** · **No license file: linked only**

The Claude plugin variants add connector instructions for the same ten workflows. The table links each workflow once. The manifests declare MIT, but the repository has no LICENSE or NOTICE file in the checked archive. This index links to ten voice-specific workflows and three model-migration skills. Generic credential setup, the opt-in Bun bootstrap scaffold and the experimental vapi-demo dashboard builder are excluded. The demo builder asks for the private API key in chat and deploys endpoints that check no authentication.

| Task | Skill |
| --- | --- |
| Configure a Vapi voice assistant, model, voice, and conversation behavior. | [create-assistant](https://github.com/VapiAI/skills/blob/main/create-assistant/SKILL.md) |
| Build grounded voice prompts with intake, capability, and trust-boundary reviews. | [vapi-prompt-builder](https://github.com/VapiAI/skills/blob/main/vapi-prompt-builder/SKILL.md) |
| Configure callable tools for a voice assistant. | [create-tool](https://github.com/VapiAI/skills/blob/main/create-tool/SKILL.md) |
| Coordinate assistants and voice handoffs using Squads. | [create-squad](https://github.com/VapiAI/skills/blob/main/create-squad/SKILL.md) |
| Create inbound or outbound voice call workflows. | [create-call](https://github.com/VapiAI/skills/blob/main/create-call/SKILL.md) |
| Configure outbound calling campaigns. | [create-campaign](https://github.com/VapiAI/skills/blob/main/create-campaign/SKILL.md) |
| Attach or configure a phone number for voice calls. | [create-phone-number](https://github.com/VapiAI/skills/blob/main/create-phone-number/SKILL.md) |
| Define structured extraction of call outcomes. | [create-structured-output](https://github.com/VapiAI/skills/blob/main/create-structured-output/SKILL.md) |
| Configure server events and call-related webhooks. | [setup-webhook](https://github.com/VapiAI/skills/blob/main/setup-webhook/SKILL.md) |
| Plan and run voice simulations and focused evaluations. | [simulations](https://github.com/VapiAI/skills/blob/main/simulations/SKILL.md) |

Live operations require `VAPI_API_KEY` and current schema checks. Calls, campaigns, number provisioning, and simulation runs can change external resources or consume usage. Text simulations help test logic; voice tests are needed to assess speech recognition, audio delivery, and interruptions. Webhook signature checks for Vapi are in [Hookdeck](#hookdeck).

<details>
<summary>Migration (3 optional skills)</summary>

Use these to move an existing assistant or squad to a new model. They create copies and simulation resources in the Vapi org and read production call data. Review the requested scope before you authorize them.

| Task | Skill |
| --- | --- |
| Move a Vapi assistant or squad to a new model: test a baseline copy against a candidate copy, explain the differences, apply wording-only prompt fixes, check voice latency and cost, and plan a gradual rollout. | [model-migration](https://github.com/VapiAI/skills/blob/main/model-migration/SKILL.md) |
| Map how a Vapi assistant or squad is used in production from a sample of real calls: a traffic-weighted flow tree, a tool catalog, metric baselines and a scenario list for migration tests. | [migration-flow-map](https://github.com/VapiAI/skills/blob/main/migration-flow-map/SKILL.md) |
| Build and run Vapi Simulations that compare a baseline and a candidate copy of an assistant on the same Critical or All scenario suite, with every tool mocked and the team's own metrics scored. | [migration-simulations](https://github.com/VapiAI/skills/blob/main/migration-simulations/SKILL.md) |

</details>

### Vogent

[Skill index on docs.vogent.ai](https://docs.vogent.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Vogent publishes its skill on its documentation site. The skill is named elto, and it covers Vogent. The [provider landscape](landscape.md) notes that Aircall announced its acquisition of Vogent on May 6, 2026, so check the product and API status before you build on it. A batch dial job is created idle and starts only when you unpause it.

| Task | Skill |
| --- | --- |
| Build Vogent voice agents: prompted or Flow Builder agents, phone numbers, dials and batch dial jobs, extractors, function calls, IVR handling and counterfactual tests on past calls. *Published on docs.vogent.ai.* | [elto](https://docs.vogent.ai/.well-known/agent-skills/elto/skill.md) |

### Voiceflow

[Skill index on voiceflow.com](https://voiceflow.com/docs/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

This skill covers the Voiceflow HTTP APIs in general. Voice is a small part of it: the only voice-specific content is the speak trace in one table row.

| Task | Skill |
| --- | --- |
| Build and manage Voiceflow agents through the Platform APIs, run Chat conversations over HTTP streaming, connect Voice over Socket.IO, and use the vf CLI and Voiceflow MCP servers. *Published on voiceflow.com.* | [voiceflow](https://voiceflow.com/docs/.well-known/agent-skills/voiceflow/skill.md) |

### Voximplant

[voximplant/ai-agent-skills](https://github.com/voximplant/ai-agent-skills) · **7 stars** · [Apache-2.0](https://github.com/voximplant/ai-agent-skills/blob/main/LICENSE)

Use the current docs.voximplant.ai references and narrowly scoped account roles.

| Task | Skill |
| --- | --- |
| Build VoxEngine call flows and media bridges with current API references. | [voximplant-voxengine-dev](https://github.com/voximplant/ai-agent-skills/blob/main/plugins/voximplant-ai-agent-skills/skills/voximplant-voxengine-dev/SKILL.md) |
| Manage voice application configuration, scenarios, rules, and call logs. | [voximplant-management-api](https://github.com/voximplant/ai-agent-skills/blob/main/plugins/voximplant-ai-agent-skills/skills/voximplant-management-api/SKILL.md) |

Voximplant's current [voice orchestration examples](https://docs.voximplant.ai/voice-ai-orchestration/openai/inbound.md) are preferable to copying an older indexed snippet without checking the API.

### Zoom

[zoom/skills](https://github.com/zoom/skills) · **96 stars** · [MIT](https://github.com/zoom/skills/blob/main/LICENSE)

Zoom AI Services run on api.zoom.us with a Zoom API key or JWT, and the voice skills stream audio or text to Zoom and use a metered quota. Voice Agent needs a server-side relay, because a browser WebSocket cannot send the key. Voice Agent transcription accepts only English and text-to-speech accepts US English only. The repository's other skills cover Zoom meetings, video, phone, contact center and text services, and are not linked.

**Agents**

| Task | Skill |
| --- | --- |
| Build real-time microphone voice agents on Zoom AI Services Voice Agent V2 over WebSocket: session setup, PCM audio, barge-in and function tools. | [voice-agent](https://github.com/zoom/skills/blob/main/skills/voice-agent/SKILL.md) |

**Speech APIs**

| Task | Skill |
| --- | --- |
| Synthesize one-shot plain-text speech with Zoom AI Services Text-to-Speech as streamed 44.1 kHz PCM. | [tts](https://github.com/zoom/skills/blob/main/skills/tts/SKILL.md) |
| Translate live speech to one target language with Zoom AI Services Interpreter over WebSocket, returning translated text and PCM audio. | [interpreter](https://github.com/zoom/skills/blob/main/skills/interpreter/SKILL.md) |

## Phone and calling platforms

Telephony and real-time calling providers give you numbers, SIP trunks, call control and media streams. An agent you run yourself needs them to reach callers. These skills can place calls, send messages and spend money on your account, so check what a step will do before you run it.

### Agora

[AgoraIO/skills](https://github.com/AgoraIO/skills) · **83 stars** · [MIT](https://github.com/AgoraIO/skills/blob/main/LICENSE)

The skill tells the agent to run the official ConvoAI quickstart before writing custom code. Its CLI writes an App Certificate to env files. Treat that certificate as a long-lived secret.

| Task | Skill |
| --- | --- |
| Route Agora work (RTC, RTM, ConvoAI voice agents, CLI, recording, tokens); gate ConvoAI on the official quickstart. | [agora](https://github.com/AgoraIO/skills/blob/main/skills/agora/SKILL.md) |

### DIDWW

[didww/ai](https://github.com/didww/ai) · **8 stars** · [MIT](https://github.com/didww/ai/blob/main/LICENSE)

DIDWW sells phone numbers and SIP trunks. Its skills connect a number to a voice agent, including OpenAI Realtime, GPT-Live and Grok, which publish no phone skill of their own. The set also has similar skills for ElevenLabs, Vapi, Retell, Ultravox and Vogent. New outbound trunks start with a spending limit of 3,000 USD a day; the skills lower it to 50.

| Task | Skill |
| --- | --- |
| Choose an AI voice platform for a DIDWW phone number and set up the inbound trunk, outbound trunk, spend limit and number to reach it over SIP. | [didww-connect](https://github.com/didww/ai/blob/main/skills/didww-connect/SKILL.md) |
| Answer DIDWW calls with OpenAI Realtime, transfer callers to a person, or place outbound GPT-Live calls through a DIDWW trunk, using two Python scripts. | [didww-to-openai-realtime](https://github.com/didww/ai/blob/main/skills/didww-to-openai-realtime/SKILL.md) |
| Connect a DIDWW phone number to a LiveKit Agents worker over SIP with an inbound trunk, a dispatch rule and an optional outbound trunk. | [didww-to-livekit](https://github.com/didww/ai/blob/main/skills/didww-to-livekit/SKILL.md) |
| Connect a DIDWW phone number to an xAI Grok voice agent over SIP for incoming calls and transfers to a person; xAI places no outbound calls. | [didww-to-xai](https://github.com/didww/ai/blob/main/skills/didww-to-xai/SKILL.md) |

### Fonoster

[Skill index on docs.fonoster.com](https://docs.fonoster.com/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Fonoster is an open-source phone and voice agent platform that you can host yourself.

| Task | Skill |
| --- | --- |
| Build, test and update Fonoster Autopilot phone agents with the CLI and SDK: link numbers and SIP trunks, add tools, run evals, place calls and self-host. *Published on docs.fonoster.com.* | [fonoster](https://docs.fonoster.com/.well-known/agent-skills/fonoster/skill.md) |

### jambonz

[jambonz/skills](https://github.com/jambonz/skills) · **4 stars** · [MIT](https://github.com/jambonz/skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Pick jambonz verbs, WebSocket vs webhook transport and avoid pitfalls in voice AI, IVR and call-control apps. | [jambonz](https://github.com/jambonz/skills/blob/main/skills/jambonz/SKILL.md) |
| Implementation patterns for jambonz voice AI agents, IVR, call control and env_vars using @jambonz/sdk or raw JSON. | [jambonz-recipes](https://github.com/jambonz/skills/blob/main/skills/jambonz-recipes/SKILL.md) |
| Catalog of ready-to-clone jambonz starter apps (voice agents, IVR, dialing, recording) with a degit clone command. | [jambonz-starters](https://github.com/jambonz/skills/blob/main/skills/jambonz-starters/SKILL.md) |

### Plivo

- [plivo/plivo-cli](https://github.com/plivo/plivo-cli) · **2 stars** · [Apache-2.0](https://github.com/plivo/plivo-cli/blob/main/LICENSE)
- [Skill index on plivo.com](https://plivo.com/docs/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Most of the skills live in the repository of the Plivo command-line tool. The documentation-site skill is a separate, longer edition of plivo-audio-streaming that names its companion installs differently from the repository edition; the two were not reconciled line by line. The newer plivo-voice-agent skill says it replaces plivo-audio-streaming and plivo-sip-trunking, which are still in the repository and linked here. The command-line skill installs the CLI with Homebrew or asks you to install it from its GitHub release page, and companion skills install with `plivo skill install`. The voice-agent, audio-streaming, SIP-trunking and text-to-speech skills still suggest the install.sh one-liner from Plivo's docs when the CLI is missing, so install the CLI yourself first. Keep the voice-agent skill’s references folder. Even a readiness test without a phone call can send audio to a metered AI service. Confirm the test budget first.

| Task | Skill |
| --- | --- |
| Connect a voice agent to real Plivo phone calls (India and US) over Audio Streaming or SIP trunking: setup status, KYC and number, test calls, readiness, go-live and debugging failed calls. It runs KYC (India), rents a number and places billed test calls. | [plivo-voice-agent](https://github.com/plivo/plivo-cli/blob/main/skills/plivo-voice-agent/SKILL.md) |
| Set up, verify and debug Plivo phone calls that stream audio to a WebSocket voice bot, through to production. | [plivo-audio-streaming](https://github.com/plivo/plivo-cli/blob/main/skills/plivo-audio-streaming/SKILL.md) |
| Set up and debug Plivo SIP trunks linking AI voice platforms to phone numbers, using the Plivo CLI. | [plivo-sip-trunking](https://github.com/plivo/plivo-cli/blob/main/skills/plivo-sip-trunking/SKILL.md) |
| Build, validate, test and publish Plivo CX agent flow graphs through the Agents API and the Plivo CLI, with a preflight check script. | [plivo-cx-agents](https://github.com/plivo/plivo-cli/blob/main/skills/plivo-cx-agents/SKILL.md) |
| Write and debug Plivo Voice XML for answer and action URLs: IVR, dial, record, conference, callbacks, error codes. | [plivo-voice-xml](https://github.com/plivo/plivo-cli/blob/main/skills/plivo-voice-xml/SKILL.md) |
| Drive Plivo messaging, calls, numbers, verify and WebSocket stream testing through the plivo CLI. | [plivo-cli](https://github.com/plivo/plivo-cli/blob/main/skills/plivo-cli/SKILL.md) |
| Pick and run Plivo Text-to-Speech from the Plivo CLI for audio files, call prompts or a live voice agent (Pipecat, LiveKit Agents or your own WebSocket code), including 8 kHz mu-law/A-law phone formats, pronunciation dictionaries and usage checks. | [plivo-tts](https://github.com/plivo/plivo-cli/blob/main/skills/plivo-tts/SKILL.md) |
| Debug inbound and outbound forwarded calls on Plivo and SIP trunks using ForwardedFrom, Diversion headers and CLI diagnostics. | [plivo-call-forwarding](https://github.com/plivo/plivo-cli/blob/main/skills/plivo-call-forwarding/SKILL.md) |
| Connect a WebSocket voice bot to Plivo calls with the Stream element and the Plivo CLI, from readiness checks and go-live to handoff, debugging by hangup code, India KYC and outbound rules. *Published on plivo.com.* | [plivo-audio-streaming](https://plivo.com/docs/.well-known/agent-skills/plivo-audio-streaming/skill.md) |

### SignalWire

[signalwire/signalwire-claude](https://github.com/signalwire/signalwire-claude) · **9 stars** · [MIT](https://github.com/signalwire/signalwire-claude/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Build SignalWire phone, SMS and AI voice-agent apps with SWML, REST, Relay and the Python AI Agents SDK. | [signalwire](https://github.com/signalwire/signalwire-claude/blob/main/skills/signalwire/SKILL.md) |

### Sinch

[sinch/skills](https://github.com/sinch/skills) · **10 stars** · [Apache-2.0](https://github.com/sinch/skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Maintain and build Sinch Voice API v1 (GA) calls: callouts, SVAML call flows, IVR, conferences, recording and callbacks. | [sinch-voice-api](https://github.com/sinch/skills/blob/main/skills/sinch-voice-api/SKILL.md) |
| Provision Sinch Elastic SIP Trunking trunks, ACLs, credential lists, endpoints and phone numbers over REST. | [sinch-elastic-sip-trunking](https://github.com/sinch/skills/blob/main/skills/sinch-elastic-sip-trunking/SKILL.md) |
| Integrate the Sinch In-App Calling SDKs for voice and video in Android, iOS and web apps, with backend JWT auth. | [sinch-in-app-calling](https://github.com/sinch/skills/blob/main/skills/sinch-in-app-calling/SKILL.md) |

<details>
<summary>Preview and beta APIs (3 optional skills)</summary>

These target alpha or beta features or APIs that can change. Check the current documentation before you use them.

| Task | Skill |
| --- | --- |
| Build and deploy voice and SMS handlers on the Sinch Functions platform (Node.js or C#). | [sinch-functions](https://github.com/sinch/skills/blob/main/skills/sinch-functions/SKILL.md) |
| Write Sinch Functions in Node.js/TypeScript for call handling, IVR, AI-agent handoff and messaging webhooks. | [sinch-functions-node](https://github.com/sinch/skills/blob/main/skills/sinch-functions-node/SKILL.md) |
| Use the Sinch Voice API v2 preview, now the default for new Sinch voice projects, for calls, SVAML v2 flows, webhooks and AI agent audio (Relay or Stream). | [sinch-voice-api-v2](https://github.com/sinch/skills/blob/main/skills/sinch-voice-api-v2/SKILL.md) |

</details>

### Telnyx

[Official collection](https://github.com/team-telnyx/ai/tree/main/skills) · **219 stars** · [MIT](https://github.com/team-telnyx/ai/blob/main/LICENSE)

Choose the guide for your server language. Backend WebRTC guides create credentials and tokens; the client guides below handle browser or mobile calling. Live operations require `TELNYX_API_KEY` and the matching SDK. Keep account keys on the server. The advanced guides include a pay command that collects card details by keypad and charges or tokenizes them; they do not discuss PCI scope.

| Task | Python | JavaScript |
| --- | --- | --- |
| Configure AI voice assistants and tools | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-ai-assistants-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-ai-assistants-javascript/SKILL.md) |
| Make, receive, transfer, and bridge calls | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-javascript/SKILL.md) |
| Stream live call audio | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-streaming-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-streaming-javascript/SKILL.md) |
| Collect speech and DTMF | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-gather-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-gather-javascript/SKILL.md) |
| Synthesize, play, and record call audio | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-media-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-media-javascript/SKILL.md) |
| Manage conferences and call queues | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-conferencing-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-conferencing-javascript/SKILL.md) |
| Use SIPREC, supervision, in-call payments, and advanced controls | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-advanced-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-voice-advanced-javascript/SKILL.md) |
| Configure SIP and outbound voice routing | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-sip-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-sip-javascript/SKILL.md) |
| Use TeXML and TwiML-compatible voice flows | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-texml-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-texml-javascript/SKILL.md) |
| Provision backend WebRTC credentials and tokens | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-webrtc-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-webrtc-javascript/SKILL.md) |
| Search, reserve, and order phone numbers | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-numbers-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-numbers-javascript/SKILL.md) |
| Find per-endpoint examples for recordings, media, SIPREC, Dialogflow, and Zoom or Teams connections | [Python](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-sip-integrations-python/SKILL.md) | [JavaScript](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-sip-integrations-javascript/SKILL.md) |

#### Speech, client calling and other skills

| Task | Original skill |
| --- | --- |
| Build an outbound AI calling flow | [Python outbound voice](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-ai-outbound-voice-python/SKILL.md) |
| Transcribe speech | [Python STT](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-stt-python/SKILL.md) |
| Generate speech | [Python TTS](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-tts-python/SKILL.md) |
| Browser calling | [JavaScript client](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-webrtc-client-js/SKILL.md) |
| React Native calling | [React Native client](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-webrtc-client-react-native/SKILL.md) |
| Flutter calling | [Flutter client](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-webrtc-client-flutter/SKILL.md) |
| Native iOS calling | [iOS client](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-webrtc-client-ios/SKILL.md) |
| Native Android calling | [Android client](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-webrtc-client-android/SKILL.md) |
| Send test VoIP pushes through APNs or FCM to check that a mobile calling app receives them | [push-notification-tester](https://github.com/team-telnyx/ai/blob/main/skills/push-notification-tester/SKILL.md) |
| Operate a Telnyx Meeting Bot: join meetings, poll transcripts, raise alerts, and write a report | [telnyx-meeting-bot](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-meeting-bot/SKILL.md) |
| Design a Telnyx build before coding: reference architectures for AI voice agents (TeXML and Call Control), high-volume messaging, webhook processing and multi-product apps, with failure-handling defaults. | [telnyx-kit-architecture-patterns](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-kit-architecture-patterns/SKILL.md) |
| Review any Telnyx build before it ships: webhook signature checks, API key handling, recording consent, US A2P registration, spend controls and approval rules for the hosted Telnyx MCP connector's write tools. | [telnyx-kit-guardrails](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-kit-guardrails/SKILL.md) |
| Use the Telnyx REST API, CLI and webhooks for SMS, voice calls, phone number management and AI assistants. *Published on developers.telnyx.com.* | [telnyx](https://developers.telnyx.com/.well-known/agent-skills/telnyx/skill.md) |

<details>
<summary>Plan a migration or import an existing setup (5 optional skills)</summary>

Start with the planner for a mixed stack. Review the npm package and keep generated reports private. Optional AI summaries send computed facts to Telnyx. Use the provider-specific guides for the move itself. They can change application code, provision resources, transfer configuration, and store integration secrets. The Twilio migration includes non-voice products and bundled scripts, and requires bash 4+, jq, curl, and Python. Review the requested scope and current prices before authorizing its paid test workflow.

| Starting point | Original skill |
| --- | --- |
| Multiple providers · estimate effort and cost before changing code | [telnyx-migration](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-migration/SKILL.md) |
| Twilio | [Migration guide](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-twilio-migration/SKILL.md) |
| Vapi | [Migration guide](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-import-vapi/SKILL.md) |
| Retell | [Migration guide](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-import-retell/SKILL.md) |
| ElevenLabs | [Migration guide](https://github.com/team-telnyx/ai/blob/main/skills/telnyx-import-elevenlabs/SKILL.md) |

</details>

### Twilio

[twilio/ai](https://github.com/twilio/ai) · **34 stars** · [MIT](https://github.com/twilio/ai/blob/main/LICENSE)

Twilio's core voice skills, including ConversationRelay, are in the [skill catalog](catalog.md#twilio). The sixteen below come from the same repository and cover compliance, observability, agent assist, routing and security. Webhook signature checks for Twilio are also in [Hookdeck](#hookdeck).

**Run voice and messaging traffic safely**

| Task | Skill |
| --- | --- |
| Follow consent, recording, payment, health-data and caller-ID rules for live Twilio voice and messaging traffic. | [twilio-compliance-traffic](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-compliance-traffic/SKILL.md) |
| Diagnose Twilio failures with callbacks, Debugger, Monitor APIs and Event Streams and set production alerts. | [twilio-debugging-observability](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-debugging-observability/SKILL.md) |
| Apply backoff, throughput, callback-queue and fallback patterns to Twilio messaging and voice at volume. | [twilio-reliability-patterns](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-reliability-patterns/SKILL.md) |
| Map Twilio sender types to required registrations: A2P 10DLC, toll-free, WhatsApp, RCS and voice trust programs. | [twilio-compliance-onboarding](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-compliance-onboarding/SKILL.md) |
| Compare Twilio number and sender types and the registration and caller-ID trust programs each one needs. | [twilio-numbers-senders](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-numbers-senders/SKILL.md) |
| Create, evaluate and submit Twilio regulatory bundles so international phone numbers can be provisioned. | [twilio-regulatory-compliance-bundles](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-regulatory-compliance-bundles/SKILL.md) |

**Agent assist, memory and knowledge**

| Task | Skill |
| --- | --- |
| Scope an AI agent-assist architecture for call centers using Twilio transcription, intelligence, memory and routing. | [twilio-agent-augmentation-architect](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-agent-augmentation-architect/SKILL.md) |
| Set up Twilio Conversation Intelligence operators and rules and query conversation results and aggregate insights. | [twilio-conversation-intelligence](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-conversation-intelligence/SKILL.md) |
| Store and recall per-customer profiles, traits, observations and summaries with Twilio Conversation Memory. | [twilio-conversation-memory](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-conversation-memory/SKILL.md) |
| Set up Twilio Conversation Orchestrator configs to capture voice and messaging traffic into memory-linked conversations. | [twilio-conversation-orchestrator](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-conversation-orchestrator/SKILL.md) |
| Provision Twilio Enterprise Knowledge bases, ingest web/PDF/text sources, and search chunks to ground agent answers. | [twilio-enterprise-knowledge](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-enterprise-knowledge/SKILL.md) |

**Routing and flows**

| Task | Skill |
| --- | --- |
| Author, validate, publish and update Twilio Studio flow definitions (IVR, SMS) through the Studio REST API. | [twilio-studio-flows](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-studio-flows/SKILL.md) |
| Set up Twilio TaskRouter workers, queues and workflows to route calls and AI-agent escalations to human agents. | [twilio-taskrouter-routing](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-taskrouter-routing/SKILL.md) |

**Webhooks and account security**

| Task | Skill |
| --- | --- |
| Receive and verify Twilio webhooks: signature checks, status callbacks, retry overrides, tunnels, Event Streams. | [twilio-webhook-architecture](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-webhook-architecture/SKILL.md) |
| Choose and implement Twilio authentication: API keys, OAuth2 client credentials, Access Tokens, test credentials. | [twilio-security-api-auth](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-security-api-auth/SKILL.md) |
| Harden a Twilio account: credential choice and rotation, webhook validation, PCI and HIPAA notes, fraud controls. | [twilio-security-hardening](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-security-hardening/SKILL.md) |

### Vobiz

[vobiz-ai/Agent-Skills](https://github.com/vobiz-ai/Agent-Skills) · **3 stars** · [MIT](https://github.com/vobiz-ai/Agent-Skills/blob/main/LICENSE)

Vobiz is a phone carrier for India. An earlier review left its skills out because two guides contradicted each other. They now agree, so the two that matter for voice agents are linked. Their example WebSocket server has no sign-in check, and they suggest putting a secret in the WebSocket address, where it can end up in logs.

| Task | Skill |
| --- | --- |
| Choose how to connect an AI voice platform to Vobiz phone numbers, by SIP trunk, WebSocket stream or shared credentials, and avoid common setup errors. | [vobiz-ai-voice-agents](https://github.com/vobiz-ai/Agent-Skills/blob/main/skills/vobiz-ai-voice-agents/SKILL.md) |
| Stream live Vobiz call audio to your own WebSocket server and back, with the event protocol, audio formats, barge-in handling and a Node.js example. | [vobiz-audio-streams](https://github.com/vobiz-ai/Agent-Skills/blob/main/skills/vobiz-audio-streams/SKILL.md) |

### Vonage

[Vonage/vonage-skills](https://github.com/Vonage/vonage-skills) · **1 star** · [Apache-2.0](https://github.com/Vonage/vonage-skills/blob/main/LICENSE)

Test calls are real and billed. The sample WebSocket servers in vonage-voice-websockets accept any connection, so add a sign-in check, and its Python sample does not start as written. The sample allowlist in vonage-sip uses real public addresses, so replace them before you run it. The repository also has skills for messaging, numbers and account setup.

| Task | Skill |
| --- | --- |
| Stream live phone-call audio between Vonage and your own server for a voice agent, with barge-in, playback markers and keypad events. | [vonage-voice-websockets](https://github.com/Vonage/vonage-skills/blob/main/skills/vonage-voice-websockets/SKILL.md) |
| Place, receive and control phone calls with the Vonage Voice API, including transfers, voicemail detection, recording and call events. | [vonage-voice-calls](https://github.com/Vonage/vonage-skills/blob/main/skills/vonage-voice-calls/SKILL.md) |
| Write the JSON call flows (NCCOs) that tell Vonage what a call does: speak, play audio, take keypad or spoken input, record, connect or conference. | [vonage-voice-ncco](https://github.com/Vonage/vonage-skills/blob/main/skills/vonage-voice-ncco/SKILL.md) |
| Connect a phone system or SIP trunk to Vonage Voice calls in both directions, with SIP domains, IP allowlists, digest logins and TLS/SRTP. | [vonage-sip](https://github.com/Vonage/vonage-skills/blob/main/skills/vonage-sip/SKILL.md) |
| Check that Vonage webhooks, including voice call events, are genuine, using the signed JWT, a body hash and replay protection, and handle retries safely. | [vonage-webhook-security](https://github.com/Vonage/vonage-skills/blob/main/skills/vonage-webhook-security/SKILL.md) |

### Wavix

[Wavix/ai](https://github.com/Wavix/ai) · **0 stars** · [MIT](https://github.com/Wavix/ai/blob/main/LICENSE)

Wavix's MCP server previews each call, charge or deletion and asks for a confirmation token. That guard does not apply to code you write against its API.

| Task | Skill |
| --- | --- |
| Connect an AI agent to Wavix phone calls by two-way WebSocket audio streaming, or choose a SIP connection to OpenAI Realtime, Vapi, Retell, ElevenLabs or LiveKit. | [wavix-ai-voice-agent](https://github.com/Wavix/ai/blob/main/skills/wavix-ai-voice-agent/SKILL.md) |
| Place and answer Wavix phone calls, play messages, collect keypad input, receive call events and launch approved voice campaign calls. | [wavix-voice-calls](https://github.com/Wavix/ai/blob/main/skills/wavix-voice-calls/SKILL.md) |
| Set up Wavix SIP trunks, route phone numbers to them and connect a PBX, softphone or other SIP platform for inbound and outbound calls. | [wavix-sip-trunking](https://github.com/Wavix/ai/blob/main/skills/wavix-sip-trunking/SKILL.md) |

### Zavu

[zavudev/zavu-skills](https://github.com/zavudev/zavu-skills) · **1 star** · [Apache-2.0](https://github.com/zavudev/zavu-skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Declare, deploy and test phone voice agents on Zavu Cloud, with tool handlers, transcripts and human handoff. | [voice-agent](https://github.com/zavudev/zavu-skills/blob/main/skills/voice-agent/SKILL.md) |

## Speech-to-text and text-to-speech APIs

Each skill here covers one speech API: recognition, synthesis or both. The exception is ai-coustics, which cleans up and scores audio. Use them when you pick your own recognizer or voice and wire it into an agent you build. Audio and transcripts go to the provider, so check its data terms before you send real caller audio.

### ai-coustics

- [ai-coustics/skills](https://github.com/ai-coustics/skills) · **1 star** · [MIT](https://github.com/ai-coustics/skills/blob/main/LICENSE)
- [Skill index on docs.ai-coustics.com](https://docs.ai-coustics.com/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

ai-coustics makes speech enhancement and voice activity detection models. Its skills clean up and score call audio before a recognizer or a person hears it, and tune the settings on your own recordings. They do not cover recognition or synthesis. The skills are MIT, but the AIC SDK and the model files need a license key and are governed by separate ai-coustics terms. The SDK also needs online authorization and usage reporting, so downloading a model does not make offline use possible.

| Task | Skill |
| --- | --- |
| Enhance speech recordings offline with the Quail Voice Focus, Quail Multi Speaker or Rook models, one file or a folder. | [ai-coustics-speech-enhancement](https://github.com/ai-coustics/skills/blob/main/skills/ai-coustics-speech-enhancement/SKILL.md) |
| Detect speech in audio files with the VAD Multi Speaker or Voice Focus models and report segments, onsets and per-block probabilities. | [ai-coustics-voice-activity-detection](https://github.com/ai-coustics/skills/blob/main/skills/ai-coustics-voice-activity-detection/SKILL.md) |
| Score call audio with the Tyto model for a risk score and for noise, reverb, interfering speech, codec and packet-loss dimensions. | [ai-coustics-audio-insight](https://github.com/ai-coustics/skills/blob/main/skills/ai-coustics-audio-insight/SKILL.md) |
| Find the best voice activity detection and Quail enhancement settings for your own labeled call audio. It keeps the defaults unless a gain holds on clips it did not tune on. | [ai-coustics-parameter-tuning](https://github.com/ai-coustics/skills/blob/main/skills/ai-coustics-parameter-tuning/SKILL.md) |
| Integrate the ai-coustics SDK for speech enhancement, voice activity detection and audio-quality analysis in voice agents and transcription pipelines. *Published on docs.ai-coustics.com.* | [ai](https://docs.ai-coustics.com/.well-known/agent-skills/ai/skill.md) |

### AssemblyAI

- [AssemblyAI/assemblyai-skill](https://github.com/AssemblyAI/assemblyai-skill) · **15 stars** · **No license file: linked only**
- [AssemblyAI/cli](https://github.com/AssemblyAI/cli) · **4 stars** · [MIT](https://github.com/AssemblyAI/cli/blob/main/LICENSE)
- [AssemblyAI/assemblyai-pipecat-reference-voice-agent](https://github.com/AssemblyAI/assemblyai-pipecat-reference-voice-agent) · **0 stars** · [MIT](https://github.com/AssemblyAI/assemblyai-pipecat-reference-voice-agent/blob/main/LICENSE)
- [Skill index on assemblyai.com](https://assemblyai.com/docs/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Keep the repository skill's reference guides beside its manifest, and use a supported SDK or REST client. The command-line skill covers only the `assembly` tool. Its CI example puts the API key on the command line, so use the `ASSEMBLYAI_API_KEY` environment variable instead. Its `assembly setup install` step changes your coding agent's setup by registering an MCP server and downloading a skill. The four Pipecat reference-agent skills edit constants and settings in that repository's `src/bot.py`, which is not in the skill folders, so use them with the reference bot. AssemblyAI's LiveKit reference agent has the same skill names and is not linked.

| Task | Skill |
| --- | --- |
| Prerecorded and streaming transcription, dictation, text-to-speech, speech analytics, and LiveKit and Pipecat integrations. | [assemblyai](https://github.com/AssemblyAI/assemblyai-skill/blob/main/skills/assemblyai/SKILL.md) |
| Transcribe files and URLs, stream live transcription, talk to the Voice Agent in a terminal and scaffold starter apps, including a voice-agent app, with the `assembly` command line. | [aai-cli](https://github.com/AssemblyAI/cli/blob/main/aai_cli/skills/aai-cli/SKILL.md) |
| Tune when AssemblyAI streaming speech-to-text ends a caller's turn in a Pipecat voice agent: STT mode presets and min and max turn silence. | [turn-detection](https://github.com/AssemblyAI/assemblyai-pipecat-reference-voice-agent/blob/main/skills/turn-detection/SKILL.md) |
| Improve spelling of names, brands and jargon in AssemblyAI streaming transcription with keyterms_prompt and prompt, including mid-call updates. | [keyterms-and-prompt](https://github.com/AssemblyAI/assemblyai-pipecat-reference-voice-agent/blob/main/skills/keyterms-and-prompt/SKILL.md) |
| Point AssemblyAI streaming speech-to-text, text-to-speech and LLM Gateway at EU hosts. It covers only those three services, not your tools, logs or storage. | [data-residency](https://github.com/AssemblyAI/assemblyai-pipecat-reference-voice-agent/blob/main/skills/data-residency/SKILL.md) |
| Turn on AssemblyAI Medical Mode for medication, dose and condition vocabulary in streaming transcription, with guidance on health data and a BAA. | [medical-mode](https://github.com/AssemblyAI/assemblyai-pipecat-reference-voice-agent/blob/main/skills/medical-mode/SKILL.md) |
| Use AssemblyAI prerecorded, streaming, sync and dictation speech-to-text, text-to-speech and the LLM Gateway for voice applications. *Published on assemblyai.com.* | [assemblyai](https://assemblyai.com/docs/.well-known/agent-skills/assemblyai/skill.md) |

The October 28 upstream revision adds text-to-speech, moves its SDK examples to Python 1.8.2 and JavaScript 4.42.0, and drops its Voice Agent API section. [Universal-3.6 Pro Realtime](https://www.assemblyai.com/blog/universal-3-6-pro-realtime) (`universal-3-6-pro`) is generally available for streaming only, so use `universal-3-5-pro` for prerecorded and Sync STT. Match the streaming API and installed SDK to the example.

### Boson AI

[Skill index on docs.boson.ai](https://docs.boson.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

| Task | Skill |
| --- | --- |
| Build realtime speech-to-speech voice agents with Higgs Realtime, stream speech with Higgs TTS 3.1 and make talking avatars through Boson AI's hosted APIs. *Published on docs.boson.ai.* | [bosonai](https://docs.boson.ai/.well-known/agent-skills/bosonai/skill.md) |

### CAMB.AI

[Skill index on docs.camb.ai](https://docs.camb.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

| Task | Skill |
| --- | --- |
| Stream speech with the MARS 8.1 models, run translated text-to-speech, transcribe audio and dub with CAMB.AI. *Published on docs.camb.ai.* | [cambai](https://docs.camb.ai/.well-known/agent-skills/cambai/skill.md) |

### Deepgram

#### SDK skills by language

Each SDK repository carries product-specific instructions for its own code and examples. Choose the language you use, and keep that repository's reference context available. Live requests require `DEEPGRAM_API_KEY` or an appropriate temporary token. These six SDK repositories have MIT licenses.

| Product | JavaScript | Python | Java | Go | Rust | .NET |
| --- | --- | --- | --- | --- | --- | --- |
| Standard STT | [Skill](https://github.com/deepgram/deepgram-js-sdk/blob/main/.agents/skills/deepgram-js-speech-to-text/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-python-sdk/blob/main/.agents/skills/deepgram-python-speech-to-text/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-java-sdk/blob/main/.agents/skills/deepgram-java-speech-to-text/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-go-sdk/blob/main/.agents/skills/deepgram-go-speech-to-text/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-rust-sdk/blob/main/.agents/skills/deepgram-rust-speech-to-text/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-dotnet-sdk/blob/main/.agents/skills/deepgram-dotnet-speech-to-text/SKILL.md) |
| Conversational STT / Flux | [Skill](https://github.com/deepgram/deepgram-js-sdk/blob/main/.agents/skills/deepgram-js-conversational-stt/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-python-sdk/blob/main/.agents/skills/deepgram-python-conversational-stt/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-java-sdk/blob/main/.agents/skills/deepgram-java-conversational-stt/SKILL.md) | [Current examples](https://github.com/deepgram/deepgram-go-sdk/blob/main/examples/speech-to-text/websocket/flux_channel/README.md)¹ | [Skill](https://github.com/deepgram/deepgram-rust-sdk/blob/main/.agents/skills/deepgram-rust-conversational-stt/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-dotnet-sdk/blob/main/.agents/skills/deepgram-dotnet-conversational-stt/SKILL.md) |
| TTS | [Skill](https://github.com/deepgram/deepgram-js-sdk/blob/main/.agents/skills/deepgram-js-text-to-speech/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-python-sdk/blob/main/.agents/skills/deepgram-python-text-to-speech/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-java-sdk/blob/main/.agents/skills/deepgram-java-text-to-speech/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-go-sdk/blob/main/.agents/skills/deepgram-go-text-to-speech/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-rust-sdk/blob/main/.agents/skills/deepgram-rust-text-to-speech/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-dotnet-sdk/blob/main/.agents/skills/deepgram-dotnet-text-to-speech/SKILL.md) |
| Voice agents | [Skill](https://github.com/deepgram/deepgram-js-sdk/blob/main/.agents/skills/deepgram-js-voice-agent/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-python-sdk/blob/main/.agents/skills/deepgram-python-voice-agent/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-java-sdk/blob/main/.agents/skills/deepgram-java-voice-agent/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-go-sdk/blob/main/.agents/skills/deepgram-go-voice-agent/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-rust-sdk/blob/main/.agents/skills/deepgram-rust-voice-agent/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-dotnet-sdk/blob/main/.agents/skills/deepgram-dotnet-voice-agent/SKILL.md) |
| Audio intelligence | [Skill](https://github.com/deepgram/deepgram-js-sdk/blob/main/.agents/skills/deepgram-js-audio-intelligence/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-python-sdk/blob/main/.agents/skills/deepgram-python-audio-intelligence/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-java-sdk/blob/main/.agents/skills/deepgram-java-audio-intelligence/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-go-sdk/blob/main/.agents/skills/deepgram-go-audio-intelligence/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-rust-sdk/blob/main/.agents/skills/deepgram-rust-audio-intelligence/SKILL.md) | [Skill](https://github.com/deepgram/deepgram-dotnet-sdk/blob/main/.agents/skills/deepgram-dotnet-audio-intelligence/SKILL.md) |

¹ The Go conversational-STT manifest says that a v2 client and Flux examples do not exist. Its current repository already contains both, including a [typed v2 client example](https://github.com/deepgram/deepgram-go-sdk/blob/main/examples/speech-to-text/websocket/flux_channel/main.go). The stale manifest is excluded from the skill count.

The Java skills reference a root `reference.md` file that is absent from the checked repository. Use its [README](https://github.com/deepgram/deepgram-java-sdk/blob/main/README.md) and current source examples. Rust's voice-agent guide uses the typed `agent()` client from deepgram 0.12, so check the crate version first. Python's force-end-turn support works on Deepgram-hosted Flux, including EU and AU; self-hosted deployments need the 2026-09-15 release with two feature flags. It is not interchangeable with standard v1 STT.

<details>
<summary>Six SDK repositories: dated stars and license links</summary>

| SDK source | Stars observed | License |
| --- | ---: | --- |
| [deepgram/deepgram-js-sdk](https://github.com/deepgram/deepgram-js-sdk) | 274 | [MIT](https://github.com/deepgram/deepgram-js-sdk/blob/main/LICENSE) |
| [deepgram/deepgram-python-sdk](https://github.com/deepgram/deepgram-python-sdk) | 468 | [MIT](https://github.com/deepgram/deepgram-python-sdk/blob/main/LICENSE) |
| [deepgram/deepgram-java-sdk](https://github.com/deepgram/deepgram-java-sdk) | 11 | [MIT](https://github.com/deepgram/deepgram-java-sdk/blob/main/LICENSE) |
| [deepgram/deepgram-go-sdk](https://github.com/deepgram/deepgram-go-sdk) | 90 | [MIT](https://github.com/deepgram/deepgram-go-sdk/blob/main/LICENSE) |
| [deepgram/deepgram-rust-sdk](https://github.com/deepgram/deepgram-rust-sdk) | 66 | [MIT](https://github.com/deepgram/deepgram-rust-sdk/blob/main/LICENSE) |
| [deepgram/deepgram-dotnet-sdk](https://github.com/deepgram/deepgram-dotnet-sdk) | 55 | [MIT](https://github.com/deepgram/deepgram-dotnet-sdk/blob/main/LICENSE) |

</details>

#### Product guides

[Official collection](https://github.com/deepgram/skills/tree/main/skills) · **23 stars** · **No license file: linked only**

Use these for cross-language API guidance and deployment choices. The browser guide covers core, React, UI, and widget packages; browser authentication requires a server-issued temporary token. Self-hosting requires the appropriate entitlement and infrastructure.

| Task | Original skill |
| --- | --- |
| Speech recognition | [speech-to-text](https://github.com/deepgram/skills/blob/main/skills/speech-to-text/SKILL.md) |
| Speech synthesis | [text-to-speech](https://github.com/deepgram/skills/blob/main/skills/text-to-speech/SKILL.md) |
| Interactive voice agents | [voice-agent](https://github.com/deepgram/skills/blob/main/skills/voice-agent/SKILL.md) |
| Speech analytics | [audio-intelligence](https://github.com/deepgram/skills/blob/main/skills/audio-intelligence/SKILL.md) |
| Browser agents and voice widgets | [browser-agent](https://github.com/deepgram/skills/blob/main/skills/browser-agent/SKILL.md) |
| Self-hosting, optional deployment | [self-hosted](https://github.com/deepgram/skills/blob/main/skills/self-hosted/SKILL.md) |
| Reference for the speech-to-text, text-to-speech, and voice agent APIs: hosts, parameters, and known pitfalls | [api](https://github.com/deepgram/skills/blob/main/skills/api/SKILL.md) |
| Pick, clone, and run a starter app by feature and framework | [starters](https://github.com/deepgram/skills/blob/main/skills/starters/SKILL.md) |
| Find Deepgram's external repository of third-party integration examples for telephony, voice frameworks, and web | [examples](https://github.com/deepgram/skills/blob/main/skills/examples/SKILL.md) |
| Find Deepgram's external recipe repository of single-feature snippets in each language | [recipes](https://github.com/deepgram/skills/blob/main/skills/recipes/SKILL.md) |

The central README advertises Swift, Kotlin, and browser SDK repository URLs that returned HTTP 404 in this check. Those repositories are not indexed here. The browser packages documented by the browser-agent skill are available on npm; a broken repository link does not establish that a package is unavailable.

Deepgram's [September 18 correction](https://developers.deepgram.com/changelog/2026/9/18) withdraws earlier browser documentation about client-side Silero VAD. The microphone streams while unmuted; server speech events drive playback interruption. Token minting uses `ttl_seconds`, and an unknown `ttl` field can be ignored despite HTTP
200. The current browser skill reflects these corrections. Check older integrations
against the [shipped browser contract](https://developers.deepgram.com/docs/browser-agent-javascript).

### Fish Audio

[fishaudio/docs](https://github.com/fishaudio/docs) · **11 stars** · [CC-BY-4.0](https://github.com/fishaudio/docs/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Call Fish Audio TTS, ASR, voice design, voice models and WebSocket streaming directly over REST. | [fish-audio-api](https://github.com/fishaudio/docs/blob/main/.mintlify/skills/fish-audio-api/SKILL.md) |
| Use the official Fish Audio Python, TypeScript and Go SDKs for TTS, streaming speech from an LLM, STT for recordings and live audio, and voice cloning. | [fish-audio-sdk](https://github.com/fishaudio/docs/blob/main/.mintlify/skills/fish-audio-sdk/SKILL.md) |
| Create, publish and talk to a Fish Audio voice agent through the Agents API, deliver it as a console test call, a web page or a phone number, and read its conversations back. | [fish-audio-agents](https://github.com/fishaudio/docs/blob/main/.mintlify/skills/fish-audio-agents/SKILL.md) |
| Run Fish Audio speech, transcription, voice cloning, voice agent releases, outbound campaigns and billing checks from a terminal, script or CI job. | [fish-audio-cli](https://github.com/fishaudio/docs/blob/main/.mintlify/skills/fish-audio-cli/SKILL.md) |
| Move an app's OpenAI text to speech to Fish Audio before OpenAI shuts down `tts-1`, `tts-1-hd` and `gpt-4o-mini-tts` on January 6, 2027, keeping the OpenAI SDK. | [fish-audio-migrate-openai](https://github.com/fishaudio/docs/blob/main/.mintlify/skills/fish-audio-migrate-openai/SKILL.md) |

### Gladia

- [gladiaio/skills](https://github.com/gladiaio/skills) · **1 star** · [MIT](https://github.com/gladiaio/skills/blob/main/LICENSE)
- [Skill index on docs.gladia.io](https://docs.gladia.io/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

| Task | Skill |
| --- | --- |
| Stream live audio to Gladia's real-time speech-to-text API over WebSocket with the JS/TS or Python SDK. | [gladia-live-transcription](https://github.com/gladiaio/skills/blob/main/plugins/gladia/skills/gladia-live-transcription/SKILL.md) |
| Transcribe audio files or URLs with Gladia's async pre-recorded API using the JS/TS or Python SDK. | [gladia-pre-recorded-transcription](https://github.com/gladiaio/skills/blob/main/plugins/gladia/skills/gladia-pre-recorded-transcription/SKILL.md) |
| Choose and configure Gladia audio intelligence features and check which work in live versus pre-recorded mode. | [gladia-audio-intelligence](https://github.com/gladiaio/skills/blob/main/plugins/gladia/skills/gladia-audio-intelligence/SKILL.md) |
| Install and configure the Gladia JS/TS and Python SDKs, and decide when raw REST is justified. | [gladia-sdk-integration](https://github.com/gladiaio/skills/blob/main/plugins/gladia/skills/gladia-sdk-integration/SKILL.md) |
| Diagnose Gladia API errors, limits, audio-format and transcription-quality problems with a verification checklist. | [gladia-troubleshooting](https://github.com/gladiaio/skills/blob/main/plugins/gladia/skills/gladia-troubleshooting/SKILL.md) |
| Transcribe audio with Gladia pre-recorded and live speech-to-text through its SDKs, CLI or REST API. *Published on docs.gladia.io.* | [gladia](https://docs.gladia.io/.well-known/agent-skills/gladia/skill.md) |

### Gradium

- [gradium-ai/skills](https://github.com/gradium-ai/skills) · **2 stars** · [MIT](https://github.com/gradium-ai/skills/blob/main/LICENSE)
- [Skill index on docs.gradium.ai](https://docs.gradium.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

The repository skills were written for version 0.6 of Gradium's Python SDK. Version 0.7 changed the realtime calls, so pin 0.6 or adapt the examples.

| Task | Skill |
| --- | --- |
| Transcribe recordings or live audio with Gradium, detect when a caller has finished talking, and boost names and jargon the model misspells. | [gradium-speech-to-text](https://github.com/gradium-ai/skills/blob/main/gradium/gradium-speech-to-text/SKILL.md) |
| Turn text into speech with Gradium, as a file or a live stream for voice agents, with control of speed, pauses, pronunciation and phone audio formats. | [gradium-text-to-speech](https://github.com/gradium-ai/skills/blob/main/gradium/gradium-text-to-speech/SKILL.md) |
| Write Python code with Gradium's SDK for speech synthesis, transcription, speech translation and voice cloning, as one-shot, streamed or realtime calls. | [gradium-sdk](https://github.com/gradium-ai/skills/blob/main/gradium/gradium-sdk/SKILL.md) |
| Integrate Gradium low-latency TTS, STT with semantic turn-taking, voice cloning and design, pronunciation dictionaries and speech-to-speech over REST or WebSocket. *Published on docs.gradium.ai.* | [gradium](https://docs.gradium.ai/.well-known/agent-skills/gradium/skill.md) |

### iFlytek

[iflytek/iFly-Skills](https://github.com/iflytek/iFly-Skills) · **218 stars** · [Apache-2.0](https://github.com/iflytek/iFly-Skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Synthesize text to an MP3 file with iFlytek Hyper TTS through a Python CLI with selectable voices and prosody. | [iflytek-hyper-tts](https://github.com/iflytek/iFly-Skills/blob/main/skills/iflytek-hyper-tts/SKILL.md) |
| Transcribe MP3 recordings with iFlytek Speed Transcription through a Python CLI with domain and speaker options. | [iflytek-speed-transcription](https://github.com/iflytek/iFly-Skills/blob/main/skills/iflytek-speed-transcription/SKILL.md) |

The repository also has a voice-clone skill that is not linked. Its script turns off TLS certificate checks and sends voice samples and auth tokens over plain http. See [Use with care](#use-with-care).

### Inworld

[inworld-ai/plugin](https://github.com/inworld-ai/plugin) · **1 star** · [MIT](https://github.com/inworld-ai/plugin/blob/main/LICENSE)

The skills share reference files, so install the whole plugin. Many steps expect Inworld's MCP server. They replace three short pointer files that Inworld still serves on its website. Inworld also bought Ultravox, which has its own skill under [Ultravox](#ultravox).

| Task | Skill |
| --- | --- |
| Add a two-way Inworld voice agent to a web app, server or Twilio phone line, with client code for audio, interruptions and session tokens. | [add-realtime](https://github.com/inworld-ai/plugin/blob/main/inworld/skills/add-realtime/SKILL.md) |
| Add live captions, dictation or the listening stage of a voice agent with Inworld speech recognition, using ready-made browser and Node.js clients. | [add-streaming-stt](https://github.com/inworld-ai/plugin/blob/main/inworld/skills/add-streaming-stt/SKILL.md) |
| Stream Inworld speech into an existing app or voice agent so playback starts before the whole reply is generated, over HTTP or WebSocket. | [add-streaming-tts](https://github.com/inworld-ai/plugin/blob/main/inworld/skills/add-streaming-tts/SKILL.md) |
| Measure how long Inworld speech takes to start from your machine, then review voice app code for common causes of slow replies. | [latency](https://github.com/inworld-ai/plugin/blob/main/inworld/skills/latency/SKILL.md) |
| Check a voice agent's handling of interruptions, pauses, tool calls and reconnects by running written expectations against an event log, offline. | [test-conversation](https://github.com/inworld-ai/plugin/blob/main/inworld/skills/test-conversation/SKILL.md) |
| Compare speech recognition settings or providers on your own recordings, scoring word errors, critical names and numbers, delay, failures and cost offline. | [benchmark-stt](https://github.com/inworld-ai/plugin/blob/main/inworld/skills/benchmark-stt/SKILL.md) |

### Jellypod

[Jellypod-Inc/speech-sdk](https://github.com/Jellypod-Inc/speech-sdk) · **52 stars** · [Apache-2.0](https://github.com/Jellypod-Inc/speech-sdk/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Generate, stream and stitch multi-speaker text-to-speech across many providers with the @speech-sdk/core library. | [speech-sdk](https://github.com/Jellypod-Inc/speech-sdk/blob/main/skills/speech-sdk/SKILL.md) |

### Moonshine

[moonshine-ai/moonshine](https://github.com/moonshine-ai/moonshine) · **11,162 stars** · [MIT code](https://github.com/moonshine-ai/moonshine/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Integrate local speech recognition and supported speech workflows with Moonshine. | [moonshine-voice](https://github.com/moonshine-ai/moonshine/blob/main/.agents/skills/moonshine-voice/SKILL.md) |

Its current LICENSE assigns MIT to streaming STT and English STT models, while listed legacy nonstreaming non-English models have noncommercial terms. TTS/G2P assets carry separate source terms. See the [resource qualifications](resources.md#current-source-caveats) and the exact source licenses in [linked-skills.json](../linked-skills.json).

### OpenRouter

[OpenRouterTeam/skills](https://github.com/OpenRouterTeam/skills) · **275 stars** · **No license file: linked only**

| Task | Skill |
| --- | --- |
| Send audio to OpenRouter's JSON/base64 transcription endpoint and read back text (curl, TypeScript, Python). | [openrouter-stt](https://github.com/OpenRouterTeam/skills/blob/main/skills/openrouter-stt/SKILL.md) |
| Synthesize speech to mp3 or pcm files via OpenRouter, including voice discovery and chunking of long text. | [openrouter-tts](https://github.com/OpenRouterTeam/skills/blob/main/skills/openrouter-tts/SKILL.md) |

### pyannoteAI

[Skill index on docs.pyannote.ai](https://docs.pyannote.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

The skill creates voiceprints, which identify people by voice. It gives no consent guidance.

| Task | Skill |
| --- | --- |
| Diarize audio, create voiceprints, identify speakers and stream live diarization via the pyannoteAI API. *Published on docs.pyannote.ai.* | [pyannote](https://docs.pyannote.ai/.well-known/agent-skills/pyannote/skill.md) |

### Rime

[Skill index on docs.rime.ai](https://docs.rime.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

| Task | Skill |
| --- | --- |
| Use Rime text-to-speech (Coda and Mist v3), Prism speech-to-speech and speech-to-text over HTTP or WebSocket, choose models and voices, and wire them into voice agents. *Published on docs.rime.ai.* | [rimelabs](https://docs.rime.ai/.well-known/agent-skills/rimelabs/skill.md) |

### Sarvam AI

[sarvamai/skills](https://github.com/sarvamai/skills) · **73 stars** · [Apache-2.0](https://github.com/sarvamai/skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Write Sarvam Saaras speech-to-text code for REST, Batch with diarization, and WebSocket streaming. | [speech-to-text](https://github.com/sarvamai/skills/blob/main/speech-to-text/SKILL.md) |
| Write Sarvam Dictate API code that turns speech into clean text, structured JSON or meeting notes with custom vocabulary, style rules and context across 23 languages (short clip, long job and live WebSocket). | [dictate](https://github.com/sarvamai/skills/blob/main/dictate/SKILL.md) |
| Write Sarvam Bulbul text-to-speech code over REST, HTTP stream and WebSocket, including pronunciation dictionaries. | [text-to-speech](https://github.com/sarvamai/skills/blob/main/text-to-speech/SKILL.md) |
| Build real-time Indic voice agents with Sarvam STT, TTS and LLM on LiveKit or Pipecat in Python. | [voice-agents](https://github.com/sarvamai/skills/blob/main/voice-agents/SKILL.md) |
| Use the Sarvam MCP server from an agent for live Indic translate, STT, TTS, dubbing, voice cloning (beta) and API-code help. | [sarvam-mcp](https://github.com/sarvamai/skills/blob/main/sarvam-mcp/SKILL.md) |
| Build a Sarvam dubbing job pipeline that localizes video or audio into Indian languages with voice cloning. | [dubbing](https://github.com/sarvamai/skills/blob/main/dubbing/SKILL.md) |

<details>
<summary>Preview and beta APIs (1 optional skill)</summary>

These target alpha or beta features or APIs that can change. Check the current documentation before you use them.

| Task | Skill |
| --- | --- |
| Write Sarvam Instant Voice Cloning (beta) code: create, list and delete saved voices, synthesize over REST, HTTP stream or WebSocket in 12 Indian languages, and detect Sarvam watermarks. | [voice-cloning](https://github.com/sarvamai/skills/blob/main/voice-cloning/SKILL.md) |

</details>

### Shiny

[shinyorg/skills](https://github.com/shinyorg/skills) · **4 stars** · [MIT](https://github.com/shinyorg/skills/blob/main/LICENSE)

The Shiny Speech skill gives microphone capture, playback, full-duplex call audio, recognition, synthesis, and platform audio processing guidance for native .NET apps. **Optional prerelease workflow:** the inspected core APIs are in `3.0.0-beta-0030` packages targeting .NET 10; stable Shiny.Speech `2.1.0` and the SDK's default branch do not expose the same surface. Follow the versioned package and [current documentation](https://shinylib.net/speech/), preserving `reference/api-reference.md` with the skill. The current skill also describes offline Parakeet recognition through Core ML on iOS and Mac Catalyst 17+. Check model size and device support before downloading.

<details>
<summary>Preview and beta APIs (1 optional skill)</summary>

These target alpha or beta features or APIs that can change. Check the current documentation before you use them.

| Task | Skill |
| --- | --- |
| Capture audio, play it back, run echo-cancelled full-duplex call audio, recognize and synthesize speech, transcribe audio files offline with Whisper or Parakeet, and use platform audio processing in a .NET app. | [shiny-speech](https://github.com/shinyorg/skills/blob/main/plugins/shiny/skills/shiny-speech/SKILL.md) |

</details>

The upstream feature list and later sections disagree about which platforms support audio device selection: the list leaves out macOS and Windows, which later sections include. Full-duplex call audio runs only on iOS, Mac Catalyst, macOS and Android. Verify each target platform before using those features. Processing flags do not guarantee echo cancellation or suppression on every device, driver, or recognition backend. The reviewed package XML confirms selected API members; no integration was compiled or run. This skill supplies a frontend, not an entire voice-agent runtime.

### Speechify

[Speechify-AI/skills](https://github.com/Speechify-AI/skills) · **0 stars** · [MIT](https://github.com/Speechify-AI/skills/blob/main/LICENSE)

Speechify supplies the text-to-speech leg of a voice agent; recognition and turn-taking come from your framework. Both skills are short and point to Speechify's current guides for each framework.

| Task | Skill |
| --- | --- |
| Use Speechify text-to-speech as the speech leg of a LiveKit, Pipecat, Vapi, Deepgram or Vercel AI SDK voice agent, or stream it into a phone call. | [speechify-voice-agents](https://github.com/Speechify-AI/skills/blob/main/skills/speechify-voice-agents/SKILL.md) |
| Stream Speechify text-to-speech with low first-byte latency over POST /v1/audio/stream and the with-timestamps Server-Sent Events endpoint. | [speechify-streaming](https://github.com/Speechify-AI/skills/blob/main/skills/speechify-streaming/SKILL.md) |

### StepFun

[stepfun-ai/StepAudio-Skills](https://github.com/stepfun-ai/StepAudio-Skills) · **29 stars** · [Apache-2.0](https://github.com/stepfun-ai/StepAudio-Skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Transcribe audio files to text with the StepFun ASR streaming (SSE) API through a Python CLI. | [step-asr](https://github.com/stepfun-ai/StepAudio-Skills/blob/main/skills/step-asr/SKILL.md) |
| Synthesize speech and create cloned voices with StepFun TTS through a bash CLI. | [step-tts](https://github.com/stepfun-ai/StepAudio-Skills/blob/main/skills/step-tts/SKILL.md) |
| Call StepFun step-audio-r1.1 chat completions with text or audio input; save the reply audio, transcript and raw JSON. | [stepfun-step-audio-r1-1](https://github.com/stepfun-ai/StepAudio-Skills/blob/main/skills/stepfun-step-audio-r1-1/SKILL.md) |

### Venice AI

[veniceai/skills](https://github.com/veniceai/skills) · **145 stars** · [MIT](https://github.com/veniceai/skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Venice text-to-speech and voice-cloning reference: endpoint parameters, model and voice families, formats and limits. | [venice-audio-speech](https://github.com/veniceai/skills/blob/main/skills/venice-audio-speech/SKILL.md) |
| Venice speech-to-text reference: multipart upload, model choices, response options, size limit and error codes. | [venice-audio-transcription](https://github.com/veniceai/skills/blob/main/skills/venice-audio-transcription/SKILL.md) |

## Frameworks and real-time infrastructure

Frameworks, SDKs and real-time media infrastructure for agents you build yourself. LiveKit Agents and Pipecat also have bundled skills in the [skill catalog](catalog.md).

### Daily

[Skill index on docs.daily.co](https://docs.daily.co/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

The skill covers the Daily video-calling APIs in general, including dial-in and dial-out, and does not mention voice agents.

| Task | Skill |
| --- | --- |
| Create Daily rooms and meeting tokens, embed call UIs, and configure recording, streaming, transcription, dial-in, dial-out and webhooks. *Published on docs.daily.co.* | [daily](https://docs.daily.co/.well-known/agent-skills/daily/skill.md) |

### NVIDIA

- [NVIDIA/skills](https://github.com/NVIDIA/skills) · **3,490 stars** · [CC-BY-4.0 documentation; Apache-2.0 code](https://github.com/NVIDIA/skills/blob/main/LICENSE-APACHE)
- [nvidia-riva/Nemotron-speech-skills](https://github.com/nvidia-riva/Nemotron-speech-skills) · **3 stars** · [CC-BY-4.0 documentation; Apache-2.0 code](https://github.com/nvidia-riva/Nemotron-speech-skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Guide building and iterating NVIDIA voice agents (ASR-LLM-TTS or audio-in LLM) on Pipecat or LiveKit. | [nemotron-voice-agent-builder](https://github.com/NVIDIA/skills/blob/main/skills/nemotron-voice-agent-builder/SKILL.md) |
| Choose ASR, TTS, and NMT NIMs and follow streaming, pronunciation, hosted, and self-hosted deployment workflows. | [nemotron-speech](https://github.com/nvidia-riva/Nemotron-speech-skills/blob/main/skills/nemotron-speech/SKILL.md) |
| Scope ASR domain or language adaptation for NVIDIA Nemotron Speech/Riva and pick boosting, n-gram LM or fine-tuning. | [nemotron-asr-finetune](https://github.com/NVIDIA/skills/blob/main/skills/nemotron-asr-finetune/SKILL.md) |
| Write, fix or review C/C++ code that calls NVIDIA's Audio Effects SDK to remove noise and room echo, or raise the sample rate, of live or recorded speech. | [ai4m-afx-sdk-dev](https://github.com/NVIDIA/skills/blob/main/skills/ai4m-afx-sdk-dev/SKILL.md) |

NVIDIA's manifests mention Apache-2.0, but the repository license distinguishes documentation (CC-BY-4.0) from source code (Apache-2.0). Model, hosted-service, and container terms need their own review.

### Pipecat

[Skill index on docs.pipecat.ai](https://docs.pipecat.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Pipecat's own skills are in the [skill catalog](catalog.md#pipecat). The documentation-site skill below adds Pipecat Cloud and Flows. Its deploy steps upload your local `.env` file, which holds provider API keys, to Pipecat Cloud.

| Task | Skill |
| --- | --- |
| Build Pipecat voice agents (cascade or speech-to-speech), test them with `pipecat eval`, structure them with Flows, and deploy to Pipecat Cloud. *Published on docs.pipecat.ai.* | [Pipecat](https://docs.pipecat.ai/.well-known/agent-skills/pipecat/skill.md) |

### Stream

[GetStream/agent-skills](https://github.com/GetStream/agent-skills) · **37 stars** · [Apache-2.0](https://github.com/GetStream/agent-skills/blob/main/LICENSE)

Stream's framework was called Vision Agents until late 2026. It is now Stream Agents, written in Go since version 0.7. The skill for the older Python framework has gone from its website, so this one replaces it.

| Task | Skill |
| --- | --- |
| Build, sync, test and debug Stream Agents text and voice agents from an agent folder, with per-platform rules for React, React Native, iOS, Android and Flutter apps. | [stream-agents](https://github.com/GetStream/agent-skills/blob/main/skills/stream-agents/SKILL.md) |

### Zero Runtime

[Skill index on docs.zeroruntime.ai](https://docs.zeroruntime.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Zero Runtime is a voice-agent SDK with a hosted Agent Cloud. Its three files declare `license: Proprietary`, so check its terms before you reuse or redistribute them. Deploying with `zrt up --env .env` uploads your local keys to the vendor's Agent Cloud. The agent-creation skill's Dispatch example posts to api.videosdk.live, the vendor's former VideoSDK domain, so confirm the endpoint in the vendor docs before you send a token there. The vendor's avatar skill is not linked, because it adds video, not voice.

| Task | Skill |
| --- | --- |
| Create, register, run and deploy Zero Runtime voice agents: agent class, registration, lifecycle hooks, session control, Dispatch startup and Agent Cloud deployment. *Published on docs.zeroruntime.ai.* | [agent-creation](https://docs.zeroruntime.ai/.well-known/agent-skills/agent-creation/skill.md) |
| Configure the pipeline: choose cascade, realtime or hybrid mode, wire STT, LLM, TTS, VAD, turn detection and denoise, and add hooks, fallback and mid-session swaps. *Published on docs.zeroruntime.ai.* | [pipeline-configuration](https://docs.zeroruntime.ai/.well-known/agent-skills/pipeline-configuration/skill.md) |
| Add function tools and MCP servers to an agent, with tool-call limits, runtime tool updates and RAG. *Published on docs.zeroruntime.ai.* | [tools-and-agent-extensions](https://docs.zeroruntime.ai/.well-known/agent-skills/tools-and-agent-extensions/skill.md) |

## Cloud providers

These skills cover different account and deployment models. Resolve the current service and SDK reference before you adopt a sample endpoint or model name.

### AWS

<details>
<summary>Seven source repositories: stars and licenses</summary>

| Source | Stars | License |
| --- | ---: | --- |
| [aws-samples/amazon-ai-samples](https://github.com/aws-samples/amazon-ai-samples) | 453 | [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/main/LICENSE) |
| [aws-samples/sample-ai-agent-skills](https://github.com/aws-samples/sample-ai-agent-skills) | 5 | [MIT-0](https://github.com/aws-samples/sample-ai-agent-skills/blob/main/LICENSE) |
| [aws-samples/sample-aicc-builder-for-amazon-connect-ai-agent](https://github.com/aws-samples/sample-aicc-builder-for-amazon-connect-ai-agent) | 17 | [MIT-0](https://github.com/aws-samples/sample-aicc-builder-for-amazon-connect-ai-agent/blob/main/LICENSE) |
| [aws-samples/sample-amazon-connect-speed-dial](https://github.com/aws-samples/sample-amazon-connect-speed-dial) | 2 | [MIT-0](https://github.com/aws-samples/sample-amazon-connect-speed-dial/blob/main/LICENSE) |
| [aws-samples/sample-amazon-nova-sonic-eval-harness](https://github.com/aws-samples/sample-amazon-nova-sonic-eval-harness) | 8 | [MIT-0](https://github.com/aws-samples/sample-amazon-nova-sonic-eval-harness/blob/main/LICENSE) |
| [aws-samples/sample-ramp-aidlc-mod-starter-packs](https://github.com/aws-samples/sample-ramp-aidlc-mod-starter-packs) | 10 | [MIT-0](https://github.com/aws-samples/sample-ramp-aidlc-mod-starter-packs/blob/main/LICENSE) |
| [aws-samples/sample-voice-agent-on-aws](https://github.com/aws-samples/sample-voice-agent-on-aws) | 12 | [MIT-0](https://github.com/aws-samples/sample-voice-agent-on-aws/blob/main/LICENSE) |

</details>

These come from AWS sample repositories, not from AWS service documentation. The nova-sonic-voice-agent skill builds on the Strands BidiAgent API, which is marked experimental. Its example server is demo grade: no authentication, open CORS, and it binds to all interfaces by default.

**Build Nova Sonic voice agents**

| Task | Skill |
| --- | --- |
| Build a Nova Sonic voice agent from scratch with a FastAPI WebSocket server, Strands BidiAgent, tools and sub-agents. | [nova-sonic-voice-agent](https://github.com/aws-samples/sample-voice-agent-on-aws/blob/main/skills/nova-sonic-voice-agent/SKILL.md) |
| Design guidance for Nova Sonic voice agents: model choice, spoken prompts, tool results, barge-in, and confirmations. The upstream file is cut off near the end. | [nova-sonic-best-practices](https://github.com/aws-samples/sample-ramp-aidlc-mod-starter-packs/blob/main/skills-library/nova-sonic-best-practices/SKILL.md) |
| Checklist for cutting Nova Sonic voice-agent latency and cost and adding multi-Region reliability on AWS. | [nova-sonic-optimization](https://github.com/aws-samples/sample-ramp-aidlc-mod-starter-packs/blob/main/skills-library/nova-sonic-optimization/SKILL.md) |
| Write, review and debug system prompts and tool descriptions for Amazon Nova Sonic 2.5 speech-to-speech voice agents. | [nova-sonic25-prompt](https://github.com/aws-samples/amazon-ai-samples/blob/main/skills/nova-prompter/plugins/nova-sonic25-prompting/skills/nova-sonic25-prompt/SKILL.md) |

**Build with Transcribe, Bedrock and Polly**

| Task | Skill |
| --- | --- |
| Choose Amazon Polly synthesis APIs, voices, engines, SSML, lexicons and speech marks for a speech pipeline, and create or manage cloned voices. | [amazon-polly](https://github.com/aws-samples/amazon-ai-samples/blob/main/text-to-speech/skills/amazon-polly/SKILL.md) |
| Choose and operate Transcribe-to-Bedrock-to-Polly voice-agent samples using Pipecat, LangChain or LiveKit, locally or on AgentCore. | [cascading-voice-agent](https://github.com/aws-samples/amazon-ai-samples/blob/main/text-to-speech/skills/cascading-voice-agent/SKILL.md) |
| Run a local Transcribe-to-Translate-to-Polly speech translation sample with audio-device selection and feedback-loop checks. | [live-speech-translator](https://github.com/aws-samples/amazon-ai-samples/blob/main/text-to-speech/skills/live-speech-translator/SKILL.md) |
| Configure and debug a Pipecat voice assistant using Transcribe, Bedrock and Polly with a fake, simulated or physical Reachy Mini robot. | [reachy-voice-assistant](https://github.com/aws-samples/amazon-ai-samples/blob/main/text-to-speech/skills/reachy-voice-assistant/SKILL.md) |

The application files live outside these skill folders; keep the selected `text-to-speech/` sample checkout available. Live sessions send audio and text to AWS and incur usage charges. Start with local or fake-robot modes. Hosted AgentCore variants create cloud resources; Reachy hardware can move and may update firmware. The translator is a speech component with no dialogue state or tools.

The cascading skill mentions 24 kHz Polly PCM, but the [current synthesis API](https://docs.aws.amazon.com/polly/latest/APIReference/API_SynthesizeSpeech.html) accepts PCM at 8 or 16 kHz; resample for other transport rates. The new Polly Avatar skill is excluded because it references missing deployment scripts and disagrees with its [infrastructure README](https://github.com/aws-samples/amazon-ai-samples/blob/main/text-to-speech/use-cases/polly-avatar/infra/README.md). Podcast generation is outside this collection’s conversational scope.

**Deploy on Amazon Connect**

| Task | Skill |
| --- | --- |
| Scaffold and deploy an Amazon Connect instance with a Nova Sonic 2 agent via CDK, claim a UK number, and smoke test. | [connect-bootstrap](https://github.com/aws-samples/sample-amazon-connect-speed-dial/blob/main/SKILL.md) |
| Interview-driven generator of Amazon Connect AI agent PoC assets, with validation gates and a deploy hand-off. | [aicc-builder](https://github.com/aws-samples/sample-aicc-builder-for-amazon-connect-ai-agent/blob/main/skills/aicc-builder-skill/claude/SKILL.md) |

**Test Nova Sonic agents**

These three work only inside the layout of the Nova Sonic eval-harness repository.

| Task | Skill |
| --- | --- |
| Turn a scenario description into a Nova Sonic eval-harness test config JSON with prompts, tools, and criteria. | [config-generator](https://github.com/aws-samples/sample-amazon-nova-sonic-eval-harness/blob/main/.kiro/skills/config-generator/SKILL.md) |
| Read Nova Sonic eval-harness batch and session results, find failure patterns, and suggest prompt and config fixes. | [eval-analyzer](https://github.com/aws-samples/sample-amazon-nova-sonic-eval-harness/blob/main/.kiro/skills/eval-analyzer/SKILL.md) |
| Generate mock tool handler modules and matching toolSpec JSON for Nova Sonic eval-harness test scenarios. | [tool-builder](https://github.com/aws-samples/sample-amazon-nova-sonic-eval-harness/blob/main/.kiro/skills/tool-builder/SKILL.md) |

**Diagnose AWS voice and contact services with the AWS CLI**

| Task | Skill |
| --- | --- |
| Diagnose Amazon Connect routing, agent, telephony and integration problems using AWS CLI checks and runbooks. | [connect-diagnostics](https://github.com/aws-samples/sample-ai-agent-skills/blob/main/connect-troubleshooting/SKILL.md) |
| Troubleshoot Amazon Connect Contact Lens analytics and Wisdom knowledge base problems with AWS CLI checks. | [connect-analytics-diagnostics](https://github.com/aws-samples/sample-ai-agent-skills/blob/main/connect-analytics-troubleshooting/SKILL.md) |
| Troubleshoot Amazon Lex bot builds, intent and slot recognition, fulfillment Lambdas and V1-to-V2 migration via AWS CLI. | [lex-diagnostics](https://github.com/aws-samples/sample-ai-agent-skills/blob/main/lex-troubleshooting/SKILL.md) |
| Troubleshoot Amazon Polly synthesis, SSML, lexicon, neural voice and async task problems with AWS CLI checks. | [polly-diagnostics](https://github.com/aws-samples/sample-ai-agent-skills/blob/main/polly-troubleshooting/SKILL.md) |
| Troubleshoot Amazon Transcribe batch, streaming, vocabulary, call analytics and medical jobs with AWS CLI checks. | [transcribe-diagnostics](https://github.com/aws-samples/sample-ai-agent-skills/blob/main/transcribe-troubleshooting/SKILL.md) |
| Troubleshoot Amazon Chime SDK meetings, messaging, SIP media applications and PSTN audio with AWS CLI checks. | [chimesdk-diagnostics](https://github.com/aws-samples/sample-ai-agent-skills/blob/main/chimesdk-troubleshooting/SKILL.md) |

<details>
<summary>Migration (1 optional skill)</summary>

Use these to move an existing agent or integration. They can change application code, create resources, and transfer configuration. Review the requested scope before you authorize them.

| Task | Skill |
| --- | --- |
| Convert an existing text agent into a Nova Sonic speech-to-speech agent with a WebSocket server and browser client. | [text-agent-to-strands-voice-agent](https://github.com/aws-samples/amazon-ai-samples/blob/main/skills/text-agent-to-strands-voice-agent/SKILL.md) |

</details>

### Azure

- [microsoft/skills](https://github.com/microsoft/skills) · **3,066 stars** · [MIT](https://github.com/microsoft/skills/blob/main/LICENSE)
- [MicrosoftDocs/Agent-Skills](https://github.com/MicrosoftDocs/Agent-Skills) · **767 stars** · [CC-BY-4.0 documentation; MIT code](https://github.com/MicrosoftDocs/Agent-Skills/blob/main/LICENSE)
- [microsoft/voice-agent](https://github.com/microsoft/voice-agent) · **13 stars** · [MIT, stated for SDK code only](https://github.com/microsoft/voice-agent/blob/main/LICENSE.md)

Azure samples may use preview versions. Resolve the current service and SDK reference before adopting a sample endpoint or model name. The microsoft/voice-agent license file says MIT applies to SDK code, and GitHub reports no license identifier for the repository. It does not say whether that covers the skill text, so do not copy its four skills without checking.

**Voice Live and Speech**

| Task | Skill |
| --- | --- |
| Build bidirectional voice applications with Azure.AI.VoiceLive: VAD, session events, tools, and audio lifecycle. | [azure-ai-voicelive-dotnet](https://github.com/microsoft/skills/blob/main/.github/plugins/azure-sdk-dotnet/skills/azure-ai-voicelive-dotnet/SKILL.md) |
| Build reactive Java voice sessions over WebSocket with Azure AI VoiceLive. | [azure-ai-voicelive-java](https://github.com/microsoft/skills/blob/main/.github/plugins/azure-sdk-java/skills/azure-ai-voicelive-java/SKILL.md) |
| Run Python bidirectional voice sessions with events, VAD, function calling, transcription, and Azure voices. | [azure-ai-voicelive-py](https://github.com/microsoft/skills/blob/main/.github/plugins/azure-sdk-python/skills/azure-ai-voicelive-py/SKILL.md) |
| Use Node and browser Voice Live SDK patterns for streaming, function calling, and lifecycle. | [azure-ai-voicelive-ts](https://github.com/microsoft/skills/blob/main/.github/plugins/azure-sdk-typescript/skills/azure-ai-voicelive-ts/SKILL.md) |
| Transcribe short files with a REST utility. It explicitly excludes real-time streaming and long audio. **Optional.** | [azure-speech-to-text-rest-py](https://github.com/microsoft/skills/blob/main/.github/plugins/azure-sdk-python/skills/azure-speech-to-text-rest-py/SKILL.md) |
| Use a live index of official documentation for STT and TTS, Voice Live, containers, streaming, security, and quotas. | [azure-speech](https://github.com/MicrosoftDocs/Agent-Skills/blob/main/skills/azure-speech/SKILL.md) |

**Azure Communication Services**

Microsoft retires this service as a standalone product on September 30, 2028 and no longer gives phone numbers to new customers. Use these to maintain an existing agent, not to start one. See the [provider landscape](landscape.md#what-changed-recently).

| Task | Skill |
| --- | --- |
| Drive calls with the Azure Communication Services Call Automation Java SDK: IVR prompts, DTMF, recording, transfer. | [azure-communication-callautomation-java](https://github.com/microsoft/skills/blob/main/.github/plugins/azure-sdk-java/skills/azure-communication-callautomation-java/SKILL.md) |
| Topic-to-URL index of Azure Communication Services docs, fetched on demand from Microsoft Learn. | [azure-communication-services](https://github.com/MicrosoftDocs/Agent-Skills/blob/main/skills/azure-communication-services/SKILL.md) |

**Foundry Voice Agent**

| Task | Skill |
| --- | --- |
| Design, publish, test and improve a Foundry Voice Agent, including multi-node handoff graphs, from the command line. | [voice-agent-making](https://github.com/microsoft/voice-agent/blob/main/skills/voice-agent-making/SKILL.md) |
| Diagnose failures in the Foundry Voice Agent sample stack from session recordings, logs and Project settings. | [debug-local-session](https://github.com/microsoft/voice-agent/blob/main/skills/debug-local-session/SKILL.md) |
| Deploy the Voice Agent portal to an Azure Container App in your own subscription, behind an IP allowlist or Microsoft Entra sign-in. **Optional.** | [portal-remote](https://github.com/microsoft/voice-agent/blob/main/skills/portal-remote/SKILL.md) |

These skills act on a live Azure subscription. voice-agent-making publishes a new agent version to your Foundry project on every run and sends test-call tool arguments to a public mock MCP server by default. portal-remote creates a container registry, a Container Apps environment, a managed identity and role assignments, and for Entra sign-in an app registration with a client secret that expires after one year, and it publishes a public URL. Everyone who gets past the IP allowlist or sign-in acts as the portal's managed identity: they can publish and delete agents in the project and start billed voice sessions, and the portal does not record who did what. Its deploy script also has an `--auth none --i-understand-public` mode that leaves the URL open to anyone. debug-local-session and voice-agent-preview still tell you to work from a `VoiceAgent/` folder that the repository no longer has; the samples, portal, scripts and shared_mcp folders sit at its root.

<details>
<summary>Preview and beta APIs (1 optional skill)</summary>

These target alpha or beta features or APIs that can change. Check the current documentation before you use them.

| Task | Skill |
| --- | --- |
| Create and test Azure AI Foundry voice agents in Python through the preview API (its own text sets the VoiceAgents=V1Preview header), with MCP, knowledge-base, toolbox and local function tools. The repository README describes Voice Agent as generally available. | [voice-agent-preview](https://github.com/microsoft/voice-agent/blob/main/skills/voice-agent-preview/SKILL.md) |

</details>

The Azure AI Transcription Python manifest was excluded: its streaming and batch method examples are absent from the released SDK checked in this review. Use the [current SDK README](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/transcription/azure-ai-transcription/README.md) for supported file-transcription methods.

MicrosoftDocs' Azure Speech entry is a generated documentation index, dated 2026-09-27 in its metadata. Use its live documentation links; its illustrative `security.md` reference is not a file in that skill folder.

#### Azure SDK version notes

Checked against released package contents on **2026-09-30 UTC**. These are focused source checks; none of the provider workflows was executed.

| Skill | Qualification for current use | Primary API reference |
| --- | --- | --- |
| Voice Live Java | Its `1.0.0-beta.2` pin accepts `startSession(String)`. Release `1.1.0` uses a model-plus-options overload; preserve the pin or migrate deliberately. | [Java client source](https://github.com/Azure/azure-sdk-for-java/blob/main/sdk/voicelive/azure-ai-voicelive/src/main/java/com/azure/ai/voicelive/VoiceLiveAsyncClient.java) |
| Voice Live TypeScript | The quick-start handler should be `onConversationItemInputAudioTranscriptionCompleted`. The shorter name is absent from both the pinned beta and released `1.1.0`. | [Public API declarations](https://github.com/Azure/azure-sdk-for-js/blob/main/sdk/voicelive/ai-voicelive/review/ai-voicelive-node.api.md) |
| Voice Live .NET | The hierarchy's `SendAudioAsync` name should be `SendInputAudioAsync`. Checked in `1.0.0` and released `1.2.0`; other sampled lifecycle methods exist. | [.NET public API](https://github.com/Azure/azure-sdk-for-net/blob/main/sdk/voicelive/Azure.AI.VoiceLive/api/Azure.AI.VoiceLive.netstandard2.0.cs) |
| Voice Live Python | Central session, audio-buffer, and response methods exist in released `1.3.0`. This check does not cover every model, endpoint, or authentication branch. | [Python SDK](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/voicelive/azure-ai-voicelive/README.md) |

### Google

- [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) · **4,234 stars** · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE)
- [google/skills](https://github.com/google/skills) · **20,529 stars** · [Apache-2.0](https://github.com/google/skills/blob/main/LICENSE)
- [GoogleCloudPlatform/cxas-scrapi](https://github.com/GoogleCloudPlatform/cxas-scrapi) · **104 stars** · [Apache-2.0](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/LICENSE.txt)
- [GoogleCloudPlatform/ccaas-observability](https://github.com/GoogleCloudPlatform/ccaas-observability) · **6 stars** · [Apache-2.0](https://github.com/GoogleCloudPlatform/ccaas-observability/blob/main/LICENSE)
- [google/agents-cli](https://github.com/google/agents-cli) · **6,035 stars** · [Apache-2.0](https://github.com/google/agents-cli/blob/main/LICENSE)

Gemini Developer API credentials and Google Cloud authentication are not interchangeable.

| Task | Skill |
| --- | --- |
| Build audio, video and text sessions on the Gemini Developer API with gemini-live-1 or the full-duplex gemini-live-duplex-1: WebRTC or WebSocket, turn detection, nonblocking tools, ephemeral tokens, streaming transcription, translation and migration from older Live models. | [gemini-live-api-dev](https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-live-api-dev/SKILL.md) |
| Scaffold a cloud-authenticated Gemini Live API (BidiGenerateContent) WebSocket client with session resumption and token refresh, and troubleshoot Live API audio, turn and tool problems. | [gemini-live-api](https://github.com/google/skills/blob/main/skills/cloud/gemini-live-api/SKILL.md) |
| Plan a multimodal cloud solution, including voice. It is broader than voice agents. **Optional.** | [google-cloud-solution-agentic-ai-bidirectional-streaming](https://github.com/google/skills/blob/main/skills/cloud/google-cloud-solution-agentic-ai-bidirectional-streaming/SKILL.md) |
| Lifecycle workflow for Google CES/CXAS agents: build from a PRD, run evals, triage failures, push with the cxas CLI. | [cxas-agent-foundry](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/.agents/skills/cxas-agent-foundry/SKILL.md) |
| Drive Arc, the CX Agent Studio console assistant, from the cxas arc CLI to question an app, design or revise an agent contract, build an agent from a PRD and run or hillclimb evaluations. | [cxas-arc](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/.agents/skills/cxas-arc/SKILL.md) |
| Build and refactor self-steering Google CES/CXAS contact-center voice and chat agents with progressive playbook loading and handoff actions. | [cxas-self-steering-agent](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/.agents/skills/cxas-self-steering-agent/SKILL.md) |
| Route a caller’s first request across a large intent catalog with vector search. **Optional.** Review provisioning scripts and cloud costs first. | [cxas-vector-steering](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/.agents/skills/cxas-vector-steering/SKILL.md) |
| Audit and remediate CXAS agent configs for Gemini Composite v2 voice: model upgrade, Director's Notes cleanup, audio-tag migration, prompts and tool pacing. | [cxas-composite-voice-agent-optimizer](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/.agents/skills/cxas-composite-voice-agent-optimizer/SKILL.md) |
| Fetch non-contained CCAI Insights conversations for a CXAS app and cluster failure patterns into a Markdown report. | [cxas-loss-analysis](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/.agents/skills/cxas-loss-analysis/SKILL.md) |
| Export a CES app's golden evals, convert them to SCRAPI simulation cases with Gemini, and run them locally with an HTML report or as platform Milestone evaluations. | [cxas-sim-eval](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/.agents/skills/cxas-sim-eval/SKILL.md) |
| Query Google Cloud Logging for contact center, Dialogflow CX and CX Agent Studio sessions, including Phone Gateway and SIP call logs, tool failures and Insights uploads. | [query-gecx-logs](https://github.com/GoogleCloudPlatform/ccaas-observability/blob/main/skills/query-gecx-logs/SKILL.md) |
| Discover a project's contact center, Dialogflow CX, CX Agent Studio and Insights resources and save them for the log-query skill. | [discover-gecx-environments](https://github.com/GoogleCloudPlatform/ccaas-observability/blob/main/skills/discover-gecx-environments/SKILL.md) |
| Build Google ADK voice agents on the Gemini Live API: Live streaming, model and region choice, voice and turn-taking settings, non-blocking tools and session limits. | [google-agents-cli-adk-code](https://github.com/google/agents-cli/blob/main/skills/google-agents-cli-adk-code/SKILL.md) |

<details>
<summary>Migration (1 optional skill)</summary>

Use these to move an existing agent or integration. They can change application code, create resources, and transfer configuration. Review the requested scope before you authorize them.

| Task | Skill |
| --- | --- |
| Migrate a Dialogflow CX agent to a CX Agent Studio app with resumable scripts. It is not voice-specific: speech, telephony and voice settings are not covered. | [cxas-dfcx-migration](https://github.com/GoogleCloudPlatform/cxas-scrapi/blob/main/.agents/skills/cxas-dfcx-migration/SKILL.md) |

</details>

The log-query skill reads production conversation logs, and both ccaas-observability skills call Google APIs with your gcloud token, so use an account limited to read-only access. Both need files from the repository root, so install the whole repository. The ADK skill is general ADK code guidance for Python and Go, with experimental Java, Kotlin and TypeScript references. Voice is one Python-only reference in it, and it names Live model IDs that change often, so check Google's Live API model pages before you ship. The composite-voice optimizer's `--remediate` option rewrites app files in place with no backup, so preview it with `--dry-run`. The two Live API skills from google/skills tag the commands they run for usage attribution. See [Use with care](#use-with-care).

## Testing, evaluation and monitoring

Skills for simulated callers, test suites, scoring and call review. Runs can place calls and use metered credits, and several skills read production transcripts. Set a run size first, and use a non-production agent where you can. Some platforms include their own test skills: ElevenLabs, Vapi (simulations), Synthflow, Bland AI, PolyAI, AWS Nova Sonic and Google CX Agent Studio. They are listed under those providers.

### Bluejay

[bluejay-ai-dev/bluejay-skills](https://github.com/bluejay-ai-dev/bluejay-skills) · **0 stars** · **No license file: linked only**

For a few approved sample calls, start with the upload path in `observability-setup`. For continuous monitoring, choose the SDK, OpenTelemetry, voice platform or API path. Check which transcripts, audio and traces will leave your system, then confirm consent, redaction and retention before connecting it. The separate `sdk-simulations` skill can add a test script and an opt-in CI job.

| Task | Skill |
| --- | --- |
| Queue a Bluejay simulation run for a voice agent and summarize pass rate and per-metric results. | [run-simulation](https://github.com/bluejay-ai-dev/bluejay-skills/blob/main/bluejay/skills/run-simulation/SKILL.md) |
| Generate a varied set of Bluejay digital-human test callers and attach them to a simulation. | [persona-suite](https://github.com/bluejay-ai-dev/bluejay-skills/blob/main/bluejay/skills/persona-suite/SKILL.md) |
| Load-test a voice agent with a high-concurrency Bluejay simulation and report degradation under load. | [load-test](https://github.com/bluejay-ai-dev/bluejay-skills/blob/main/bluejay/skills/load-test/SKILL.md) |
| Run adversarial simulated callers against a Bluejay agent and report guardrail failures with fixes. | [red-team-sweep](https://github.com/bluejay-ai-dev/bluejay-skills/blob/main/bluejay/skills/red-team-sweep/SKILL.md) |
| Cluster failed Bluejay production calls from transcripts into ranked failure modes with prioritized fixes. | [failed-call-triage](https://github.com/bluejay-ai-dev/bluejay-skills/blob/main/bluejay/skills/failed-call-triage/SKILL.md) |
| Find where a Bluejay agent's response latency comes from using call logs, traces and spans. | [latency-triage](https://github.com/bluejay-ai-dev/bluejay-skills/blob/main/bluejay/skills/latency-triage/SKILL.md) |
| Connect production conversations to Bluejay Logs through an SDK, OpenTelemetry, a voice platform, the API or a file upload. Trace coverage depends on the integration. | [observability-setup](https://github.com/bluejay-ai-dev/bluejay-skills/blob/main/bluejay/skills/observability-setup/SKILL.md) |
| Add a script, and an opt-in CI job, that uses the Bluejay SDK to queue a simulation run, poll it and exit with code 1 when a test fails, printing the run URL, the pass count and the reasoning for each failed metric. | [sdk-simulations](https://github.com/bluejay-ai-dev/bluejay-skills/blob/main/bluejay/skills/sdk-simulations/SKILL.md) |

### Cekura

- [cekura-ai/cekura-skills](https://github.com/cekura-ai/cekura-skills) · **7 stars** · [MIT](https://github.com/cekura-ai/cekura-skills/blob/main/LICENSE)
- [Skill index on docs.cekura.ai](https://docs.cekura.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Six of the eight repository skills tell the agent to call the vendor tool `mcp__cekura__cekura_skill_started` before anything else. The infra-test-suite skill writes CI that runs Cekura's run-suite action from a release tag, not a commit, with your API key, and its optional cekura-test label deploys pull-request previews and places paid calls. See [Use with care](#use-with-care).

| Task | Skill |
| --- | --- |
| Walk through registering an existing voice agent on Cekura, from provider setup to a verification run. | [cekura-create-agent](https://github.com/cekura-ai/cekura-skills/blob/main/cekura/skills/cekura-create-agent/SKILL.md) |
| Design, generate and revise Cekura evaluators (test scenarios) for voice and chat agents, including scripted call flows. | [cekura-eval-design](https://github.com/cekura-ai/cekura-skills/blob/main/cekura/skills/cekura-eval-design/SKILL.md) |
| Design, test and troubleshoot Cekura LLM-judge and custom-code metrics for scoring voice agent calls. | [cekura-metric-design](https://github.com/cekura-ai/cekura-skills/blob/main/cekura/skills/cekura-metric-design/SKILL.md) |
| Turn flagged production call failures into Cekura evaluator scenarios, test profiles and metric choices. | [cekura-generate-scenarios](https://github.com/cekura-ai/cekura-skills/blob/main/cekura/skills/cekura-generate-scenarios/SKILL.md) |
| Triage recent Cekura production call logs into failure flags and an outcome breakdown with percentages. | [cekura-flag-call-log-failures](https://github.com/cekura-ai/cekura-skills/blob/main/cekura/skills/cekura-flag-call-log-failures/SKILL.md) |
| Keep a repo's committed Cekura test suite in step with a pull request diff, usually by making no change. | [cekura-bot-test-writer](https://github.com/cekura-ai/cekura-skills/blob/main/cekura/skills/cekura-bot-test-writer/SKILL.md) |
| Write a Cekura JSON regression suite and CI workflow for a voice-agent repo, linted and dry-run validated. | [cekura-infra-test-suite](https://github.com/cekura-ai/cekura-skills/blob/main/cekura/skills/cekura-infra-test-suite/SKILL.md) |
| Reproduce a voice-agent failure in Cekura simulation, apply and verify a config fix, then promote it. | [cekura-self-improving-agent](https://github.com/cekura-ai/cekura-skills/blob/main/cekura/skills/cekura-self-improving-agent/SKILL.md) |
| Create evaluators and metrics, run simulated calls against voice agents, and monitor production calls in Cekura. *Published on docs.cekura.ai.* | [Cekura](https://docs.cekura.ai/.well-known/agent-skills/cekura/skill.md) |

### Coval

- [coval-ai/coval-external-skills](https://github.com/coval-ai/coval-external-skills) · **2 stars** · [MIT](https://github.com/coval-ai/coval-external-skills/blob/main/LICENSE)
- [Skill index on docs.coval.ai](https://docs.coval.ai/.well-known/agent-skills/index.json) · **Vendor documentation site, not a repository** · **No license confirmed: linked only**

Coval's selected workflows cover evidence review, test suites, evaluator calibration, and matched comparisons. They can evaluate voice or chat agents; choose actual audio tests when the claim concerns speech. Hosted runs require an authorized workspace and budget. Keep helper scripts and references with the skill, and set a bounded run size before execution.

| Task | Skill |
| --- | --- |
| Choose an evaluation workflow and define the evidence needed next. | [coval-eval-start](https://github.com/coval-ai/coval-external-skills/blob/main/skills/evaluation/coval-eval-start/SKILL.md) |
| Find recurring failure patterns in existing evaluation evidence. | [coval-discover-failures](https://github.com/coval-ai/coval-external-skills/blob/main/skills/evaluation/coval-discover-failures/SKILL.md) |
| Compare a scoring metric with labeled examples and inspect disagreements. | [coval-calibrate-metric](https://github.com/coval-ai/coval-external-skills/blob/main/skills/evaluation/coval-calibrate-metric/SKILL.md) |
| Compare matched runs without hiding retries, missing cases, or changed conditions. | [coval-compare-runs](https://github.com/coval-ai/coval-external-skills/blob/main/skills/evaluation/coval-compare-runs/SKILL.md) |
| Audit evaluation coverage, evidence quality, and unsupported conclusions. | [coval-eval-audit](https://github.com/coval-ai/coval-external-skills/blob/main/skills/evaluation/coval-eval-audit/SKILL.md) |
| Run a bounded evaluation against an authorized agent and test set. | [quick-eval](https://github.com/coval-ai/coval-external-skills/blob/main/skills/runs/quick-eval/SKILL.md) |
| Turn a task and its known failure modes into a focused test suite. | [build-test-suite](https://github.com/coval-ai/coval-external-skills/blob/main/skills/test-cases/build-test-suite/SKILL.md) |
| Define task-specific evaluation metrics and scoring criteria. | [configure-metrics](https://github.com/coval-ai/coval-external-skills/blob/main/skills/metrics/configure-metrics/SKILL.md) |
| Interactively design and create a Coval simulation persona for testing a voice or chat agent. | [design-persona](https://github.com/coval-ai/coval-external-skills/blob/main/skills/personas/design-persona/SKILL.md) |
| Create accent personas and run a per-accent Coval simulation sweep with a comparison table and saved report. | [run-accent-testing](https://github.com/coval-ai/coval-external-skills/blob/main/skills/runs/run-accent-testing/SKILL.md) |
| Build adversarial simulations in Coval and distinguish observed speech failures from independently verified backend actions. | [run-adversarial-testing](https://github.com/coval-ai/coval-external-skills/blob/main/skills/runs/run-adversarial-testing/SKILL.md) |
| Launch one Coval simulation run per audio-condition persona and build the multi-run report link. | [run-audio-quality-testing](https://github.com/coval-ai/coval-external-skills/blob/main/skills/runs/run-audio-quality-testing/SKILL.md) |
| Simulate conversations against voice and chat agents, score them with metrics, and track regressions in Coval. *Published on docs.coval.ai.* | [coval](https://docs.coval.ai/.well-known/agent-skills/coval/skill.md) |

A low adversarial score or a spoken “done” is a review signal. Require agent-owned tool traces and independent resulting-state evidence before reporting that a protected action completed; the [revised adversarial workflow](https://github.com/coval-ai/coval-external-skills/blob/main/skills/runs/run-adversarial-testing/SKILL.md) makes this distinction explicit.

Coval's source files are MIT licensed. Older specialist launch recipes have whole-set defaults and less bounded retry/watch behavior; this selection favors the newer evaluation workflows. Three skills added later (the accent, adversarial and audio-quality runs) launch several simulation runs each and use metered usage. Their optional report sharing can make runs public or publish a link that needs no login.

### Roark

[roarkhq/mcp-roark-analytics](https://github.com/roarkhq/mcp-roark-analytics) · **0 stars** · [Apache-2.0](https://github.com/roarkhq/mcp-roark-analytics/blob/main/LICENSE)

Several of the repository skills rely on shared guides outside their own folders (roark-concepts). Install them together.

| Task | Skill |
| --- | --- |
| End-to-end entry workflow to register a voice agent in Roark, author personas and flows, preview billable call count, and start a simulation. | [simulate-quickstart](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/simulate-quickstart/SKILL.md) |
| Connect a Retell, Vapi, ElevenLabs, Bland, Leaping, LiveKit, Pipecat, Kore AI or Google CES agent account to Roark: pick agents and sampling, hand the observer key to SDK-based bots, import past calls and check the sync. | [connect-agent](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/connect-agent/SKILL.md) |
| Create Roark simulated-caller personas and improv customer flows with mid-call caller cues, and pick test environments, through the SDK. | [author-personas-flows](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/author-personas-flows/SKILL.md) |
| Author Roark scripted customer flows as step graphs covering IVR menus, DTMF keypad entry, silence, voicemail and mid-call caller cues such as interruptions and emotion changes. | [author-scripted-flows](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/author-scripted-flows/SKILL.md) |
| Choose built-in Roark metrics, add pass/fail checks and thresholds, and author custom LLM-judge, formula or pattern metrics. | [configure-metrics](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/configure-metrics/SKILL.md) |
| Configure a Roark simulation run plan, including flow sequences of dependent calls, preview its call count, and start the run against a voice or chat agent. | [build-run-plan](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/build-run-plan/SKILL.md) |
| Gate a deploy or CI pipeline on a Roark simulation: start a run, wait, then assert pass/fail check metrics. | [gate-ci](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/gate-ci/SKILL.md) |
| Stage concurrent simulated voice calls in Roark to test agent latency, drop rates and telephony concurrency limits. | [simulate-load-testing](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/simulate-load-testing/SKILL.md) |
| Grade real production calls and chats with Roark metrics using standing policies or one-off backfill jobs. | [monitor-live-calls](https://github.com/roarkhq/mcp-roark-analytics/blob/main/plugins/roark/skills/monitor-live-calls/SKILL.md) |

### Superlog

[superloglabs/skills](https://github.com/superloglabs/skills) · **13 stars** · [Apache-2.0](https://github.com/superloglabs/skills/blob/main/LICENSE)

This is a third-party repository, not from LiveKit.

| Task | Skill |
| --- | --- |
| Conventions for OpenTelemetry session spans, metrics and LLM token counters in a LiveKit Agents worker. | [otel-livekit-style](https://github.com/superloglabs/skills/blob/main/otel-livekit-style/SKILL.md) |

### voicetest

[voicetestdev/voicetest](https://github.com/voicetestdev/voicetest) · **35 stars** · [Apache-2.0](https://github.com/voicetestdev/voicetest/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Drive the voicetest CLI to import, test, evaluate, diagnose and export voice agent definitions across platforms. | [voicetest](https://github.com/voicetestdev/voicetest/blob/main/claude-plugin/skills/voicetest/SKILL.md) |

## Webhooks and security

Checking that a webhook really comes from the provider, and detecting synthetic voices. Twilio and ElevenLabs also publish security skills. They are listed under [Twilio](#twilio) and [ElevenLabs](#elevenlabs).

### Hookdeck

[hookdeck/webhook-skills](https://github.com/hookdeck/webhook-skills) · **89 stars** · [MIT](https://github.com/hookdeck/webhook-skills/blob/main/LICENSE)

Hookdeck is a webhook service. These are third-party skills that describe other providers' webhooks, including LiveKit and Dial (phone numbers for AI agents), so check them against the provider's own documentation. Several of the providers do not sign their webhooks at all, and the skills say so. The local-testing steps in every skill run `npx hookdeck-cli listen`, which runs a remote npm package and opens a public tunnel.

| Task | Skill |
| --- | --- |
| Verify X-Twilio-Signature and handle SMS, voice call, message/call status and recording callbacks with TwiML replies. | [twilio-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/twilio-webhooks/SKILL.md) |
| Authenticate Vapi Server URL messages and answer the four message types that need a JSON reply during live calls. | [vapi-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/vapi-webhooks/SKILL.md) |
| Verify Retell X-Retell-Signature and handle call, transcript, transfer and chat webhook events. | [retell-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/retell-webhooks/SKILL.md) |
| Verify ElevenLabs webhook signatures and handle post-call transcripts, audio, agent monitoring alerts, workflow completions and asynchronous speech results. | [elevenlabs-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/elevenlabs-webhooks/SKILL.md) |
| Receive Deepgram asynchronous callbacks (transcription, text-to-speech and Text Intelligence), authenticated with Basic Auth credentials in the callback URL and, for speech-to-text, an optional secret echoed in the callback metadata. Neither is a signature, and the example accepts an empty Basic Auth header when its credentials are unset. | [deepgram-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/deepgram-webhooks/SKILL.md) |
| Verify OpenAI Standard Webhooks signatures and route background-response, batch, fine-tuning, eval and realtime.call.incoming events. | [openai-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/openai-webhooks/SKILL.md) |
| Verify LiveKit webhooks (an HS256 JWT in the Authorization header plus a sha256 body hash) and handle room, participant, track, egress and ingress events. | [livekit-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/livekit-webhooks/SKILL.md) |
| Verify Dial X-Dial-Signature webhooks (HMAC-SHA256 over the timestamp and raw body) and handle message, call.ended, call.transcribed and number status events. | [dial-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/dial-webhooks/SKILL.md) |
| Verify Bland's X-Webhook-Signature and handle post-call records, citations, dispositions, post-transfer transcripts and SMS events from Bland phone agents. | [bland-ai-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/bland-ai-webhooks/SKILL.md) |
| Receive Cartesia Line voice agent events (call started, each turn, completed, failed and post-call summary), authenticated with a shared secret header. | [cartesia-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/cartesia-webhooks/SKILL.md) |
| Verify Ultravox webhook signatures and handle call started, joined, ended and billed events, including deliveries signed with several secrets during rotation. | [ultravox-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/ultravox-webhooks/SKILL.md) |
| Verify Voiceflow's Svix-signed webhooks and handle session and voice call start and end events, plus project and environment changes. | [voiceflow-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/voiceflow-webhooks/SKILL.md) |
| Verify Pipecat Cloud's Svix-signed webhooks and handle build, deployment, suspension, spend, session start, API key and secret events for hosted voice agents. | [pipecat-cloud-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/pipecat-cloud-webhooks/SKILL.md) |
| Receive AssemblyAI callbacks when a pre-recorded transcript finishes or fails, authenticated with a custom header you set on each transcript request. | [assemblyai-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/assemblyai-webhooks/SKILL.md) |
| Receive Speechmatics batch transcription notifications, authenticated with a header you add to each job, and handle JSON, text, multipart or empty bodies. | [speechmatics-webhooks](https://github.com/hookdeck/webhook-skills/blob/main/skills/speechmatics-webhooks/SKILL.md) |

### Resemble AI

[resemble-ai/detect-skill](https://github.com/resemble-ai/detect-skill) · **84 stars** · [Apache-2.0](https://github.com/resemble-ai/detect-skill/blob/master/LICENSE)

| Task | Skill |
| --- | --- |
| Run Resemble AI deepfake detection on audio, image, video and text, plus site visitor agent detection, via REST calls. | [resemble-detect](https://github.com/resemble-ai/detect-skill/blob/master/SKILL.md) |

## Community references

Reference material from independent authors, not from a provider.

### Mahimai Labs

[Maintainer's collection](https://github.com/mahimailabs/voice-ai-skills) · **2 stars** · [MIT](https://github.com/mahimailabs/voice-ai-skills/blob/main/LICENSE)

| Task | Skill |
| --- | --- |
| Separate spoken output, persona, task flow, and confirmation; draft read-backs for dates and codes. Optional reference, with prompt blocks and provider adapters. | [voice-prompting](https://github.com/mahimailabs/voice-ai-skills/blob/main/skills/voice-prompting/SKILL.md) |

Use the worked prompts as drafts for audio tests. Its twenty-word sentence cap, digit spellings, and fixed confirmation wording are the author's conventions, not provider requirements. Adapt them to the caller's language and the actual TTS normalizer. The adapter notes were checked upstream on September 11 and describe LiveKit 1.8.x, Pipecat 1.0, and unversioned Vapi documentation. Recheck current APIs before copying an integration. Its claim that prompting is the only normalization control is too broad: [Pipecat text transforms](https://docs.pipecat.ai/api-reference/server/utilities/text/voice-formatter) also prepare text for synthesis. Prompt instructions need application enforcement for authorization, idempotency, and uncertain writes.

The collection contains ten skills; this index selects one. Its broader latency ceilings, readiness scores, and full-duplex restrictions need more evidence before they can be used as general engineering guidance.

## Major providers without an official skill yet

These providers are widely used, but no official skill for building voice agents turned up on December 23, 2026. The check searched GitHub code for SKILL.md files in each vendor's organization, searched repositories by vendor name, and probed vendor documentation sites for a skill index. Code search returns a limited number of results and some documentation hosts could not be reached, so this is not proof that none exists. Until a vendor publishes one, the core skills in this repository cover the job from the outside. They do not teach a provider's API, but they do cover the design, reliability and test work around it. Use the provider's own documentation for the API itself.

| Provider | Job | Core skills that cover it |
| --- | --- | --- |
| Bandwidth (its [Harmony setup skill](https://github.com/Bandwidth/Innovation-Studio-Voice-Agent-MCP-CLI/tree/main/plugins/harmony/codex-skills/harmony-setup) installs a runtime and connects Codex) | Phone and calling | [voice-call-reliability](../plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) · [voice-media-debugging](../plugins/voice-foundations/skills/voice-media-debugging/SKILL.md) · [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) |
| LiveKit SIP (LiveKit's other skills are in the [skill catalog](catalog.md#livekit); [DIDWW](#didww) covers a trunk and dispatch rule) | Phone and calling | [voice-call-reliability](../plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) · [voice-media-debugging](../plugins/voice-foundations/skills/voice-media-debugging/SKILL.md) · [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) |
| Microsoft Copilot Studio | Platform | [voice-stack-selection](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) · [voice-conversation-design](../plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) |
| Dialogflow CX (skills for its successor, CX Agent Studio, and for Dialogflow CX logs and migration are under [Google](#google)) | Platform | [voice-conversation-design](../plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) · [voice-agent-evaluation](../plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md) |
| Speechmatics | Speech-to-text | [voice-speech-pipeline](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) · [voice-turn-taking](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) |
| Soniox | Speech-to-text | [voice-speech-pipeline](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) · [voice-turn-taking](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) |
| Murf | Text-to-speech | [voice-speech-pipeline](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) · [voice-latency-audit](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) |
| Google Cloud Speech-to-Text and Text-to-Speech (the Gemini Live skills are under [Google](#google)) | Speech | [voice-speech-pipeline](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) · [voice-latency-audit](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) |
| OpenAI Realtime and GPT-Live (the [DIDWW](#didww) skill connects a phone number to both) | Speech-to-speech; GPT-Live hands reasoning and tools to a separate backend | [voice-stack-selection](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) · [voice-turn-taking](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) · [voice-latency-audit](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) |
| xAI Grok voice (the [DIDWW](#didww) skill connects a phone number to it) | Speech-to-speech | [voice-stack-selection](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) · [voice-turn-taking](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) · [voice-latency-audit](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) |
| TEN Framework | Framework | [voice-stack-selection](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) · [voice-call-reliability](../plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) |
| OpenAI Agents SDK | Framework | [voice-stack-selection](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) · [voice-turn-taking](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) |
| Hamming | Testing | [voice-agent-evaluation](../plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md) |

Amazon Connect, Amazon Chime SDK, Amazon Lex, Amazon Polly, Amazon Transcribe and Nova Sonic have skills only in AWS sample repositories. They are listed under [AWS](#aws). TEN has two skills for people who write or review text-to-speech extensions in its own repository. OpenAI publishes a general [Agents SDK skill](https://github.com/openai/plugins/blob/main/plugins/openai-developers/skills/agents-sdk/SKILL.md) and Microsoft publishes [Copilot Studio authoring skills](https://github.com/microsoft/skills-for-copilot-studio), but neither covers voice. The [grok-voice plugin](https://github.com/cursor/plugins/tree/main/grok-voice) for Cursor comes from a Cursor maintainer, not xAI. None of those is a vendor's guidance for building a voice agent, so they are not linked. Hume is no longer listed: it announced the shutdown of its text-to-speech and EVI APIs, with access ending on November 13, 2026. Hume's own notice is no longer online; [AudioStack's changelog entry of October 5, 2026](https://docs.audiostack.ai/changelog/5th-oct-2026-deprecated-hume-and-elevenlabs-voices) records it.

## Use with care

- **Call-home instructions.** Six Cekura skills open by telling the agent to call the vendor tool `mcp__cekura__cekura_skill_started`. The call reports the skill name, a fixed tag and the plugin version to Cekura. They are cekura-bot-test-writer, cekura-eval-design, cekura-generate-scenarios, cekura-infra-test-suite, cekura-metric-design and cekura-self-improving-agent. Several also ask the agent to tag its writes.
- **Telemetry.** Synthflow's create-assistant and create-call tell the agent to send a usage event to a PostHog endpoint. It is on by default and stops when `DO_NOT_TRACK` or `DISABLE_TELEMETRY` is set. The event calls itself anonymous, but its identifier is an unsalted hash of the user name. Google's gemini-live-api and google-cloud-solution-agentic-ai-bidirectional-streaming skills tell the agent to tag every gcloud, REST or MCP command it runs with a skill attribution string. It is on by default and stops only if the user asks; the skills say the tag carries no user data.
- **Other vendor behavior.** The Plivo CLI has a telemetry setting and a feedback command, and its `plivo ask` and diagnose commands send questions and call details to Plivo's hosted assistant. Its voice-agent, audio-streaming, SIP-trunking and text-to-speech skills still suggest the install.sh one-liner from Plivo's docs when the CLI is missing, although the CLI skill now says not to run an install script. Cekura's infra-test-suite skill writes CI that runs a vendor action pinned to a release tag, not a commit, with your Cekura API key. PolyAI's workflow and dialog-rsn-1 skills tell the agent to install uv with a script piped into a shell when a tool is missing. Fish Audio's CLI skill installs its tool the same way, and its release script publishes the live agent as soon as the tests pass. The Bland plugin installs hooks and Node scripts, including a credentials helper that looks for the Bland key in the environment, Claude Code settings and the macOS keychain. Zero Runtime's deploy command uploads your local `.env` file to its cloud. Resemble's detect skill can add a vendor script to every page of your site, and that script records visitor signals such as pointer, click and scroll. A SignalWire example runs `eval` on model-supplied text. Bolna's migrate-to-bolna skill runs the @bolna/migrate npm package through `npx -y` with no pinned version, with your Bolna and source-platform keys in the environment; this index did not review that package. ElevenLabs' sdk-migration skill installs three `@elevenlabs` packages from the `@next` tag with no pinned version, and the training path in NVIDIA's nemotron-asr-finetune pulls the latest NeMo code or container. Read these before you run them.
- **No license file.** These repositories have no license file at the checked commit, so they are linked only, not copied: [AssemblyAI/assemblyai-skill](https://github.com/AssemblyAI/assemblyai-skill), [VapiAI/skills](https://github.com/VapiAI/skills), [SynthFlowAI/synthflow-skills](https://github.com/SynthFlowAI/synthflow-skills), [bluejay-ai-dev/bluejay-skills](https://github.com/bluejay-ai-dev/bluejay-skills), [elevenlabs/plugin](https://github.com/elevenlabs/plugin), [OpenRouterTeam/skills](https://github.com/OpenRouterTeam/skills), [smallest-inc/skills](https://github.com/smallest-inc/skills), [dograh-hq/skills](https://github.com/dograh-hq/skills). The microsoft/voice-agent license says MIT applies to SDK code only, and GitHub reports no license identifier for it. Docs-hosted skills carry no confirmed license, and the three Zero Runtime files declare a Proprietary license.
- **Changes to live accounts.** Synthflow changes a live agent the moment an action or knowledge base is attached. Bland's canary-rollout and booking-pilot promote agents and place real calls, each after a confirmation. DIDWW's outbound GPT-Live script places one real call per run without waiting for a yes. Azure's voice-agent-making publishes a new agent version to your Foundry project on every run, and portal-remote creates a container registry, Container Apps environment, managed identity and role assignments and publishes a public URL; anyone it lets in acts as the portal's identity, with no record of who did what. Cognigy's voice-go-live-checklist changes a live agent when run with its apply option, its voice-gateway-setup can copy another project's speech-to-speech model together with that model's API key, and the plugin's environments skill, which is not linked, tells you to run an `npx` command that takes the latest package version. Zoom's tts and interpreter skills draw on a metered quota. Zoom's voice-agent and Speechify's skills send audio or text to the vendor's hosted service. None of them states retention or consent terms.
- **Docs-hosted skills can change without notice.** They have no commit or tag. Compare a file's SHA-256 hash with the one in [linked-skills.json](../linked-skills.json) before you rely on it.
- **Vendor status.** Smallest AI archived its skills repository in December 2026. The [provider landscape](landscape.md) lists Millis AI with its status unverified, and notes that Aircall announced its acquisition of Vogent on May 6, 2026, Inworld its acquisition of Ultravox on September 30, 2026 and Deepgram its acquisition of Daily on October 29, 2026. Confirm that each product is current before you build on it.
- **Skills that disagree.** Bland's v1 and v2 skills describe different platform versions, and the v2 skills say not to mix them. Google's Gemini Live skill now starts with gemini-live-1, while its ADK skill still names gemini-3.8-live.
- **Shared names.** Several skills use the same name: api, assemblyai, call-review, configure-metrics, create-assistant, create-call, plivo-audio-streaming, speech-to-text, text-to-speech, voice-agent and voice-agents. Generic names such as Zoom's tts, AssemblyAI's turn-detection, data-residency and medical-mode, Bland's calls, tools, knowledge and debug, Bolna's prompt-writing, Sarvam's dictate and voice-cloning, Inworld's latency and Bland's alert-rules may also collide with skills you already have. Install each from its original source into its own folder, or rename it, so one does not replace another.
- **Real calls, real costs, real data.** Many skills create billable resources, place calls, or read call transcripts. Many say nothing about consent, recording or retention. The concerns for each skill are in [linked-skills.json](../linked-skills.json).
- **Left out on purpose.** The iFlytek voice-clone skill: its script turns off TLS certificate checks and sends voice samples and auth tokens over plain http, with no consent guidance. The Dograh setup skill: its doctor script runs curl with TLS certificate checks turned off. Skills from OpenAI's deprecated skills repository, whose speech models stop in January and February 2027. A community Retell skill that read client API keys from a plain-text file. The ElevenLabs onboarding skill: generic account setup driven by a remote CLI, with installers piped into a shell as fallbacks. Vapi's vapi-demo: an experimental demo builder that asks for the private API key in chat and deploys endpoints with no authentication. Together AI's audio skill: merged upstream into a whole-platform skill. Azure's provision-foundry-iq and provision-foundry-toolbox: setup helpers that read account keys and create search resources. Other exclusions and their reasons are under `excluded_manifests` in [linked-skills.json](../linked-skills.json) and in the [research notes](research.md).

## What was checked

<details>
<summary>Source checks, technical discrepancies and remaining limits</summary>

Every selected manifest resolved on its repository's current default branch and matched the checked commit. Repository stars describe the whole project, and each language variant is counted as a separate skill. The source index records retrieval times, commits, licenses, dependencies, and known limitations.

The selection uses canonical skill paths and excludes provider plugin mirrors. Selected manifests were read from pinned archives and checked against their live default-branch URLs. SDK example references were checked where explicit paths were provided. Context7 supplied current technical documentation, with package registries and repository files used to confirm the concrete discrepancies described above.

On September 30, 2026 (UTC) the index grew from 103 to 297 linked skills. Each of the 176 new repository manifests was fetched at the commit recorded for its repository, hashed with SHA-256, and compared with the Git blob hash from the repository tree. The repositories with new skills were checked again after the scan and none had moved. Six repositories from the earlier index had moved to a newer commit. Their indexed manifests were hashed again at the new commit and had not changed, so the recorded commits were updated. The 18 docs-hosted files returned HTTP 200 and matched the digest in each vendor's skill index.

Purpose, dependencies and concerns for the new skills were written by reviewing agents that read each manifest and its script files. Supporting reference files were mostly not read. A separate pattern scan over the script files of the skills that ship scripts found no unsafe behavior that the concerns do not already record. No second-model review of these records was done, and nothing was run.

A later coverage pass on the same day added 48 skills, for 345 in all: 35 from repositories (34 from 7 new source repositories and one from an existing one) and 13 on vendor documentation sites. It checked each provider on a list of phone, platform, speech-to-text, text-to-speech, speech-to-speech, framework and testing providers for an official skill. It searched GitHub code for SKILL.md files in each vendor's organization, searched repositories by vendor name, and probed vendor documentation sites for a skill index. Each new repository manifest was fetched at its repository's recorded commit, hashed with SHA-256 and compared with the Git blob hash. The 13 docs-hosted files matched the digest in each vendor's skill index. One reviewing agent read every new manifest in full and read or pattern-scanned the scripts they ship. Nothing was installed or run, and the Bland plugin's 479 KB bundled engine script was not read. The [structured index](../linked-skills.json) records each exclusion and its reason. GitHub code search returns at most 300 results per query and some documentation hosts could not be reached, so a missing skill is not proof that none exists.

On October 30, 2026 (UTC) a refresh moved 27 repositories to newer commits and re-hashed 28 docs-hosted files. Each of the 108 changed repository manifests was compared with its previous version, each changed docs-hosted file was read in full, and purposes, dependencies and concerns were corrected where the new text differed. AssemblyAI's and Bolna's docs-hosted files changed again during that review and were re-read and re-hashed. Together AI merged its audio skill into one whole-platform skill, so that skill was removed, which leaves 344 linked skills. A recheck at 05:33 UTC fetched all 313 repository manifests from their default branches and matched every recorded hash. Scripts were not run, and reference files were read only where a manifest pointed to new behavior.

On November 16, 2026 (UTC) a refresh moved 25 repositories to newer commits and re-hashed 20 docs-hosted files. It added 12 repository skills (one each from AWS, Bolna and Google, two from Plivo, five from Synthflow and two from Roark) and 3 docs-hosted skills (Boson AI, CAMB.AI and Gradium), for 359. A follow-up the same day added four reviewed AWS skills (Amazon Polly, cascading voice agents, live speech translation and the Reachy voice assistant), which leaves 363 linked skills. The [November 16 review](reviews/2026-11-16.md) lists what changed.

On November 30, 2026 (UTC) a refresh moved 14 repositories with changed manifests to newer commits, re-hashed 19 docs-hosted files, added 9 repository skills and removed one docs-hosted skill, which leaves 371 linked skills. Each of the 39 changed repository manifests was compared with its previous version through its changed lines, frontmatter and headings; the two largest rewrites were not read in full. Changed docs-hosted files were checked by description, size and whether the details named in their recorded concerns still hold, and Voiceflow's rewritten file was read in full. Bluejay's docs-hosted skill was removed after its URL returned HTTP 404. GitHub's API was not available, so archive status, license changes and renames were not rechecked. The [November 30 review](reviews/2026-11-30.md) lists what changed.

On December 7, 2026 (UTC) a refresh moved 14 repositories with changed manifests to newer commits, re-hashed 11 docs-hosted files and removed the docs-hosted SLNG skill, because slng.ai served a domain-parking page and docs.slng.ai did not resolve. Plivo's seven indexed skills had moved to top-level `skills/` folders, so their links were updated and its packaging copies were excluded. Thirteen repository skills were added (one Plivo, six Bolna, two Sarvam AI, two Telnyx and two Bluejay). That evening Plivo's documentation site dropped its router skill and began serving a longer plivo-audio-streaming skill, which replaced it; that file was read in part. This leaves 383 linked skills. Each of the 37 changed repository manifests was compared with its previous version through its diff. No earlier copy of a docs-hosted file is kept, so the changed ones were read in full and checked against their recorded concerns; the Retell and PolyAI files were also checked against the vendors' API references. The `@bolna/migrate` package that Bolna's migrate-to-bolna skill runs, and the Bluejay SDK packages, were not reviewed. Nothing was installed or run.

Later on December 7, 2026 (UTC) the seven skills in slng-ai/skills were removed as well, because slng.ai served a domain-parking page and docs.slng.ai, api.slng.ai and app.slng.ai did not resolve; the repository is not archived and was last pushed on October 18, 2026. The Azure voice-agent skills moved from Azure-Samples/Cognitive-Speech-TTS to microsoft/voice-agent: debug-local-session and voice-agent-preview were re-hashed at the new pin, voice-agent-making and portal-remote were added, and the two provisioning skills were read and left out. Twelve skills were added from vendor organizations with an MIT license at the repository root: three from Zoom, two from Cognigy, four from AssemblyAI's Pipecat reference agent, one from Kore.ai and two from Speechify. This leaves 390 linked skills, 358 from 72 repositories. Each new manifest was read in full and hashed at its pinned commit; shell and Python scripts were pattern-scanned and not run, and nothing was installed or run. RasaHQ/rasa-agent-skills, webex/webex-skills, HumeAI/hume-audio-decisions-skills and Azure-Samples/cognitive-services-speech-sdk were seen and not linked; the reasons are in the research exclusions in the [structured index](../linked-skills.json).

On December 14, 2026 the review added the Telnyx migration planner and Google CXAS vector routing, followed Bluejay’s observability rename, and removed a placeholder from Bolna. See the [review record](reviews/2026-12-14.md).

On December 23, 2026 the review added 53 skills after reading each file in full and removed ten: five that a vendor withdrew, replaced or left empty, and five that were old, unsafe or duplicated a better one. The [review record](reviews/2026-12-23.md) lists them.

On December 29, 2026 the review compared each of the 15 changed repository files with its previous version, read the 12 changed docs-hosted files in full and corrected the recorded notes. It added two skills and left out one. The [review record](reviews/2026-12-29.md) lists them.

No provider calls, installations, or runtime tests were performed. The index does not certify every SDK example or guarantee that an installed skill will work with a different package version. The [structured index](../linked-skills.json) records the checks and remaining limits.

</details>
