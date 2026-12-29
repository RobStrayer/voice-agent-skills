# Installing and using the skills

[Home](../README.md) / Install

A skill is a folder with a `SKILL.md` file (plus any `references/`, `assets/` or
`scripts/` next to it). Your coding agent reads the short description of every
installed skill and loads the full instructions when a task matches. Install the
**whole folder**, not just `SKILL.md`.

![Three skill tiers — 13 original voice-foundations skills, 39 bundled vendor snapshots, and 436 linked ecosystem skills. Add this GitHub repo in Claude Code or Codex CLI, or copy individual skill folders.](../assets/diagrams/skill-architecture.svg)

The commands below add **this GitHub repository** as a custom plugin source.
They work independently of listings in the [Claude directory](https://claude.ai/plugins)
and the [ChatGPT and Codex directory](https://chatgpt.com/plugins). Run Codex CLI
commands in a terminal. They do not install anything into a ChatGPT chat.

## Claude Code: plugin marketplace

Add the repository once, then choose from six bundles.

```text
/plugin marketplace add RobStrayer/voice-agent-skills
/plugin install voice-foundations@voice-agent-skills
```

Or from your shell:

```bash
claude plugin marketplace add RobStrayer/voice-agent-skills
claude plugin install voice-foundations@voice-agent-skills
```

Recent versions do both steps in one command:
`/plugin install voice-foundations --marketplace RobStrayer/voice-agent-skills`
(Claude Code 2.1.275 or later; the same with `claude plugin install` in a shell
needs 2.1.292 or later).

| Plugin | What you get |
| --- | --- |
| `voice-foundations` | The provider-neutral skills written for this repo. Start here. |
| `voice-livekit` | LiveKit agent development, simulations and production evaluations (dated copy) |
| `voice-pipecat` | Pipecat's official skills (dated copy) |
| `voice-elevenlabs` | ElevenLabs' official skills (dated copy) |
| `voice-twilio` | Twilio's official voice skills (dated copy) |
| `voice-cartesia` | Cartesia's official speech API and Managed Agents skills, including tools, testing, metrics and webhooks (dated copy) |

Plugin skills are namespaced, so `voice-turn-taking` runs as
`/voice-foundations:voice-turn-taking`. Claude also picks skills automatically
when your request matches their description.

### Update

Auto-update is off by default for third-party marketplaces, so pull new versions
yourself:

```bash
claude plugin marketplace update voice-agent-skills
claude plugin update voice-foundations@voice-agent-skills
```

Inside a session, `/plugin marketplace update voice-agent-skills` refreshes the
marketplace. An updated plugin loads in your next session or after
`/reload-plugins`. To have Claude Code check for you, turn on auto-update for this
marketplace under `/plugin` → Marketplaces
([CLI reference](https://code.claude.com/docs/en/plugins/cli-reference),
[how plugins load](https://code.claude.com/docs/en/plugins/loading.md)).

## Codex: plugin marketplace

The Codex CLI catalog contains `voice-foundations`, with the 13 original skills.

```bash
codex plugin marketplace add RobStrayer/voice-agent-skills
codex plugin add voice-foundations@voice-agent-skills
```

Start a new Codex session after installing. To update later, run
`codex plugin marketplace upgrade voice-agent-skills` and start a new session
([Codex CLI reference](https://learn.chatgpt.com/docs/cli/reference)). Then check
that `codex plugin list` shows the new version; if not, run the `codex plugin add`
command above again. For the provider skills in Codex, use `npx skills` below.

## Any agent: `npx skills`

The [`skills` CLI](https://github.com/vercel-labs/skills) finds every skill in the
repo and installs it for Claude Code, Codex, Grok Build (formerly Cursor) and other agents it supports:

```bash
npx skills add RobStrayer/voice-agent-skills --list
npx skills add RobStrayer/voice-agent-skills --skill voice-turn-taking
```

It needs Node.js 22.20 or later and installs into the current project. Add `-g` to
install for all your projects.

## Copy a folder by hand

Clone the repo and copy the skill folders you want into your agent's skills
directory:

| Agent | Personal skills | Project skills |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/<name>/` | `.claude/skills/<name>/` |
| OpenAI Codex | `~/.agents/skills/<name>/` (older Codex versions: `~/.codex/skills/`) | `.agents/skills/<name>/` ([Codex skills docs](https://learn.chatgpt.com/docs/build-skills)) |
| Hermes Agent | `~/.hermes/skills/<name>/` | `.agents/skills/<name>/`, then run `hermes skills trust` once in that project ([Hermes skills docs](https://hermesagent.com/docs/user-guide/features/skills)) |
| Grok Build (formerly Cursor) | `~/.agents/skills/<name>/`, the one folder both its app and its terminal version read | App: `.agents/skills/<name>/`. Terminal: `.grok/skills/<name>/` ([Grok Build skills docs](https://docs.grok.com/build/agents-window/skills)) |
| GitHub Copilot | `~/.copilot/skills/<name>/` | `.github/skills/<name>/` |
| Gemini CLI | `~/.gemini/skills/<name>/` | `.gemini/skills/<name>/` |
| Google Antigravity (replacing Gemini CLI) | `~/.gemini/config/skills/<name>/` or `~/.agents/skills/<name>/` | `.agents/skills/<name>/` ([Antigravity skills docs](https://antigravity.google/docs/skills/)) |
| Devin Desktop (formerly Windsurf) | `~/.config/devin/skills/<name>/` | `.devin/skills/<name>/` (the older `.windsurf/skills/` is still read; [Devin Desktop docs](https://docs.devin.ai/desktop/devin-local/customizations)) |

```bash
git clone https://github.com/RobStrayer/voice-agent-skills.git
cp -r voice-agent-skills/plugins/voice-foundations/skills/voice-turn-taking ~/.claude/skills/
```

## Fresh copies versus snapshots

The `voice-foundations` skills are written and maintained here. The provider folders
(`livekit`, `pipecat`, `elevenlabs`, `twilio`, `cartesia`) are **dated
copies** of each vendor's official skills, pinned to the commits in
[`sources.json`](../sources.json). They don't update themselves. For the newest
version, install from the vendor's own repo; every entry in the
[catalog](catalog.md) links to it.

Provider skills describe real products and sometimes expect a vendor CLI, SDK or
MCP server. This repo supplies the instructions, not those tools, API keys or
accounts. Skills never expand what you've authorized: live calls, phone numbers
and paid API requests still need your go-ahead.

The first snapshots date to September 29, 2026. The ElevenLabs and Twilio
bundles were last refreshed on December 17, 2026, the LiveKit bundle on December
23 and the Cartesia bundle on December 29. Check the
[skill catalog](catalog.md) for each exact revision and the
[documentation review](documentation-review.md) for the sources checked.

## Runtime notes

| Collection | Prerequisites and material caveats |
| --- | --- |
| Foundations | Project files, traces, or test artifacts appropriate to the task. Current documentation access is needed for version-sensitive claims; stack selection calls for Context7, with direct official documentation when its index is missing or stale. No paid vendor runtime is required for a review. |
| LiveKit | Relevant SDK/CLI and LiveKit documentation access. Use the Docs MCP for reference material and the API MCP for production evaluations. Scheduled improvements require a separate budget, access to approved session data and a human reviewer. Simulations and operations can create billable or live resources. The building skill now defaults to LiveKit Inference rather than provider plugins (plugins only on LiveKit OSS, for models Inference does not offer, or at the user's request), and the debugger's new audio mode needs LiveKit Cloud project credentials because it speaks each turn through Inference text-to-speech. Current skills replace the older `livekit-agents` and `livekit-simulations` pack. |
| ElevenLabs | SDK/API or ElevenLabs MCP/CLI as described by the skill. Seven of the eight skills now start with a setup line telling the agent to run `npx -y @elevenlabs/cli@latest onboard init` (an unpinned vendor CLI) and follow what it prints; it signs the user in and stores an API key in a project env file. Run that step yourself or approve it explicitly, and keep the env file out of version control. The installation guides and `realtime` also point to a `setup-api-key` skill that is not bundled here. Some references show shell installers; review the current official installation method before executing them. Voice cloning/conversion and dubbing require rights to the source material. |
| Pipecat | Python project and Pipecat CLI; hosting credentials for deploy. The pinned init/deploy skills use older `pipecat-ai-cli` installation wording. Use the current CLI instructions below. |
| Cartesia | Use API access for Sonic TTS, Ink STT, voices and localization. For Managed Agents you can start in Playground Preview or sign into the hosted Cartesia MCP server to configure an agent. Work on a development copy. Check shared tools, knowledge documents and webhook destinations before changing them. Use synthetic values in mock endpoints and get approval before routing live traffic. |
| Twilio | Account/API or Twilio MCP access appropriate to the workflow. Additional Twilio skills are mentioned by name but are outside this voice subset; get them from the full upstream pack if needed. Phone numbers, outbound calls, recordings, and infrastructure changes need task-specific authorization. |

Pipecat init/deploy mention Claude-specific `AskUserQuestion`; talk expects MCP
start/speak/listen/stop tools and its own confirmations. Hosts without those tools
need an equivalent supported workflow.
Markdown format compatibility doesn't prove runtime compatibility.

Seventeen upstream skills (ten Cartesia, seven ElevenLabs) use the Agent Skills
specification's `compatibility` field;
Twilio's architect skill also uses a provider-specific `tier` field. Codex's
skill-creator validator rejects these extra fields, although all 52 headers
parse as YAML and their required names/descriptions pass the collection checks.
Upstream content is preserved. If a host requires a narrower schema, adapt a local
installation copy and retain the original snapshot and attribution here.

No install hooks, background jobs, or provider accounts are configured by this repo.
The exception to watch is upstream text: the ElevenLabs setup line asks the agent
itself to run a vendor CLI that signs in and stores an API key, so approve that
step yourself. Skills and sample commands do not expand the user's authorization.
Keep live operations within the requested account, destination, budget, and
recording scope.

## Current documentation notes

These notes qualify examples in the dated copies. They do not modify upstream
files or certify every combination of model, SDK, and transport.

### Pipecat CLI installation

The current [Pipecat CLI overview](https://docs.pipecat.ai/api-reference/cli/overview)
installs the CLI from the main package. Cloud commands need the extra dependency:

```sh
uv tool install "pipecat-ai[cli]"
# For Pipecat Cloud commands:
uv tool install "pipecat-ai[cli]" --with pipecatcloud
```

Choose the command for your task and verify the installed version and help. The
older package name in the skill snapshot does not mean its entire workflow is
obsolete. The current [init reference](https://docs.pipecat.ai/api-reference/cli/init)
still documents interactive setup and noninteractive options.

### Telephony speech and playback

[ConversationRelay](https://www.twilio.com/docs/voice/twiml/connect/conversationrelay)
exchanges transcribed caller speech and response text with your application.
[Media Streams](https://www.twilio.com/docs/voice/media-streams/websocket-messages)
exchanges audio. Pick the boundary your application needs to control.

For bidirectional Media Streams, returned `mark` messages can follow completed
playback or a `clear` operation. Correlate them with clear events before counting
audio as played. These are transport acknowledgments, not acoustic measurements
at the caller's device. ConversationRelay has its own
[interruption messages](https://www.twilio.com/docs/voice/conversationrelay/websocket-messages);
do not apply one product's message schema to the other.

### Turn taking and interrupted speech

ElevenLabs exposes separate controls for waiting through user silence, taking a
turn, and filling a delay while the LLM is still working. A soft-timeout filler
doesn't prove that the requested answer is ready. Its
[conversation-flow documentation](https://elevenlabs.io/docs/eleven-agents/customization/conversation-flow)
describes these controls. For tools, use the current
[`interruption_mode` settings](https://elevenlabs.io/docs/eleven-agents/customization/tools/tool-configuration/tool-interruptions).
The preserved skill already documents this field. Suppressing speech interruptions
doesn't prove that an external action can be rolled back.

Cartesia's [context cancellation documentation](https://docs.cartesia.ai/use-the-api/tts-websocket/contexts)
states: "Any currently generating request will continue sending responses until
completion." For an interrupted turn, your application must also discard obsolete
chunks and stop queued playback. Test that behavior on the actual transport.
[Cartesia Managed Agents](https://docs.cartesia.ai/agents/introduction) provide managed speech
orchestration ([Cartesia stops hosting Line SDK agents](https://docs.cartesia.ai/agents/migrate-from-line-sdk) on January 1, 2027; Line agents you host yourself keep working); using the standalone speech API leaves more of that work with your
application.

For LiveKit metrics, tools, and turn handling, use the dated source notes in
[latency audit](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) and
[agent evaluation](../plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md). Match
examples to the installed SDK version before copying event handlers.

### LiveKit's GPT-Live example

The `building-livekit-agents` skill sets the session model to `openai/gpt-live-1`.
OpenAI [shuts that model down](https://developers.openai.com/api/docs/deprecations)
on June 1, 2027. For a new agent, use `openai/gpt-live-1.1`, the replacement OpenAI
names. [LiveKit Inference](https://docs.livekit.io/agents/models/realtime/) lists both.

### ElevenLabs Realtime inventory command

The `realtime` skill's Step 0 inventory command quotes its file filter as
`--include='*.{ts,tsx,js,jsx,mjs,py}'`. grep's `--include` glob has no brace
expansion, and the quotes stop the shell from expanding it, so the command
searches no files and prints nothing. In a test with GNU grep 3.11, that form
missed `.ts` and `.py` files containing the search terms. Pass one quoted
`--include` per extension instead (`--include='*.ts' --include='*.tsx'` and so
on), and don't read an empty result as nothing to migrate.

### OpenAI speech and transcription model deprecations

This repo bundled OpenAI's `speech` and `transcribe` skills (the
`voice-openai-speech` plugin) until version 1.5.2. They were removed on December 23,
2026. OpenAI has marked [their source repository](https://github.com/openai/skills)
as deprecated, and its [deprecations page](https://developers.openai.com/api/docs/deprecations)
ends every model they use.

- **Text to speech.** `tts-1`, `tts-1-hd` and `gpt-4o-mini-tts` stop on January 6,
  2027. The listed replacement, `gpt-realtime-2.1-mini`, does not work with the
  Audio speech endpoint that the skill's script calls, so a new model name alone
  does not fix it. The code has to move to the Realtime API or to another
  [text-to-speech provider](landscape.md#e-low-latency-text-to-speech).
- **Transcription.** `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` and
  `gpt-4o-transcribe-diarize` stop on February 26, 2027. OpenAI names
  `gpt-live-transcribe` or `gpt-transcribe` instead.

If you installed the plugin, remove it with
`claude plugin uninstall voice-openai-speech@voice-agent-skills`.

## Refreshing a snapshot

Use `sources.json` to identify the exact upstream revision. Inspect a proposed
upstream diff, retain licenses and notices, update the affected checksums, and
rerun `python scripts/verify.py`. A current provider API can outpace a skill
snapshot; validate relevant behavior against official docs before live operation.

The [maintenance procedure](maintenance.md) covers source refreshes, new entries,
and checks required before publishing an update.
