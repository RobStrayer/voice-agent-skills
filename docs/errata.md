# Provider skill errata

The provider skills under `skills/<provider>/` are dated, byte-for-byte copies of each
provider's own repository. They are never edited here, so a fix to a copied file
lives on this page instead. Read the note for a skill before you copy its code or
follow its advice. Each note says what is wrong, what to do instead and where the
current vendor documentation says so.

Checked December 15, 2026 (America/New_York). [`errata.json`](../errata.json)
lists the same notes, the copied files they cover and the model shutdown dates.
`scripts/verify.py` fails when a copied file names a model on that list without a
note here, or when a listed shutdown date passes before this page is updated.
Problems that belong upstream are also drafted as "Upstream report" issues in
this repository so they can be filed with the provider.

The provider-neutral skills in [voice-foundations](../plugins/voice-foundations/README.md)
cover the same ground without vendor code. Pair each provider skill with the
foundations skill named in its note.

## OpenAI

Reported for upstream in [issue #29](https://github.com/RobStrayer/voice-agent-skills/issues/29).

### OpenAI speech default model shuts down January 6, 2027

Files: `skills/openai/speech/SKILL.md`, `scripts/text_to_speech.py`, `references/audio-api.md`, `references/cli.md`.

The speech skill and its script default to `gpt-4o-mini-tts-2025-12-15` and also
document `tts-1` and `tts-1-hd`. OpenAI's
[deprecations page](https://developers.openai.com/api/docs/deprecations) removes all
three (and `gpt-4o-mini-tts`, `gpt-4o-mini-tts-2025-03-20`) from the API on
**January 6, 2027**. The listed replacement, `gpt-realtime-2.1-mini`, is a Realtime API
model. OpenAI's [text to speech guide](https://developers.openai.com/api/docs/guides/text-to-speech)
says it "isn't a supported model for `/v1/audio/speech`", so changing the model name
in the script won't keep it working: the script calls `client.audio.speech`.

What to do:

- Until January 6, 2027 the script works as written. Don't build anything new on it.
- After that date, generate speech through a Realtime API session with
  `gpt-realtime-2.1-mini` (see OpenAI's Realtime guide), or use another provider's
  speech API from the [catalog](catalog.md). Treat the bundled script as removed.
- If a host has already installed this skill, tell the agent not to run
  `text_to_speech.py` after the shutdown date.

### OpenAI transcription models shut down February 26, 2027

Files: `skills/openai/transcribe/SKILL.md`, `scripts/transcribe_diarize.py`, `references/api.md`.

The transcribe skill defaults to `gpt-4o-mini-transcribe` and uses
`gpt-4o-transcribe-diarize` for speaker labels. Both shut down on **February 26, 2027**
(deprecations page). OpenAI's [file transcription guide](https://developers.openai.com/api/docs/guides/speech-to-text)
recommends `gpt-transcribe` for recordings and `gpt-live-transcribe` for live audio, and
marks its speaker-label examples as using deprecated models. The script ties `diarized_json` output and known-speaker references to
`gpt-4o-transcribe-diarize`, so speaker labels stop working at the shutdown even if
you switch the default to `gpt-transcribe` for plain text. As of this check OpenAI
lists no diarizing successor on the same endpoint, so plan a replacement for
speaker labels before that date.

### OpenAI speech: keep your Codex approval settings

The Codex network note recommends `approval_policy = "never"`, `network_access = true` and
`--ask-for-approval never` so the script can reach the API. That turns off approvals for
everything the agent does in the session, not only the speech request.

Keep your usual sandbox and approval settings. Approve the one network call when Codex
asks, or allow network access for a single run you start yourself. Don't change your
global Codex configuration for this skill.

### OpenAI scripts: speaker audio, output paths, file size and retry waits

These are in the copied `speech` and `transcribe` scripts. Each is minor, and [docs/usage.md](usage.md) already warns about the first two.

- **Dry runs print personal data.** `transcribe_diarize.py --dry-run` prints the request it would send, including each known-speaker clip as a base64 data URL and your prompt, and the speech script's dry run prints the source text and instructions. Don't run dry runs where terminal output is logged or shared. The clips are also uploaded on a real run: use them only with the speakers' consent and delete them when the job ends.
- **Output paths are not contained.** `text_to_speech.py` creates the parent folders and writes wherever `--out` points. Pass a path inside your project; don't build it from user input.
- **The 25 MB limit only warns.** `transcribe_diarize.py` prints a warning for a file over 25 MB and then sends it anyway, so the API rejects it. Split or compress long recordings first.
- **Fractional retry waits are cut short.** The retry-after pattern in `text_to_speech.py` is a raw string with a doubled backslash, so it matches a literal backslash: "retry after 2.5" waits 2 seconds, not 2.5. Add a little slack to any retry loop you build on it.


## ElevenLabs

Reported for upstream in [issue #28](https://github.com/RobStrayer/voice-agent-skills/issues/28).

### ElevenLabs agents: retired and retiring model names

Files: `skills/elevenlabs/agents/SKILL.md` (supported LLM table) and
`references/agent-configuration.md`.

- `gemini-4-argon` is deprecated by Google effective December 15, 2026, and requests
  are routed to `gemini-4-carbon` ([Gemini deprecations](https://ai.google.dev/gemini-api/docs/deprecations)).
  Pick a current Google model instead.
- `gpt-4o`, `gpt-4o-mini`, `gpt-4.1` and `gpt-4.1-mini` shut down on **January 14, 2027**; OpenAI
  lists `gpt-6-luna` as the replacement ([OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)).

Check ElevenLabs' current model list in the agent settings before you choose, because
the list in the copy is dated.

### ElevenLabs realtime: OpenAI model names in the migration guide

Files: `skills/elevenlabs/realtime/SKILL.md` and `references/session-config.md`.

These OpenAI names are the "before" side of a migration, so the skill keeps them in
its search pattern and its sample session. `gpt-4o-realtime-preview` was shut down on
**May 7, 2026** (replacement `gpt-realtime-1.5`), and `gpt-realtime` shuts down on
**January 20, 2027** (replacement `gpt-realtime-2.1`). Search for them to find old code;
don't copy them into new code.

### ElevenLabs setup: approve the CLI sign-in yourself

Seven of the eight skills open with a setup line that tells the agent to run
`npx -y @elevenlabs/cli@latest onboard init`. That downloads whatever CLI version is
newest, signs in and stores an API key for the project. The `realtime` skill instead
points to a `setup-api-key` skill that isn't in this bundle.

Run that step yourself, or approve it when the agent asks. Pin a CLI version you have
checked (`npx -y @elevenlabs/cli@<version> onboard init`) rather than `@latest`, or set
`ELEVENLABS_API_KEY` in the environment yourself. Never paste a key into the chat.

### ElevenLabs widget and Speech Engine: sign users in before minting tokens

The token and signed-URL endpoints in `widget-embedding.md` and the Speech Engine
skill mint a credential for any request. Anyone who finds the endpoint can start paid
sessions with your agent.

Before minting: require a signed-in user or a bot check, confirm that user may use
this agent, rate-limit by user and IP, send `Cache-Control: no-store` and never log the
credential. Give public demos their own low-privilege agent and quota. The
[security guide](../plugins/voice-foundations/skills/voice-agent-security/references/security-guide.md)
covers token minting for LiveKit, ElevenLabs and OpenAI.

### ElevenLabs tools: check who owns the record, and render results safely

The server-tool examples send a service credential (`Authorization: Bearer {{ORDER_API_KEY}}`),
which proves the request came from your agent. They don't prove the caller owns the
order. A spoken order ID then works like a password anyone can guess.

- Bind each lookup to a verified caller (a signed-in user, or a verification step on
  the call) and scope the query to that customer. Return only the fields the agent
  needs, and give the same answer for "not found" and "not yours".

The client-tool examples put tool output straight into the page
(`modal.innerHTML = await fetchProductCard(productId)`), navigate to a model-chosen path
(``window.location.href = `/${page}` ``, where `/evil.com` becomes `//evil.com`) and write any
`localStorage` key. A prompt-injected agent can use those.

- Build DOM nodes from typed data instead of `innerHTML`. Map route names to a fixed
  list of destinations. Allowlist storage keys and values. Ask for a confirmation in
  your own UI before anything consequential.

### ElevenLabs: don't print tokens or transcripts

Some examples print session credentials and transcripts, for example
`print(session.token, session.conversation_id)` in the agents skill. Logs keep them.

Log status and error codes only. Keep tokens in memory for the session. Show
transcripts only in a UI the user is allowed to see, under a retention policy.

### ElevenLabs widget: pin the embed script

The widget snippet loads `https://unpkg.com/@elevenlabs/convai-widget-embed` with no
version and no `integrity` attribute, so every page load runs whatever version is newest.

Pin a version in the URL and add a Subresource Integrity hash with
`crossorigin="anonymous"`, or serve a copy you've reviewed from your own site.

### ElevenLabs text to speech: the raw response accessor

"Tracking Costs" calls `client.text_to_speech.convert.with_raw_response(...)`. In the
ElevenLabs Python SDK 2.83.0, `with_raw_response` is a property of the text-to-speech
client, not of `convert`, so that line fails. Use
`client.text_to_speech.with_raw_response.convert(...)` and read the headers from the
result.

The server-side speech-to-text example installs and imports `pydub`. Python 3.13
removed the `audioop` module that `pydub` needs, so on 3.13 or later install
`audioop-lts` as well or decode the audio another way.

This ElevenLabs snapshot (`19f67eb4`) was one commit behind upstream `main` on
December 15, 2026, and the Cartesia snapshot (`fc04c794`) two commits behind. The weekly
upstream check refreshes them; until then, compare with upstream before you copy code.

### ElevenLabs outbound calls: confirm the person before account details

The batch example calls a "payment-reminder-agent", passes each person's balance into
the call, records it, and opens with "a friendly reminder about your account" before
any check that the right person answered. A family member or someone with a
reassigned number would hear that the person owes money. For a third-party debt
collector that can be a prohibited disclosure.

- Confirm you reached the right person before any account detail.
- Name the business and say the caller is an AI in the opening.
- Keep voicemail free of balances and account details.
- Give the person a way to refuse recording (see the Twilio note below).
- Run each planned call through
  [`predial_gate.py`](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md#pre-dial-check);
  its fixtures include this wrong-person case. Collections calls need a plan reviewed by
  counsel first.

### ElevenLabs latency figures and large skill files

- **Latency.** The copied text-to-speech and agents files list `eleven_flash_v2_5` and `eleven_flash_v2` at about 75 ms. ElevenLabs's models page now lists Flash v2.5 at about 100 ms, the same as Eleven v4 Turbo ([models](https://elevenlabs.io/docs/models), checked December 15, 2026). Plan on about 100 ms of model time, before network and playback.
- **Size.** The agents skill's `SKILL.md` is about 700 lines (37 KB), above the Agent Skills guidance of under 500 lines. It loads in full when the skill triggers, so install it only where you build ElevenLabs agents.

## Twilio

Reported for upstream in [issue #27](https://github.com/RobStrayer/voice-agent-skills/issues/27).

### Twilio recordings: keep card numbers away from the agent and the transcript

File: `skills/twilio/twilio-call-recordings/SKILL.md` (PCI DSS paragraph).

The skill says "If collecting verbally, pause recording for the duration." Pausing a
recording is a recording control. It is not a way to take card numbers. When an AI
agent, speech-to-text or a call transcript is on the call, the spoken digits still
reach the speech service, the language model and its logs, whether or not the
recording is paused.

What to do:

- Collect card data with Twilio's [`<Pay>`](https://www.twilio.com/docs/voice/twiml/pay) verb or
  a payment provider's DTMF capture, so the digits go straight to the processor and
  the agent, speech-to-text and language model are out of the audio path for that
  step.
- Never ask the caller to say card numbers to the agent, and never let the language
  model see or log them. Twilio's own architect skill in this bundle says the same.
- Keep pause and resume for what they are: limiting what the recording holds.
- PCI Mode is account-wide and can't be turned off. Use a sub-account if only some
  calls need it (the skill says this correctly).

Pair with [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md)
and [voice-data-capture](../plugins/voice-foundations/skills/voice-data-capture/SKILL.md).

### Twilio outbound: AI-voice sales calls need written consent

File: `skills/twilio/twilio-voice-outbound-calls/SKILL.md` (description and safety note).

The skill is described for "sales dialers" and sums up the TCPA as "obtain prior
express consent". For telemarketing calls that use an artificial or prerecorded
voice, [47 CFR 64.1200(a)(2) and (a)(3)](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-L/section-64.1200)
require prior express **written** consent, and the FCC's
[Declaratory Ruling 24-17](https://www.fcc.gov/document/fcc-confirms-tcpa-applies-ai-technologies-generate-human-voices)
holds that AI-generated voices are artificial voices. 64.1200(b)(1) also requires the
message to identify the business at the start. The 8 a.m. to 9 p.m. recipient-local
window is the federal floor; some states are stricter.

What to do:

- Don't dial an AI or prerecorded sales call without signed written consent that
  names the seller and covers an automated or AI voice.
- Name the business and say the caller is an AI at the start, and offer the opt-out.
- Run every planned call through the fail-closed pre-dial check in
  [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md#pre-dial-check):
  `python3 scripts/predial_gate.py call.json` blocks the call when consent, the
  do-not-call scrub, the calling window, the opening, the wrong-party check or the
  recording refusal branch is missing.

Not legal advice. Confirm the plan with counsel for each place you call.

### Twilio ConversationRelay: message types and fields

File: `skills/twilio/twilio-voice-conversation-relay/SKILL.md` (WebSocket message tables and CANNOT list).

Checked against Twilio's [ConversationRelay WebSocket messages](https://www.twilio.com/docs/voice/conversationrelay/websocket-messages)
page:

| The skill says | Twilio's page says |
| --- | --- |
| First message is `connected` with `callSid`, `streamSid` | First message is `setup` with `sessionId`, `callSid`, `from`, `to`, `direction`, `customParameters` and more |
| Inbound `interrupt` has no fields | It carries `utteranceUntilInterrupt` and `durationUntilInterruptMs` |
| You can send an `interrupt` message | There is no outbound `interrupt`. Outbound types are `text`, `play`, `sendDigits`, `language`, `config`, `hints`, `end` |
| `end` takes `reason` | `end` takes `handoffData`, a string passed to the `<Connect>` action URL |
| Twilio won't play audio until it sees `last: true` | Twilio recommends streaming tokens as soon as they are available; `last` marks the final token of the turn |
| No mid-session changes except language; no automatic reconnection | `config` messages change language and session settings mid-call, and `applicationReconnect="true"` reconnects a dropped WebSocket |

Use the interrupt's `utteranceUntilInterrupt` to trim the conversation history to what
the caller actually heard. Handle `setup` before the first `prompt`, and read
`connectionType` when reconnection is on.

### Twilio ConversationRelay: validate the WebSocket signature

File: `skills/twilio/twilio-voice-conversation-relay/SKILL.md` (Python and Node.js servers).

The sample servers accept any WebSocket connection. Twilio's message page says:
"Your WebSocket server must validate incoming messages from Twilio using the
`X-Twilio-Signature` header." Anyone who finds the URL could otherwise send fake
`prompt` messages to your language model and its tools.

What to do:

- On the WebSocket upgrade request, validate `X-Twilio-Signature` with the Twilio helper
  library's request validator and your auth token, against the exact `wss://` URL
  Twilio connected to. Reject the upgrade when it fails.
- After `setup`, check that `callSid` and `accountSid` match a call you started or
  accepted, and bind the session to that call. Drop messages for any other call.
- Keep the auth token server-side and out of logs.

Pair with [voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md).

### Twilio recordings: validate and correlate status callbacks

The skill says to validate `X-Twilio-Signature` on recording callbacks, but the
example right below it stores `RecordingUrl` and the other form fields without doing
so.

In the handler: validate the signature first, using the exact public URL and all
posted parameters. Check that the call and recording belong to your account and to a
call you have on record. Ignore repeated callbacks. Build the media URL from the
validated recording SID and Twilio's API origin, never from the posted URL.

### Twilio recordings and outbound: let people refuse recording

The recording examples announce "This call may be recorded" and start recording at
once, and the outbound example sets `record=True`. None of them offers a way to
refuse.

Keep the announcement: under Washington's rule (RCW 9.73.030) a recorded announcement
counts as consent, and the
[legal guide](../plugins/voice-foundations/skills/voice-phone-compliance/references/legal-requirements-guide.md)
defaults to announcing and then stopping on objection. Add the stop: when the caller
objects, pause or stop the recording (or end the call) and log it. All-party-consent
states may need more than an announcement; follow the legal guide for each state.

### Twilio recordings and architect: PCI Mode, deletion and consent claims

- The recordings skill says something stays true "even after PCI is disabled", and a
  few lines later that PCI Mode can't be reversed. Treat PCI Mode as permanent for
  the account, which is what Twilio's documentation says.
- `recording.delete()` is labeled GDPR erasure. Deleting the recording doesn't delete
  transcripts, Voice Intelligence results, your own copies, logs or vendor copies.
  Erasure has to cover every store.
- The architect skill gives a blanket rule of explicit consent in the EU and "7
  attempts per debt per 7-day window". The EU rule depends on the country and the
  legal basis, and the Regulation F limit is a rebuttable presumption for debt
  collectors, not a flat cap for every caller. Check each claim for your
  jurisdiction and industry in the
  [compliance skill](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md).

### Twilio conference calls: build TwiML with the SDK and own the destinations

The skill warns "Never interpolate untrusted user input into inline twiml=" and then
builds inline TwiML strings with `{conference_name}` in several examples.

Build TwiML with the helper library (`VoiceResponse`), not f-strings. Take conference
names, participants and transfer numbers from your own server-side routes or an
allowlist, not from the model or the caller. Turn on only the geographic permissions
you need, and cap transfers, call length and spend per call. The same applies to the
transfer destinations in Cartesia's tools skill.

### Twilio TwiML: validate webhook signatures

The TwiML skill lists "Public HTTPS URL" as the requirement for webhooks but doesn't
validate `X-Twilio-Signature`. Anyone can then post a fake call to your handlers.

Validate the signature on every voice, fallback, action and status route with the
helper library's validator, and reject the request when it fails. Sign against the
public URL Twilio called: behind a proxy, rebuild it from your configured hostname or
trusted forwarding headers.

### Twilio examples: use your own test numbers

The copied outbound, recordings and TwiML examples dial `+15558675310` and call from `+15017122661` (Twilio's documentation sample). `+1 555 867 5310` is not in the 555-0100 to 555-0199 range set aside for fiction, so it may belong to someone. Replace both with a number you own and a phone you can answer before you run any example, and never point an example at a number you got from a document.

## Cartesia

Reported for upstream in [issue #30](https://github.com/RobStrayer/voice-agent-skills/issues/30).

### Cartesia endpoints and webhooks: verify the caller before personal context

The endpoints skill keys transfer context on a value the caller gives, and the
webhooks skill looks up a record by the `from` number to personalize the greeting.
Caller ID can be spoofed and callers can give someone else's value.

Use those values only to find candidate records. Greet generically until the caller
is verified. Pass context through a short-lived, single-use reference held on your
server and bound to the verified person. The skill's delete-after-read advice is good;
keep it.

### Cartesia tools: fixed destinations and safe rendering

Transfer targets and client actions in the tools skill can come from the model. Map
each to a fixed, server-owned list of destinations, and render tool output as data,
not HTML. See the ElevenLabs tools and Twilio conference notes above for the same
pattern.

### Cartesia migration: keep the export private

The copied `cartesia-agents-migrate-from-elevenlabs` skill saves the ElevenLabs agent export to a local file next to the project, and can write `migration-report.md` beside it. An export holds the agent's prompt, tool URLs and sometimes secrets or customer details. Keep it outside the repository (this repo's `.gitignore` ignores `exports/`, recordings and transcripts), delete it after the migration, and don't pass its values as command-line arguments, which shell history keeps. The data-capture read-back checker takes `--stdin` for the same reason.

## LiveKit

Reported for upstream in [issue #32](https://github.com/RobStrayer/voice-agent-skills/issues/32).

### LiveKit: keep transcripts and audio minimal

The operating, evals and scenario skills describe keeping transcripts and audio for
evaluation and debugging, with no redaction or retention guidance.

Use synthetic test callers by default. Before you capture or export real calls,
decide which fields you keep and why, what the vendor's terms allow, encryption,
who can read it, and when it is deleted. Redact card numbers, health details and
identifiers. For security scenarios, assert on backend state (what the tool did),
not only on the transcript. See
[voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md).

## Pipecat

Reported for upstream in [issue #31](https://github.com/RobStrayer/voice-agent-skills/issues/31).

### Pipecat talk: who can speak commands

The talk skill runs a voice session over the Pipecat Playground, a Daily room or a
phone call, lets the voice ask the coding agent to edit files and run commands, and
asks for confirmation only by voice on the same channel. Anyone who can join that
room or call that number can give commands.

Use a private transport that only you can join. Approve file edits and commands in
the coding agent's own UI, not by voice. Stop taking commands if you can't be sure
who is speaking.

### Pipecat init and deploy: CLI package and host-specific questions

Both skills tell you to install `pipecat-ai-cli`. The current
[Pipecat CLI docs](https://docs.pipecat.ai/api-reference/cli/overview) install
`uv tool install "pipecat-ai[cli]"` (add `--with pipecatcloud` for Cloud commands).
They also rely on Claude Code's `AskUserQuestion` tool; in other hosts, answer the
same questions in chat.

### Pipecat deploy: keep secrets and recordings out of the image

The deploy skill checks the Dockerfile and lock file and mentions `.dockerignore`
only for the 500 MB image limit.

Add a `.dockerignore` that excludes `.env` files, keys, recordings, transcripts and test
fixtures with real data. Pass only the named secrets the bot needs, and don't print
them in deploy output.

## All provider skills

### Short skill names can collide

Several provider skills have generic names: `init`, `deploy`, `talk`, `speech`,
`transcribe`, `agents`, `realtime`. Plugin installs namespace them
(`/voice-pipecat:init`), so they're safe there. With `npx skills` or a hand copy into a
shared skills folder they can clash with other skills or a host's built-in commands.
Prefer the plugin install for provider skills, and copy by hand only the ones you
need.

### Where the security, compliance and data-capture checks apply

The provider skills don't mention the foundations skills that check their riskiest
steps. Use this map:

| When a provider skill... | Also use |
| --- | --- |
| takes speech, keypad digits, caller ID or SIP headers as input | [voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md) |
| calls a tool, looks up a customer or reads a knowledge base | [voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md), [voice-data-capture](../plugins/voice-foundations/skills/voice-data-capture/SKILL.md) |
| dials out, records, or keeps transcripts | [voice-phone-compliance](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) |
| collects phone numbers, codes, dates or card details | [voice-data-capture](../plugins/voice-foundations/skills/voice-data-capture/SKILL.md) |
| mints a browser token or exposes a public agent | [voice-agent-security](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md) |
