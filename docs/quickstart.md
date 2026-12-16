# Quickstart: your first voice agent skill

[Home](../README.md) / Quickstart

Install the skills, run a booking flow offline, then have your coding agent build a
real one. Plan on about 15 minutes for the first three steps; the build takes
longer and depends on the stack you pick.

## Before you start

- A coding agent that loads skills: Claude Code or the Codex CLI for the plugin
  install, or any host that supports the open skills format
  ([install guide](usage.md)).
- Python 3.9 or later, for the offline starter and the skill scripts.
- For step 4 only: an account with one provider (for example LiveKit, Pipecat
  Cloud, ElevenLabs or Twilio) and its API key in your environment. Never paste a
  key into the chat.

## 1. Install the foundations and one provider bundle

In Claude Code:

```text
/plugin marketplace add RobStrayer/voice-agent-skills
/plugin install voice-foundations@voice-agent-skills
/plugin install voice-livekit@voice-agent-skills
```

In the Codex CLI, add the marketplace first, then install `voice-foundations`:

```text
codex plugin marketplace add RobStrayer/voice-agent-skills
codex plugin add voice-foundations@voice-agent-skills
```

Then add one provider skill
with `npx skills add RobStrayer/voice-agent-skills --skill <name>`. Start a new
session afterward. Check the [provider skill errata](errata.md) for the bundle you
chose.

## 2. Run the offline booking starter

```bash
git clone https://github.com/RobStrayer/voice-agent-skills
cd voice-agent-skills
python3 examples/booking-starter/booking.py
python3 examples/booking-starter/booking.py --selftest
```

You should see the agent read "Tuesday at 10 am" back, write one booking after the
"yes", and a `PASS` line. The [starter](../examples/README.md) shows the rules every
voice agent needs before speech is involved: book only slots you offered, read back
before you write, and don't count a "yes" to a read-back the caller interrupted.

## 3. Ask a skill a question about it

With the foundations installed, try:

> Use voice-data-capture to review examples/booking-starter/booking.py. Which
> spoken answers would still book the wrong slot? Add a failing test first.

The agent should name the skill it used and add a test before changing code.

## 4. Build the real thing

> Use voice-stack-selection to pick a stack for a phone booking agent that books
> slots from my calendar. Then use the provider skill to build it, keeping the
> booking-starter tests passing.

## If it doesn't work

| Symptom | Usual cause | Fix |
| --- | --- | --- |
| The agent ignores the skill | The host didn't match your request to the skill's description | Name the skill in the prompt, and start a new session after installing |
| A provider skill asks to run a CLI that signs in | The upstream setup step | Approve or run it yourself; see the [errata](errata.md#elevenlabs-setup-approve-the-cli-sign-in-yourself) |
| A model name is rejected | The copy names a model the provider has retired | Check the [errata](errata.md) for the replacement |

Next: [build your first voice agent](getting-started.md) for the full path from a
browser demo to a phone number.
