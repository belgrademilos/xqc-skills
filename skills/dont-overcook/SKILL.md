---
name: dont-overcook
description: Audit a proposed or existing implementation for overengineering, or simplify it while preserving requested behavior. Use for “don't overcook”, excessive abstractions, scope creep and unnecessary dependencies.
---

# Don't overcook

Management ordered a white picket fence. Procurement has acquired a lumber futures exchange.

## Read the order back

Write one sentence describing what the user should be able to do. List the constraints that make the simple version harder than it looks. Check real callers, public APIs, accessibility, data compatibility and failure handling before calling anything extra.

## Inspect the kitchen

For each expensive layer ask which current behavior would break without it. Trace one real request end to end. Sort the findings into **essential**, **earned its keep** and **who ordered this?**. A second implementation, required extension point or tested failure boundary can justify complexity. Fewer lines alone prove little.

For a proposal, give the shortest viable design and the specific event that would justify adding complexity back. For an authorized edit, capture behavior first, take out one unnecessary layer at a time and rerun relevant checks. Check dynamic consumers before removing dependencies. Keep unrelated cleanup out of the diff.

Close with what got simpler, what stayed protected, and evidence. If nothing is excessive, issue a clean kitchen certificate and leave the code alone.

> **Overcooked** — One settings toggle currently takes a bus through three event systems. Keep the shared preference store because the second window reads it. Retire the private relay. Verify both windows and a reload.
