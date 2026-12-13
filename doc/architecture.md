# Architecture: palette, roles, themes

> **Status (2026-12-13):** the palette, the roles, the theme `hilling` and the contrast check
> exist (v0.3.0, see [themes/README.md](../themes/README.md)); a theme still names palette colours directly, as the
> palette has no steps yet. The rest of this page is the plan, tracked by the epic
> [#1](https://github.com/guhilling/design/issues/1); each part says which issue builds it. Update
> the page in the same pull request that builds a part.

The goal: hilling.it and TaskFest switch colour themes the way they switch between light and dark
today, and no theme can reach a site with text that is too faint to read.

## Three layers

| Layer | File | Says | Who reads it |
| --- | --- | --- | --- |
| Palette | `palette/palette.json` | every colour, as **steps of a hue** | the generator |
| Roles | `themes/roles.json` | the roles, by group; with #10 also which **step** each takes, per scheme: `accent` → `strong` (light), `light` (dark) | the generator |
| Themes | `themes/<name>.theme.json` | which **hue** fills each group of roles: `accent` → blue | the generator |

The generator writes `themes.css`: one block per theme and scheme, setting the roles as custom
properties, `--color-<role>`; every selector is in `:where()`, so a site's own rule wins. It also
writes `themes.json`, the same values as data, for what a site draws at build time (hilling.it's
backdrops, [#7](https://github.com/guhilling/design/issues/7)). A site imports `themes.css` and uses
only the roles, in its CSS and in its inline SVGs (`var(--color-accent)`); what is its own (hilling.it's
`--ill-accent`) it derives from them. `<html data-theme data-scheme>` picks the theme and the
scheme, both set before the first paint, as the scheme is today. `hilling` is on `:root`, so a
missing, empty or unknown `data-theme` still gets every role; without `data-scheme` the scheme is
the system's.

**What exists (#3)** is the last two layers in one: `themes/roles.json` names the roles by group,
and a theme, `themes/hilling.theme.json`, gives each role a palette colour for each scheme. The step in
between comes with the new palette (#10), whose hues all have the same steps; then a theme names
hues and `roles.json` the steps. The role names come from hilling.it's custom properties. A box,
which shows the other scheme (hilling.it's cards), has roles of its own, `box-*`, which the site
maps onto the page's roles inside the box, so that its drawings follow too. The navigation's and
the footer's colours are roles (`nav-*`, `band-*`) for the same reason: a theme reaches them.
The logo's roles are in `themes/logo.json`, the same in every theme
([#6](https://github.com/guhilling/design/issues/6)).

A theme is light **and** dark: today's colours become the theme `hilling`, and the header's switch
keeps switching the scheme within whatever theme is active.

## Steps: a contract, not a look

A role names a step, never a colour, so every step means the same in every hue: the same
luminance, and with it the same contrast. A theme that uses only steps meets the floors by
construction, whichever hue it picks. The target for the new palette (#10):

| Step | Luminance (WCAG) | Contract | For |
| --- | --- | --- | --- |
| 1 tint | ~0.85 | | tinted surfaces on light pages |
| 2 light | ~0.62 | ≥ 12:1 on black, ≥ 3:1 on step 4 | accent on dark pages; the accent inside a box in step 4 |
| 3 soft | ~0.36 | ≥ 8:1 on black | decoration; fills with black text |
| 4 strong | ~0.13 | ≥ 6:1 on white, white text on it | accent and links on light pages, buttons |
| 5 deep | ~0.05 | | tinted surfaces on dark pages |
| 6 night | ~0.015 | | the dark page's tint |

The hue comes from OKLCH; each step is solved for WCAG luminance, so that equal steps mean equal
contrast. **The logo's colours are anchors**: they are taken exactly (they are printed on business
cards), and a test holds that they still meet their step's contract. Logo blue is a `strong`, logo
green and the logo's orange are `soft`.

Yellow follows from the contract: no bright yellow reaches 4.5:1 on white, so its `strong` comes
out as a dark ochre. Bright yellow lives in steps 1 to 3, on dark pages or with black text.

## The contrast check

`themes/pairs.json` lists which role is drawn on which, and its floor: WCAG 2's 4.5:1 for text,
3:1 for lines, shapes and a form field's edge. `themes/contrast.py` computes every pair for every
theme and scheme, the logo's roles included; `generate.py` writes nothing while one is below its
floor, and CI fails. The pairs come from the tables in hilling-it-website's
[colour page](https://github.com/guhilling/hilling-it-website/blob/main/doc/colours.md), and
[themes/README.md](../themes/README.md) shows each theme's ratios. WCAG 2 rather than APCA: it is
what the site's colour page and the accessibility rules it follows measure.

One more kind of rule besides contrast: roles that must **differ**, `error` from `accent` and
from `link`, so that a red theme cannot show its errors in the brand's red. Two roles differ when
their hues are at least 30° apart, or when one is a grey and the other is not: the error red
`#b42318` and the logo's orange, darkened (`#be510e`), are 19° apart and read alike.

**Exemptions** are pairs that stay below a floor on purpose, each with its reason and who decided
it; a new one is Gunnar's to decide. He approved the first three on 2026-12-12 and the last two on
2026-12-13 ([#4](https://github.com/guhilling/design/issues/4)):

| Pair | Ratio (light, dark) | Why |
| --- | --- | --- |
| `surface` on `background` | 1.1:1, 1.8:1 | the quiet grey of code blocks, which no text or control depends on |
| `border` on `background` | 1.1:1, 1.8:1 | the same grey for lines and frames; a form field's edge, which must be seen, is `text-muted` |
| `nav-hover` on `nav-pill` | 1.4:1 | the entry under the pointer: the pointer already marks it, and its text has its own floor |
| `logo-it` on `logo-tld` | 2.6:1 | ".it" in the logo, whose colours never change |
| `nav-pill` on `background` | 1.1:1, 18.8:1 | the header's pill and round buttons; what they hold has its own floor against the pill |

## How a site gets it

As an npm git dependency on a tag, see [releases.md](releases.md). Nothing is loaded at run time:
the build bakes the themes into the site's CSS.

## What does not follow a theme

- The logo keeps its colours in every theme ([#6](https://github.com/guhilling/design/issues/6),
  decided 2026-12-12). A design for an occasion, such as Christmas, may decorate it
  ([#12](https://github.com/guhilling/design/issues/12)).
- Other people's logos keep their colours (Kubernetes, Tux, Red Hat, …).
- Files a browser loads by itself: the favicon and the touch icon stay the logo's.
- hilling.it's backdrops are SVG files with fixed colours; they are drawn per theme (#7).
- The `theme-color` meta tag is set by the same script that sets `data-theme` (#8).
