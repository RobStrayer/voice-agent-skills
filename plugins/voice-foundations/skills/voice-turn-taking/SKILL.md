---
name: voice-turn-taking
description: Design, debug, and tune voice-agent turn boundaries and interruptions. Use for callers being cut off, slow endpointing, ignored corrections, backchannels stopping speech, unstable streaming transcripts, or audio and tool state diverging after barge-in.
license: MIT
---

# Voice turn taking

## First 10 minutes

1. Trace one failed turn before tuning: speech activity, transcript revisions, completion decision, user-turn commit, generated and played output, interruption decision and tool outcome ([turn-taking guide](references/turn-taking-guide.md)).
2. Separate voice activity detection from the end-of-turn decision and from interruption eligibility.
3. Test short corrections, backchannels, hesitation and the target languages on the same labeled cases.
4. On an accepted interruption, follow the five steps in the guide: invalidate the reply ID, stop playback and flush, close the speech stream, cancel the reply, trim history to what was heard.
5. Change the smallest thing the trace supports, and compare false cutoffs as well as delay.

Example prompt:

> Callers get cut off when they pause halfway through a phone number. Use voice-turn-taking to find what ends the caller's turn, and show me a test that reproduces the cutoff before changing any thresholds.

| Setting | Default in this skill's sources |
| --- | --- |
| LiveKit endpointing without the multimodal turn detector | `min_delay` 0.5 s, `max_delay` 3.0 s |
| LiveKit endpointing with the multimodal turn detector | `min_delay` 0.3 s, `max_delay` 2.5 s |
| LiveKit preemptive generation | On for the language model; `preemptive_tts` off |
| Pipecat Smart Turn v3.2 input | 16 kHz mono, so resample 8 kHz phone audio with one stateful resampler per stream |

Read [the turn-taking guide](references/turn-taking-guide.md) before changing detection or interruption behavior. It covers completion signals, streaming transcripts, response state, a worked booking correction, tuning, instrumentation, and current integration requirements.

Establish the actual media path, languages, installed SDK/model versions, and who commits turns. Resolve the relevant library through Context7 and check its current primary documentation. Keep documented provider behavior separate from application policy and assumptions.

Trace one failed interaction before tuning: speech activity, transcript revisions, completion decision, user-turn commit, generated output, played output, interruption decision, and tool outcome. Use one clock or explicit causal events. Preserve missing observations as unknown.

Separate VAD from end-of-turn decisions and interruption eligibility. Test short corrections, backchannels, hesitation, and the target languages. A final STT segment need not end the conversational turn; an empty transcript need not mean no speech.

On an accepted interruption, invalidate obsolete response output, stop playback, and repair history using available played evidence. Reconcile external tool operations independently before retrying. Preserve existing task authorization; do not introduce routine approval for read-only diagnosis or replay fixtures.

Recommend the smallest change supported by the trace. Compare it on the same labeled cases, including failure and fallback paths, with explicit error costs and denominators. Report the configuration/version, deciding evidence, remaining unknowns, and regression result. Do not call an unexecuted configuration or synthetic timeline a measured improvement.
