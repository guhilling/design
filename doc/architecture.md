# Architecture: palette, roles, themes

> **Status (2026-12-14):** the palette with its steps (v0.6.0, #10, see
> [palette/README.md](../palette/README.md)), the roles, the contrast check and the themes exist
> (see [themes/README.md](../themes/README.md)): `hilling` and `taskfest` on today's names, and on
> the steps `sea`, `wood`, `vfl` (#11), `christmas` (#12) and `high-contrast`, which is also a mode
> (#23). The rest of this page is the plan, tracked by the epic
> [#1](https://github.com/guhilling/design/issues/1); each part says which issue builds it. Update
> the page in the same pull request that builds a part.

The goal: hilling.it and TaskFest switch colour themes the way they switch between light and dark
today, and no theme can reach a site with text that is too faint to read.

## Three layers

| Layer | File | Says | Who reads it |
| --- | --- | --- | --- |
| Palette | `palette/hues.json` → `palette/palette.json` | every colour, as **steps of a hue** (and today's names, until the sites have moved) | the generator |
| Roles | `themes/roles.json` | the roles, by group, and what each is for | the generator |
| Themes | `themes/<name>.theme.json` | which palette colour each role takes, per scheme; a new theme names **steps**: `accent` → `teal-strong` (light), `teal-light` (dark) | the generator |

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
and a theme, `themes/hilling.theme.json`, gives each role a palette colour for each scheme. The palette
has had its steps since #10, and the themes since #11 name them. The plan had been that
`roles.json` names the step and a theme only the hue; the first themes on steps showed that a theme
picks the step per role too (Christmas has its boxes in `green-deep` with `yellow-light` in them),
so a theme names the step, and the contract the steps keep is what makes that safe. The role names come from hilling.it's custom properties. A box,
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
construction, whichever hue it picks. The palette (#10, `palette/hues.json`) has five steps; the
contract is what `palette/test_steps.py` holds for every hue:

| Step | Luminance (WCAG) | Contract | For |
| --- | --- | --- | --- |
| `tint` | 0.85 | | tinted surfaces on light pages |
| `light` | 0.62 | ≥ 12:1 on black, ≥ 3:1 on its `strong`, ≥ 4.5:1 on its `deep` | the accent on dark pages; the accent inside a box |
| `soft` | 0.37 | ≥ 7:1 on black | decoration; fills with black text |
| `strong` | 0.12 | ≥ 6:1 on white, ≥ 4.5:1 on its `tint` | the accent and links on light pages, buttons with white text |
| `deep` | 0.05 | | tinted surfaces and boxes on dark pages |

Dark pages are black, so there is no step darker than `deep` (Gunnar, 2026-12-14). `soft`'s floor
is WCAG's AAA level for text, 7:1, because the logo's green, 7.97:1, cannot reach 8:1 (Gunnar,
2026-12-14).

The hue comes from OKLCH; each step is solved for WCAG luminance, so that equal steps mean equal
contrast, with as much chroma as the step allows and sRGB can show. **Anchors** are taken exactly,
and a test holds their values and that they meet their step's contract: the logo's colours,
because they are printed on business cards (logo blue is a `strong`, logo green and the logo's
orange are `soft`), and the VfL Osnabrück's two violets for a theme of its own, the light one a
`strong` and the dark one a `deep` (Gunnar, 2026-12-14; both meet their steps' contracts, so no
sixth step was needed). A row with an anchor and no hue of its own takes the anchor's hue in every
step; a row with two must name the anchor whose hue its other steps take (violet: the dark one).
`violet-strong` is 27° from `magenta-strong` in hue, under the 30° that the differ rules ask of
roles; nothing pairs the two today.

The hues are Gunnar's (2026-12-14): red, orange, yellow, green, emerald, teal, blue, violet,
magenta, and the greys, which have no hue. Two of them turn within their row:

- **Yellow** goes from 100° to 74° as it darkens. No bright yellow reaches 4.5:1 on white, and a
  dark yellow of one hue reads as olive; turned toward gold it reads ochre.
- **Red** is 17.6° in `tint`, `light` and `soft`, 33° from the logo's orange, and sRGB red's own
  29° in `strong` and `deep`, with more chroma, so that it reads as a pure red.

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
`#b42318` and the logo's orange, darkened (`#be510e`), are 16° apart and read alike. The hue is
OKLCH's, as in the palette. The palette's
`red-strong` and `orange-strong` are 21° apart, so a theme whose accent is orange takes its errors
on light pages from another hue (magenta, say); on dark pages, where errors are `light`, red and
orange are 32° apart.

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

**Stripes:** a band may be striped (the VfL's colours, 2026-12-14): `band-stripe` is its second
colour, which every pair on the band holds to as well, and `band-line` its top line, the accent
in every theme but `vfl`'s light scheme, whose accent would hardly show on its striped band. A
theme may leave both out: `generate.py` fills in the band's own colour and the accent.

**A strict theme** is held to stricter floors: `strict` in `pairs.json` names it, with WCAG AAA's
7:1 for text (1.4.6) and 4.5:1 for lines and shapes, our own choice, as AAA asks nothing more of
them; and with pairs of its own, which are then no longer exempt for it: its borders, the lines in
a box and the header's pill must reach 3:1. The theme `high-contrast` is the one (#23);
`generate.py` refuses a strict theme that does not exist, and a `high-contrast` that is not strict.

## The high-contrast mode

For visitors who need more contrast (#23, Gunnar, 2026-12-14): black, white, blue and yellow;
secondary text in a grey near black or white, at 7:1 like all text; borders that are seen; and no
red next to a green, red only for errors. It is a mode,
not a theme a visitor picks for its look: `data-contrast="more"` on `<html>` shows `high-contrast`
over whichever theme `data-theme` names, in light and dark, because its blocks come last in
`themes.css`. It is also a theme of its own (`data-theme="high-contrast"`, and in `themes.json`),
so a theme switch offers it and a site draws backdrops for it.

`themes.css` does not follow the system by itself. A site sets the attribute, before the first
paint, from a button beside the scheme switch or from `@media (prefers-contrast: more)` (macOS:
Increase contrast). Windows' contrast themes set `forced-colors` instead, where the browser picks
the colours itself; that needs nothing from a theme. A site turns the mode on when it is ready
for it: hilling.it first on its staging site. `themes.json` has no entry for the mode, only the
theme: what a site draws for a theme (hilling.it's backdrops) was checked against that theme's
colours, not the mode's, so a site drops such artwork while the mode is on.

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
