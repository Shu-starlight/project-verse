# Open Verse Wordmark — Brand Stress Test

> Status: Exploratory / No selection. None of these proofs is an approved VERSE logo.

This phase tests whether the three retained wordmark directions can support a durable brand across small digital sizes, product surfaces, presentations, print, and fabrication. It does not add a new logo direction or make a final selection.

## Candidates in scope

- [`OVW-F01-06`](../variants/OVW-F01-06.svg) — Final-E Next Arm
- [`OVW-F05-03`](../variants/OVW-F05-03.svg) — Human Joints
- [`OVW-F03-04`](../variants/OVW-F03-04.svg) — Expanding Cadence

The source studies remain unchanged. Files under [`optical-proofs/`](./optical-proofs/) are optical test proofs of the same three IDs, limited to line width, balance, spacing, final E, R, and V adjustments.

## Review package

- [Brand Review Report](./Brand%20Review%20Report.md)
- [Optical correction comparison](./optical-correction-sheet.svg)
- [16–1024px legibility comparison](./size-legibility.svg)
- [Digital context mockups](./digital-contexts.svg)
- [Physical context mockups](./physical-contexts.svg)

The favicon and app-icon scenes deliberately use the full wordmark. No monogram or substitute symbol is introduced to hide a small-size failure.

## Follow-up

The 2026-07-13 [Inevitable Refinement](../inevitable-refinement/README.md) continues only the `OVW-F01-06` lead proof. It preserves this phase as a three-candidate historical comparison and does not alter the source studies or the findings recorded here.

## Regenerate and verify

The stress-test assets use the existing custom SVG geometry and Python standard library only.

```sh
python3 design/explorations/open-verse-wordmark/stress-test/generate.py
python3 design/explorations/open-verse-wordmark/stress-test/generate.py --check
```

## Limits

The SVG scenes are controlled comparison mockups, not evidence from physical production. Embroidery, print, laser, and signage require material samples. Unmoderated third-party recognition testing and trademark clearance also remain required before any adoption decision.
