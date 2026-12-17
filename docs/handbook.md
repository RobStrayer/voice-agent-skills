# Build the conversation, end to end

[Home](../README.md) / Engineering handbook

Follow a call from the first sound at the microphone to a confirmed result.
Each chapter explains the problem, works through an example or a decision, and
gives you checks to run on a real project.

**[01 Design](#01-design-the-system)** · **[02 Listen and respond](#02-listen-and-respond)** ·
**[03 Act and connect](#03-act-and-connect)** · **[04 Operate and verify](#04-operate-and-verify)**

Source review dates and version qualifications live in each guide.
**Guide** links teach the topic; **Skill** links give a coding agent its working instructions.
New to voice agents? Read [getting started](getting-started.md) first. For one call
followed end to end, read [how a voice call really works](walkthrough.md).

## 01 Design the system

**Start with responsibilities.** Decide who owns the audio, the turn, the action,
and the recovery before committing to a provider.

| Work area | What you'll work through | Open |
| :--- | :--- | :--- |
| **Architecture** | Speech paths, hosting, transport, capacity, cost, and a worked appointment-system decision | [Guide](../plugins/voice-foundations/skills/voice-stack-selection/references/architecture-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md) |
| **Conversation and accessibility** | Useful questions, narrow repairs, confirmations, and supported alternatives to speech | [Skill and checklist](../plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) |
| **Cost** | Per-minute cost from phone, speech, model and server prices, with stress cases | [Skill and estimator](../plugins/voice-foundations/skills/voice-cost-estimation/SKILL.md) |

![Audio, call control, and business actions have separate owners and evidence.](../plugins/voice-foundations/skills/voice-stack-selection/assets/voice-system-map.svg)


**Leave with:** a stack choice, who owns each part, and what would make you change
your mind.

## 02 Listen and respond

**Preserve the caller's words and their chance to finish.** Capture quality,
turn decisions, recognition, and playback influence one another.

| Work area | What you'll work through | Open |
| :--- | :--- | :--- |
| **Turn taking and interruptions** | Hesitation, overlapping speech, false interruptions, response cancellation, and safe recovery | [Guide](../plugins/voice-foundations/skills/voice-turn-taking/references/turn-taking-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-turn-taking/SKILL.md) |
| **Noise and echo** | Processing owners, endpoint echo references, quiet speech, and paired audio tests | [Guide](../plugins/voice-foundations/skills/voice-audio-frontends/references/audio-frontends-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-audio-frontends/SKILL.md) |
| **Recognition** | Interim revisions, critical fields, language variation, and transcript finality | [Guide](../plugins/voice-foundations/skills/voice-speech-pipeline/references/speech-pipeline-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) |
| **Synthesis and playback** | Phrase boundaries, pronunciation, queued audio, final flushes, and stale speech | [Guide](../plugins/voice-foundations/skills/voice-speech-pipeline/references/speech-pipeline-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-speech-pipeline/SKILL.md) |

![Turn commitment moves from listening to a candidate end before responding. An eligible interruption yields old output; business actions keep a separate lifetime.](../plugins/voice-foundations/skills/voice-turn-taking/assets/turn-controller.svg)


<details>
<summary>See where the echo reference belongs</summary>

![The rendering endpoint feeds its playback reference into capture processing. Optional server enhancement does not automatically receive that reference.](../plugins/voice-foundations/skills/voice-audio-frontends/assets/echo-processing.svg)

[Walk through the noisy-laptop example →](../plugins/voice-foundations/skills/voice-audio-frontends/references/audio-frontends-guide.md)

</details>

<details>
<summary>See how streaming chunks and barge-in cancellation fit together</summary>

![Four stages overlap going forward: speech-to-text sends words while the caller is still talking, the language model streams its reply in short phrases, speech synthesis starts on the first phrase, and small chunks of audio play as they arrive. When the caller interrupts, three things are cancelled together, drawn in the order the caller notices them: flush the queued audio, close the speech synthesis stream, cancel the model's reply. Actions already sent to another system keep running, so check their status separately.](../assets/diagrams/streaming-pipeline.svg)

[Open the speech pipeline engineering guide →](../plugins/voice-foundations/skills/voice-speech-pipeline/references/speech-pipeline-guide.md)

</details>

**Leave with:** a trace of what happened and when, the audio format each step
expects, and a test set with quiet speech, pauses, corrections and both sides
talking at once.

## 03 Act and connect

**Make the spoken promise match the real outcome.** A stopped sentence, an
accepted request, and a completed business action are different evidence.

| Work area | What you'll work through | Open |
| :--- | :--- | :--- |
| **Names, numbers, and emails** | Asking, reading back, validating and storing caller details before anything is written | [Skill and read-back script](../plugins/voice-foundations/skills/voice-data-capture/SKILL.md) |
| **Tools, transactions, and handoffs** | Lost responses, idempotency, corrected intent, action ledgers, and ownership | [Guide](../plugins/voice-foundations/skills/voice-conversation-design/references/transactions-and-handoffs.md) · [Skill](../plugins/voice-foundations/skills/voice-conversation-design/SKILL.md) |
| **Telephony and call control** | Signaling versus media, codecs, DTMF, transfers, webhook evidence, and cleanup | [Guide](../plugins/voice-foundations/skills/voice-call-reliability/references/telephony-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) |
| **Phone rules** | Consent, AI disclosure, do-not-call lists, calling hours, recording consent, caller ID and spam labels | [Legal guide](../plugins/voice-foundations/skills/voice-phone-compliance/references/legal-requirements-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-phone-compliance/SKILL.md) |

![A caller correction stops old playback while the first booking action remains pending. Its eventual result must be reconciled before acting on the corrected request.](../plugins/voice-foundations/skills/voice-conversation-design/assets/interrupted-action.svg)


<details>
<summary>See a handoff that preserves the caller on failure</summary>

![A recoverable handoff verifies acceptance and connected parties before retiring only the bot. Unconfirmed outcomes return to a supported fallback.](../plugins/voice-foundations/skills/voice-call-reliability/assets/recoverable-handoff.svg)

[Compare transfer choices and failure paths →](../plugins/voice-foundations/skills/voice-call-reliability/references/telephony-guide.md)

</details>

**Leave with:** clear states for actions still in progress, someone who owns
checking what really happened, and a way to get the caller back on track after
every failed handoff.

## 04 Operate and verify

**Test the whole path the caller uses.** A fast model, a connected socket, and
a successful text simulation each prove only part of it.

| Work area | What you'll work through | Open |
| :--- | :--- | :--- |
| **Production operations** | Admission, warm capacity, graceful draining, dependency failure, and cost boundaries | [Guide](../plugins/voice-foundations/skills/voice-call-reliability/references/production-operations-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-call-reliability/SKILL.md) |
| **Latency and media debugging** | Compatible clocks, first useful speech, buffering, one-way audio, and stale output | [Latency skill](../plugins/voice-foundations/skills/voice-latency-audit/SKILL.md) · [Media skill](../plugins/voice-foundations/skills/voice-media-debugging/SKILL.md) |
| **Evaluation and release** | Conversation, tools, audio, transport, failure, and lifecycle evidence | [Skill and test matrix](../plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md) |
| **Security** | Prompt injection by voice, key handling, caller identity, toll fraud, and red-team scripts | [Guide](../plugins/voice-foundations/skills/voice-agent-security/references/security-guide.md) · [Skill](../plugins/voice-foundations/skills/voice-agent-security/SKILL.md) |

| Ask before shipping | Evidence to keep |
| :--- | :--- |
| Did the right thing happen? | Expected and observed tool outcomes; final application state |
| Could the caller follow the conversation? | Delivered audio, interruptions, repairs, and human listening |
| Does the session recover? | Failed starts, disconnects, transfers, pending actions, and cleanup |
| What changed under load? | Comparable traffic, resource use, failure counts, and latency distributions |

![An illustrative timeline of one reply: the turn is committed at 260 ms, the first phrase is ready at 720 ms, playback starts at 1,060 ms and useful words are heard at 1,120 ms.](../assets/diagrams/latency-budget.svg)

![Four testing layers drawn as a ladder, cheapest at the bottom and most realistic at the top: logic checks with no audio on every edit, in milliseconds; replay of recorded audio on every pull request, in seconds; simulated calls with many turns before merge, in minutes; and real phone calls as canary and live checks. Report results by caller group, not as one average.](../assets/diagrams/evaluation-layers.svg)

### When a booking looks like a failed call

A caller accepts Tuesday at ten. The evaluator marks the call as a failure
because the caller never heard the time. Should the agent try booking again?

![A fictional booking saves once. The agent generates a full confirmation, but the call ends after the caller hears “You’re booked.” The appointment exists and the read-back is incomplete.](../assets/diagrams/booking-evidence.svg)

Check the booking record first. In this case the write succeeded, so another
attempt could create a duplicate. The generated reply includes the time, but
the caller-side playback ends before it. Score the booking and the read-back
separately. If all you have is generated text, mark delivery **unknown**.

Turn that distinction into a regression test. Use a fake calendar, end playback
after two words, then reconnect the same caller in the test. Expect one saved
appointment and a fresh read-back of the existing time. Run it again with full
playback. Only the delivery result should change.

For production scoring, see the [LiveKit evaluation skills](catalog.md#livekit)
and [Cartesia metrics](catalog.md#cartesia). For the case where the booking
service never replies, see [transactions and handoffs](../plugins/voice-foundations/skills/voice-conversation-design/references/transactions-and-handoffs.md).

<details>
<summary>See the trust boundaries in a live voice call</summary>

![Two zones split by a trust boundary. Everything from the caller side is untrusted: speech and background audio, caller ID and keypad digits, and documents and webhook data. All of it flows into the model, which can only propose an action. Below the boundary, trusted server code decides, with four checks: verified identity, allowlists and spending caps, explicit confirmation, and redaction in logs.](../assets/diagrams/voice-trust-boundaries.svg)

[Open the voice agent security guide →](../plugins/voice-foundations/skills/voice-agent-security/references/security-guide.md)

</details>

**Leave with:** a release test set you can repeat, and a written list of what you
haven't checked.

---

[Choose a skill](catalog.md) · [Find runtime components](resources.md) ·
[Installation](usage.md) · [Glossary](glossary.md) · [Source review](documentation-review.md) · [Back to home](../README.md)
