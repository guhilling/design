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
- [`logo.json`](logo.json): the logo's roles, the same in every theme, as its colours are printed
  (decided in [#6](https://github.com/guhilling/design/issues/6)).
- [`generate.py`](generate.py) writes `themes.css` and the tables below; `test_generate.py` fails
  when either is stale, when a theme misses a role, and when it names a colour the palette does
  not have.

```sh
python3 themes/generate.py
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
<!-- themes:end -->
