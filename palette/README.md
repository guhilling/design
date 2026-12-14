# The palette

The colours Gunnar's sites and apps share: [hilling.it](https://github.com/guhilling/hilling-it-website)
and [TaskFest](https://github.com/guhilling/ai-assisted-todolist), on the web and in the apps.
They come from the hilling.it logo.

The rules (Gunnar, 2026-11-02, 2026-11-07, 2026-12-10 and 2026-12-14):
- Use these colours. A new one is added here, and only after asking Gunnar.
- Every logo but the sites' own keeps its own colours.
- The greys are plain greys, without a tint.
- The logo's colours are exact, in every step that holds one: they are printed on business cards.

![The steps, a row for each hue, and today's names](overview.svg)

## The steps

Every hue comes in five steps, and a step means the same in every hue: the same WCAG luminance,
and with it the same contrast ([doc/architecture.md](../doc/architecture.md), #10). A colour is
named `<hue>-<step>`, such as `blue-strong`.

`hues.json` defines them: each step's luminance, the most chroma it may take and its contract;
each hue's angle in OKLCH (or one per step), what differs from a step's defaults, and its anchors,
colours taken exactly instead of solved. `steps.py` solves each step for its luminance, with as
much chroma as the step allows and sRGB can show, and `test_steps.py` holds every step of every
hue to its contract and every anchor to its value.

<!-- steps:start -->
| | `tint` | `light` | `soft` | `strong` | `deep` |
| --- | --- | --- | --- | --- | --- |
| **red** | ![#ffe8e8](swatches/red-tint.svg) `#ffe8e8` | ![#ffbebf](swatches/red-light.svg) `#ffbebf` | ![#ff7b84](swatches/red-soft.svg) `#ff7b84` | ![#c11911](swatches/red-strong.svg) `#c11911` | ![#7e150e](swatches/red-deep.svg) `#7e150e` |
| **orange** | ![#ffe9de](swatches/orange-tint.svg) `#ffe9de` | ![#ffc19f](swatches/orange-light.svg) `#ffc19f` | ![#f28b4b](swatches/orange-soft.svg) `#f28b4b` logo-dot | ![#9e4900](swatches/orange-strong.svg) `#9e4900` | ![#66310b](swatches/orange-deep.svg) `#66310b` |
| **yellow** | ![#f9efb1](swatches/yellow-tint.svg) `#f9efb1` | ![#f0cd1e](swatches/yellow-light.svg) `#f0cd1e` | ![#c89f00](swatches/yellow-soft.svg) `#c89f00` | ![#815a00](swatches/yellow-strong.svg) `#815a00` | ![#593900](swatches/yellow-deep.svg) `#593900` |
| **green** | ![#e0f4ca](swatches/green-tint.svg) `#e0f4ca` | ![#b3dc7d](swatches/green-light.svg) `#b3dc7d` | ![#7eae2a](swatches/green-soft.svg) `#7eae2a` logo-green | ![#4a6b00](swatches/green-strong.svg) `#4a6b00` | ![#304606](swatches/green-deep.svg) `#304606` |
| **emerald** | ![#cbf8dc](swatches/emerald-tint.svg) `#cbf8dc` | ![#7ae3a8](swatches/emerald-light.svg) `#7ae3a8` | ![#00bb74](swatches/emerald-soft.svg) `#00bb74` | ![#007043](swatches/emerald-strong.svg) `#007043` | ![#00492a](swatches/emerald-deep.svg) `#00492a` |
| **teal** | ![#bef9f2](swatches/teal-tint.svg) `#bef9f2` | ![#46e5d7](swatches/teal-light.svg) `#46e5d7` | ![#00b7ac](swatches/teal-soft.svg) `#00b7ac` | ![#006d66](swatches/teal-strong.svg) `#006d66` | ![#004843](swatches/teal-deep.svg) `#004843` |
| **blue** | ![#dff0ff](swatches/blue-tint.svg) `#dff0ff` | ![#a3d4ff](swatches/blue-light.svg) `#a3d4ff` | ![#3aaaff](swatches/blue-soft.svg) `#3aaaff` | ![#0067a6](swatches/blue-strong.svg) `#0067a6` logo-blue | ![#06426b](swatches/blue-deep.svg) `#06426b` |
| **violet** | ![#f2eaff](swatches/violet-tint.svg) `#f2eaff` | ![#dbc5ff](swatches/violet-light.svg) `#dbc5ff` | ![#bd8dff](swatches/violet-soft.svg) `#bd8dff` | ![#84329d](swatches/violet-strong.svg) `#84329d` vfl-violet-light | ![#572b87](swatches/violet-deep.svg) `#572b87` vfl-violet |
| **magenta** | ![#ffe7f4](swatches/magenta-tint.svg) `#ffe7f4` | ![#ffbae1](swatches/magenta-light.svg) `#ffbae1` | ![#f37ac4](swatches/magenta-soft.svg) `#f37ac4` | ![#a3377d](swatches/magenta-strong.svg) `#a3377d` | ![#632c4e](swatches/magenta-deep.svg) `#632c4e` |
| **grey** | ![#ededed](swatches/grey-tint.svg) `#ededed` | ![#cecece](swatches/grey-light.svg) `#cecece` | ![#a4a4a4](swatches/grey-soft.svg) `#a4a4a4` | ![#616161](swatches/grey-strong.svg) `#616161` | ![#3f3f3f](swatches/grey-deep.svg) `#3f3f3f` |

| Step | Luminance | For | Contract | Lowest |
| --- | --- | --- | --- | --- |
| `tint` | 0.85 | Tinted surfaces on light pages, such as a chip behind strong text. | – | – |
| `light` | 0.62 | The accent, links and buttons on dark pages; the accent inside a box in strong or deep. | ≥ 12:1 on black; ≥ 3:1 on its strong; ≥ 4.5:1 on its deep | 13.34:1 (grey); 3.84:1 (blue); 6.40:1 (violet) |
| `soft` | 0.37 | Decoration; fills with black text. | ≥ 7:1 on black | 7.97:1 (green) |
| `strong` | 0.12 | The accent, links and buttons on light pages, with white text on it. | ≥ 6:1 on white; ≥ 4.5:1 on its tint | 6.02:1 (blue); 5.17:1 (blue) |
| `deep` | 0.05 | Tinted surfaces and boxes on dark pages. | – | – |

- **red**: Gunnar, 2026-12-14: the light steps 33° from the logo's orange; strong and deep at sRGB red's own hue, with more chroma, so they read as a pure red.
- **orange**: The logo's orange, exact; the hue is the anchor's.
- **yellow**: Gunnar, 2026-12-14: one yellow, turning toward gold as it darkens, so that its dark steps read ochre rather than olive.
- **green**: The logo's green, exact; the hue is the anchor's.
- **blue**: The logo's blue, exact; the hue is the anchor's. Gunnar, 2026-12-14: the only blue.
- **violet**: Gunnar, 2026-12-14: the VfL Osnabrück's two violets, exact, for a theme of its own: the light one as strong, the dark one as deep. The other steps keep the dark one's hue.
- **grey**: Plain greys, without a tint (Gunnar, 2026-12-10 and 2026-12-14).
<!-- steps:end -->

## Today's names

The colours the sites use today, by name, with their exact values. They stay until hilling.it and
TaskFest have moved to the steps; some are a step already (`logo-blue` is `blue-strong`).
Black replaced near-black, and charcoal dark-grey, on 2026-12-10 (Gunnar); both left once
hilling.it and TaskFest had moved. Green is the logo's: on hilling.it it stays in the logo;
TaskFest uses it as its own colour, in `logo-green-dark` wherever it has to be read on a light
background.

`aliases.json` holds them, `hues.json` the steps, and `python3 palette/generate.py` writes
`palette.json` (both together, for the sites and the themes), `palette.css` (custom properties
named `--palette-<name>`), the overview and the tables here, with a swatch in `swatches/` for each
colour; CI fails when any of them is stale. The groups below come from each colour's hue, so a new
colour finds its own; each group goes from light to dark.
Which colour a site uses for what, and the colours only one site needs, are each site's own
documentation: [hilling.it's](https://github.com/guhilling/hilling-it-website/blob/main/doc/colours.md)
and [TaskFest's](https://github.com/guhilling/ai-assisted-todolist/blob/main/doc/decisions/frontend.md#colours-and-faces-from-hillingits-new-site).

<!-- palette:start -->
### White and greys

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#ffffff](swatches/white.svg) | `white` | `#ffffff` | Light backgrounds; text on the blue. | 1.0:1 | 21.0:1 |
| ![#f2f2f2](swatches/light-grey.svg) | `light-grey` | `#f2f2f2` | Quiet surfaces and lines on light backgrounds; text on dark ones. | 1.1:1 | 18.8:1 |
| ![#a9a9a9](swatches/mid-grey.svg) | `mid-grey` | `#a9a9a9` | Secondary text on dark backgrounds. | 2.4:1 | 8.9:1 |
| ![#656565](swatches/grey.svg) | `grey` | `#656565` | Secondary text on light backgrounds; the edge of a form field. | 5.8:1 | 3.6:1 |
| ![#383838](swatches/charcoal.svg) | `charcoal` | `#383838` | Quiet surfaces and lines on dark backgrounds, set apart from black (1.8:1). | 11.7:1 | 1.8:1 |
| ![#000000](swatches/black.svg) | `black` | `#000000` | Text on light backgrounds; dark backgrounds; shadows and backdrops, with transparency. | 21.0:1 | 1.0:1 |

### Red

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#f3685e](swatches/pale-red.svg) | `pale-red` | `#f3685e` | The light red, just lighter (same hue and saturation): errors on dark grey surfaces. | 3.0:1 | 7.0:1 |
| ![#f04438](swatches/light-red.svg) | `light-red` | `#f04438` | Errors on dark backgrounds. | 3.8:1 | 5.6:1 |
| ![#b42318](swatches/red.svg) | `red` | `#b42318` | Errors on light backgrounds. | 6.6:1 | 3.2:1 |

### Orange

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#f28b4b](swatches/logo-dot.svg) | `logo-dot` | `#f28b4b` | The dot in the logo, on light backgrounds. | 2.5:1 | 8.6:1 |
| ![#be510e](swatches/logo-dot-dark.svg) | `logo-dot-dark` | `#be510e` | The logo's dot, just darker (same hue and saturation): orange text, and the edge of an orange surface, on light backgrounds. | 4.8:1 | 4.4:1 |

### Green

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#7eae2a](swatches/logo-green.svg) | `logo-green` | `#7eae2a` | The logo's green. On light backgrounds only as decoration: it fails contrast there. | 2.6:1 | 8.0:1 |
| ![#58791d](swatches/logo-green-dark.svg) | `logo-green-dark` | `#58791d` | The logo's green, just darker (same hue and saturation): green text on light backgrounds. | 5.0:1 | 4.2:1 |

### Blue

| | Name | Value | For | On white | On black |
| --- | --- | --- | --- | --- | --- |
| ![#a6d8f5](swatches/light-blue.svg) | `light-blue` | `#a6d8f5` | Links, accents and buttons on dark backgrounds. | 1.5:1 | 13.8:1 |
| ![#0067a6](swatches/logo-blue.svg) | `logo-blue` | `#0067a6` | The logo's blue: links, accents and buttons on light backgrounds. | 6.0:1 | 3.5:1 |
<!-- palette:end -->

Contrast is WCAG's: text needs 4.5:1 (AA), lines and shapes 3:1.

## The faces

Not colours, but shared the same way: Quicksand for the logo and the wordmarks, Space Grotesk for
headings and Inter Tight for running text, all from Google Fonts under the SIL Open Font License,
self-hosted rather than loaded from Google.
