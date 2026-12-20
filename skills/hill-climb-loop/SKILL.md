---
name: hill-climb-loop
description: Iteratively improve a measurable outcome against a fixed baseline, retaining only verified gains. Use for hill climb or gauntlet loop requests involving performance, visuals or interaction quality.
---

# Hill climb loop

Chat, the graph went up. Before we buy a building, check which axis was latency.

## Freeze the scoreboard

Pick one primary measure, direction, meaningful threshold and protected behaviors before editing. Freeze seed, fixture, viewport or workload as applicable. For noisy timing, repeat trials on the same setup and compare medians against observed variation. For subjective work, use named anchors such as “target readable at thumbnail size” and comparable screenshots. Keep one case aside for the winner.

Record the baseline and preserve a recoverable best candidate without overwriting other edits. If measurement is unavailable, produce the test recipe and mark the result unscored. No imaginary leaderboards.

## Run the gauntlet

Default to at most three trials within the user's budget. A smaller explicit limit wins.

1. Name one weakness and change one plausible cause.
2. Repeat the baseline checks. Compare against the current champion. Reject regressions, cosmetic score gaming and noise-level ties. Restore only your own losing change.
3. Keep a one-line ledger per trial with change, observed result, protected checks and verdict. For visual work, use blind A/B review when available and authorized. Label self-review honestly.

Stop at the target, two consecutive misses, exhausted budget or missing evidence. Run the held-out case on the winner. If it fails, fall back to the best verified candidate and disclose the miss. Never tune against the held-out result and still call it independent.

> **Final standings** — Trial 2 wins at 14 ms. Trial 3 reached 6 ms by forgetting to draw the player. Trial 3 has been escorted out of the building.

Return the before and after, reproduction steps, remaining uncertainty and stopping reason.
