# design

The colours, themes and faces that [hilling.it](https://github.com/guhilling/hilling-it-website)
and [TaskFest](https://github.com/guhilling/ai-assisted-todolist) share.

- [The palette](palette/README.md): every colour, as steps of a hue, what it is for, and its contrast.
- [The themes](themes/README.md): the roles a site colours with, and the colour each takes in each
  theme.
- [The layout](layout/README.md): the page follows the window, only running text has a greatest
  width.
- [Architecture](doc/architecture.md): palette, roles and themes, and the contrast check (epic
  [#1](https://github.com/guhilling/design/issues/1)).
- [Releases](doc/releases.md): tags, and how a site installs one.

```sh
python3 -m unittest discover -s palette -p 'test_*.py'   # the palette's generated files
python3 -m unittest discover -s themes -p 'test_*.py'    # the themes and themes.css
python3 -m unittest discover -s layout -p 'test_*.py'    # only running text has a greatest width
python3 -m unittest test_package                          # what npm installs
```

The palette came from [conventions](https://github.com/guhilling/conventions) on 2026-12-11,
history included.

## License

Apache-2.0, see [LICENSE](LICENSE).
