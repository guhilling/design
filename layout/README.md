# Layout

How wide a page is, for every site and every generated HTML page (reports, documentation):

- **The layout follows the window.** No greatest width for the page, its boxes, its tables or its
  grids of cards.
- **Only running text has one**, `--layout-text` (46rem), because long lines are hard to read.
- **A table never scrolls sideways while the window has room for it.** It takes the whole width; if
  even that is too little, the table scrolls, never the page.
- A column that holds long paths or addresses lets them break, so that one of them does not make the
  whole table scroll.

[`layout.css`](layout.css) does this, with five classes:

| Class | On | Does |
| --- | --- | --- |
| `layout-page` | the page's main part, also beside a sidebar | fills the room it has, with a gutter; long words and wide code never widen the page |
| `layout-text` | the parent of paragraphs, headings and lists | limits those, its direct children, and nothing else in it |
| `layout-table` | a `div` around a `table` | the table takes the whole width |
| `layout-break` | a cell (`td`) that holds long paths or addresses | they may break, so the column can be narrow |
| `layout-cards` | the parent of cards | as many columns as fit, each at least `--layout-card` wide |

```html
<main class="layout-page layout-text">
  <p>Text, limited.</p>
  <div class="layout-table" tabindex="0" role="region" aria-label="Prices"><table>…</table></div>
</main>
```

`tabindex`, `role` and a name let a keyboard reach a table that does scroll. A site changes
`--layout-text`, `--layout-gutter` or `--layout-card` for itself; its own rules win over these.
The colours come from the [themes](../themes/README.md).

A page is checked at 1280, 1920 and 2560 pixels: no table scrolls that would fit the window.
