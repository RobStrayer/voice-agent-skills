![Voice Agent Skills: skills, guides and diagrams for building AI voice agents people enjoy talking to. A sound wave runs from green listening bars through violet thinking dots to orange speaking bars.](assets/diagrams/hero.svg)

<p align="center">
  <a href="https://github.com/RobStrayer/voice-agent-skills/actions/workflows/verify.yml"><img alt="verify" src="https://github.com/RobStrayer/voice-agent-skills/actions/workflows/verify.yml/badge.svg"></a>
  <a href="https://robstrayer.github.io/voice-agent-skills/"><img alt="Website: read the guides" src="https://img.shields.io/badge/website-read%20the%20guides-0b7a53"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://github.com/RobStrayer/voice-agent-skills/releases/latest"><img alt="Latest version" src="https://badgen.net/github/tag/RobStrayer/voice-agent-skills?label=version"></a>
  <a href="https://github.com/RobStrayer/voice-agent-skills/commits/main"><img alt="Last commit" src="https://badgen.net/github/last-commit/RobStrayer/voice-agent-skills"></a>
  <a href="docs/usage.md"><img alt="Clones" src="https://raw.githubusercontent.com/RobStrayer/voice-agent-skills/badges/clones.svg"></a>
  <img alt="Visitors" src="https://visitor-badge.laobi.icu/badge?page_id=RobStrayer.voice-agent-skills">
  <a href="docs/usage.md"><img alt="Works with Claude Code, Codex, Hermes and Cursor" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Codex%20%7C%20Hermes%20%7C%20Cursor-6e56cf"></a>
  <a href="CONTRIBUTING.md"><img alt="Pull requests welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg"></a>
</p>

A free, open collection for anyone building a voice AI agent: a phone receptionist,
a booking line, a browser assistant, or anything else people talk to. It has plain
guides for beginners, diagrams that show how the parts fit, and **skills** your
coding agent (Claude Code, Codex, Hermes Agent, Cursor and others) can load to do the work properly.

**13 original skills · 41 bundled provider skills · 391 linked skills from 64 providers and authors · 43 runtime resources**

## Start here

- **New to voice agents?** [Build your first voice agent](docs/getting-started.md): how it works, a first hour, a phone number and a test checklist.
- **Deciding what to build?** [What to build](docs/what-to-build.md): use cases ranked by difficulty and value.
- **Choosing providers?** [Provider landscape](docs/landscape.md): platforms, frameworks, speech APIs and phone carriers compared.
- **Stuck on a problem?** [Common problems](docs/common-problems.md): symptom, cause, fix and the skill that helps.
- **Ready to hand work to a coding agent?** [Install the skills](#install-the-skills).

## How a voice agent works

![A caller's audio goes to three stages. Listen: voice activity, turn detection and speech-to-text. Think: language model, tools and conversation state. Speak: text-to-speech, streaming playback and barge-in handling. Reply audio streams back to the caller.](assets/diagrams/voice-agent-anatomy.svg)

Every voice agent listens, thinks and speaks, many times a minute. The hard part
is making those stages hand off fast enough to feel like a conversation, and
making the whole thing behave when real people pause, mumble, change their minds
and interrupt. That is what this repo is about.

## Where should you start?

![A decision flowchart. No code: use a managed platform such as Vapi, Retell, ElevenAgents or Bland. Code and full control: use an open-source framework such as LiveKit Agents or Pipecat. Code for a browser or app: use a speech-to-speech API such as OpenAI GPT-Live or Gemini Live. Code for phone calls: use a phone provider plus your own code, such as Twilio ConversationRelay, Telnyx or Plivo.](assets/diagrams/where-to-start.svg)

The [getting started guide](docs/getting-started.md) links the official quickstart
for each path, and the [stack selection skill](plugins/voice-foundations/skills/voice-stack-selection/SKILL.md)
walks your coding agent through the choice with you.

## Install the skills

A skill is a folder with a `SKILL.md` file that tells a coding agent how to do one
job well. Install them in whichever way suits your tools.

The commands below install directly from this GitHub repository. You can
skip the public plugin directories.

**Claude Code**

```text
/plugin marketplace add RobStrayer/voice-agent-skills
/plugin install voice-foundations@voice-agent-skills
```

Provider plugins are also available: `voice-livekit`, `voice-pipecat`,
`voice-elevenlabs`, `voice-twilio`, `voice-cartesia` and `voice-openai-speech`.

**Codex CLI**

```bash
codex plugin marketplace add RobStrayer/voice-agent-skills
codex plugin add voice-foundations@voice-agent-skills
```

**Any agent that supports the open skills format** (Claude Code, Codex and others)

```bash
npx skills add RobStrayer/voice-agent-skills --skill voice-turn-taking
```

**By hand:** copy a skill folder (the whole folder, not just `SKILL.md`) into
`~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex), `~/.hermes/skills/`
(Hermes Agent), `.cursor/skills/` (Cursor) or `.github/skills/` (GitHub Copilot);
see the [install guide](docs/usage.md) for every supported path.

Then give the agent a real task and the evidence it needs:

> Use voice-turn-taking and voice-audio-frontends on this project. Callers get cut
> off when they pause, and the agent sometimes hears its own voice. Find where turn
> decisions and echo cancellation happen, then propose tests before changing any
> thresholds.

[Full install guide, including every plugin and host](docs/usage.md)

## Find a skill for the job

These thirteen skills are original to this repo and work with any provider.

| What you're working on | Skill |
| --- | --- |
| Choosing a platform, framework or speech model | [voice-stack-selection](plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) |
| Writing prompts for the ear, confirmations, repairs and handoffs | [voice-conversation-design](plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) |
| The agent cuts people off, or won't stop when interrupted | [voice-turn-taking](plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) |
| Echo, background noise, or quiet words going missing | [voice-audio-frontends](plugins/voice-foundations/skills/voice-audio-frontends/SKILL.md) |
| Misheard names and numbers, pronunciation, streaming speech | [voice-speech-pipeline](plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) |
| Capturing phone numbers, emails, names and addresses correctly | [voice-data-capture](plugins/voice-foundations/skills/voice-data-capture/SKILL.md) |
| Replies feel slow and you need to know where the time goes | [voice-latency-audit](plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) |
| Silent, one-way or garbled audio, codec and sample-rate errors | [voice-media-debugging](plugins/voice-foundations/skills/voice-media-debugging/SKILL.md) |
| Phone numbers, transfers, dropped calls, scaling and deploys | [voice-call-reliability](plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) |
| Testing calls, tools and recovery before you ship | [voice-agent-evaluation](plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md) |
| Working out the cost per minute before you commit | [voice-cost-estimation](plugins/voice-foundations/skills/voice-cost-estimation/SKILL.md) |
| Consent, AI disclosure, calling hours and recording rules | [voice-phone-compliance](plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) |
| Prompt injection, leaked keys, caller identity and abuse | [voice-agent-security](plugins/voice-foundations/skills/voice-agent-security/SKILL.md) |

## Level up

![A four-step staircase. 1, Talk to it: voice-stack-selection. 2, Put it to work: voice-conversation-design, voice-turn-taking, voice-data-capture, voice-phone-compliance. 3, Own the pipeline: voice-speech-pipeline, voice-latency-audit, voice-audio-frontends, voice-media-debugging. 4, Run it for real: voice-agent-evaluation, voice-call-reliability, voice-agent-security, voice-cost-estimation.](assets/diagrams/learning-path.svg)

## Common problems

![The twenty problems builders hit most, in four groups with a one-line fix each. The conversation: knowing when the caller is done, caller trust, names and numbers, interruptions, echo and noise, languages. Actions and the phone: phone plumbing, tool calls, guardrails, handoffs, voicemail and spam labels, consent. Choosing: platform, cost, one model or a pipeline. Running it: latency, reliability, observability, testing, changing APIs.](assets/diagrams/common-problems.svg)

The [common problems guide](docs/common-problems.md) gives the cause of each one, the fixes builders report, sources, and the skill that helps.

## Provider skills

Six provider collections are bundled here as dated copies, each linked to its
maintained original:

| Collection | What's in it |
| --- | --- |
| [LiveKit](https://github.com/livekit/agent-skills) | Build, debug and simulate agents, score production sessions and review fixes |
| [Pipecat](https://github.com/pipecat-ai/skills) | Start and deploy Pipecat projects, talk to agents through MCP |
| [ElevenLabs](https://github.com/elevenlabs/skills) | Conversational agents, Realtime voice models, Speech Engine, speech-to-text, text-to-speech, dubbing, voice changing and isolation |
| [Twilio](https://github.com/twilio/ai) | Voice architecture, ConversationRelay, TwiML, outbound calls, conferences, recordings |
| [Cartesia](https://github.com/cartesia-ai/skills) | Speech APIs, Managed Agents, ElevenLabs migration, testing, metrics, tool endpoints and event webhooks |
| [OpenAI](https://github.com/openai/skills) | Speech generation and transcription from files (not a realtime agent runtime) |

The [linked skills index](docs/more-skills.md) points to 391 more skills from
64 providers and other authors. Most come from the provider itself; community and
third-party ones are marked. Every entry is pinned to a commit or file hash and
was checked against it. The [resource library](docs/resources.md) lists
frameworks, turn detectors, speech models and evaluation tools.

### Skills by provider

Each provider links to its skills. The number counts them, bundled and linked
together, with language variants counted separately. Providers in **bold** also
have skills bundled here. "More" counts providers with one skill each; every
linked provider is in the [A to Z list](docs/more-skills.md#find-your-provider).

| Category | Providers and how many skills each has | Total |
| --- | --- | ---: |
| **Agent platforms** | [**ElevenLabs**](docs/more-skills.md#elevenlabs)&nbsp;`30` · [Bland](docs/more-skills.md#bland-ai)&nbsp;`22` · [Bolna](docs/more-skills.md#bolna)&nbsp;`16` · [Vapi](docs/more-skills.md#vapi)&nbsp;`13` · [Synthflow](docs/more-skills.md#synthflow)&nbsp;`12` · [PolyAI](docs/more-skills.md#polyai)&nbsp;`6` · [Patter](docs/more-skills.md#patter)&nbsp;`4` · [Smallest AI](docs/more-skills.md#smallest-ai)&nbsp;`4` · [Zoom](docs/more-skills.md#zoom)&nbsp;`3` · [Cognigy](docs/more-skills.md#cognigy)&nbsp;`2` · [Dograh](docs/more-skills.md#dograh)&nbsp;`2` · [Retell](docs/more-skills.md#retell-ai)&nbsp;`2` · [Voximplant](docs/more-skills.md#voximplant)&nbsp;`2` · [6 more](docs/more-skills.md#managed-voice-agent-platforms) | 124 |
| **Phone and calling** | [Telnyx](docs/more-skills.md#telnyx)&nbsp;`42` · [**Twilio**](docs/more-skills.md#twilio)&nbsp;`22` · [Plivo](docs/more-skills.md#plivo)&nbsp;`9` · [Sinch](docs/more-skills.md#sinch)&nbsp;`6` · [jambonz](docs/more-skills.md#jambonz)&nbsp;`3` · [3 more](docs/more-skills.md#phone-and-calling-platforms) | 85 |
| **Speech-to-text and text-to-speech** | [Deepgram](docs/more-skills.md#deepgram)&nbsp;`39` · [**Cartesia**](docs/catalog.md#cartesia)&nbsp;`12` · [AssemblyAI](docs/more-skills.md#assemblyai)&nbsp;`7` · [Sarvam AI](docs/more-skills.md#sarvam-ai)&nbsp;`7` · [Gladia](docs/more-skills.md#gladia)&nbsp;`6` · [ai-coustics](docs/more-skills.md#ai-coustics)&nbsp;`4` · [Fish Audio](docs/more-skills.md#fish-audio)&nbsp;`3` · [Inworld](docs/more-skills.md#inworld)&nbsp;`3` · [StepFun](docs/more-skills.md#stepfun)&nbsp;`3` · [iFlytek](docs/more-skills.md#iflytek)&nbsp;`2` · [**OpenAI**](docs/catalog.md#openai)&nbsp;`2` · [OpenRouter](docs/more-skills.md#openrouter)&nbsp;`2` · [Speechify](docs/more-skills.md#speechify)&nbsp;`2` · [Venice AI](docs/more-skills.md#venice-ai)&nbsp;`2` · [8 more](docs/more-skills.md#speech-to-text-and-text-to-speech-apis) | 102 |
| **Frameworks and media** | [**LiveKit**](docs/catalog.md#livekit)&nbsp;`10` · [**Pipecat**](docs/more-skills.md#pipecat)&nbsp;`4` · [NVIDIA](docs/more-skills.md#nvidia)&nbsp;`3` · [Zero Runtime](docs/more-skills.md#zero-runtime)&nbsp;`3` · [2 more](docs/more-skills.md#frameworks-and-real-time-infrastructure) | 22 |
| **Testing and monitoring** | [Coval](docs/more-skills.md#coval)&nbsp;`13` · [Roark](docs/more-skills.md#roark)&nbsp;`10` · [Cekura](docs/more-skills.md#cekura)&nbsp;`9` · [Bluejay](docs/more-skills.md#bluejay)&nbsp;`8` · [2 more](docs/more-skills.md#testing-evaluation-and-monitoring) | 42 |
| **Cloud** | [AWS](docs/more-skills.md#aws)&nbsp;`20` · [Google](docs/more-skills.md#google)&nbsp;`14` · [Azure](docs/more-skills.md#azure)&nbsp;`12` | 46 |
| **Webhooks and security** | [Hookdeck](docs/more-skills.md#hookdeck)&nbsp;`9` · [1 more](docs/more-skills.md#webhooks-and-security) | 10 |

Cloud includes the speech-to-speech models Nova Sonic, Gemini Live and Azure Voice Live.
**No official voice-agent skill yet** (checked December 7, 2026): Vonage,
Bandwidth, Speechmatics, Soniox, OpenAI GPT-Live and Realtime, and [a few others](docs/more-skills.md#major-providers-without-an-official-skill-yet),
which the core skills here cover from the outside.

## Go deeper

| Guide | What it covers |
| --- | --- |
| [How a voice call really works](docs/walkthrough.md) | One conversation followed from capture to playback, actions, phone routing and tests |
| [Engineering handbook](docs/handbook.md) | Every work area with its deep guide and skill |
| [Glossary](docs/glossary.md) | Barge-in, endpointing, SIP, μ-law and every other term, in plain English |
| [Skill catalog](docs/catalog.md) | Every skill in this repo, with its source |
| [Diagram style](docs/diagram-style.md) | How the figures are made, so you can edit or add one |
| [Research notes](docs/research.md) | What was searched, what was left out and why |
| [Maintenance](docs/maintenance.md) | How the collection is reviewed, synced, released and published as a website |
| [Changelog](CHANGELOG.md) | What changed in each release |

## Contributing

Corrections, new skills and better diagrams are welcome. Read the
[contributing guide](CONTRIBUTING.md), then run `python scripts/verify.py` before
opening a pull request; it checks sources, licenses, links and figures.

Original material is [MIT licensed](LICENSE). Bundled provider copies keep their
own licenses; see [third-party notices](THIRD_PARTY_NOTICES.md).

Maintained by [Rob Strayer](https://github.com/RobStrayer).
