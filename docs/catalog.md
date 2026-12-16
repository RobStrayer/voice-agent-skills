# Skill catalog

[Home](../README.md) / Skill catalog

**54 skills in this repo** · **13 original foundations** · **41 provider skills**

Choose a foundation for the engineering problem, then a provider skill for the implementation. All provider names below open the original maintained source; **Snapshot** opens the dated copy kept here.

Reviewed: **2026-12-14 UTC**. [More upstream skills](more-skills.md) cover additional providers and language-specific SDKs. [Usage notes](usage.md) explain host compatibility, tools, and runtime caveats. Install from the original source for its latest instructions; frontmatter names are preserved.

## Choose your starting point

| You want to… | Start with |
| --- | --- |
| Choose the stack and ownership boundaries | [voice-stack-selection](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) |
| Improve listening, noise handling, or turn taking | [voice-audio-frontends](../plugins/voice-foundations/skills/voice-audio-frontends/SKILL.md) · [voice-turn-taking](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) |
| Integrate recognition and spoken output | [voice-speech-pipeline](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) |
| Capture names, numbers and emails correctly | [voice-data-capture](../plugins/voice-foundations/skills/voice-data-capture/SKILL.md) |
| Fix conversation, tool progress, or handoffs | [voice-conversation-design](../plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) · [voice-call-reliability](../plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) |
| Investigate delay, silence, or stale playback | [voice-latency-audit](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) · [voice-media-debugging](../plugins/voice-foundations/skills/voice-media-debugging/SKILL.md) |
| Test a change before release | [voice-agent-evaluation](../plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md) |
| Estimate what it will cost | [voice-cost-estimation](../plugins/voice-foundations/skills/voice-cost-estimation/SKILL.md) |
| Stay legal on the phone, or fix spam-labeled numbers | [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) |
| Review security before launch | [voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md) |

**Provider skills:** [LiveKit](#livekit)&nbsp;`10` · [ElevenLabs](#elevenlabs)&nbsp;`8` · [Twilio](#twilio)&nbsp;`6` · [Pipecat](#pipecat)&nbsp;`3` · [Cartesia](#cartesia)&nbsp;`12` · [OpenAI](#openai)&nbsp;`2`

## Foundations

Original provider-neutral skills. Use with project context and redacted evidence.

| Skill | What it helps with |
| --- | --- |
| [voice-agent-evaluation](../plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md) | Design and run proportionate voice agent evaluations covering conversation success, turn taking, tool correctness, audio behavior, failures, and lifecycle cleanup. |
| [voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md) | Harden a voice agent against prompt injection by phone, spoofed caller ID, leaked keys, PII in transcripts, toll fraud and cloning misuse; includes red-team scripts. |
| [voice-audio-frontends](../plugins/voice-foundations/skills/voice-audio-frontends/SKILL.md) | Diagnose echo and noise, choose processing placement, preserve quiet speech, and compare enhancement with paired tests. |
| [voice-call-reliability](../plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) | Design and debug telephony, transfers, capacity, shutdown, observability, and incident recovery. |
| [voice-conversation-design](../plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) | Write and evaluate voice agent prompts for spoken turn taking, concise responses, clarification, tool progress, interruptions, and safe handoffs. |
| [voice-cost-estimation](../plugins/voice-foundations/skills/voice-cost-estimation/SKILL.md) | Estimate cost per minute, per call and per month from your own prices, find what drives the bill, and stress-test the numbers. |
| [voice-data-capture](../plugins/voice-foundations/skills/voice-data-capture/SKILL.md) | Capture phone numbers, emails, names, addresses, dates, amounts and codes by voice: ask, read back, validate in code and confirm before anything is written. Includes a read-back script. |
| [voice-latency-audit](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) | Investigate voice agent response delay using raw turn events, consistent clocks, component timings, and audio playback evidence; use for latency regressions and benchmark audits. |
| [voice-media-debugging](../plugins/voice-foundations/skills/voice-media-debugging/SKILL.md) | Isolate bad codecs, sample rates, buffering, one-way audio, and stale playback after interruption. |
| [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) | Keep AI phone agents legal and their numbers deliverable: consent, AI disclosure, do-not-call, calling hours, recording consent, STIR/SHAKEN and spam labels. Not legal advice. |
| [voice-speech-pipeline](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) | Select and integrate streaming recognition and synthesis, handle transcript revisions and playback, and test task-specific accuracy. |
| [voice-stack-selection](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) | Choose a practical architecture for a voice AI agent by comparing realtime speech models, STT-LLM-TTS pipelines, transports, and hosting against the user's constraints. |
| [voice-turn-taking](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) | Design turn ownership, diagnose early endpoints and false interruptions, and coordinate output cancellation with action state. |

Source: original Voice Agent Skills material. License: [MIT](../LICENSE).


## LiveKit

For a single failure, start with `reviewing-livekit-eval-results`. Use `writing-livekit-evals` to change how a session is scored. Both use the LiveKit API MCP server and can involve private session data. The [Agent Evals guide](https://docs.livekit.io/testing/evals/) explains how scoring works.

**Before scheduling improvements**, agree on access, a simulation budget and a reporting destination. The improvement skill can read production sessions, save evaluation drafts and open pull requests. Keep merge and deploy access out of the scheduled job.

Official lifecycle skills. Relevant SDK/CLI and documentation MCP may be needed. The refreshed instructions set `LK_SOURCE=skills` on agent-run CLI commands, or `X-LiveKit-Source: skills` on direct Cloud API calls, to report skill attribution to LiveKit. They say not to add that attribution to user scripts, CI or documentation. See the [upstream explanation](https://github.com/livekit/agent-skills/blob/main/skills/reading-livekit-docs/SKILL.md#running-lk-commands).

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [building-livekit-agents](https://github.com/livekit/agent-skills/blob/main/skills/building-livekit-agents/SKILL.md) | Build voice agents, tools, handoffs, and agent workflows with LiveKit; on LiveKit Cloud it defaults to LiveKit Inference for models. | [Snapshot](../skills/livekit/building-livekit-agents/SKILL.md) |
| [debugging-livekit-agents](https://github.com/livekit/agent-skills/blob/main/skills/debugging-livekit-agents/SKILL.md) | Drive a local agent through a multi-turn conversation, in text mode or (with a LiveKit Cloud project) audio mode, to diagnose behavior. | [Snapshot](../skills/livekit/debugging-livekit-agents/SKILL.md) |
| [operating-livekit-agents](https://github.com/livekit/agent-skills/blob/main/skills/operating-livekit-agents/SKILL.md) | Deploy, roll back, configure, and operate LiveKit workers. | [Snapshot](../skills/livekit/operating-livekit-agents/SKILL.md) |
| [reading-livekit-docs](https://github.com/livekit/agent-skills/blob/main/skills/reading-livekit-docs/SKILL.md) | Retrieve current SDK, CLI, integration, and provider documentation. | [Snapshot](../skills/livekit/reading-livekit-docs/SKILL.md) |
| [running-livekit-simulations](https://github.com/livekit/agent-skills/blob/main/skills/running-livekit-simulations/SKILL.md) | Run simulation scenarios and investigate their outcomes. | [Snapshot](../skills/livekit/running-livekit-simulations/SKILL.md) |
| [testing-livekit-agents](https://github.com/livekit/agent-skills/blob/main/skills/testing-livekit-agents/SKILL.md) | Write turn-level regression tests using the project test suite. | [Snapshot](../skills/livekit/testing-livekit-agents/SKILL.md) |
| [writing-livekit-scenarios](https://github.com/livekit/agent-skills/blob/main/skills/writing-livekit-scenarios/SKILL.md) | Author and maintain agent simulation scenarios. | [Snapshot](../skills/livekit/writing-livekit-scenarios/SKILL.md) |
| [improving-livekit-agents](https://github.com/livekit/agent-skills/blob/main/skills/improving-livekit-agents/SKILL.md) | Plan a supervised first run, set a simulation budget and schedule follow-up fixes as pull requests for human review. | [Snapshot](../skills/livekit/improving-livekit-agents/SKILL.md) |
| [reviewing-livekit-eval-results](https://github.com/livekit/agent-skills/blob/main/skills/reviewing-livekit-eval-results/SKILL.md) | Triage failed production evaluations, check the evidence behind a verdict and compare sessions after a fix. | [Snapshot](../skills/livekit/reviewing-livekit-eval-results/SKILL.md) |
| [writing-livekit-evals](https://github.com/livekit/agent-skills/blob/main/skills/writing-livekit-evals/SKILL.md) | Write criteria and labels for production sessions and check how the scores compare with human judgments. | [Snapshot](../skills/livekit/writing-livekit-evals/SKILL.md) |

<details>
<summary>Source, snapshot, license and dated stars</summary>

Errata: [fixes and cautions for these copies](errata.md#livekit).

Current source: [livekit/agent-skills](https://github.com/livekit/agent-skills/tree/main). [Recorded snapshot](https://github.com/livekit/agent-skills/tree/bebe6dd9a07427726b2d006768356f85f3d2690c). License: MIT. Source repository stars: 75 (dated snapshot; applies to the source collection).

</details>



## ElevenLabs

Official speech and agent workflows. Requires the relevant SDK/API, CLI, or MCP.
The eight bundled skills are the upstream ones that build, voice or transcribe a
conversation; upstream skills for music, sound effects and other media are linked
from the [skills index](more-skills.md#elevenlabs) instead. The **agents** skill is
large (about 700 lines, 37 KB) and loads in full when it triggers.

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [agents](https://github.com/elevenlabs/skills/blob/main/agents/SKILL.md) | Build and configure conversational agents, tools, procedures, widgets, and phone integrations, or define an agent with its tools and workflow as code and push it from the SDK. Pushing also updates the agent's tools, which ElevenLabs does not version: the change reaches every agent and branch that uses them. | [Snapshot](../skills/elevenlabs/agents/SKILL.md) |
| [dubbing](https://github.com/elevenlabs/skills/blob/main/dubbing/SKILL.md) | Translate and dub recorded speech. | [Snapshot](../skills/elevenlabs/dubbing/SKILL.md) |
| [realtime](https://github.com/elevenlabs/skills/blob/main/realtime/SKILL.md) | Switch an ElevenAgents agent to an Eleven Realtime model, or move a browser app from OpenAI Realtime to ElevenLabs' compatible API. | [Snapshot](../skills/elevenlabs/realtime/SKILL.md) |
| [speech-engine](https://github.com/elevenlabs/skills/blob/main/speech-engine/SKILL.md) | Add real-time voice to an agent runtime you own: Speech Engine handles speech-to-text and text-to-speech while your server supplies the replies. | [Snapshot](../skills/elevenlabs/speech-engine/SKILL.md) |
| [speech-to-text](https://github.com/elevenlabs/skills/blob/main/speech-to-text/SKILL.md) | Scribe v3 file transcription and Scribe v3 Live streaming transcription, turn prediction, entity redaction, and commit strategies. | [Snapshot](../skills/elevenlabs/speech-to-text/SKILL.md) |
| [text-to-speech](https://github.com/elevenlabs/skills/blob/main/text-to-speech/SKILL.md) | Speech generation, streaming, and voice settings. | [Snapshot](../skills/elevenlabs/text-to-speech/SKILL.md) |
| [voice-changer](https://github.com/elevenlabs/skills/blob/main/voice-changer/SKILL.md) | Convert a voice while retaining speech delivery. | [Snapshot](../skills/elevenlabs/voice-changer/SKILL.md) |
| [voice-isolator](https://github.com/elevenlabs/skills/blob/main/voice-isolator/SKILL.md) | Isolate spoken voice from noisy audio. | [Snapshot](../skills/elevenlabs/voice-isolator/SKILL.md) |

<details>
<summary>Source, snapshot, license and dated stars</summary>

Errata: [fixes and cautions for these copies](errata.md#elevenlabs).

Current source: [elevenlabs/skills](https://github.com/elevenlabs/skills/tree/main). [Recorded snapshot](https://github.com/elevenlabs/skills/tree/19f67eb4da5a6f66466f2f57baf01909d137241f). License: MIT. Source repository stars: 569 (dated snapshot; applies to the source collection).

</details>



## Twilio

Selected official voice skills. Requires appropriate Twilio API/MCP access; optional sibling skills stay upstream.

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [twilio-ai-agent-architect](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-ai-agent-architect/SKILL.md) | Select a Twilio conversational architecture and implementation path. | [Snapshot](../skills/twilio/twilio-ai-agent-architect/SKILL.md) |
| [twilio-call-recordings](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-call-recordings/SKILL.md) | Implement call recording, channels, pause/resume, and recording workflows. | [Snapshot](../skills/twilio/twilio-call-recordings/SKILL.md) |
| [twilio-conference-calls](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-conference-calls/SKILL.md) | Build conferences, transfers, holds, coaching, and supervisor participation. | [Snapshot](../skills/twilio/twilio-conference-calls/SKILL.md) |
| [twilio-voice-conversation-relay](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-voice-conversation-relay/SKILL.md) | Integrate ConversationRelay with WebSocket messages, models, and tools. | [Snapshot](../skills/twilio/twilio-voice-conversation-relay/SKILL.md) |
| [twilio-voice-outbound-calls](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-voice-outbound-calls/SKILL.md) | Create outbound call flows with status tracking and SIP integration. | [Snapshot](../skills/twilio/twilio-voice-outbound-calls/SKILL.md) |
| [twilio-voice-twiml](https://github.com/twilio/ai/blob/main/skills/twilio/twilio-voice-twiml/SKILL.md) | Define voice call behavior and IVR flows using TwiML. | [Snapshot](../skills/twilio/twilio-voice-twiml/SKILL.md) |

<details>
<summary>Source, snapshot, license and dated stars</summary>

Errata: [fixes and cautions for these copies](errata.md#twilio).

Current source: [twilio/ai](https://github.com/twilio/ai/tree/main). [Recorded snapshot](https://github.com/twilio/ai/tree/3f16737b0ed86830773655a4889748bc4994f17f). License: MIT. Source repository stars: 34 (dated snapshot; applies to the source collection).

</details>



## Pipecat

Official CLI and MCP workflows. Some instructions assume Claude Code tools; verify current CLI installation.

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [deploy](https://github.com/pipecat-ai/skills/blob/main/skills/deploy/SKILL.md) | Deploy a Pipecat agent using the supported platform workflow. | [Snapshot](../skills/pipecat/deploy/SKILL.md) |
| [init](https://github.com/pipecat-ai/skills/blob/main/skills/init/SKILL.md) | Initialize a Pipecat project using its CLI. | [Snapshot](../skills/pipecat/init/SKILL.md) |
| [talk](https://github.com/pipecat-ai/skills/blob/main/skills/talk/SKILL.md) | Use the Pipecat MCP to start and converse with an agent. | [Snapshot](../skills/pipecat/talk/SKILL.md) |

<details>
<summary>Source, snapshot, license and dated stars</summary>

Errata: [fixes and cautions for these copies](errata.md#pipecat).

Current source: [pipecat-ai/skills](https://github.com/pipecat-ai/skills/tree/main). [Recorded snapshot](https://github.com/pipecat-ai/skills/tree/cca35d3b85665fb417fddb2bc8ec8a5c3805aa57). License: BSD-2-Clause. Source repository stars: 27 (dated snapshot; applies to the source collection).

</details>



## Cartesia

Use `cartesia-api` for speech in your own application. For a hosted Managed Agent, start in Playground or connect the Cartesia MCP server. The [event webhook](https://docs.cartesia.ai/agents/webhooks) delivers call events. A webhook tool calls an endpoint during a conversation and uses its reply.

Test on a separate development agent. Tools and knowledge documents can be shared with live agents, so check who uses them before editing. Get approval before sending call data to a new endpoint, dialing, buying a number or changing live traffic.

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [cartesia-api](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-api/SKILL.md) | Integrate Cartesia Sonic TTS, Ink STT, streaming, voices, SDKs, and Managed Agents pointers. | [Snapshot](../skills/cartesia/cartesia-api/SKILL.md) |
| [cartesia-agents](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents/SKILL.md) | Preview a hosted agent, configure its tools and knowledge, and plan a move from the Line SDK. | [Snapshot](../skills/cartesia/cartesia-agents/SKILL.md) |
| [cartesia-agents-intake](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-intake/SKILL.md) | Agree on goals, call flow and test cases for a new or migrated agent before configuring it. | [Snapshot](../skills/cartesia/cartesia-agents-intake/SKILL.md) |
| [cartesia-agents-prompting](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-prompting/SKILL.md) | Write or revise a Cartesia voice agent's instructions and introduction for spoken delivery, with a worked example prompt. | [Snapshot](../skills/cartesia/cartesia-agents-prompting/SKILL.md) |
| [cartesia-agents-tools](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-tools/SKILL.md) | Add, change and debug the tools a Cartesia Managed Agent calls: system tools, webhook tools and client tools, their execution settings, mock endpoints and test calls. | [Snapshot](../skills/cartesia/cartesia-agents-tools/SKILL.md) |
| [cartesia-agents-knowledge-base](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-knowledge-base/SKILL.md) | Create, organize, edit and test the knowledge base documents a Cartesia Managed Agent searches during calls. | [Snapshot](../skills/cartesia/cartesia-agents-knowledge-base/SKILL.md) |
| [cartesia-agents-multilingual](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-multilingual/SKILL.md) | Set up the languages a Cartesia Managed Agent speaks, a voice for each, how callers switch, and tests for each language. | [Snapshot](../skills/cartesia/cartesia-agents-multilingual/SKILL.md) |
| [cartesia-agents-endpoints](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-endpoints/SKILL.md) | Build and test the HTTPS endpoint a webhook tool calls during a conversation. | [Snapshot](../skills/cartesia/cartesia-agents-endpoints/SKILL.md) |
| [cartesia-agents-metrics](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-metrics/SKILL.md) | Define a metric, check its verdicts on sample calls and compare agent versions. | [Snapshot](../skills/cartesia/cartesia-agents-metrics/SKILL.md) |
| [cartesia-agents-migrate-from-elevenlabs](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-migrate-from-elevenlabs/SKILL.md) | Map an ElevenLabs export to a development agent and identify features that need redesign before switching numbers. | [Snapshot](../skills/cartesia/cartesia-agents-migrate-from-elevenlabs/SKILL.md) |
| [cartesia-agents-testing](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-testing/SKILL.md) | Reproduce a call on a development agent, test a change, then plan promotion or rollback. | [Snapshot](../skills/cartesia/cartesia-agents-testing/SKILL.md) |
| [cartesia-agents-webhooks](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-webhooks/SKILL.md) | Handle call events and supply caller context at the start of a call. Check delivery and signatures. | [Snapshot](../skills/cartesia/cartesia-agents-webhooks/SKILL.md) |

<details>
<summary>Source, snapshot, license and dated stars</summary>

Errata: [fixes and cautions for these copies](errata.md#cartesia).

Current source: [cartesia-ai/skills](https://github.com/cartesia-ai/skills/tree/main). [Recorded snapshot](https://github.com/cartesia-ai/skills/tree/fc04c7946e0f113d4a41b5395ea6ce7405846be4). License: MIT. Source repository stars: 6 (dated snapshot; applies to the source collection).

</details>



## OpenAI

Official file-based speech workflows. Included Python scripts need Python/OpenAI SDK and API access.

OpenAI has scheduled the models these two skills default to for removal: text to speech on January 6, 2027 and transcription on February 26, 2027. The install guide lists the [models and their replacements](usage.md#openai-speech-and-transcription-model-deprecations), and the [errata](errata.md#openai) say what to do for each skill.

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [speech](https://github.com/openai/skills/blob/main/skills/.curated/speech/SKILL.md) | Generate speech from text using the OpenAI audio API and included CLI. | [Snapshot](../skills/openai/speech/SKILL.md) |
| [transcribe](https://github.com/openai/skills/blob/main/skills/.curated/transcribe/SKILL.md) | Transcribe recorded audio, with optional diarization and known-speaker references. | [Snapshot](../skills/openai/transcribe/SKILL.md) |

<details>
<summary>Source, snapshot, license and dated stars</summary>

Errata: [fixes and cautions for these copies](errata.md#openai).

Current source: [openai/skills](https://github.com/openai/skills/tree/main). [Recorded snapshot](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431). License: Apache-2.0 (per-skill). Source repository stars: 27,814 (dated snapshot; applies to the source collection).

</details>
