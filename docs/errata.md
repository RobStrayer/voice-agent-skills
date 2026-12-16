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

## ElevenLabs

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

## Twilio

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
