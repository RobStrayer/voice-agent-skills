# Skill catalog

[Home](../README.md) / Skill catalog

**46 bundled skills** · **13 original foundations** · **33 provider skills**

Choose a foundation for the engineering problem, then a provider skill for the implementation. All provider names below open the original maintained source; **Snapshot** opens the dated copy kept here.

Reviewed: **2026-12-07 UTC**. [More upstream skills](more-skills.md) cover additional providers and language-specific SDKs. [Usage notes](usage.md) explain host compatibility, tools, and runtime caveats. Install from the original source for its latest instructions; frontmatter names are preserved.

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
| Stay legal on the phone, or fix spam-labelled numbers | [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) |
| Review security before launch | [voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md) |

**Provider shortcuts:** [LiveKit](#livekit) · [ElevenLabs](#elevenlabs) · [Twilio](#twilio) · [Pipecat](#pipecat) · [Cartesia](#cartesia) · [OpenAI](#openai)

## Foundations

Original provider-neutral skills. Use with project context and redacted evidence.

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [voice-agent-evaluation](../plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md) | Design and run proportionate voice agent evaluations covering conversation success, turn taking, tool correctness, audio behavior, failures, and lifecycle cleanup. | Original Voice Agent Skills material |
| [voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md) | Harden a voice agent against prompt injection by phone, spoofed caller ID, leaked keys, PII in transcripts, toll fraud and cloning misuse; includes red-team scripts. | Original Voice Agent Skills material |
| [voice-audio-frontends](../plugins/voice-foundations/skills/voice-audio-frontends/SKILL.md) | Diagnose echo and noise, choose processing placement, preserve quiet speech, and compare enhancement with paired tests. | Original Voice Agent Skills material |
| [voice-call-reliability](../plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) | Design and debug telephony, transfers, capacity, shutdown, observability, and incident recovery. | Original Voice Agent Skills material |
| [voice-conversation-design](../plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) | Write and evaluate voice agent prompts for spoken turn taking, concise responses, clarification, tool progress, interruptions, and safe handoffs. | Original Voice Agent Skills material |
| [voice-cost-estimation](../plugins/voice-foundations/skills/voice-cost-estimation/SKILL.md) | Estimate cost per minute, per call and per month from your own prices, find what drives the bill, and stress-test the numbers. | Original Voice Agent Skills material |
| [voice-data-capture](../plugins/voice-foundations/skills/voice-data-capture/SKILL.md) | Capture phone numbers, emails, names, addresses, dates, amounts and codes by voice: ask, read back, validate in code and confirm before anything is written. Includes a read-back script. | Original Voice Agent Skills material |
| [voice-latency-audit](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) | Investigate voice agent response delay using raw turn events, consistent clocks, component timings, and audio playback evidence; use for latency regressions and benchmark audits. | Original Voice Agent Skills material |
| [voice-media-debugging](../plugins/voice-foundations/skills/voice-media-debugging/SKILL.md) | Isolate bad codecs, sample rates, buffering, one-way audio, and stale playback after interruption. | Original Voice Agent Skills material |
| [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) | Keep AI phone agents legal and their numbers deliverable: consent, AI disclosure, do-not-call, calling hours, recording consent, STIR/SHAKEN and spam labels. Not legal advice. | Original Voice Agent Skills material |
| [voice-stack-selection](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) | Choose a practical architecture for a voice AI agent by comparing realtime speech models, STT-LLM-TTS pipelines, transports, and hosting against the user's constraints. | Original Voice Agent Skills material |
| [voice-speech-pipeline](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) | Select and integrate streaming recognition and synthesis, handle transcript revisions and playback, and test task-specific accuracy. | Original Voice Agent Skills material |
| [voice-turn-taking](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) | Design turn ownership, diagnose early endpoints and false interruptions, and coordinate output cancellation with action state. | Original Voice Agent Skills material |

Source: original Voice Agent Skills material. License: [MIT](../LICENSE).


## LiveKit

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

<details>
<summary>Source, snapshot, license and dated stars</summary>

Current source: [livekit/agent-skills](https://github.com/livekit/agent-skills/tree/main). [Recorded snapshot](https://github.com/livekit/agent-skills/tree/ea4ab0e7231e63215fd4cca4a8c8696c8a1a7235). License: MIT. Source repository stars: 75 (dated snapshot; applies to the source collection).

</details>



## ElevenLabs

Official speech and agent workflows. Requires the relevant SDK/API, CLI, or MCP.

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

Current source: [elevenlabs/skills](https://github.com/elevenlabs/skills/tree/main). [Recorded snapshot](https://github.com/elevenlabs/skills/tree/2a0bc1b03965fc70e6ae1990ccb877da4e2187fe). License: MIT. Source repository stars: 569 (dated snapshot; applies to the source collection).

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

Current source: [twilio/ai](https://github.com/twilio/ai/tree/main). [Recorded snapshot](https://github.com/twilio/ai/tree/8aba46fb65dc8d9a20f4b301a68352064b4159a5). License: MIT. Source repository stars: 34 (dated snapshot; applies to the source collection).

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

Current source: [pipecat-ai/skills](https://github.com/pipecat-ai/skills/tree/main). [Recorded snapshot](https://github.com/pipecat-ai/skills/tree/cca35d3b85665fb417fddb2bc8ec8a5c3805aa57). License: BSD-2-Clause. Source repository stars: 27 (dated snapshot; applies to the source collection).

</details>



## Cartesia

Official Cartesia speech API and Managed Agents workflows. Requires Cartesia service access. Cartesia removed `cartesia-line` upstream on November 3, 2026 ahead of its Line SDK hosted-agent sunset, added three skills for Cartesia Managed Agents on November 24, 2026, added two more for agent tools and knowledge bases on December 1, 2026, and added one for multilingual agents on December 7, 2026. The agents skills work through the hosted Cartesia MCP server, where a configuration change goes live at once, calls ring real people and phone numbers cost money; they tell the agent to make changes on a separate dev agent and to confirm with the user first. Tools and knowledge documents are shared between agents, so editing one changes every agent that uses it, with no version to roll back to.

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [cartesia-api](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-api/SKILL.md) | Integrate Cartesia Sonic TTS, Ink Whisper STT, streaming, voices, SDKs, and Managed Agents pointers. | [Snapshot](../skills/cartesia/cartesia-api/SKILL.md) |
| [cartesia-agents](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents/SKILL.md) | Build, test and improve Cartesia Managed Agents through the Cartesia MCP server: dev-agent workflow, call review, tools, knowledge, phone numbers and going live. | [Snapshot](../skills/cartesia/cartesia-agents/SKILL.md) |
| [cartesia-agents-intake](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-intake/SKILL.md) | Work out what a new voice agent should do and write it up as an agent brief with success checks and test calls. | [Snapshot](../skills/cartesia/cartesia-agents-intake/SKILL.md) |
| [cartesia-agents-prompting](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-prompting/SKILL.md) | Write or revise a Cartesia voice agent's instructions and introduction for spoken delivery, with a worked example prompt. | [Snapshot](../skills/cartesia/cartesia-agents-prompting/SKILL.md) |
| [cartesia-agents-tools](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-tools/SKILL.md) | Add, change and debug the tools a Cartesia Managed Agent calls: system tools, webhook tools and client tools, their execution settings, mock endpoints and test calls. | [Snapshot](../skills/cartesia/cartesia-agents-tools/SKILL.md) |
| [cartesia-agents-knowledge-base](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-knowledge-base/SKILL.md) | Create, organize, edit and test the knowledge base documents a Cartesia Managed Agent searches during calls. | [Snapshot](../skills/cartesia/cartesia-agents-knowledge-base/SKILL.md) |
| [cartesia-agents-multilingual](https://github.com/cartesia-ai/skills/blob/main/skills/cartesia-agents-multilingual/SKILL.md) | Set up the languages a Cartesia Managed Agent speaks, a voice for each, how callers switch, and tests for each language. | [Snapshot](../skills/cartesia/cartesia-agents-multilingual/SKILL.md) |

<details>
<summary>Source, snapshot, license and dated stars</summary>

Current source: [cartesia-ai/skills](https://github.com/cartesia-ai/skills/tree/main). [Recorded snapshot](https://github.com/cartesia-ai/skills/tree/4f507e36e42b9e56c3867df874e6d6e05761793b). License: MIT. Source repository stars: 6 (dated snapshot; applies to the source collection).

</details>



## OpenAI

Official file-based speech workflows. Included Python scripts need Python/OpenAI SDK and API access.

| Skill and original source | What it helps with | Bundled copy |
| --- | --- | --- |
| [speech](https://github.com/openai/skills/blob/main/skills/.curated/speech/SKILL.md) | Generate speech from text using the OpenAI audio API and included CLI. | [Snapshot](../skills/openai/speech/SKILL.md) |
| [transcribe](https://github.com/openai/skills/blob/main/skills/.curated/transcribe/SKILL.md) | Transcribe recorded audio, with optional diarization and known-speaker references. | [Snapshot](../skills/openai/transcribe/SKILL.md) |

<details>
<summary>Source, snapshot, license and dated stars</summary>

Current source: [openai/skills](https://github.com/openai/skills/tree/main). [Recorded snapshot](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431). License: Apache-2.0 (per-skill). Source repository stars: 27,814 (dated snapshot; applies to the source collection).

</details>
