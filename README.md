# Voice Agent Skills

![Voice Agent Skills: skills, guides and diagrams for building AI voice agents people enjoy talking to. A sound wave runs from green listening bars through violet thinking dots to orange speaking bars.](assets/diagrams/hero.svg)

<p align="center">
  <a href="docs/usage.md"><img alt="Works with Claude Code, Codex, Hermes and Cursor" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Codex%20%7C%20Hermes%20%7C%20Cursor-6e56cf"></a>
  <a href="https://robstrayer.github.io/voice-agent-skills/"><img alt="Website: read the guides" src="https://img.shields.io/badge/website-read%20the%20guides-0b7a53"></a>
  <a href="CONTRIBUTING.md"><img alt="Pull requests welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg"></a>
  <br>
  <a href="https://github.com/RobStrayer/voice-agent-skills/actions/workflows/verify.yml"><img alt="verify" src="https://github.com/RobStrayer/voice-agent-skills/actions/workflows/verify.yml/badge.svg"></a>
  <a href="https://github.com/RobStrayer/voice-agent-skills/releases/latest"><img alt="Version v1.5.1" src="assets/badges/version.svg?v=1.5.1"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://github.com/RobStrayer/voice-agent-skills/commits/main"><img alt="Last commit" src="https://badgen.net/github/last-commit/RobStrayer/voice-agent-skills"></a>
  <a href="docs/usage.md"><img alt="Clones" src="https://raw.githubusercontent.com/RobStrayer/voice-agent-skills/badges/clones.svg"></a>
  <img alt="Visitors" src="https://visitor-badge.laobi.icu/badge?page_id=RobStrayer.voice-agent-skills">
</p>

Build a voice agent that handles interruptions, books appointments and transfers
calls. Follow the free guides, or install skills in Claude Code, Codex and other
coding agents to work on your own project.

**13 original skills · 41 bundled provider skills · 391 linked skills · 43 runtime resources**

## Start here

- **Try it in 15 minutes.** Follow the [quickstart](docs/quickstart.md): install, run the offline booking starter, then build.
- **Build your first agent.** [Pick a project](docs/what-to-build.md#good-first-projects) and [get it talking](docs/getting-started.md).
- **Choose a stack.** [Follow the decision chart](#where-should-you-start) or [compare 212 products](docs/landscape.md).
- **Use a coding agent.** [Install the skills](#install-the-skills) and [pick one for the job](#find-a-skill-for-the-job).
- **Find a provider.** Browse the [bundled collections](#provider-skills) or the [provider index](#skills-by-provider).
- **Fix a call.** [Look up a symptom](#troubleshoot-by-symptom) or [trace one call end to end](docs/walkthrough.md).
- **Prepare for production.** [Test like a caller](docs/getting-started.md#test-it-like-a-caller) and [check launch readiness](docs/handbook.md#04-operate-and-verify).

## How a voice agent works

A caller says “Tuesday at ten.” The agent has to hear the time, match it to
the slot it offered, save the booking and say the time back. Each step can
succeed while the next one fails.

![The agent listens for the end of “Tuesday at ten,” checks that the calendar saved the appointment, then streams the spoken confirmation. If the caller interrupts, playback stops and the agent listens again.](assets/diagrams/voice-agent-anatomy.svg)

This example uses speech-to-text, a language model with tools and text-to-speech.
[Compare three speech architectures](docs/walkthrough.md#three-speech-paths-worth-comparing)
or [see what happened to the confirmation](#common-problems).

## Where should you start?

![Choose a managed platform for a visual builder. Otherwise, choose an open-source framework if you need control of each stage. For custom code without that requirement, start with a phone provider for calls or a speech-to-speech API for a browser or app.](assets/diagrams/where-to-start.svg)

Compare [managed platforms](docs/landscape.md#a-managed-voice-agent-platforms),
[frameworks](docs/landscape.md#c-orchestration-frameworks),
[phone providers](docs/landscape.md#f-telephony-and-transport) and
[speech-to-speech APIs](docs/landscape.md#b-speech-to-speech-and-realtime-models).
You can combine these paths. For example, a framework can run a speech model
while your server handles call routing.

[Try a quickstart](docs/getting-started.md#your-first-hour) · [Connect a phone number](docs/getting-started.md#put-it-on-a-phone-number)

## Install the skills

A skill is a folder with a `SKILL.md` file and supporting material for one job.
The Claude Code and Codex CLI commands below add **this GitHub repository** as
a custom plugin source. They work independently of public directory listings.

**Claude Code** · Run inside a session to install all 13 original skills.

```text
/plugin marketplace add RobStrayer/voice-agent-skills
/plugin install voice-foundations@voice-agent-skills
```

**Codex CLI** · Install the same 13 skills in a terminal, then start a new session.

```bash
codex plugin marketplace add RobStrayer/voice-agent-skills
codex plugin add voice-foundations@voice-agent-skills
```

**One skill at a time** · For agents that support the open skills format.

```bash
npx skills add RobStrayer/voice-agent-skills --skill voice-turn-taking
```

Try this with the turn-taking skill installed.

> Callers get cut off when they pause halfway through a phone number.
> Use voice-turn-taking to find what ends the caller’s turn. Show me a test
> that reproduces the cutoff before changing any thresholds.

More prompts to try once the foundations plugin is installed:

> Use voice-latency-audit on this trace. Where did the 2.4 seconds before the
> agent's first word go, and which stage should I fix first?

> Use voice-cost-estimation to price 5,000 three-minute calls a month on
> Deepgram, gpt-6-luna and ElevenLabs, with Twilio phone numbers.

> Use voice-phone-compliance to check this outbound campaign before the first
> dial. Which states and hours are blocked, and what must the agent say first?

Some skills work better with a documentation tool: `voice-stack-selection` asks for
[Context7](https://github.com/upstash/context7) (an MCP server with current library
docs) and falls back to the vendors' own pages when it is missing.

**Provider plugins** · In Claude Code, add a provider bundle the same way, for
example `/plugin install voice-livekit@voice-agent-skills`. The bundles are
`voice-livekit`, `voice-pipecat`, `voice-elevenlabs`, `voice-twilio`,
`voice-cartesia` and `voice-openai-speech`. Install only what you use: every
installed skill's description is loaded into each session.

The [install guide](docs/usage.md) covers provider plugins and updates. You can
also [copy a complete skill folder](docs/usage.md#copy-a-folder-by-hand) into
Hermes Agent, Cursor, GitHub Copilot and other hosts.

## Find a skill for the job

The 13 original skills work across providers. Each one gives a coding agent
a task and checks to run. The [skill catalog](docs/catalog.md) lists everything
included in the repository.

| Task | Skill |
| --- | --- |
| Choose a platform, framework or speech model | [voice-stack-selection](plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) |
| Write spoken prompts, confirmations and handoffs | [voice-conversation-design](plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) |
| Estimate cost per minute and test how it changes with call volume | [voice-cost-estimation](plugins/voice-foundations/skills/voice-cost-estimation/SKILL.md) |
| Fix cutoffs, long pauses and missed interruptions | [voice-turn-taking](plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) |
| Reduce echo and background noise without losing quiet words | [voice-audio-frontends](plugins/voice-foundations/skills/voice-audio-frontends/SKILL.md) |
| Trace recognition errors, pronunciation and streaming playback | [voice-speech-pipeline](plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) |
| Confirm names, phone numbers, emails and addresses | [voice-data-capture](plugins/voice-foundations/skills/voice-data-capture/SKILL.md) |
| Recover dropped calls and failed transfers | [voice-call-reliability](plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) |
| Plan for consent, recording, AI disclosure and calling hours | [voice-phone-compliance](plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) |
| Measure the delay from the last word to the first audible reply | [voice-latency-audit](plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) |
| Diagnose silent or one-way audio, codecs and sample rates | [voice-media-debugging](plugins/voice-foundations/skills/voice-media-debugging/SKILL.md) |
| Test tool calls, recovery and what the caller actually heard | [voice-agent-evaluation](plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md) |
| Review caller identity, tool permissions and abuse risks | [voice-agent-security](plugins/voice-foundations/skills/voice-agent-security/SKILL.md) |

### Level up

Follow the [four-step learning path](docs/getting-started.md#where-next) or go
straight to the handbook chapter you need.

[01 Design](docs/handbook.md#01-design-the-system) · [02 Listen and respond](docs/handbook.md#02-listen-and-respond) · [03 Act and connect](docs/handbook.md#03-act-and-connect) · [04 Operate and verify](docs/handbook.md#04-operate-and-verify)

## Common problems

Back to Tuesday at ten. The agent generated a complete confirmation, but the
call ended after two words. Should it book the appointment again?

![One calendar record exists and the agent generated a full confirmation, but playback stopped after “You’re booked.” Repeating the booking could create a duplicate.](assets/diagrams/booking-evidence.svg)

[Turn this case into a regression test](docs/handbook.md#when-a-booking-looks-like-a-failed-call)
that checks the saved appointment and the spoken confirmation separately.

### Troubleshoot by symptom

The [troubleshooting guide](docs/common-problems.md) covers 20 problems with
causes, fixes, sources and a skill to use for each.

| Area | Jump to a problem |
| --- | --- |
| Conversation | [Awkward pauses](docs/common-problems.md#2-turn-taking-knowing-when-the-caller-has-finished) · [Interruptions](docs/common-problems.md#11-interruptions-and-barge-in) · [Caller trust](docs/common-problems.md#6-caller-trust-and-conversation-design) · [Wrong names or numbers](docs/common-problems.md#9-getting-the-data-right) |
| Speech and timing | [Slow replies](docs/common-problems.md#1-latency-callers-hear-is-not-what-the-dashboard-shows) · [Echo and noise](docs/common-problems.md#13-echo-and-background-noise) · [Languages and accents](docs/common-problems.md#14-languages-accents-and-switching) · [Speech architecture](docs/common-problems.md#12-speech-to-speech-or-a-cascade) |
| Phone calls | [Silent calls](docs/common-problems.md#3-phone-plumbing) · [Failed transfers](docs/common-problems.md#18-handing-the-call-to-a-person) · [Voicemail and spam labels](docs/common-problems.md#19-outbound-calling-voicemail-screening-and-spam-labels) · [Consent](docs/common-problems.md#20-compliance-and-consent) |
| Actions and tests | [Tool calls](docs/common-problems.md#7-tool-calls-in-the-middle-of-a-conversation) · [Guardrails](docs/common-problems.md#15-hallucination-guardrails-and-security) · [Missing evidence](docs/common-problems.md#10-seeing-what-actually-happened-on-a-call) · [Unrealistic tests](docs/common-problems.md#16-testing-that-predicts-real-calls) |
| Deployment | [Platform lock-in](docs/common-problems.md#4-choosing-a-platform-and-avoiding-lock-in) · [Unexpected costs](docs/common-problems.md#5-cost-headline-price-versus-the-invoice) · [Failures at scale](docs/common-problems.md#8-reliability-at-scale) · [API changes](docs/common-problems.md#17-fast-moving-apis-and-silent-model-changes) |

## Provider skills

This repo includes dated copies of six providers’ skills. Select a provider
to visit its source repository or a count to see the bundled skills. The copies
are never edited here; read the [provider skill errata](docs/errata.md) before
you copy their code.

| Provider | What you can do | Skills |
| --- | --- | ---: |
| [Cartesia](https://github.com/cartesia-ai/skills) | Build Managed Agents, connect tools and measure calls | [12 skills](docs/catalog.md#cartesia) |
| [ElevenLabs](https://github.com/elevenlabs/skills) | Create agents, stream speech, dub or isolate voices | [8 skills](docs/catalog.md#elevenlabs) |
| [LiveKit](https://github.com/livekit/agent-skills) | Build, simulate and debug agents, then score live calls | [10 skills](docs/catalog.md#livekit) |
| [OpenAI](https://github.com/openai/skills) | Generate speech files and transcribe recordings ([models retire in 2027](docs/errata.md#openai)) | [2 skills](docs/catalog.md#openai) |
| [Pipecat](https://github.com/pipecat-ai/skills) | Set up and deploy pipelines or talk to agents over MCP | [3 skills](docs/catalog.md#pipecat) |
| [Twilio](https://github.com/twilio/ai) | Route calls, write TwiML and set up call recording ([read the errata first](docs/errata.md#twilio)) | [6 skills](docs/catalog.md#twilio) |

### Skills by provider

The [linked skills index](docs/more-skills.md) covers 391 additional skills
from 64 providers and authors. Select a task for the whole group or a name
to jump to that provider. Each entry records a source commit or file hash.

| Task | Examples | Linked skills |
| --- | --- | ---: |
| [Build a hosted agent](docs/more-skills.md#managed-voice-agent-platforms) | [Bland AI](docs/more-skills.md#bland-ai) · [ElevenLabs](docs/more-skills.md#elevenlabs) · [Retell AI](docs/more-skills.md#retell-ai) · [Vapi](docs/more-skills.md#vapi) | 116 |
| [Connect phone calls](docs/more-skills.md#phone-and-calling-platforms) | [Plivo](docs/more-skills.md#plivo) · [Telnyx](docs/more-skills.md#telnyx) · [Twilio](docs/more-skills.md#twilio) | 79 |
| [Add speech APIs](docs/more-skills.md#speech-to-text-and-text-to-speech-apis) | [AssemblyAI](docs/more-skills.md#assemblyai) · [Deepgram](docs/more-skills.md#deepgram) · [Sarvam AI](docs/more-skills.md#sarvam-ai) | 88 |
| [Build a real-time pipeline](docs/more-skills.md#frameworks-and-real-time-infrastructure) | [Daily](docs/more-skills.md#daily) · [NVIDIA](docs/more-skills.md#nvidia) · [Pipecat](docs/more-skills.md#pipecat) | 9 |
| [Use cloud speech services](docs/more-skills.md#cloud-providers) | [AWS](docs/more-skills.md#aws) · [Azure](docs/more-skills.md#azure) · [Google](docs/more-skills.md#google) | 46 |
| [Test and monitor calls](docs/more-skills.md#testing-evaluation-and-monitoring) | [Bluejay](docs/more-skills.md#bluejay) · [Cekura](docs/more-skills.md#cekura) · [Coval](docs/more-skills.md#coval) · [Roark](docs/more-skills.md#roark) | 42 |
| [Verify webhooks or voices](docs/more-skills.md#webhooks-and-security) | [Hookdeck](docs/more-skills.md#hookdeck) · [Resemble AI](docs/more-skills.md#resemble-ai) | 10 |
| [Write spoken prompts](docs/more-skills.md#community-references) | [Mahimai Labs](docs/more-skills.md#mahimai-labs) | 1 |

<details>
<summary>All 67 providers and authors, A to Z (the 64 above plus those with bundled copies only)</summary>

Select **bundled** for the copy in this repo or **linked** for the upstream
index. Language variants count separately.

| Provider or author | Skills by source | Total |
| --- | --- | ---: |
| Agora | [1 linked](docs/more-skills.md#agora) | 1 |
| ai-coustics | [4 linked](docs/more-skills.md#ai-coustics) | 4 |
| AssemblyAI | [7 linked](docs/more-skills.md#assemblyai) | 7 |
| AWS | [20 linked](docs/more-skills.md#aws) | 20 |
| Azure | [12 linked](docs/more-skills.md#azure) | 12 |
| Bland AI | [22 linked](docs/more-skills.md#bland-ai) | 22 |
| Bluejay | [8 linked](docs/more-skills.md#bluejay) | 8 |
| Bolna | [16 linked](docs/more-skills.md#bolna) | 16 |
| Boson AI | [1 linked](docs/more-skills.md#boson-ai) | 1 |
| CAMB.AI | [1 linked](docs/more-skills.md#cambai) | 1 |
| Cartesia | [12 bundled](docs/catalog.md#cartesia) | 12 |
| Cekura | [9 linked](docs/more-skills.md#cekura) | 9 |
| Cognigy | [2 linked](docs/more-skills.md#cognigy) | 2 |
| Coval | [13 linked](docs/more-skills.md#coval) | 13 |
| Daily | [1 linked](docs/more-skills.md#daily) | 1 |
| Dasha | [1 linked](docs/more-skills.md#dasha) | 1 |
| Deepgram | [39 linked](docs/more-skills.md#deepgram) | 39 |
| Dograh | [2 linked](docs/more-skills.md#dograh) | 2 |
| ElevenLabs | [8 bundled](docs/catalog.md#elevenlabs) · [22 linked](docs/more-skills.md#elevenlabs) | 30 |
| Fish Audio | [3 linked](docs/more-skills.md#fish-audio) | 3 |
| Gladia | [6 linked](docs/more-skills.md#gladia) | 6 |
| Google | [14 linked](docs/more-skills.md#google) | 14 |
| Gradium | [1 linked](docs/more-skills.md#gradium) | 1 |
| Hookdeck | [9 linked](docs/more-skills.md#hookdeck) | 9 |
| iFlytek | [2 linked](docs/more-skills.md#iflytek) | 2 |
| Inworld | [3 linked](docs/more-skills.md#inworld) | 3 |
| jambonz | [3 linked](docs/more-skills.md#jambonz) | 3 |
| Jellypod | [1 linked](docs/more-skills.md#jellypod) | 1 |
| Kore.ai | [1 linked](docs/more-skills.md#koreai) | 1 |
| LiveKit | [10 bundled](docs/catalog.md#livekit) | 10 |
| Mahimai Labs | [1 linked](docs/more-skills.md#mahimai-labs) | 1 |
| Millis AI | [1 linked](docs/more-skills.md#millis-ai) | 1 |
| Moonshine | [1 linked](docs/more-skills.md#moonshine) | 1 |
| NVIDIA | [3 linked](docs/more-skills.md#nvidia) | 3 |
| OpenAI | [2 bundled](docs/catalog.md#openai) | 2 |
| OpenRouter | [2 linked](docs/more-skills.md#openrouter) | 2 |
| Patter | [4 linked](docs/more-skills.md#patter) | 4 |
| Pipecat | [3 bundled](docs/catalog.md#pipecat) · [1 linked](docs/more-skills.md#pipecat) | 4 |
| Plivo | [9 linked](docs/more-skills.md#plivo) | 9 |
| PolyAI | [6 linked](docs/more-skills.md#polyai) | 6 |
| pyannoteAI | [1 linked](docs/more-skills.md#pyannoteai) | 1 |
| Resemble AI | [1 linked](docs/more-skills.md#resemble-ai) | 1 |
| Retell AI | [2 linked](docs/more-skills.md#retell-ai) | 2 |
| Rime | [1 linked](docs/more-skills.md#rime) | 1 |
| Roark | [10 linked](docs/more-skills.md#roark) | 10 |
| Sarvam AI | [7 linked](docs/more-skills.md#sarvam-ai) | 7 |
| Shiny | [1 linked](docs/more-skills.md#shiny) | 1 |
| SignalWire | [1 linked](docs/more-skills.md#signalwire) | 1 |
| Sinch | [6 linked](docs/more-skills.md#sinch) | 6 |
| Smallest AI | [4 linked](docs/more-skills.md#smallest-ai) | 4 |
| Speechify | [2 linked](docs/more-skills.md#speechify) | 2 |
| StepFun | [3 linked](docs/more-skills.md#stepfun) | 3 |
| Superlog | [1 linked](docs/more-skills.md#superlog) | 1 |
| Synthflow | [12 linked](docs/more-skills.md#synthflow) | 12 |
| Telnyx | [42 linked](docs/more-skills.md#telnyx) | 42 |
| Twilio | [6 bundled](docs/catalog.md#twilio) · [16 linked](docs/more-skills.md#twilio) | 22 |
| Ultravox | [1 linked](docs/more-skills.md#ultravox) | 1 |
| Vapi | [13 linked](docs/more-skills.md#vapi) | 13 |
| Venice AI | [2 linked](docs/more-skills.md#venice-ai) | 2 |
| Vision Agents | [1 linked](docs/more-skills.md#vision-agents) | 1 |
| Vogent | [1 linked](docs/more-skills.md#vogent) | 1 |
| Voiceflow | [1 linked](docs/more-skills.md#voiceflow) | 1 |
| voicetest | [1 linked](docs/more-skills.md#voicetest) | 1 |
| Voximplant | [2 linked](docs/more-skills.md#voximplant) | 2 |
| Zavu | [1 linked](docs/more-skills.md#zavu) | 1 |
| Zero Runtime | [3 linked](docs/more-skills.md#zero-runtime) | 3 |
| Zoom | [3 linked](docs/more-skills.md#zoom) | 3 |

</details>

Looking for a provider without a published skill? Check the
[coverage notes](docs/more-skills.md#major-providers-without-an-official-skill-yet)
and [runtime library](docs/resources.md) for frameworks, models and evaluation tools.

## Go deeper

The [engineering handbook](docs/handbook.md) connects the skills to worked
examples, tests and implementation guides.

| Engineering question | Worked example or tool |
| --- | --- |
| What will a minute of conversation cost? | [Run the cost estimator with your own prices](plugins/voice-foundations/skills/voice-cost-estimation/SKILL.md#3-run-the-numbers) |
| What if the caller changes the date mid-booking? | [Trace the interruption and correction](plugins/voice-foundations/skills/voice-turn-taking/references/turn-taking-guide.md#worked-example-a-correction-during-booking) |
| How do I test names, emails and phone numbers? | [Try the spoken data capture test cases](plugins/voice-foundations/skills/voice-data-capture/references/test-fixtures.md#fixtures-by-field) |
| What if the calendar never returns a result? | [Recover an uncertain booking](plugins/voice-foundations/skills/voice-conversation-design/references/transactions-and-handoffs.md#work-through-an-uncertain-booking) |
| Where did the delay happen? | [Read one turn on a timeline](docs/walkthrough.md#read-one-turn-from-left-to-right) |
| How do I deploy while calls are active? | [Drain sessions before replacing workers](plugins/voice-foundations/skills/voice-call-reliability/references/production-operations-guide.md#drain-before-replacing-and-define-the-deadline-outcome) |

[Use cases by difficulty](docs/what-to-build.md) · [Glossary](docs/glossary.md) · [Research and sources](docs/research.md)

## Contributing

Corrections, new skills and diagrams are welcome. See the [contributing guide](CONTRIBUTING.md)
and run `python3 scripts/verify.py` before opening a pull request.

[Diagram style](docs/diagram-style.md) · [Maintenance](docs/maintenance.md) · [Changelog](CHANGELOG.md)

Maintained by [Rob Strayer](https://github.com/RobStrayer). Original material is
[MIT licensed](LICENSE). Provider copies retain their [own licenses](THIRD_PARTY_NOTICES.md).
