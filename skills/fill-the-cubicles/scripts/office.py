"""Render a local, self-contained office from a JSON snapshot."""
import argparse
from collections import Counter
from html import escape
import json
from pathlib import Path

LABELS = {"working": "Cooking", "done": "Verified", "blocked": "Blocked", "unknown": "Unknown"}


def field(row, key, default=None):
    if not isinstance(row, dict):
        raise ValueError("Expected an object")
    value = row.get(key, default)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Expected nonempty text for {key}")
    return escape(value.strip())


def render(snapshot):
    stamp = field(snapshot, "as_of")
    desks = snapshot.get("desks")
    if not isinstance(desks, list):
        raise ValueError("Expected a desks array")
    counts = Counter()
    cards = []
    for row in desks:
        state = field(row, "state", "unknown")
        if state not in LABELS:
            raise ValueError(f"Unknown state {state}")
        receipt = field(row, "receipt", None if state == "done" else "No recent evidence.")
        counts[state] += 1
        cards.append(f"""<details class="{state}"><summary>
        <span class="tag">{LABELS[state]}</span>
        <svg viewBox="0 0 80 38" aria-hidden="true"><use href="#desk"/></svg>
        <strong>{field(row, 'name')}</strong>
        <span class="task">{field(row, 'task')}</span>
        <span class="toggle">Receipt</span></summary><p>{receipt}</p></details>""")
    totals = "".join(f'<span class="{s}">{counts[s]} {label}</span>' for s, label in LABELS.items())
    floor = "".join(cards) or "<p>No desks reported. Management is investigating.</p>"
    template = Path(__file__).with_name("office.html").read_text(encoding="utf-8")
    return template.replace("<!--totals-->", totals).replace("<!--stamp-->", stamp).replace("<!--floor-->", floor)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        html = render(json.loads(args.snapshot.read_text(encoding="utf-8")))
        with args.output.open("x", encoding="utf-8") as target:
            target.write(html)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
