# Examples

Small programs you can run with no accounts, keys or network. CI runs each one's
`--selftest` on every pull request.

| Example | What it shows | Run |
| --- | --- | --- |
| [booking-starter](booking-starter/booking.py) | The "Tuesday at ten" booking from the README as text turns: offered slots only, read-back before the write, a "no" that isn't a yes, and an interrupted read-back | `python3 examples/booking-starter/booking.py` |

To grow the starter into a real agent, replace the text turns with your
speech-to-text output and the agent lines with text-to-speech, then keep the
selftest cases as your first regression tests. The
[quickstart](../docs/quickstart.md) walks through it, and
[voice-agent-evaluation](../plugins/voice-foundations/skills/voice-agent-evaluation/SKILL.md)
shows how to extend the tests to recorded and simulated calls.
