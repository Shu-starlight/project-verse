# VERSE Design System

> Build the Next Verse.

Status: Day Zero / v0.1

Last updated: 2026-07-12

This document is the initial shared language for VERSE's brand and product interfaces. It is a working contract, not a finished catalog. Changes should preserve trust, clarity, accessibility, and long-term consistency, and their reasons should be recorded when they affect the system broadly.

## 1. Design principles

### Purpose before decoration

Ask why an element exists before deciding how it looks. Visual choices must support understanding, action, or trust.

### Every detail has a reason

Spacing, hierarchy, color, motion, and copy must be intentional. Avoid arbitrary variation and novelty without a user benefit.

### Trust over hype

Show what is known, distinguish plans from facts, and never manufacture proof. Calm precision is more valuable than exaggerated impact.

### Clear, then distinctive

Accessibility and comprehension come first. VERSE should feel recognizable through disciplined typography, space, contrast, and motion—not through visual noise.

### Built for change

Use tokens and reusable components so the system can evolve without making each surface inconsistent.

## 2. Brand expression

VERSE should feel:

- Ambitious, but grounded
- Intelligent, but understandable
- Precise, but human
- Future-facing, but credible
- Bold, but never loud for its own sake

The primary expression is generous space, sharp hierarchy, near-black depth, white clarity, and restrained electric accents.

## 3. Color system

### Core palette

| Token | Name | Value | Primary role |
| --- | --- | --- | --- |
| `color.brand.midnight` | Midnight Black | `#070A12` | Primary dark surface, primary text on light surfaces |
| `color.brand.white` | White | `#FFFFFF` | Primary light surface, primary text on dark surfaces |
| `color.brand.indigo` | Electric Indigo | `#6E61FF` | Brand accent, focus, selected and active states |
| `color.brand.cyan` | Cyan | `#2DD4F0` | Secondary accent, data highlight, limited emphasis |

Core colors are brand primitives, not automatic text/background pairings. Assign colors by semantic role and verify contrast in the actual state.

### Semantic roles

| Semantic token | Initial value | Use |
| --- | --- | --- |
| `color.bg.canvas` | `#FFFFFF` | Default light canvas |
| `color.bg.inverse` | `#070A12` | Dark sections and inverse surfaces |
| `color.bg.subtle` | `#F5F7FA` | Grouping and secondary surfaces |
| `color.bg.elevated` | `#FFFFFF` | Cards, dialogs, menus |
| `color.text.primary` | `#070A12` | Main text on light surfaces |
| `color.text.inverse` | `#FFFFFF` | Main text on Midnight Black |
| `color.text.secondary` | `#475569` | Supporting text on light surfaces |
| `color.text.muted` | `#64748B` | Metadata and low-emphasis text |
| `color.border.default` | `#CBD5E1` | Standard boundaries |
| `color.border.strong` | `#64748B` | High-emphasis boundaries |
| `color.action.primary` | `#070A12` | Default primary action background |
| `color.action.accent` | `#6E61FF` | Active/selected accent and brand emphasis |
| `color.focus` | `#6E61FF` | Keyboard focus ring on light surfaces |
| `color.focus.inverse` | `#2DD4F0` | Keyboard focus ring on dark surfaces |

Neutral and feedback colors are provisional until they are tested across real product states. Feedback must use an icon or text label as well as color.

### Contrast guidance

Measured WCAG contrast for the core colors:

| Pair | Ratio | Guidance |
| --- | ---: | --- |
| Midnight Black / White | `19.79:1` | Passes AA and AAA for normal text |
| Midnight Black / Electric Indigo | `4.54:1` | Passes AA for normal text; do not use for small low-weight text without testing |
| Midnight Black / Cyan | `11.11:1` | Passes AA and AAA for normal text |
| White / Electric Indigo | `4.36:1` | Fails AA for normal text; allowed only for large text where applicable |
| White / Cyan | `1.78:1` | Decorative use only; never a text pair |
| Electric Indigo / Cyan | `2.45:1` | Decorative use only; not for essential boundaries or text |

Do not place normal-size white text on Electric Indigo. Prefer White on Midnight Black for primary actions, or Midnight Black text on Electric Indigo after testing every interaction state. All text should meet WCAG 2.2 AA: at least `4.5:1` for normal text and `3:1` for large text. Non-text controls and focus indicators need at least `3:1` against adjacent colors.

### Usage rules

- Use one dominant background and no more than one electric accent in a local composition.
- Reserve Cyan for limited emphasis, illustration, or data—not long-form text or primary calls to action.
- Do not communicate status, selection, or errors by color alone.
- Test hover, active, disabled, focus, and dark-surface variants separately.
- Never lower text opacity until its resulting contrast has been verified.

## 4. Typography

### Font families

- Latin: `Inter`
- Japanese preferred: `IBM Plex Sans JP`
- Japanese fallback: `Noto Sans JP`
- System fallback: `-apple-system`, `BlinkMacSystemFont`, `"Segoe UI"`, `sans-serif`

Recommended stack:

```css
font-family: Inter, "IBM Plex Sans JP", "Noto Sans JP", -apple-system,
  BlinkMacSystemFont, "Segoe UI", sans-serif;
```

Use locally hosted or privacy-conscious font delivery where practical. Define fallbacks so content remains usable before web fonts load. Avoid more than four font weights unless a measured need exists.

### Type scale

| Token | Desktop size / line height | Mobile size / line height | Weight | Use |
| --- | --- | --- | ---: | --- |
| `type.display` | `64 / 72px` | `44 / 52px` | 700 | Short brand statements and hero messages |
| `type.h1` | `48 / 58px` | `36 / 44px` | 700 | One page title |
| `type.h2` | `36 / 46px` | `30 / 38px` | 600 | Major section heading |
| `type.h3` | `28 / 38px` | `24 / 32px` | 600 | Subsection heading |
| `type.h4` | `22 / 30px` | `20 / 28px` | 600 | Component group heading |
| `type.body.lg` | `18 / 30px` | `18 / 30px` | 400 | Lead paragraph |
| `type.body.md` | `16 / 26px` | `16 / 26px` | 400 | Default body text |
| `type.body.sm` | `14 / 22px` | `14 / 22px` | 400 | Supporting text |
| `type.label` | `14 / 20px` | `14 / 20px` | 600 | Controls and labels |
| `type.caption` | `12 / 18px` | `12 / 18px` | 500 | Non-essential metadata only |

Use `clamp()` between mobile and desktop values for large headings. Treat the table as a starting point; Japanese glyph density, localization, and actual viewport widths must be reviewed before release.

### Typography rules

- Keep one `h1`-level page title and preserve a logical heading hierarchy.
- Limit English body lines to roughly `55–75ch`; target roughly `30–40em` for Japanese prose.
- Do not use all caps for sentences. It is acceptable for short Latin metadata when letter spacing and pronunciation remain clear.
- Use weight and space before introducing another color or font size.
- Keep body copy left-aligned. Avoid full justification and long centered paragraphs.
- Do not place essential copy inside images.
- Use tabular numerals for metrics that must align.

## 5. Spacing and layout

### Spacing scale

VERSE uses a 4px base grid with a deliberately limited scale.

| Token | Value |
| --- | ---: |
| `space.0` | `0` |
| `space.1` | `4px` |
| `space.2` | `8px` |
| `space.3` | `12px` |
| `space.4` | `16px` |
| `space.6` | `24px` |
| `space.8` | `32px` |
| `space.12` | `48px` |
| `space.16` | `64px` |
| `space.24` | `96px` |
| `space.32` | `128px` |

Prefer spacing tokens over one-off values. Optical adjustments are allowed when documented in a component and must not create a parallel scale.

### Layout rules

- Build mobile-first and enhance progressively.
- Use a content container up to `1200px`; allow wider media only with an explicit reason.
- Initial page gutters: `20px` below `768px`, `32px` from `768px`, and `48px` from `1024px`.
- Initial section spacing: `64px` mobile, `96px` tablet, and `128px` desktop for primary sections.
- Use 4 columns on compact layouts, 8 on medium layouts, and 12 on large layouts when a grid is useful.
- Let content determine height. Avoid fixed heights for text-bearing components.
- Use logical CSS properties so future localization is not unnecessarily difficult.

### Reference breakpoints

Breakpoints are implementation aids, not device labels:

- `sm`: `480px`
- `md`: `768px`
- `lg`: `1024px`
- `xl`: `1280px`

Add a breakpoint only when content or layout actually breaks. Components should respond to their available space; use container queries where they simplify local behavior.

## 6. Shape, borders, and elevation

- `radius.sm`: `6px` for compact controls
- `radius.md`: `10px` for buttons, inputs, and small cards
- `radius.lg`: `16px` for major surfaces
- `radius.full`: `9999px` only for circular controls, avatars, and true pills
- `border.default`: `1px solid`
- `shadow.sm`: subtle separation for menus or low elevation
- `shadow.md`: dialogs and temporary overlays only

Use borders and spacing before shadows. Avoid stacking multiple elevations or using glow as decoration. Radius should communicate a shared system, not a trend.

## 7. Components

Every component must define anatomy, variants, responsive behavior, content limits, keyboard behavior, focus state, disabled/loading states, and error handling where relevant.

### Button

- Variants: primary, secondary, and text.
- Primary should normally use Midnight Black with White text on light surfaces.
- Minimum target size: `44 × 44px`; visible button height should normally be at least `44px`.
- Use a verb-led label such as “View the roadmap,” not vague labels such as “Click here.”
- Loading state must retain dimensions, communicate progress, and prevent duplicate submission.
- Disabled state must not be the only explanation for unavailable action.
- Icon-only buttons require an accessible name and tooltip where the icon is not universally understood.

### Text link

- Use underlines in prose or provide another non-color cue.
- Show distinct hover and keyboard-focus states.
- External behavior or file downloads should be clear from context.

### Form controls

- Every control needs a persistent visible label; placeholder text is supplementary.
- Connect help and error text programmatically to the control.
- Keep entered values after validation errors whenever safe.
- State the expected format before submission.
- Do not use color alone to indicate required, valid, or invalid status.

### Card

- A card groups related content; it is not a default wrapper for every section.
- If the whole card is interactive, expose one clear interactive target and avoid nested controls.
- Keep heading hierarchy valid outside as well as inside the card.
- Avoid fixed-height copy areas that truncate localized text.

### Navigation

- Mark the current location visually and programmatically.
- Provide a skip link and meaningful landmark labels.
- Mobile navigation must support keyboard operation, focus containment while open, Escape to close, and focus restoration.
- Do not hide critical destinations only behind hover.

### Dialog and drawer

- Use only when interruption is justified.
- Move focus into the surface, contain it while modal, close on Escape where safe, and return focus to the trigger.
- Use a visible title and an explicit close control.
- Never place essential legal or safety information only in a dismissible surface.

### Status, badge, and notice

- Pair color with concise text and, when helpful, an icon.
- Clearly distinguish `Draft`, `Planned`, `Exploratory`, `Beta`, and `Available`.
- Do not style future concepts so they can be mistaken for currently available services.

## 8. Iconography and imagery

### Icons

- Use a single outline family with consistent stroke, optical size, and corner treatment.
- Default sizes are `16`, `20`, and `24px`; do not scale arbitrary SVGs with mismatched strokes.
- Icons support meaning but do not replace labels for unfamiliar actions.
- Decorative icons use empty alternative text or are hidden from assistive technology.
- Prefer existing system icons before creating a near-duplicate.

### Photography and illustration

- Prefer real process, real people with consent, and real environments over generic “AI future” imagery.
- Avoid visual clichés such as glowing brains, humanoid robots, and unsupported futuristic spectacle.
- Images should feel observational, precise, and human. Use strong negative space and natural contrast.
- Document source, license, consent, and required attribution.
- AI-generated imagery must be reviewed for misleading details, bias, provenance, and disclosure needs.

## 9. Motion principles

Motion explains change, hierarchy, or causality. It must not exist only to make the interface feel busy.

| Token | Value | Typical use |
| --- | ---: | --- |
| `motion.fast` | `120ms` | Hover, press, focus feedback |
| `motion.base` | `200ms` | Small state transitions |
| `motion.slow` | `320ms` | Dialogs and layout transitions |
| `ease.standard` | `cubic-bezier(0.2, 0, 0, 1)` | Most transitions |
| `ease.exit` | `cubic-bezier(0.4, 0, 1, 1)` | Elements leaving the view |

Rules:

- Animate `transform` and `opacity` when possible; avoid layout-thrashing properties.
- Do not delay access to content for entrance animation.
- Avoid parallax, continuous ambient motion, autoplay, and flashing unless an essential use case is proven.
- Respect `prefers-reduced-motion: reduce`; remove spatial movement and use an immediate or short opacity change.
- Keep interaction feedback near the action that caused it.
- Motion must not be required to understand status or location.

## 10. Accessibility

Target WCAG 2.2 AA for all public and product surfaces.

Minimum acceptance criteria:

- Semantic HTML and native controls are used before ARIA.
- All functionality is available with a keyboard alone.
- Focus is visible, ordered logically, and never trapped unintentionally.
- Text and non-text contrast are checked in every state.
- Touch/click targets are at least `44 × 44px` wherever practical.
- Pages remain usable at `200%` zoom and at narrow viewport widths without two-dimensional scrolling, except for genuinely two-dimensional content.
- Images have appropriate alternative text; decorative images are ignored by assistive technology.
- Audio/video includes the captions, transcript, and controls needed for its content.
- Errors are identified in text, announced when appropriate, and provide recovery guidance.
- Content does not rely on color, location, shape, sound, or motion alone.
- Reduced-motion, forced-colors, high-contrast, and increased-text settings are reviewed where supported.

Automated checks are required but insufficient. Include keyboard, screen-reader smoke, zoom/reflow, and contrast review in proportion to the change.

## 11. Responsive behavior

- Start with the smallest supported layout and the essential content order.
- Keep source order meaningful; do not use CSS reordering to create a conflicting reading or focus order.
- Wrap controls and labels instead of shrinking them below readable or tappable sizes.
- Use responsive images with explicit dimensions to reduce layout shift.
- Tables need an intentional narrow-width strategy: reflow, prioritized columns, or clearly labeled horizontal scrolling.
- Test at content-driven widths between breakpoints, not only named viewport presets.
- Test long Japanese strings, English strings, large text, empty states, and realistic maximum content.

## 12. Copy system

### Voice

VERSE copy is direct, calm, and specific. It can be ambitious without pretending uncertainty has disappeared.

- State the user value before the implementation detail.
- Prefer short, active sentences and familiar words.
- Explain specialized terms the first time they appear.
- Separate confirmed facts, current possibilities, plans, and exploration.
- Use sentence case for interface labels and headings unless a proper name requires otherwise.
- Avoid hype words such as “revolutionary,” “unprecedented,” or “guaranteed” without verifiable evidence.
- Do not invent customers, results, company scale, partnerships, quotes, or traction.
- Label temporary content as `Placeholder`, `Draft`, or `Sample` in the UI and source data.

Examples:

| Prefer | Avoid |
| --- | --- |
| “AI活用の初期設計を支援します。” | “AIですべてを一瞬で変革します。” |
| “提供内容は検討中です。” | “業界No.1のサービスです。” |
| “Build the Next Verse.” | “The future is already ours.” |
| “送信できませんでした。入力内容を確認してください。” | “エラーが発生しました。” |

### Calls to action

Use labels that describe the next result: “Read the manifesto,” “Explore the roadmap,” or “Contact VERSE.” Avoid “More,” “Go,” and repeated “Learn more” labels without context.

## 13. Implementation tokens

Use three layers: primitive tokens store raw values, semantic tokens describe intent, and component tokens handle a justified local mapping. Components should consume semantic or component tokens, not raw hex values.

Initial CSS custom properties:

```css
:root {
  /* Primitive colors */
  --verse-midnight: #070a12;
  --verse-white: #ffffff;
  --verse-indigo: #6e61ff;
  --verse-cyan: #2dd4f0;

  /* Semantic colors */
  --color-bg-canvas: var(--verse-white);
  --color-bg-inverse: var(--verse-midnight);
  --color-bg-subtle: #f5f7fa;
  --color-text-primary: var(--verse-midnight);
  --color-text-inverse: var(--verse-white);
  --color-text-secondary: #475569;
  --color-border-default: #cbd5e1;
  --color-action-primary: var(--verse-midnight);
  --color-action-accent: var(--verse-indigo);
  --color-focus: var(--verse-indigo);

  /* Typography */
  --font-sans: Inter, "IBM Plex Sans JP", "Noto Sans JP", -apple-system,
    BlinkMacSystemFont, "Segoe UI", sans-serif;
  --text-body: 1rem;
  --leading-body: 1.625;

  /* Space */
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-6: 1.5rem;
  --space-8: 2rem;
  --space-12: 3rem;
  --space-16: 4rem;
  --space-24: 6rem;
  --space-32: 8rem;

  /* Shape and motion */
  --radius-sm: 0.375rem;
  --radius-md: 0.625rem;
  --radius-lg: 1rem;
  --motion-fast: 120ms;
  --motion-base: 200ms;
  --motion-slow: 320ms;
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

Token names should express role rather than appearance. Prefer `--color-text-secondary` over `--gray-600` in component code. Do not add a token for a single unexplained exception.

## 14. Design and implementation review

Before a component or page is complete, verify:

- The purpose and primary user action are clear.
- Copy distinguishes fact, possibility, plan, and placeholder content.
- Existing tokens and components were reused where appropriate.
- Hierarchy, spacing, and responsive behavior work with realistic content.
- All interactive states exist: default, hover, focus, active, disabled, loading, success, and error as applicable.
- Keyboard navigation, focus behavior, semantics, contrast, zoom, and reduced motion were checked.
- The smallest and largest intended widths were tested, plus at least one width between breakpoints.
- Tests, lint, type checks, and build were run when available.
- A broad system change includes its reason and migration impact in `docs/DECISIONS/`.

The final question is not whether a surface looks futuristic. It is whether it earns trust and can remain coherent as VERSE grows.
