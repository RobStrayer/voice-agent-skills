---
name: voice-stack-selection
description: Choose a voice AI architecture, speech engine, transport, and hosting model from real constraints. Use when comparing platforms or frameworks, planning browser or phone agents, weighing cost and lock-in between architectures, or migrating an existing stack. For a per-minute or monthly cost estimate, use voice-cost-estimation.
license: MIT
---

# Voice stack selection

## First 10 minutes

1. Collect channel, languages, tool actions, traffic, deployment limits, budget and caller experience; ask only for missing facts that change the decision.
2. Compare two or three complete call paths, keeping speech engine, orchestration, transport, hosting and business state separate.
3. Check current official documentation and installed SDK versions for each candidate.
4. Fill in the architecture guide's worksheet.
5. Recommend one default, and name the requirement that would change the decision.

Example prompt:

> We need a phone agent that books appointments and transfers to staff. Use voice-stack-selection to compare two or three complete stacks and recommend one.

| Default | What this skill says |
| --- | --- |
| Recommendation | The smallest architecture that meets the task and operating constraints |
| Comparison size | Two or three complete call paths |
| Evidence | An example does not prove an untested combination works or meets a latency target |
| Documentation | Use Context7 to find the library, then open the primary sources |

Recommend the smallest architecture that meets the user's task and operating constraints.
Read [the architecture guide](references/architecture-guide.md) before recommending a stack.
It covers ownership, media paths, interruptions, capacity, cost, a worksheet, and a proof of concept.

Start with channel, languages, tool actions, traffic, deployment limits, budget, and caller
experience. Ask only for missing facts that change the decision; label other assumptions.

Compare two or three complete call paths. Keep speech engine, orchestration, transport,
hosting, and business state separate. A provider name alone does not specify an architecture.

Use Context7 to resolve the relevant library and query current official documentation,
then open the primary sources. Check installed SDK versions and the exact integration.
Record review dates and source URLs. An example does not prove an untested combination
works or meets a latency target.

Deliver one recommendation, its deciding tradeoff, a condition for switching, the worksheet,
a media/control flow sketch, and the smallest useful comparison test. Separate documented
behavior, engineering recommendations, and unknowns. Reuse existing user authorization;
run paid or live tests only within that scope.
