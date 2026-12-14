# Themes

A site colours with **roles**, never with colours: `color: var(--color-text)`, in its CSS and in
its inline SVGs. A **theme** says which palette colour each role takes, in the light and in the
dark scheme. `themes.css` sets them all as custom properties; a site imports it and picks the
theme on `<html>`:

```html
<html data-theme="hilling">
```

Where `data-theme` is missing, empty or names no theme, the theme is `hilling`. The scheme is the
visitor's system's (`@media (prefers-color-scheme: dark)`) unless `data-scheme="light"` or
`data-scheme="dark"` on `<html>` says otherwise, which is what a scheme switch sets. Every selector
is in `:where()`, so a site's own rule for a role wins over the theme, whatever the order of the
stylesheets. `data-contrast="more"` on `<html>` shows the high-contrast mode over any theme
([#23](https://github.com/guhilling/design/issues/23)); a site sets it, from a button or from
`@media (prefers-contrast: more)`.

- [`roles.json`](roles.json): the roles, by group, and what each is for; a site's CSS names them
  `--color-<role>`.
- [`hilling.theme.json`](hilling.theme.json): the theme `hilling`, what hilling.it shows today.
  A new theme is another `<name>.theme.json`.
- [`taskfest.theme.json`](taskfest.theme.json): the theme `taskfest`, what TaskFest's web front
  end shows ([#14](https://github.com/guhilling/design/issues/14)): hilling's, with the logo's
  green as its brand (darker on white) and the pale red for errors in dark.
- [`sea.theme.json`](sea.theme.json), [`wood.theme.json`](wood.theme.json) and
  [`vfl.theme.json`](vfl.theme.json): sea (teal, the logo's blue as brand), wood (orange, ochre,
  dark brown boxes) and the VfL Osnabrück's violet
  ([#11](https://github.com/guhilling/design/issues/11)), and
  [`christmas.theme.json`](christmas.theme.json): green, red and gold
  ([#12](https://github.com/guhilling/design/issues/12)). They name the palette's steps.
- [`high-contrast.theme.json`](high-contrast.theme.json): black, white, blue and yellow, held to
  WCAG AAA (`strict` in `pairs.json`); also the mode for `data-contrast="more"`
  ([#23](https://github.com/guhilling/design/issues/23)).
- [`logo.json`](logo.json): the logo's roles, the same in every theme, as its colours are printed
  (decided in [#6](https://github.com/guhilling/design/issues/6)).
- [`pairs.json`](pairs.json): which role is drawn on which, its contrast floor, the exemptions,
  and the roles that must differ; [`contrast.py`](contrast.py) checks every theme against it
  ([doc/architecture.md](../doc/architecture.md#the-contrast-check) says how).
- [`generate.py`](generate.py) writes `themes.css`, `themes.json` (the same values as data, for
  generators such as hilling.it's backdrops) and the tables below, and nothing while the contrast
  check fails; `test_generate.py` fails when any of them is stale, when a theme misses a role, and when it names a colour the palette does
  not have.

```sh
python3 themes/generate.py
python3 themes/contrast.py                                # every theme's ratios
python3 -m unittest discover -s themes -p 'test_*.py'
```

**A box** (hilling.it's cards and course list) shows the other scheme. Its roles are the `box-*`
ones, and a site maps them onto the page's inside a box, so that everything in the box, its
drawings included, follows:

```css
.card {
  --color-surface: var(--color-box-surface);
  --color-text: var(--color-box-text);
  /* … every box-* role */
}
```

A site derives what is its own from the roles: hilling.it's `--ill-accent` is `--color-accent`.

## The roles

<!-- themes:start -->
### The logo, in every theme

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-logo-name` | "hilling" in the logo; light where the page is dark | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-logo-tld` | the box behind ".it" | ![#7eae2a](../palette/swatches/logo-green.svg) `logo-green` | ![#7eae2a](../palette/swatches/logo-green.svg) `logo-green` |
| `--color-logo-it` | ".it" in its box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-logo-dot` | the dot; black where "hilling" is light | ![#f28b4b](../palette/swatches/logo-dot.svg) `logo-dot` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-logo-dot-on-dark` | the dot on a dark band, whatever the page's scheme | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |

### The theme hilling

#### The page

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-background` | the page | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-surface` | quiet areas: code blocks | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#383838](../palette/swatches/charcoal.svg) `charcoal` |
| `--color-border` | lines and frames | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#383838](../palette/swatches/charcoal.svg) `charcoal` |
| `--color-text` | text | ![#000000](../palette/swatches/black.svg) `black` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-text-muted` | secondary text: captions, notes; a form field's edge | ![#656565](../palette/swatches/grey.svg) `grey` | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` |
| `--color-heading` | headings, and the drawings' lines | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-link` | links in text | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-focus` | focus rings | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-accent` | hover underlines, the line above a card's title, buttons, the drawings' accent | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-on-accent` | text on the accent | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-error` | error messages and an invalid field's edge | ![#b42318](../palette/swatches/red.svg) `red` | ![#f04438](../palette/swatches/light-red.svg) `light-red` |
| `--color-brand` | the brand's colour in both schemes: the front page's main button, a course's facts | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` |
| `--color-on-brand` | text on the brand's colour | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### Frames

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-frame` | the photo's and the badges' frames, and cards framed like them | ![#ffffff](../palette/swatches/white.svg) `white` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-frame-heading` | headings in a framed card | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-frame-text-muted` | secondary text in a framed card | ![#656565](../palette/swatches/grey.svg) `grey` | ![#656565](../palette/swatches/grey.svg) `grey` |

#### Boxes, in the other scheme

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-box-surface` | a box: cards and the course list, in the other scheme | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-box-background` | a drawing's panels in a box | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-box-border` | lines in a box | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-box-text` | text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-text-muted` | secondary text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-heading` | headings in a box, and its drawings' lines | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-link` | links in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` |
| `--color-box-focus` | focus rings in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-accent` | the accent in a box, and its drawings' accent | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` |
| `--color-box-pill` | a pill in a box: a course's duration | ![#ffffff](../palette/swatches/white.svg) `white` | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` |
| `--color-box-on-pill` | text on a box's pill | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### The navigation

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-nav-pill` | the header's pill, and the round buttons beside it | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-nav-text` | the entries' text on the pill | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-current` | the current page's entry | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-on-current` | its text | ![#ffffff](../palette/swatches/white.svg) `white` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-nav-hover` | the entry under the pointer | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-nav-on-hover` | its text | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |

#### The band and the footer

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-band` | the footer, and the front page's band | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-stripe` | the band's second colour, in stripes; the band's own where a theme has none | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-text` | text on the band | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-band-muted` | secondary text on the band | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` |
| `--color-band-line` | the band's top line | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-band-gap` | the room between the band and the footer | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |

#### Contrast

| Pair | For | Floor | Light | Dark |
| --- | --- | --- | --- | --- |
| `text` on `background` |  | 4.5:1 | 21.0:1 | 18.8:1 |
| `text-muted` on `background` | secondary text; a form field's edge | 4.5:1 | 5.8:1 | 8.9:1 |
| `heading` on `background` |  | 4.5:1 | 21.0:1 | 21.0:1 |
| `link` on `background` |  | 4.5:1 | 6.0:1 | 13.8:1 |
| `error` on `background` |  | 4.5:1 | 6.6:1 | 5.6:1 |
| `focus` on `background` |  | 3.0:1 | 6.0:1 | 13.8:1 |
| `accent` on `background` | underlines, a button's shape | 3.0:1 | 6.0:1 | 13.8:1 |
| `brand` on `background` | the main button's shape | 3.0:1 | 6.0:1 | 3.5:1 |
| `text` on `surface` | code blocks | 4.5:1 | 18.8:1 | 10.5:1 |
| `text-muted` on `surface` |  | 4.5:1 | 5.2:1 | 5.0:1 |
| `heading` on `surface` |  | 4.5:1 | 18.8:1 | 11.7:1 |
| `link` on `surface` |  | 4.5:1 | 5.4:1 | 7.7:1 |
| `on-accent` on `accent` | buttons | 4.5:1 | 6.0:1 | 13.8:1 |
| `on-brand` on `brand` | the main button | 4.5:1 | 6.0:1 | 6.0:1 |
| `frame-heading` on `frame` |  | 4.5:1 | 21.0:1 | 18.8:1 |
| `frame-text-muted` on `frame` |  | 4.5:1 | 5.8:1 | 5.2:1 |
| `box-surface` on `background` | a box against the page | 3.0:1 | 6.0:1 | 18.8:1 |
| `box-text` on `box-surface` |  | 4.5:1 | 6.0:1 | 18.8:1 |
| `box-text-muted` on `box-surface` |  | 4.5:1 | 6.0:1 | 18.8:1 |
| `box-heading` on `box-surface` |  | 4.5:1 | 6.0:1 | 18.8:1 |
| `box-link` on `box-surface` |  | 4.5:1 | 6.0:1 | 5.4:1 |
| `box-focus` on `box-surface` |  | 3.0:1 | 6.0:1 | 18.8:1 |
| `box-accent` on `box-surface` | a drawing's accent in a box | 3.0:1 | 3.9:1 | 5.4:1 |
| `box-heading` on `box-background` | a drawing's lines on its panels | 3.0:1 | 6.0:1 | 21.0:1 |
| `box-accent` on `box-background` |  | 3.0:1 | 3.9:1 | 6.0:1 |
| `box-on-pill` on `box-pill` |  | 4.5:1 | 21.0:1 | 6.0:1 |
| `box-pill` on `box-surface` |  | 3.0:1 | 6.0:1 | 5.4:1 |
| `nav-text` on `nav-pill` |  | 4.5:1 | 18.8:1 | 18.8:1 |
| `nav-current` on `nav-pill` |  | 3.0:1 | 5.4:1 | 18.8:1 |
| `nav-on-current` on `nav-current` |  | 4.5:1 | 6.0:1 | 13.8:1 |
| `nav-on-hover` on `nav-hover` |  | 4.5:1 | 13.8:1 | 13.8:1 |
| `band-text` on `band` |  | 4.5:1 | 18.8:1 | 18.8:1 |
| `band-muted` on `band` |  | 4.5:1 | 8.9:1 | 8.9:1 |
| `band-text` on `band-stripe` |  | 4.5:1 | 18.8:1 | 18.8:1 |
| `band-muted` on `band-stripe` |  | 4.5:1 | 8.9:1 | 8.9:1 |
| `band-line` on `band` | the band's top line | 3.0:1 | 3.5:1 | 13.8:1 |
| `band-line` on `band-stripe` |  | 3.0:1 | 3.5:1 | 13.8:1 |
| `logo-name` on `background` | "hilling" in the header; large, so a line's floor | 3.0:1 | 6.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.1:1 | 1.8:1 |
| `border` on `background` | exempt: the quiet grey of lines and frames; a form field's edge, which must be seen, is text-muted (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.1:1 | 1.8:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 1.4:1 | 1.4:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |
| `nav-pill` on `background` | exempt: the header's grey pill and round buttons: what they hold (text, icons) has its own floor against the pill (Gunnar, 2026-12-13 (#4)) | none | 1.1:1 | 18.8:1 |

### The theme christmas

#### The page

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-background` | the page | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-surface` | quiet areas: code blocks | ![#e0f4ca](../palette/swatches/green-tint.svg) `green-tint` | ![#304606](../palette/swatches/green-deep.svg) `green-deep` |
| `--color-border` | lines and frames | ![#e0f4ca](../palette/swatches/green-tint.svg) `green-tint` | ![#304606](../palette/swatches/green-deep.svg) `green-deep` |
| `--color-text` | text | ![#000000](../palette/swatches/black.svg) `black` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-text-muted` | secondary text: captions, notes; a form field's edge | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-heading` | headings, and the drawings' lines | ![#304606](../palette/swatches/green-deep.svg) `green-deep` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-link` | links in text | ![#4a6b00](../palette/swatches/green-strong.svg) `green-strong` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-focus` | focus rings | ![#4a6b00](../palette/swatches/green-strong.svg) `green-strong` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-accent` | hover underlines, the line above a card's title, buttons, the drawings' accent | ![#4a6b00](../palette/swatches/green-strong.svg) `green-strong` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-on-accent` | text on the accent | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-error` | error messages and an invalid field's edge | ![#a3377d](../palette/swatches/magenta-strong.svg) `magenta-strong` | ![#ffbae1](../palette/swatches/magenta-light.svg) `magenta-light` |
| `--color-brand` | the brand's colour in both schemes: the front page's main button, a course's facts | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` |
| `--color-on-brand` | text on the brand's colour | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### Frames

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-frame` | the photo's and the badges' frames, and cards framed like them | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-frame-heading` | headings in a framed card | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-frame-text-muted` | secondary text in a framed card | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` |

#### Boxes, in the other scheme

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-box-surface` | a box: cards and the course list, in the other scheme | ![#304606](../palette/swatches/green-deep.svg) `green-deep` | ![#e0f4ca](../palette/swatches/green-tint.svg) `green-tint` |
| `--color-box-background` | a drawing's panels in a box | ![#304606](../palette/swatches/green-deep.svg) `green-deep` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-box-border` | lines in a box | ![#304606](../palette/swatches/green-deep.svg) `green-deep` | ![#e0f4ca](../palette/swatches/green-tint.svg) `green-tint` |
| `--color-box-text` | text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-text-muted` | secondary text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-heading` | headings in a box, and its drawings' lines | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-link` | links in a box | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#4a6b00](../palette/swatches/green-strong.svg) `green-strong` |
| `--color-box-focus` | focus rings in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-accent` | the accent in a box, and its drawings' accent | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` |
| `--color-box-pill` | a pill in a box: a course's duration | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` |
| `--color-box-on-pill` | text on a box's pill | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### The navigation

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-nav-pill` | the header's pill, and the round buttons beside it | ![#e0f4ca](../palette/swatches/green-tint.svg) `green-tint` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-nav-text` | the entries' text on the pill | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-current` | the current page's entry | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-on-current` | its text | ![#ffffff](../palette/swatches/white.svg) `white` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-nav-hover` | the entry under the pointer | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-nav-on-hover` | its text | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |

#### The band and the footer

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-band` | the footer, and the front page's band | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-stripe` | the band's second colour, in stripes; the band's own where a theme has none | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-text` | text on the band | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-band-muted` | secondary text on the band | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-band-line` | the band's top line | ![#4a6b00](../palette/swatches/green-strong.svg) `green-strong` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-band-gap` | the room between the band and the footer | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` |

#### Contrast

| Pair | For | Floor | Light | Dark |
| --- | --- | --- | --- | --- |
| `text` on `background` |  | 4.5:1 | 21.0:1 | 17.9:1 |
| `text-muted` on `background` | secondary text; a form field's edge | 4.5:1 | 6.2:1 | 13.3:1 |
| `heading` on `background` |  | 4.5:1 | 10.5:1 | 21.0:1 |
| `link` on `background` |  | 4.5:1 | 6.2:1 | 13.5:1 |
| `error` on `background` |  | 4.5:1 | 6.2:1 | 13.4:1 |
| `focus` on `background` |  | 3.0:1 | 6.2:1 | 13.5:1 |
| `accent` on `background` | underlines, a button's shape | 3.0:1 | 6.2:1 | 13.5:1 |
| `brand` on `background` | the main button's shape | 3.0:1 | 6.1:1 | 3.4:1 |
| `text` on `surface` | code blocks | 4.5:1 | 18.0:1 | 8.9:1 |
| `text-muted` on `surface` |  | 4.5:1 | 5.3:1 | 6.7:1 |
| `heading` on `surface` |  | 4.5:1 | 9.0:1 | 10.5:1 |
| `link` on `surface` |  | 4.5:1 | 5.3:1 | 6.7:1 |
| `on-accent` on `accent` | buttons | 4.5:1 | 6.2:1 | 13.5:1 |
| `on-brand` on `brand` | the main button | 4.5:1 | 6.1:1 | 6.1:1 |
| `frame-heading` on `frame` |  | 4.5:1 | 21.0:1 | 17.9:1 |
| `frame-text-muted` on `frame` |  | 4.5:1 | 6.2:1 | 5.3:1 |
| `box-surface` on `background` | a box against the page | 3.0:1 | 10.5:1 | 18.0:1 |
| `box-text` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-text-muted` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-heading` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-link` on `box-surface` |  | 4.5:1 | 6.7:1 | 5.3:1 |
| `box-focus` on `box-surface` |  | 3.0:1 | 10.5:1 | 18.0:1 |
| `box-accent` on `box-surface` | a drawing's accent in a box | 3.0:1 | 6.7:1 | 5.3:1 |
| `box-heading` on `box-background` | a drawing's lines on its panels | 3.0:1 | 10.5:1 | 21.0:1 |
| `box-accent` on `box-background` |  | 3.0:1 | 6.7:1 | 6.1:1 |
| `box-on-pill` on `box-pill` |  | 4.5:1 | 13.5:1 | 6.1:1 |
| `box-pill` on `box-surface` |  | 3.0:1 | 6.7:1 | 5.3:1 |
| `nav-text` on `nav-pill` |  | 4.5:1 | 18.0:1 | 17.9:1 |
| `nav-current` on `nav-pill` |  | 3.0:1 | 5.3:1 | 17.9:1 |
| `nav-on-current` on `nav-current` |  | 4.5:1 | 6.1:1 | 13.5:1 |
| `nav-on-hover` on `nav-hover` |  | 4.5:1 | 13.5:1 | 13.5:1 |
| `band-text` on `band` |  | 4.5:1 | 17.9:1 | 17.9:1 |
| `band-muted` on `band` |  | 4.5:1 | 13.3:1 | 13.3:1 |
| `band-text` on `band-stripe` |  | 4.5:1 | 17.9:1 | 17.9:1 |
| `band-muted` on `band-stripe` |  | 4.5:1 | 13.3:1 | 13.3:1 |
| `band-line` on `band` | the band's top line | 3.0:1 | 3.4:1 | 13.5:1 |
| `band-line` on `band-stripe` |  | 3.0:1 | 3.4:1 | 13.5:1 |
| `logo-name` on `background` | "hilling" in the header; large, so a line's floor | 3.0:1 | 6.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 2.0:1 |
| `border` on `background` | exempt: the quiet grey of lines and frames; a form field's edge, which must be seen, is text-muted (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 2.0:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 1.3:1 | 1.3:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |
| `nav-pill` on `background` | exempt: the header's grey pill and round buttons: what they hold (text, icons) has its own floor against the pill (Gunnar, 2026-12-13 (#4)) | none | 1.2:1 | 17.9:1 |

### The theme high-contrast

#### The page

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-background` | the page | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-surface` | quiet areas: code blocks | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-border` | lines and frames | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#a4a4a4](../palette/swatches/grey-soft.svg) `grey-soft` |
| `--color-text` | text | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-text-muted` | secondary text: captions, notes; a form field's edge | ![#3f3f3f](../palette/swatches/grey-deep.svg) `grey-deep` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-heading` | headings, and the drawings' lines | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-link` | links in text | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-focus` | focus rings | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-accent` | hover underlines, the line above a card's title, buttons, the drawings' accent | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-on-accent` | text on the accent | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-error` | error messages and an invalid field's edge | ![#7e150e](../palette/swatches/red-deep.svg) `red-deep` | ![#ffbebf](../palette/swatches/red-light.svg) `red-light` |
| `--color-brand` | the brand's colour in both schemes: the front page's main button, a course's facts | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#a3d4ff](../palette/swatches/blue-light.svg) `blue-light` |
| `--color-on-brand` | text on the brand's colour | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |

#### Frames

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-frame` | the photo's and the badges' frames, and cards framed like them | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-frame-heading` | headings in a framed card | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-frame-text-muted` | secondary text in a framed card | ![#3f3f3f](../palette/swatches/grey-deep.svg) `grey-deep` | ![#3f3f3f](../palette/swatches/grey-deep.svg) `grey-deep` |

#### Boxes, in the other scheme

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-box-surface` | a box: cards and the course list, in the other scheme | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-box-background` | a drawing's panels in a box | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-box-border` | lines in a box | ![#a4a4a4](../palette/swatches/grey-soft.svg) `grey-soft` | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` |
| `--color-box-text` | text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-text-muted` | secondary text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-heading` | headings in a box, and its drawings' lines | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-link` | links in a box | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` |
| `--color-box-focus` | focus rings in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-accent` | the accent in a box, and its drawings' accent | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` |
| `--color-box-pill` | a pill in a box: a course's duration | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-on-pill` | text on a box's pill | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### The navigation

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-nav-pill` | the header's pill, and the round buttons beside it | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-nav-text` | the entries' text on the pill | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-current` | the current page's entry | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-on-current` | its text | ![#000000](../palette/swatches/black.svg) `black` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-nav-hover` | the entry under the pointer | ![#a3d4ff](../palette/swatches/blue-light.svg) `blue-light` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-nav-on-hover` | its text | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |

#### The band and the footer

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-band` | the footer, and the front page's band | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-stripe` | the band's second colour, in stripes; the band's own where a theme has none | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-text` | text on the band | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-band-muted` | secondary text on the band | ![#3f3f3f](../palette/swatches/grey-deep.svg) `grey-deep` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-band-line` | the band's top line | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-band-gap` | the room between the band and the footer | ![#000000](../palette/swatches/black.svg) `black` | ![#3f3f3f](../palette/swatches/grey-deep.svg) `grey-deep` |

#### Contrast

| Pair | For | Floor | Light | Dark |
| --- | --- | --- | --- | --- |
| `text` on `background` |  | 7.0:1 | 21.0:1 | 21.0:1 |
| `text-muted` on `background` | secondary text; a form field's edge | 7.0:1 | 10.5:1 | 17.9:1 |
| `heading` on `background` |  | 7.0:1 | 21.0:1 | 21.0:1 |
| `link` on `background` |  | 7.0:1 | 10.5:1 | 13.5:1 |
| `error` on `background` |  | 7.0:1 | 10.5:1 | 13.4:1 |
| `focus` on `background` |  | 4.5:1 | 10.5:1 | 13.5:1 |
| `accent` on `background` | underlines, a button's shape | 4.5:1 | 10.5:1 | 13.5:1 |
| `brand` on `background` | the main button's shape | 4.5:1 | 10.5:1 | 13.4:1 |
| `text` on `surface` | code blocks | 7.0:1 | 17.9:1 | 21.0:1 |
| `text-muted` on `surface` |  | 7.0:1 | 9.0:1 | 17.9:1 |
| `heading` on `surface` |  | 7.0:1 | 17.9:1 | 21.0:1 |
| `link` on `surface` |  | 7.0:1 | 9.0:1 | 13.5:1 |
| `on-accent` on `accent` | buttons | 7.0:1 | 10.5:1 | 13.5:1 |
| `on-brand` on `brand` | the main button | 7.0:1 | 10.5:1 | 13.4:1 |
| `frame-heading` on `frame` |  | 7.0:1 | 21.0:1 | 21.0:1 |
| `frame-text-muted` on `frame` |  | 7.0:1 | 10.5:1 | 10.5:1 |
| `box-surface` on `background` | a box against the page | 4.5:1 | 21.0:1 | 21.0:1 |
| `box-text` on `box-surface` |  | 7.0:1 | 21.0:1 | 21.0:1 |
| `box-text-muted` on `box-surface` |  | 7.0:1 | 21.0:1 | 21.0:1 |
| `box-heading` on `box-surface` |  | 7.0:1 | 21.0:1 | 21.0:1 |
| `box-link` on `box-surface` |  | 7.0:1 | 13.5:1 | 10.5:1 |
| `box-focus` on `box-surface` |  | 4.5:1 | 21.0:1 | 21.0:1 |
| `box-accent` on `box-surface` | a drawing's accent in a box | 4.5:1 | 13.5:1 | 10.5:1 |
| `box-heading` on `box-background` | a drawing's lines on its panels | 4.5:1 | 21.0:1 | 21.0:1 |
| `box-accent` on `box-background` |  | 4.5:1 | 13.5:1 | 10.5:1 |
| `box-on-pill` on `box-pill` |  | 7.0:1 | 13.5:1 | 21.0:1 |
| `box-pill` on `box-surface` |  | 4.5:1 | 13.5:1 | 21.0:1 |
| `nav-text` on `nav-pill` |  | 7.0:1 | 21.0:1 | 21.0:1 |
| `nav-current` on `nav-pill` |  | 4.5:1 | 13.5:1 | 21.0:1 |
| `nav-on-current` on `nav-current` |  | 7.0:1 | 13.5:1 | 13.5:1 |
| `nav-on-hover` on `nav-hover` |  | 7.0:1 | 13.4:1 | 13.5:1 |
| `band-text` on `band` |  | 7.0:1 | 17.9:1 | 21.0:1 |
| `band-muted` on `band` |  | 7.0:1 | 9.0:1 | 13.3:1 |
| `band-text` on `band-stripe` |  | 7.0:1 | 17.9:1 | 21.0:1 |
| `band-muted` on `band-stripe` |  | 7.0:1 | 9.0:1 | 13.3:1 |
| `band-line` on `band` | the band's top line | 4.5:1 | 9.0:1 | 13.5:1 |
| `band-line` on `band-stripe` |  | 4.5:1 | 9.0:1 | 13.5:1 |
| `logo-name` on `background` | "hilling" in the header; large, so a line's floor | 4.5:1 | 6.0:1 | 21.0:1 |
| `border` on `background` | lines and frames, which must be seen | 3.0:1 | 6.2:1 | 8.4:1 |
| `box-border` on `box-surface` | lines in a box, which must be seen | 3.0:1 | 8.4:1 | 6.2:1 |
| `nav-pill` on `background` | the header's pill and round buttons, which must be seen | 3.0:1 | 21.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 1.0:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 13.4:1 | 1.6:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |

### The theme sea

#### The page

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-background` | the page | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-surface` | quiet areas: code blocks | ![#bef9f2](../palette/swatches/teal-tint.svg) `teal-tint` | ![#004843](../palette/swatches/teal-deep.svg) `teal-deep` |
| `--color-border` | lines and frames | ![#bef9f2](../palette/swatches/teal-tint.svg) `teal-tint` | ![#004843](../palette/swatches/teal-deep.svg) `teal-deep` |
| `--color-text` | text | ![#000000](../palette/swatches/black.svg) `black` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-text-muted` | secondary text: captions, notes; a form field's edge | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-heading` | headings, and the drawings' lines | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-link` | links in text | ![#006d66](../palette/swatches/teal-strong.svg) `teal-strong` | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` |
| `--color-focus` | focus rings | ![#006d66](../palette/swatches/teal-strong.svg) `teal-strong` | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` |
| `--color-accent` | hover underlines, the line above a card's title, buttons, the drawings' accent | ![#006d66](../palette/swatches/teal-strong.svg) `teal-strong` | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` |
| `--color-on-accent` | text on the accent | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-error` | error messages and an invalid field's edge | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` | ![#ffbebf](../palette/swatches/red-light.svg) `red-light` |
| `--color-brand` | the brand's colour in both schemes: the front page's main button, a course's facts | ![#0067a6](../palette/swatches/blue-strong.svg) `blue-strong` | ![#0067a6](../palette/swatches/blue-strong.svg) `blue-strong` |
| `--color-on-brand` | text on the brand's colour | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### Frames

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-frame` | the photo's and the badges' frames, and cards framed like them | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-frame-heading` | headings in a framed card | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-frame-text-muted` | secondary text in a framed card | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` |

#### Boxes, in the other scheme

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-box-surface` | a box: cards and the course list, in the other scheme | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#bef9f2](../palette/swatches/teal-tint.svg) `teal-tint` |
| `--color-box-background` | a drawing's panels in a box | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-box-border` | lines in a box | ![#06426b](../palette/swatches/blue-deep.svg) `blue-deep` | ![#bef9f2](../palette/swatches/teal-tint.svg) `teal-tint` |
| `--color-box-text` | text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-text-muted` | secondary text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-heading` | headings in a box, and its drawings' lines | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-link` | links in a box | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` | ![#006d66](../palette/swatches/teal-strong.svg) `teal-strong` |
| `--color-box-focus` | focus rings in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-accent` | the accent in a box, and its drawings' accent | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` | ![#0067a6](../palette/swatches/blue-strong.svg) `blue-strong` |
| `--color-box-pill` | a pill in a box: a course's duration | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` | ![#0067a6](../palette/swatches/blue-strong.svg) `blue-strong` |
| `--color-box-on-pill` | text on a box's pill | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### The navigation

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-nav-pill` | the header's pill, and the round buttons beside it | ![#bef9f2](../palette/swatches/teal-tint.svg) `teal-tint` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-nav-text` | the entries' text on the pill | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-current` | the current page's entry | ![#0067a6](../palette/swatches/blue-strong.svg) `blue-strong` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-on-current` | its text | ![#ffffff](../palette/swatches/white.svg) `white` | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` |
| `--color-nav-hover` | the entry under the pointer | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` |
| `--color-nav-on-hover` | its text | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |

#### The band and the footer

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-band` | the footer, and the front page's band | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-stripe` | the band's second colour, in stripes; the band's own where a theme has none | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-text` | text on the band | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-band-muted` | secondary text on the band | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-band-line` | the band's top line | ![#006d66](../palette/swatches/teal-strong.svg) `teal-strong` | ![#46e5d7](../palette/swatches/teal-light.svg) `teal-light` |
| `--color-band-gap` | the room between the band and the footer | ![#bef9f2](../palette/swatches/teal-tint.svg) `teal-tint` | ![#bef9f2](../palette/swatches/teal-tint.svg) `teal-tint` |

#### Contrast

| Pair | For | Floor | Light | Dark |
| --- | --- | --- | --- | --- |
| `text` on `background` |  | 4.5:1 | 21.0:1 | 17.9:1 |
| `text-muted` on `background` | secondary text; a form field's edge | 4.5:1 | 6.2:1 | 13.3:1 |
| `heading` on `background` |  | 4.5:1 | 10.5:1 | 21.0:1 |
| `link` on `background` |  | 4.5:1 | 6.2:1 | 13.4:1 |
| `error` on `background` |  | 4.5:1 | 6.1:1 | 13.4:1 |
| `focus` on `background` |  | 3.0:1 | 6.2:1 | 13.4:1 |
| `accent` on `background` | underlines, a button's shape | 3.0:1 | 6.2:1 | 13.4:1 |
| `brand` on `background` | the main button's shape | 3.0:1 | 6.0:1 | 3.5:1 |
| `text` on `surface` | code blocks | 4.5:1 | 18.0:1 | 8.9:1 |
| `text-muted` on `surface` |  | 4.5:1 | 5.3:1 | 6.6:1 |
| `heading` on `surface` |  | 4.5:1 | 9.0:1 | 10.5:1 |
| `link` on `surface` |  | 4.5:1 | 5.3:1 | 6.7:1 |
| `on-accent` on `accent` | buttons | 4.5:1 | 6.2:1 | 13.4:1 |
| `on-brand` on `brand` | the main button | 4.5:1 | 6.0:1 | 6.0:1 |
| `frame-heading` on `frame` |  | 4.5:1 | 21.0:1 | 17.9:1 |
| `frame-text-muted` on `frame` |  | 4.5:1 | 6.2:1 | 5.3:1 |
| `box-surface` on `background` | a box against the page | 3.0:1 | 10.5:1 | 18.0:1 |
| `box-text` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-text-muted` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-heading` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-link` on `box-surface` |  | 4.5:1 | 6.7:1 | 5.3:1 |
| `box-focus` on `box-surface` |  | 3.0:1 | 10.5:1 | 18.0:1 |
| `box-accent` on `box-surface` | a drawing's accent in a box | 3.0:1 | 6.7:1 | 5.2:1 |
| `box-heading` on `box-background` | a drawing's lines on its panels | 3.0:1 | 10.5:1 | 21.0:1 |
| `box-accent` on `box-background` |  | 3.0:1 | 6.7:1 | 6.0:1 |
| `box-on-pill` on `box-pill` |  | 4.5:1 | 13.4:1 | 6.0:1 |
| `box-pill` on `box-surface` |  | 3.0:1 | 6.7:1 | 5.2:1 |
| `nav-text` on `nav-pill` |  | 4.5:1 | 18.0:1 | 17.9:1 |
| `nav-current` on `nav-pill` |  | 3.0:1 | 5.2:1 | 17.9:1 |
| `nav-on-current` on `nav-current` |  | 4.5:1 | 6.0:1 | 13.4:1 |
| `nav-on-hover` on `nav-hover` |  | 4.5:1 | 13.4:1 | 13.4:1 |
| `band-text` on `band` |  | 4.5:1 | 17.9:1 | 17.9:1 |
| `band-muted` on `band` |  | 4.5:1 | 13.3:1 | 13.3:1 |
| `band-text` on `band-stripe` |  | 4.5:1 | 17.9:1 | 17.9:1 |
| `band-muted` on `band-stripe` |  | 4.5:1 | 13.3:1 | 13.3:1 |
| `band-line` on `band` | the band's top line | 3.0:1 | 3.4:1 | 13.4:1 |
| `band-line` on `band-stripe` |  | 3.0:1 | 3.4:1 | 13.4:1 |
| `logo-name` on `background` | "hilling" in the header; large, so a line's floor | 3.0:1 | 6.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 2.0:1 |
| `border` on `background` | exempt: the quiet grey of lines and frames; a form field's edge, which must be seen, is text-muted (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 2.0:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 1.3:1 | 1.3:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |
| `nav-pill` on `background` | exempt: the header's grey pill and round buttons: what they hold (text, icons) has its own floor against the pill (Gunnar, 2026-12-13 (#4)) | none | 1.2:1 | 17.9:1 |

### The theme taskfest

#### The page

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-background` | the page | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-surface` | quiet areas: code blocks | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#383838](../palette/swatches/charcoal.svg) `charcoal` |
| `--color-border` | lines and frames | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#383838](../palette/swatches/charcoal.svg) `charcoal` |
| `--color-text` | text | ![#000000](../palette/swatches/black.svg) `black` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-text-muted` | secondary text: captions, notes; a form field's edge | ![#656565](../palette/swatches/grey.svg) `grey` | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` |
| `--color-heading` | headings, and the drawings' lines | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-link` | links in text | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-focus` | focus rings | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-accent` | hover underlines, the line above a card's title, buttons, the drawings' accent | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-on-accent` | text on the accent | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-error` | error messages and an invalid field's edge | ![#b42318](../palette/swatches/red.svg) `red` | ![#f3685e](../palette/swatches/pale-red.svg) `pale-red` |
| `--color-brand` | the brand's colour in both schemes: the front page's main button, a course's facts | ![#58791d](../palette/swatches/logo-green-dark.svg) `logo-green-dark` | ![#7eae2a](../palette/swatches/logo-green.svg) `logo-green` |
| `--color-on-brand` | text on the brand's colour | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |

#### Frames

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-frame` | the photo's and the badges' frames, and cards framed like them | ![#ffffff](../palette/swatches/white.svg) `white` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-frame-heading` | headings in a framed card | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-frame-text-muted` | secondary text in a framed card | ![#656565](../palette/swatches/grey.svg) `grey` | ![#656565](../palette/swatches/grey.svg) `grey` |

#### Boxes, in the other scheme

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-box-surface` | a box: cards and the course list, in the other scheme | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-box-background` | a drawing's panels in a box | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-box-border` | lines in a box | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-box-text` | text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-text-muted` | secondary text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-heading` | headings in a box, and its drawings' lines | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-link` | links in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` |
| `--color-box-focus` | focus rings in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-accent` | the accent in a box, and its drawings' accent | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` |
| `--color-box-pill` | a pill in a box: a course's duration | ![#ffffff](../palette/swatches/white.svg) `white` | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` |
| `--color-box-on-pill` | text on a box's pill | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### The navigation

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-nav-pill` | the header's pill, and the round buttons beside it | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-nav-text` | the entries' text on the pill | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-current` | the current page's entry | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-on-current` | its text | ![#ffffff](../palette/swatches/white.svg) `white` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-nav-hover` | the entry under the pointer | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-nav-on-hover` | its text | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |

#### The band and the footer

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-band` | the footer, and the front page's band | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-stripe` | the band's second colour, in stripes; the band's own where a theme has none | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-text` | text on the band | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-band-muted` | secondary text on the band | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` |
| `--color-band-line` | the band's top line | ![#0067a6](../palette/swatches/logo-blue.svg) `logo-blue` | ![#a6d8f5](../palette/swatches/light-blue.svg) `light-blue` |
| `--color-band-gap` | the room between the band and the footer | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |

#### Contrast

| Pair | For | Floor | Light | Dark |
| --- | --- | --- | --- | --- |
| `text` on `background` |  | 4.5:1 | 21.0:1 | 18.8:1 |
| `text-muted` on `background` | secondary text; a form field's edge | 4.5:1 | 5.8:1 | 8.9:1 |
| `heading` on `background` |  | 4.5:1 | 21.0:1 | 21.0:1 |
| `link` on `background` |  | 4.5:1 | 6.0:1 | 13.8:1 |
| `error` on `background` |  | 4.5:1 | 6.6:1 | 7.0:1 |
| `focus` on `background` |  | 3.0:1 | 6.0:1 | 13.8:1 |
| `accent` on `background` | underlines, a button's shape | 3.0:1 | 6.0:1 | 13.8:1 |
| `brand` on `background` | the main button's shape | 3.0:1 | 5.0:1 | 8.0:1 |
| `text` on `surface` | code blocks | 4.5:1 | 18.8:1 | 10.5:1 |
| `text-muted` on `surface` |  | 4.5:1 | 5.2:1 | 5.0:1 |
| `heading` on `surface` |  | 4.5:1 | 18.8:1 | 11.7:1 |
| `link` on `surface` |  | 4.5:1 | 5.4:1 | 7.7:1 |
| `on-accent` on `accent` | buttons | 4.5:1 | 6.0:1 | 13.8:1 |
| `on-brand` on `brand` | the main button | 4.5:1 | 5.0:1 | 8.0:1 |
| `frame-heading` on `frame` |  | 4.5:1 | 21.0:1 | 18.8:1 |
| `frame-text-muted` on `frame` |  | 4.5:1 | 5.8:1 | 5.2:1 |
| `box-surface` on `background` | a box against the page | 3.0:1 | 6.0:1 | 18.8:1 |
| `box-text` on `box-surface` |  | 4.5:1 | 6.0:1 | 18.8:1 |
| `box-text-muted` on `box-surface` |  | 4.5:1 | 6.0:1 | 18.8:1 |
| `box-heading` on `box-surface` |  | 4.5:1 | 6.0:1 | 18.8:1 |
| `box-link` on `box-surface` |  | 4.5:1 | 6.0:1 | 5.4:1 |
| `box-focus` on `box-surface` |  | 3.0:1 | 6.0:1 | 18.8:1 |
| `box-accent` on `box-surface` | a drawing's accent in a box | 3.0:1 | 3.9:1 | 5.4:1 |
| `box-heading` on `box-background` | a drawing's lines on its panels | 3.0:1 | 6.0:1 | 21.0:1 |
| `box-accent` on `box-background` |  | 3.0:1 | 3.9:1 | 6.0:1 |
| `box-on-pill` on `box-pill` |  | 4.5:1 | 21.0:1 | 6.0:1 |
| `box-pill` on `box-surface` |  | 3.0:1 | 6.0:1 | 5.4:1 |
| `nav-text` on `nav-pill` |  | 4.5:1 | 18.8:1 | 18.8:1 |
| `nav-current` on `nav-pill` |  | 3.0:1 | 5.4:1 | 18.8:1 |
| `nav-on-current` on `nav-current` |  | 4.5:1 | 6.0:1 | 13.8:1 |
| `nav-on-hover` on `nav-hover` |  | 4.5:1 | 13.8:1 | 13.8:1 |
| `band-text` on `band` |  | 4.5:1 | 18.8:1 | 18.8:1 |
| `band-muted` on `band` |  | 4.5:1 | 8.9:1 | 8.9:1 |
| `band-text` on `band-stripe` |  | 4.5:1 | 18.8:1 | 18.8:1 |
| `band-muted` on `band-stripe` |  | 4.5:1 | 8.9:1 | 8.9:1 |
| `band-line` on `band` | the band's top line | 3.0:1 | 3.5:1 | 13.8:1 |
| `band-line` on `band-stripe` |  | 3.0:1 | 3.5:1 | 13.8:1 |
| `logo-name` on `background` | "hilling" in the header; large, so a line's floor | 3.0:1 | 6.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.1:1 | 1.8:1 |
| `border` on `background` | exempt: the quiet grey of lines and frames; a form field's edge, which must be seen, is text-muted (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.1:1 | 1.8:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 1.4:1 | 1.4:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |
| `nav-pill` on `background` | exempt: the header's grey pill and round buttons: what they hold (text, icons) has its own floor against the pill (Gunnar, 2026-12-13 (#4)) | none | 1.1:1 | 18.8:1 |

### The theme vfl

#### The page

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-background` | the page | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-surface` | quiet areas: code blocks | ![#f2eaff](../palette/swatches/violet-tint.svg) `violet-tint` | ![#572b87](../palette/swatches/violet-deep.svg) `violet-deep` |
| `--color-border` | lines and frames | ![#f2eaff](../palette/swatches/violet-tint.svg) `violet-tint` | ![#572b87](../palette/swatches/violet-deep.svg) `violet-deep` |
| `--color-text` | text | ![#000000](../palette/swatches/black.svg) `black` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-text-muted` | secondary text: captions, notes; a form field's edge | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-heading` | headings, and the drawings' lines | ![#572b87](../palette/swatches/violet-deep.svg) `violet-deep` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-link` | links in text | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` |
| `--color-focus` | focus rings | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` |
| `--color-accent` | hover underlines, the line above a card's title, buttons, the drawings' accent | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` |
| `--color-on-accent` | text on the accent | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-error` | error messages and an invalid field's edge | ![#c11911](../palette/swatches/red-strong.svg) `red-strong` | ![#ffbebf](../palette/swatches/red-light.svg) `red-light` |
| `--color-brand` | the brand's colour in both schemes: the front page's main button, a course's facts | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#bd8dff](../palette/swatches/violet-soft.svg) `violet-soft` |
| `--color-on-brand` | text on the brand's colour | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |

#### Frames

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-frame` | the photo's and the badges' frames, and cards framed like them | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-frame-heading` | headings in a framed card | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-frame-text-muted` | secondary text in a framed card | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` |

#### Boxes, in the other scheme

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-box-surface` | a box: cards and the course list, in the other scheme | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#f2eaff](../palette/swatches/violet-tint.svg) `violet-tint` |
| `--color-box-background` | a drawing's panels in a box | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-box-border` | lines in a box | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#f2eaff](../palette/swatches/violet-tint.svg) `violet-tint` |
| `--color-box-text` | text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-text-muted` | secondary text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-heading` | headings in a box, and its drawings' lines | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-link` | links in a box | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` |
| `--color-box-focus` | focus rings in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-accent` | the accent in a box, and its drawings' accent | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` |
| `--color-box-pill` | a pill in a box: a course's duration | ![#ffffff](../palette/swatches/white.svg) `white` | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` |
| `--color-box-on-pill` | text on a box's pill | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### The navigation

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-nav-pill` | the header's pill, and the round buttons beside it | ![#f2eaff](../palette/swatches/violet-tint.svg) `violet-tint` | ![#f2eaff](../palette/swatches/violet-tint.svg) `violet-tint` |
| `--color-nav-text` | the entries' text on the pill | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-current` | the current page's entry | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` |
| `--color-nav-on-current` | its text | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-nav-hover` | the entry under the pointer | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` |
| `--color-nav-on-hover` | its text | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |

#### The band and the footer

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-band` | the footer, and the front page's band | ![#572b87](../palette/swatches/violet-deep.svg) `violet-deep` | ![#572b87](../palette/swatches/violet-deep.svg) `violet-deep` |
| `--color-band-stripe` | the band's second colour, in stripes; the band's own where a theme has none | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` | ![#84329d](../palette/swatches/violet-strong.svg) `violet-strong` |
| `--color-band-text` | text on the band | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-band-muted` | secondary text on the band | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-band-line` | the band's top line | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` | ![#dbc5ff](../palette/swatches/violet-light.svg) `violet-light` |
| `--color-band-gap` | the room between the band and the footer | ![#f2eaff](../palette/swatches/violet-tint.svg) `violet-tint` | ![#f2eaff](../palette/swatches/violet-tint.svg) `violet-tint` |

#### Contrast

| Pair | For | Floor | Light | Dark |
| --- | --- | --- | --- | --- |
| `text` on `background` |  | 4.5:1 | 21.0:1 | 17.9:1 |
| `text-muted` on `background` | secondary text; a form field's edge | 4.5:1 | 6.2:1 | 13.3:1 |
| `heading` on `background` |  | 4.5:1 | 10.0:1 | 21.0:1 |
| `link` on `background` |  | 4.5:1 | 7.2:1 | 13.4:1 |
| `error` on `background` |  | 4.5:1 | 6.1:1 | 13.4:1 |
| `focus` on `background` |  | 3.0:1 | 7.2:1 | 13.4:1 |
| `accent` on `background` | underlines, a button's shape | 3.0:1 | 7.2:1 | 13.4:1 |
| `brand` on `background` | the main button's shape | 3.0:1 | 7.2:1 | 8.4:1 |
| `text` on `surface` | code blocks | 4.5:1 | 18.0:1 | 8.5:1 |
| `text-muted` on `surface` |  | 4.5:1 | 5.3:1 | 6.4:1 |
| `heading` on `surface` |  | 4.5:1 | 8.6:1 | 10.0:1 |
| `link` on `surface` |  | 4.5:1 | 6.2:1 | 6.4:1 |
| `on-accent` on `accent` | buttons | 4.5:1 | 7.2:1 | 13.4:1 |
| `on-brand` on `brand` | the main button | 4.5:1 | 7.2:1 | 8.4:1 |
| `frame-heading` on `frame` |  | 4.5:1 | 21.0:1 | 17.9:1 |
| `frame-text-muted` on `frame` |  | 4.5:1 | 6.2:1 | 5.3:1 |
| `box-surface` on `background` | a box against the page | 3.0:1 | 7.2:1 | 18.0:1 |
| `box-text` on `box-surface` |  | 4.5:1 | 7.2:1 | 18.0:1 |
| `box-text-muted` on `box-surface` |  | 4.5:1 | 7.2:1 | 18.0:1 |
| `box-heading` on `box-surface` |  | 4.5:1 | 7.2:1 | 18.0:1 |
| `box-link` on `box-surface` |  | 4.5:1 | 4.6:1 | 6.2:1 |
| `box-focus` on `box-surface` |  | 3.0:1 | 7.2:1 | 18.0:1 |
| `box-accent` on `box-surface` | a drawing's accent in a box | 3.0:1 | 4.6:1 | 6.2:1 |
| `box-heading` on `box-background` | a drawing's lines on its panels | 3.0:1 | 7.2:1 | 21.0:1 |
| `box-accent` on `box-background` |  | 3.0:1 | 4.6:1 | 7.2:1 |
| `box-on-pill` on `box-pill` |  | 4.5:1 | 21.0:1 | 7.2:1 |
| `box-pill` on `box-surface` |  | 3.0:1 | 7.2:1 | 6.2:1 |
| `nav-text` on `nav-pill` |  | 4.5:1 | 18.0:1 | 18.0:1 |
| `nav-current` on `nav-pill` |  | 3.0:1 | 6.2:1 | 6.2:1 |
| `nav-on-current` on `nav-current` |  | 4.5:1 | 7.2:1 | 7.2:1 |
| `nav-on-hover` on `nav-hover` |  | 4.5:1 | 13.4:1 | 13.4:1 |
| `band-text` on `band` |  | 4.5:1 | 8.5:1 | 8.5:1 |
| `band-muted` on `band` |  | 4.5:1 | 6.4:1 | 6.4:1 |
| `band-text` on `band-stripe` |  | 4.5:1 | 6.1:1 | 6.1:1 |
| `band-muted` on `band-stripe` |  | 4.5:1 | 4.6:1 | 4.6:1 |
| `band-line` on `band` | the band's top line | 3.0:1 | 6.4:1 | 6.4:1 |
| `band-line` on `band-stripe` |  | 3.0:1 | 4.6:1 | 4.6:1 |
| `logo-name` on `background` | "hilling" in the header; large, so a line's floor | 3.0:1 | 6.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 2.1:1 |
| `border` on `background` | exempt: the quiet grey of lines and frames; a form field's edge, which must be seen, is text-muted (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 2.1:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 1.3:1 | 1.3:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |
| `nav-pill` on `background` | exempt: the header's grey pill and round buttons: what they hold (text, icons) has its own floor against the pill (Gunnar, 2026-12-13 (#4)) | none | 1.2:1 | 18.0:1 |

### The theme wood

#### The page

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-background` | the page | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-surface` | quiet areas: code blocks | ![#ffe9de](../palette/swatches/orange-tint.svg) `orange-tint` | ![#66310b](../palette/swatches/orange-deep.svg) `orange-deep` |
| `--color-border` | lines and frames | ![#ffe9de](../palette/swatches/orange-tint.svg) `orange-tint` | ![#66310b](../palette/swatches/orange-deep.svg) `orange-deep` |
| `--color-text` | text | ![#000000](../palette/swatches/black.svg) `black` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-text-muted` | secondary text: captions, notes; a form field's edge | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-heading` | headings, and the drawings' lines | ![#66310b](../palette/swatches/orange-deep.svg) `orange-deep` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-link` | links in text | ![#9e4900](../palette/swatches/orange-strong.svg) `orange-strong` | ![#ffc19f](../palette/swatches/orange-light.svg) `orange-light` |
| `--color-focus` | focus rings | ![#9e4900](../palette/swatches/orange-strong.svg) `orange-strong` | ![#ffc19f](../palette/swatches/orange-light.svg) `orange-light` |
| `--color-accent` | hover underlines, the line above a card's title, buttons, the drawings' accent | ![#9e4900](../palette/swatches/orange-strong.svg) `orange-strong` | ![#ffc19f](../palette/swatches/orange-light.svg) `orange-light` |
| `--color-on-accent` | text on the accent | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-error` | error messages and an invalid field's edge | ![#a3377d](../palette/swatches/magenta-strong.svg) `magenta-strong` | ![#ffbae1](../palette/swatches/magenta-light.svg) `magenta-light` |
| `--color-brand` | the brand's colour in both schemes: the front page's main button, a course's facts | ![#815a00](../palette/swatches/yellow-strong.svg) `yellow-strong` | ![#815a00](../palette/swatches/yellow-strong.svg) `yellow-strong` |
| `--color-on-brand` | text on the brand's colour | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### Frames

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-frame` | the photo's and the badges' frames, and cards framed like them | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-frame-heading` | headings in a framed card | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-frame-text-muted` | secondary text in a framed card | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` | ![#616161](../palette/swatches/grey-strong.svg) `grey-strong` |

#### Boxes, in the other scheme

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-box-surface` | a box: cards and the course list, in the other scheme | ![#66310b](../palette/swatches/orange-deep.svg) `orange-deep` | ![#ffe9de](../palette/swatches/orange-tint.svg) `orange-tint` |
| `--color-box-background` | a drawing's panels in a box | ![#66310b](../palette/swatches/orange-deep.svg) `orange-deep` | ![#ffffff](../palette/swatches/white.svg) `white` |
| `--color-box-border` | lines in a box | ![#66310b](../palette/swatches/orange-deep.svg) `orange-deep` | ![#ffe9de](../palette/swatches/orange-tint.svg) `orange-tint` |
| `--color-box-text` | text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-text-muted` | secondary text in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-heading` | headings in a box, and its drawings' lines | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-link` | links in a box | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#9e4900](../palette/swatches/orange-strong.svg) `orange-strong` |
| `--color-box-focus` | focus rings in a box | ![#ffffff](../palette/swatches/white.svg) `white` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-box-accent` | the accent in a box, and its drawings' accent | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#815a00](../palette/swatches/yellow-strong.svg) `yellow-strong` |
| `--color-box-pill` | a pill in a box: a course's duration | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#815a00](../palette/swatches/yellow-strong.svg) `yellow-strong` |
| `--color-box-on-pill` | text on a box's pill | ![#000000](../palette/swatches/black.svg) `black` | ![#ffffff](../palette/swatches/white.svg) `white` |

#### The navigation

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-nav-pill` | the header's pill, and the round buttons beside it | ![#ffe9de](../palette/swatches/orange-tint.svg) `orange-tint` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-nav-text` | the entries' text on the pill | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-current` | the current page's entry | ![#9e4900](../palette/swatches/orange-strong.svg) `orange-strong` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-nav-on-current` | its text | ![#ffffff](../palette/swatches/white.svg) `white` | ![#ffc19f](../palette/swatches/orange-light.svg) `orange-light` |
| `--color-nav-hover` | the entry under the pointer | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` | ![#f0cd1e](../palette/swatches/yellow-light.svg) `yellow-light` |
| `--color-nav-on-hover` | its text | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |

#### The band and the footer

| Role | For | Light | Dark |
| --- | --- | --- | --- |
| `--color-band` | the footer, and the front page's band | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-stripe` | the band's second colour, in stripes; the band's own where a theme has none | ![#000000](../palette/swatches/black.svg) `black` | ![#000000](../palette/swatches/black.svg) `black` |
| `--color-band-text` | text on the band | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` | ![#ededed](../palette/swatches/grey-tint.svg) `grey-tint` |
| `--color-band-muted` | secondary text on the band | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` | ![#cecece](../palette/swatches/grey-light.svg) `grey-light` |
| `--color-band-line` | the band's top line | ![#9e4900](../palette/swatches/orange-strong.svg) `orange-strong` | ![#ffc19f](../palette/swatches/orange-light.svg) `orange-light` |
| `--color-band-gap` | the room between the band and the footer | ![#ffe9de](../palette/swatches/orange-tint.svg) `orange-tint` | ![#ffe9de](../palette/swatches/orange-tint.svg) `orange-tint` |

#### Contrast

| Pair | For | Floor | Light | Dark |
| --- | --- | --- | --- | --- |
| `text` on `background` |  | 4.5:1 | 21.0:1 | 17.9:1 |
| `text-muted` on `background` | secondary text; a form field's edge | 4.5:1 | 6.2:1 | 13.3:1 |
| `heading` on `background` |  | 4.5:1 | 10.5:1 | 21.0:1 |
| `link` on `background` |  | 4.5:1 | 6.2:1 | 13.4:1 |
| `error` on `background` |  | 4.5:1 | 6.2:1 | 13.4:1 |
| `focus` on `background` |  | 3.0:1 | 6.2:1 | 13.4:1 |
| `accent` on `background` | underlines, a button's shape | 3.0:1 | 6.2:1 | 13.4:1 |
| `brand` on `background` | the main button's shape | 3.0:1 | 6.2:1 | 3.4:1 |
| `text` on `surface` | code blocks | 4.5:1 | 18.0:1 | 8.9:1 |
| `text-muted` on `surface` |  | 4.5:1 | 5.3:1 | 6.6:1 |
| `heading` on `surface` |  | 4.5:1 | 8.9:1 | 10.5:1 |
| `link` on `surface` |  | 4.5:1 | 5.3:1 | 6.7:1 |
| `on-accent` on `accent` | buttons | 4.5:1 | 6.2:1 | 13.4:1 |
| `on-brand` on `brand` | the main button | 4.5:1 | 6.2:1 | 6.2:1 |
| `frame-heading` on `frame` |  | 4.5:1 | 21.0:1 | 17.9:1 |
| `frame-text-muted` on `frame` |  | 4.5:1 | 6.2:1 | 5.3:1 |
| `box-surface` on `background` | a box against the page | 3.0:1 | 10.5:1 | 18.0:1 |
| `box-text` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-text-muted` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-heading` on `box-surface` |  | 4.5:1 | 10.5:1 | 18.0:1 |
| `box-link` on `box-surface` |  | 4.5:1 | 6.7:1 | 5.3:1 |
| `box-focus` on `box-surface` |  | 3.0:1 | 10.5:1 | 18.0:1 |
| `box-accent` on `box-surface` | a drawing's accent in a box | 3.0:1 | 6.7:1 | 5.3:1 |
| `box-heading` on `box-background` | a drawing's lines on its panels | 3.0:1 | 10.5:1 | 21.0:1 |
| `box-accent` on `box-background` |  | 3.0:1 | 6.7:1 | 6.2:1 |
| `box-on-pill` on `box-pill` |  | 4.5:1 | 13.5:1 | 6.2:1 |
| `box-pill` on `box-surface` |  | 3.0:1 | 6.7:1 | 5.3:1 |
| `nav-text` on `nav-pill` |  | 4.5:1 | 18.0:1 | 17.9:1 |
| `nav-current` on `nav-pill` |  | 3.0:1 | 5.3:1 | 17.9:1 |
| `nav-on-current` on `nav-current` |  | 4.5:1 | 6.2:1 | 13.4:1 |
| `nav-on-hover` on `nav-hover` |  | 4.5:1 | 13.5:1 | 13.5:1 |
| `band-text` on `band` |  | 4.5:1 | 17.9:1 | 17.9:1 |
| `band-muted` on `band` |  | 4.5:1 | 13.3:1 | 13.3:1 |
| `band-text` on `band-stripe` |  | 4.5:1 | 17.9:1 | 17.9:1 |
| `band-muted` on `band-stripe` |  | 4.5:1 | 13.3:1 | 13.3:1 |
| `band-line` on `band` | the band's top line | 3.0:1 | 3.4:1 | 13.4:1 |
| `band-line` on `band-stripe` |  | 3.0:1 | 3.4:1 | 13.4:1 |
| `logo-name` on `background` | "hilling" in the header; large, so a line's floor | 3.0:1 | 6.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 2.0:1 |
| `border` on `background` | exempt: the quiet grey of lines and frames; a form field's edge, which must be seen, is text-muted (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.2:1 | 2.0:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 1.3:1 | 1.3:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |
| `nav-pill` on `background` | exempt: the header's grey pill and round buttons: what they hold (text, icons) has its own floor against the pill (Gunnar, 2026-12-13 (#4)) | none | 1.2:1 | 17.9:1 |
<!-- themes:end -->
