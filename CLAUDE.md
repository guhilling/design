# CLAUDE.md

Guidance for Claude Code when working in this repository.

The rules this repository shares with Gunnar's other repositories (asking instead of guessing,
the pull request workflow and its reviews, branches, `/doc`, secrets, Renovate, issues, TDD and
existing tests) come from the `conventions` plugin of
[conventions](https://github.com/guhilling/conventions/blob/main/plugins/conventions/rules.md),
which `.claude/settings.json` turns on, pinned to a tag. This file holds what is particular to
this repository, and wins where the two differ.

## About this project

The colours, themes, layout and faces that hilling.it
([hilling-it-website](https://github.com/guhilling/hilling-it-website)) and TaskFest
([ai-assisted-todolist](https://github.com/guhilling/ai-assisted-todolist)) share. The palette
moved here from `conventions/palette` on 2026-12-11, with its history; the `(#n)` in those older
commit messages are pull requests of guhilling/conventions. `doc/architecture.md` says where this
is heading: roles, themes, and a contrast check that refuses a theme that misses a floor.

## About the developer

Gunnar Hilling. Experienced software developer (Java), Linux, DevOps and AWS trainer. Do not
over-explain backend or tooling fundamentals. CSS and colour theory are where more context and
explanation are welcome.

## Ask, don't guess

- **A new colour, a new hue, or a changed value**: the logo's colours are also printed (business
  cards), so they never change, and any other change reaches both sites.
- Which hues a theme uses, and how it looks. Contrast floors and step targets that only have to
  satisfy the contract in `doc/architecture.md` are Claude's to choose, unless an issue says
  otherwise.

## Workflow

- Pull requests are squash-merged. The `main-branch` ruleset on GitHub refuses any other way
  onto `main`; `.githooks/pre-push` says so before a push instead of after it. This repository's
  SessionStart hook in `.claude/settings.json` activates it (`core.hooksPath`). Do not work
  around either.
- **Claude merges its own pull requests** (squash, then the branch is deleted) once CI is green
  and, where required, `/code-review high`'s findings are dealt with, unless Gunnar says
  otherwise for that pull request.
- **Generated files are committed** (`palette.json`, `palette.css`, the swatches, the overview, `themes.css`,
  `themes.json`, the themes' tables), and CI fails when one is stale. The sites install this repository as a git
  dependency, and npm would otherwise run a build on their machines and in their CI.
- **A release is a lightweight tag `vX.Y.Z` on `main`** (the `release-tags` ruleset keeps tags
  from moving). A renamed or removed colour, role or export is a major. `doc/releases.md` says
  how the sites install a tag.
- Renovate's configuration is `.github/renovate.json`, which extends the shared preset; it also
  moves the plugin's tag in `.claude/settings.json`.
- **Every `runs-on` names a fixed runner image** (`ubuntu-26.04`), never `ubuntu-latest`.

## Issues

- The issue forms are the account defaults from
  [guhilling/.github](https://github.com/guhilling/.github); the `story` and `epic` labels exist
  here for them.
- The GitHub project that holds the priorities is the
  [design project](https://github.com/users/guhilling/projects/6), number 6
  (`gh project item-add 6 --owner guhilling --url …`).
- Work that happens in hilling-it-website or ai-assisted-todolist is tracked here when it is part
  of the themes (#1), and the pull request there links the issue here.
- **`needs: Gunnar` marks an issue whose next step is Gunnar's**: a decision, an answer, or
  something only he can do (comparing a printed card). Claude adds it with a comment saying what
  is needed, and removes it once he has answered.

## Development methodology

- **TDD** for the generators and the checks (Python, `unittest`, standard library only). The
  generated CSS and SVGs are checked by tests that compare them with what the JSON says.
