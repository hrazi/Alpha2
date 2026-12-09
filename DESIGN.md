# Ledgerline Design System: "Glass Ledger v2"

Approved direction: **C2** (design-shotgun, 2026-12-09). Reference pages are in
[`design/reference/`](design/reference/). Open them in a browser; they are
self-contained (Pretext is inlined) and need no network except Google Fonts.

| Screen | Reference HTML | Approved mockup |
|---|---|---|
| IC memo editor | `finalized-memo-editor.html` | `variant-C2-memo-editor.png` |
| Deal workspace | `finalized-deal-workspace.html` | `variant-C2-deal-workspace.png` |
| Landing page | `finalized-landing-page.html` | `variant-C2-landing-page.png` |

## Principles

1. **Every number has a source.** Citations are first-class UI: numbered sidenotes in
   the margin (Tufte style), never footnotes hidden at the bottom.
2. **Unverified is loud.** Anything without a source gets amber treatment and a
   resolution action (rewrite as opinion, request data, remove).
3. **Trust is ambient.** A persistent audit strip shows tenant isolation, SOC 2,
   claim counts, model version, retrieval snapshot, and audit log id.
4. **Premium through restraint.** Hairlines, not shadows. No gradients, blobs, or emoji.
   Color is reserved for meaning (emerald = verified/action, amber = unverified,
   brass = seals and editorial labels).

## Color tokens

Canonical names. Use these in the product codebase.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` | `#F7F7F5` | `#0E1513` | App background (warm paper) |
| `--surface` | `#FFFFFF` | `#131C19` | Cards, editor canvas |
| `--surface-2` | `#FBFBFA` | `#111A17` | Recessed panels |
| `--chip` | `#F1F1EE` | `#1C2723` | Neutral chips |
| `--line` | `#E4E4E0` | `#24312D` | Hairline borders (1px) |
| `--line-strong` | `#CFCFCA` | `#36453F` | Dividers, table rules |
| `--ink` | `#0F172A` | `#E8EEEC` | Headings |
| `--body` | `#1E293B` | `#CFD8D5` | Body text |
| `--mute` | `#64748B` | `#93A29D` | Secondary text |
| `--faint` | `#6B7280` | `#8E9C97` | Meta text (AA-safe; not `#94A3B8`) |
| `--em` | `#0F5D4C` | `#3FAF8F` | Primary action, verified |
| `--em-hover` | `#0B4A3C` | `#5BC3A4` | Primary hover |
| `--em-tint` | `#E7F1EE` | `#16302A` | Cited-text highlight, selected nav |
| `--on-em` | `#FFFFFF` | `#07110E` | Text on emerald |
| `--brass` | `#B08D57` | `#C9A570` | Seals, rules, decorative strokes only |
| `--brass-ink` | `#8A6A3A` | `#DCC193` | Brass-colored **text** (AA-safe) |
| `--brass-tint` | `#F6F0E6` | `#2A2418` | Seal backgrounds |
| `--amber` | `#B45309` | `#F0B04A` | Unverified claims, warnings |
| `--amber-ink` | `#92400E` | `#F3C27A` | Amber text on tint |
| `--amber-tint` | `#FFFBEB` | `#2B2110` | Unverified callout background |
| `--amber-line` | `#D97706` | `#D99A35` | Dashed underline on unverified text |

Rule: brass `#B08D57` fails AA as text on white. Use `--brass-ink` for any brass text.

## Typography

- **Family:** Inter (Google Fonts), weights 400 / 500 / 600 / 700.
- **Features:** `font-feature-settings: 'tnum', 'ss01'` globally; all figures tabular,
  numeric table columns right-aligned.
- **Scale (px / line-height):**

| Role | Size | LH | Weight | Tracking |
|---|---|---|---|---|
| Display (landing h1) | 56 → 36 mobile | 1.05 | 600 | -0.02em |
| Page title | 24 | 1.25 | 600 | -0.01em |
| Section heading | 16 | 1.4 | 600 | 0 |
| Body / memo | 15 | 1.6 (24px) | 400 | 0 |
| UI | 14 | 1.45 | 500 | 0 |
| Meta / sidenote | 12–13 | 1.4 | 400 | 0 |
| Eyebrow label | 11 | 1.2 | 600 | 0.08em, uppercase |

## Spacing, shape, elevation

- **Grid:** 8px base. Scale: 4, 8, 12, 16, 24, 32, 48, 80.
- **Radius:** 6px controls, 8px cards, 999px pills/avatars.
- **Borders:** 1px `--line`. Selected states use a 2px emerald left rule, not fill alone.
- **Shadows:** none by default. Popovers only: `0 1px 2px rgb(15 23 42 / .06)`.
- **Motion:** 120–160ms ease-out; everything disabled under `prefers-reduced-motion`.

## Components

- **Citation marker:** superscript number in an emerald square (selected) or plain
  emerald digit; links to a sidenote showing `file p.N · §x`, a confidence glyph
  (Exact / High / Computed), and a quoted excerpt in italics.
- **Unverified claim:** dashed amber underline + amber `?` marker + amber sidenote
  callout "Unverified: no source found" with resolution buttons.
- **Audit strip:** fixed 32px bottom bar: tenant, SOC 2 seal, claims coverage bar,
  model version, retrieval snapshot, last reviewer, version, audit log id.
- **Provenance strip (workspace):** documents hash-verified, retrieval snapshot,
  cited vs flagged claims, tenant/residency.
- **Seals:** brass circular or square marks for SOC 2 / verified. Never more than
  one or two per view.
- **Buttons:** primary = solid emerald; secondary = white with `--line` border;
  destructive inside amber callouts = amber text.

## Layout & breakpoints

| Width | Memo editor | Deal workspace | Landing |
|---|---|---|---|
| ≥1440 | sidebar · memo + sidenote rail · source panel | sidebar · data room · ask · gaps | split hero |
| 1024 | source panel behind toggle | icon-rail sidebar, gaps below | narrower preview, trust 2×2 |
| 768 | sidebar drawer, sidenotes inline-expandable | tabbed panels | stacked hero, menu button |
| 375 | single column, compact top bar | single column, tables scroll in-container | full-width CTAs |

No horizontal page scroll at any width.

## Text layout (Pretext)

The reference pages use [`@chenglou/pretext`](https://github.com/chenglou/pretext)
for computed text layout, gated on `document.fonts.ready`:

- **Memo sidenotes:** `prepareWithSegments` + `layoutWithLines` find the line holding
  each citation marker, so sidenotes align to it and push down on collision.
- **Workspace:** `prepare` + `layout` self-size cards; question bubbles shrinkwrap via
  binary search on `layout().lineCount`.
- **Landing headline:** balanced rag (narrowest width with the same line count).

Known limitation: Pretext measures via canvas and ignores `ss01`, so results are
checked against the browser's real line count and corrected.

## Follow-ups

- The three reference pages use slightly different local token names
  (`--card` vs `--paper`, `--em-t` vs `--em-tint`). Normalize to the table above
  when porting to the product codebase.
- Figures and customer names in the references are illustrative placeholders.
