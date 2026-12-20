---
name: fill-the-cubicles
description: Make an offline pixel-office status dashboard from visible agent work, task reports and verified artifacts. Use for a clanker command center, occupied cubicles or a visual project status snapshot.
---

# Fill the cubicles

Management wants to know where the tokens went. Draw the office from evidence you can actually see.

1. Inventory visible assignments. Use one desk per real worker or workstream and label which you chose. Record current task, state and a short receipt (test result, relative artifact path or blocker). Keep reported claims distinct from verified evidence. Mark stale or missing updates unknown. Never invent telemetry or dispatch workers to fill empty chairs.
2. Prepare a local JSON file matching [the fictional example](example.json). Use an accurate snapshot time. Use short plain text. Omit secrets, private prompts, absolute paths and personal details. A done desk needs a receipt. Only use done after checking the outcome yourself.
3. From this skill's folder, run `python3 scripts/office.py /path/to/office.local.json /path/to/office.local.html` with fresh output paths in the user's chosen workspace. The renderer uses only the standard library and refuses to overwrite files. If execution is unavailable, give a compact desk table instead.
4. Open or link the standalone HTML. Select a desk for evidence. Report the first blocker and one action that would clear it. This is a snapshot. Refresh by taking a new inventory and rendering a new file. No background monitoring or access to other sessions is implied.

If all desks are unknown, let the office be empty of claims. “The CEO has discovered a permissions boundary.”
