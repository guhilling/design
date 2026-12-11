# design

The colours, themes and faces that [hilling.it](https://github.com/guhilling/hilling-it-website)
and [TaskFest](https://github.com/guhilling/ai-assisted-todolist) share.

- [The palette](palette/README.md): every colour, what it is for, and its contrast.
- [Architecture](doc/architecture.md): palette, roles and themes, and the contrast check (planned,
  epic [#1](https://github.com/guhilling/design/issues/1)).
- [Releases](doc/releases.md): tags, and how a site installs one.

```sh
python3 -m unittest discover -s palette -p 'test_*.py'   # the palette's generated files
python3 -m unittest test_package                          # what npm installs
```

The palette came from [conventions](https://github.com/guhilling/conventions) on 2026-12-11,
history included.

## License

Apache-2.0, see [LICENSE](LICENSE).
