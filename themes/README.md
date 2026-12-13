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
stylesheets.

- [`roles.json`](roles.json): the roles, by group, and what each is for; a site's CSS names them
  `--color-<role>`.
- [`hilling.theme.json`](hilling.theme.json): the theme `hilling`, what hilling.it shows today.
  A new theme is another `<name>.theme.json`.
- [`taskfest.theme.json`](taskfest.theme.json): the theme `taskfest`, what TaskFest's web front
  end shows ([#14](https://github.com/guhilling/design/issues/14)): hilling's, with the logo's
  green as its brand (darker on white) and the pale red for errors in dark.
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
| `--color-band-text` | text on the band | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-band-muted` | secondary text on the band | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` |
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
| `accent` on `band` | the band's top line | 3.0:1 | 3.5:1 | 13.8:1 |
| `logo-name` on `background` | "hilling" in the header; large, so 3:1 | 3.0:1 | 6.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.1:1 | 1.8:1 |
| `border` on `background` | exempt: the quiet grey of lines and frames; a form field's edge, which must be seen, is text-muted (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.1:1 | 1.8:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 1.4:1 | 1.4:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |
| `nav-pill` on `background` | exempt: the header's grey pill and round buttons: what they hold (text, icons) has its own floor against the pill (Gunnar, 2026-12-13 (#4)) | none | 1.1:1 | 18.8:1 |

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
| `--color-band-text` | text on the band | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` | ![#f2f2f2](../palette/swatches/light-grey.svg) `light-grey` |
| `--color-band-muted` | secondary text on the band | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` | ![#a9a9a9](../palette/swatches/mid-grey.svg) `mid-grey` |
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
| `accent` on `band` | the band's top line | 3.0:1 | 3.5:1 | 13.8:1 |
| `logo-name` on `background` | "hilling" in the header; large, so 3:1 | 3.0:1 | 6.0:1 | 21.0:1 |
| `surface` on `background` | exempt: the quiet grey of code blocks, which no text or control depends on (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.1:1 | 1.8:1 |
| `border` on `background` | exempt: the quiet grey of lines and frames; a form field's edge, which must be seen, is text-muted (Gunnar, 2026-11-02; as an exemption 2026-12-12 (#4)) | none | 1.1:1 | 1.8:1 |
| `nav-hover` on `nav-pill` | exempt: the entry under the pointer: the pointer already marks it, and its text has its own floor (Gunnar, 2026-11-22; as an exemption 2026-12-12 (#4)) | none | 1.4:1 | 1.4:1 |
| `logo-it` on `logo-tld` | exempt: ".it" in the logo: the logo's own colours, printed on business cards, never change (#6) (Gunnar, 2026-12-13 (#4)) | none | 2.6:1 | 2.6:1 |
| `nav-pill` on `background` | exempt: the header's grey pill and round buttons: what they hold (text, icons) has its own floor against the pill (Gunnar, 2026-12-13 (#4)) | none | 1.1:1 | 18.8:1 |
<!-- themes:end -->
