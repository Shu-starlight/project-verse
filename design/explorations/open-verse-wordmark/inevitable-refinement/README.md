# Open Verse Wordmark — Inevitable Refinement

> Status: Exploratory / Single lead proof / No adoption. None of these files is an approved VERSE logo.

This phase refines only `OVW-F01-06`, the lead proof from the Brand Stress Test. It does not add another candidate, restart the 100-study exploration, create a monogram, or solve square identity surfaces with a rescue symbol.

## Objective

The objective is not to make the wordmark more decorative. It is to remove every arbitrary or prototype-like decision until the form can be explained by reading, optical balance, production, and the meaning already contained in `VERSE`.

The retained grammar is one sentence:

> A quiet custom `VERSE` wordmark whose final E middle arm alone continues in the reading direction.

## Follow-up

The 2026-07-13 [Institutional Growth](../institutional-growth/README.md) continues this exact `OVW-F01-06` lead. It treats this proof as the preserved before-state, then shifts weight, proportion, spacing, terminals, and application context from luxury-fashion codes toward a trusted institutional signature. It does not introduce another candidate, symbol, monogram, or direct `RE:VERSE` construction.

## Review package

- [Positive optical master](./master/OVW-F01-06-positive.svg)
- [Reversed optical master](./master/OVW-F01-06-reversed.svg)
- [Before / after and construction proof](./geometry-comparison.svg)
- [16–256px visible-ink proof](./size-legibility.svg)
- [Digital environment proof](./digital-contexts.svg)
- [Physical environment proof](./physical-contexts.svg)
- [Inevitable Refinement Review](./Inevitable%20Refinement%20Review.md)

## What changed

- The V is now one contour with a two-unit optical micro-flat instead of two polygons ending in a 24.5-unit flat base.
- E verticals and horizontals use separate optical weights. The top, middle, and bottom arms are no longer mathematically identical.
- The final E middle arm is `126` units—the same as the opening V width—and is the only signature exception.
- The R bowl is one tangent-continuous curve. Its leg joins without the previous split-bowl cusp.
- The S keeps the F01 proportions while correcting the upper-left and lower-right tangent breaks.
- Pair spacing is optical rather than equal: `22 / 25 / 22 / 24`.
- The production-oriented master uses tight visible-ink bounds. Clear space is specified outside the SVG instead of being hidden in transparent canvas.
- Positive and reversed masters use subtly different optical weights while preserving the same silhouette, spacing, and idea.

## Usage findings

- Preferred digital wordmark width: `96px+` visible ink.
- Controlled exception minimum: `64px`.
- `48px`: degraded; not a primary identity size.
- `16–32px`, favicon, GitHub/X avatar, and iPhone app icon: format failure for the full horizontal wordmark.
- Minimum clear space: `0.5H`, where `H` is the `160`-unit cap height.
- Compact clear-space exception: `0.25H`, only when the environment is already constrained.

The square-surface failures are not repaired by compressing, cropping, or extracting one letter. A future square identity asset is a separate brand-system decision and is outside this phase.

## Regenerate and verify

The package uses Python's standard library and deterministic custom SVG geometry.

```sh
python3 design/explorations/open-verse-wordmark/inevitable-refinement/generate.py
python3 design/explorations/open-verse-wordmark/inevitable-refinement/generate.py --check
```

The generator verifies exact content, SVG XML, accessible titles and descriptions, a single candidate ID, geometry hashes, positive/reversed metadata, required context labels, and the absence of symbols, images, gradients, filters, or rescue effects.

## Limits

This is a stronger lead proof, not a finished or adopted logo. It still requires third-party reading and recognition tests, trademark and similarity review, real print, anodized-aluminum, embroidery, and signage samples, plus founder approval of the meaning attached to the final E.
