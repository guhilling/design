# Releases and how a site installs them

A release is a lightweight tag `vX.Y.Z` on `main`, without a GitHub Release; the `release-tags`
ruleset keeps a tag from moving or being deleted. A fix is a patch, a new colour, role or theme a
minor, and anything a site has to change for (a renamed or removed colour, role or export) a major.

## Installing

The repository is public, so a site installs a tag straight from GitHub, without a token and
without a package registry:

```sh
npm install github:guhilling/design#v0.3.0
```

which writes `"@guhilling/design": "github:guhilling/design#v0.3.0"` into `package.json`; the
lockfile records the commit. Renovate's npm manager sees the tag and opens the pull request that
moves a site to the next one, under the shared policy (majors wait for Gunnar).

npm installs a whole repository, never a subfolder, which is why `package.json` sits at the root
and `files` keeps the package to what the sites use. Generated files are committed, so nothing
builds on install; `test_package.py` holds both.

## What the package exports

| Import | File |
| --- | --- |
| `@guhilling/design/palette.css` | the colours as custom properties, `--palette-<name>` |
| `@guhilling/design/palette.json` | the same as data, for generators such as hilling.it's backdrops: today's names, then the steps |
| `@guhilling/design/themes.css` | the roles of every theme, `--color-<role>`, light and dark ([themes/README.md](../themes/README.md)) |
| `@guhilling/design/themes.json` | the same as data, each role with its value, for generators such as hilling.it's backdrops |
| `@guhilling/design/layout.css` | the page follows the window, only running text has a greatest width ([layout/README.md](../layout/README.md)) |

| Tag | What came |
| --- | --- |
| v0.1.0 | the palette, moved from conventions |
| v0.2.0 | `themes.css`: the roles and the theme `hilling` (#3) |
| v0.3.0 | the contrast check: no theme below a floor reaches `themes.css` (#4) |
| v0.4.0 | `themes.json`: the themes as data, for hilling.it's backdrops (#7) |
| v0.5.0 | the theme `taskfest`, for TaskFest (#14) |
| v0.6.0 | the palette's steps: nine hues and the greys, five steps each, `<hue>-<step>` (#10) |
| v0.7.0 | the themes `sea`, `wood`, `vfl` (#11), `christmas` (#12) and `high-contrast`, also a mode for `data-contrast="more"`, held to WCAG AAA (#23) |
| v0.8.0 | the VfL's second violet: `violet-strong` is the light one, `violet-deep` the dark one; the roles `band-stripe` and `band-line`, and `vfl`'s striped band |
| v0.9.0 | `layout.css`: the page follows the window, only running text has a greatest width |
