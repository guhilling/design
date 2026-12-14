"""Writes themes.css, themes.json and the tables in README.md from the themes:
python3 themes/generate.py

roles.json names the roles a site colours with, by group, and what each is for. Each
themes/<name>.theme.json is a theme: for the light and the dark scheme, the palette colour each
role takes; logo.json is the logo's, the same in every theme. themes.css sets them as custom
properties, --color-<role>, one block for each theme and scheme; themes.json has the same values as
data, for generators such as hilling.it's backdrops. test_generate.py fails when any of them is
stale, and when a theme misses a role or names a colour the palette does not have;
contrast.py's check (pairs.json) must pass too, or nothing is written.

How themes.css selects (test_generate.py shows a whole example):
- Every selector is in :where(), so a site's own rule wins over a theme, whatever the order.
- hilling sits on :root, so a page whose data-theme is missing, empty or names no theme still
  gets every role; each other theme comes after it, and overrides it where data-theme names it.
- Dark is the system's (@media (prefers-color-scheme: dark)) unless data-scheme="light" says
  otherwise, and data-scheme="dark" is dark whatever the system says.
- The theme high-contrast is also a mode (#23): data-contrast="more" on <html> shows it over
  whichever theme data-theme names, as its blocks come last. A site sets the attribute, from the
  visitor's button or from @media (prefers-contrast: more); themes.css does not follow the system
  by itself, so that a site turns the mode on when it is ready for it.
"""
import json
import pathlib

import contrast

HERE = pathlib.Path(__file__).resolve().parent
PALETTE = HERE.parent / "palette" / "palette.json"
SWATCHES = "../palette/swatches"
SUFFIX = ".theme.json"
START = "<!-- themes:start -->"
END = "<!-- themes:end -->"

SCHEMES = ("light", "dark")
# Roles a theme may leave out, and the role whose colour they take then: a band without stripes,
# and its top line in the accent (every theme but vfl's light scheme).
DEFAULTS = {"band-stripe": "band", "band-line": "accent"}
DEFAULT = "hilling"
CONTRAST = "high-contrast"
LOGO = "logo"


def load(contrast_must_pass=True):
    """The palette, the roles, the logo and the themes, the default first; checked. Without
    contrast_must_pass, a theme below a floor still loads, so that its ratios can be shown."""
    palette = json.loads(PALETTE.read_text())
    roles = json.loads((HERE / "roles.json").read_text())
    logo = json.loads((HERE / "logo.json").read_text())
    names = sorted(path.name.removesuffix(SUFFIX) for path in HERE.glob(f"*{SUFFIX}"))
    names.sort(key=lambda name: name != DEFAULT)
    themes = {name: filled(json.loads((HERE / f"{name}{SUFFIX}").read_text()), role_names(roles))
              for name in names}
    check(palette, roles, logo, themes)
    pairs = contrast.load()
    problems = contrast.check_pairs(pairs, roles) + check_strict(pairs, themes)
    if not problems and contrast_must_pass:
        problems = contrast.problems(palette, pairs, logo, themes)
    if problems:
        raise ValueError("\n".join(problems))
    return palette, roles, logo, themes


def filled(theme, order=None):
    """A theme with the DEFAULTS it leaves out, in `order` (roles.json's) where given."""
    def fill(given):
        given = {**{role: given[source] for role, source in DEFAULTS.items()
                    if role not in given and source in given}, **given}
        if order is None:
            return given
        return {role: given[role] for role in order if role in given} | given
    return {scheme: fill(given) if isinstance(given, dict) else given
            for scheme, given in theme.items()}


def check_strict(pairs, themes):
    """Refuses a strict theme that does not exist, and a high-contrast theme that is not strict:
    either would let the mode ship with everyone's floors, unnoticed."""
    strict, _ = contrast.strict_section(pairs)
    problems = [f"pairs.json: the strict theme {name} does not exist"
                for name in strict["themes"] if name not in themes]
    if CONTRAST in themes and CONTRAST not in strict["themes"]:
        problems.append(f"{CONTRAST} is the high-contrast mode, but pairs.json does not hold it "
                        f"to the strict floors")
    return problems


def role_names(roles):
    """The roles a theme fills, in roles.json's order: all but the logo's."""
    return [role for group, members in roles.items() if group != LOGO for role in members["roles"]]


def check(palette, roles, logo, themes):
    """Refuses a missing or unknown role or scheme, a colour that is not the palette's, a group
    without a title, and themes without the default."""
    problems = [f"group {group} has no title" for group, members in roles.items()
                if "title" not in members]
    if DEFAULT not in themes:
        problems.append(f"no theme {DEFAULT}, which a page without a theme gets")
    logo_roles = list(roles.get(LOGO, {}).get("roles", {}))
    for name, theme, expected in [(LOGO, logo, logo_roles)] + [
            (name, theme, role_names(roles)) for name, theme in themes.items()]:
        problems += [f"{name}: no {scheme} scheme" for scheme in SCHEMES if scheme not in theme]
        problems += [f"{name}: unknown scheme {scheme}" for scheme in theme if scheme not in SCHEMES]
        for scheme in SCHEMES:
            given = theme.get(scheme, {})
            where = f"{name}, {scheme}"
            problems += [f"{where}: missing {role}" for role in expected if role not in given]
            problems += [f"{where}: unknown {role}" for role in given if role not in expected]
            problems += [f"{where}: {role} is {colour}, not a palette colour"
                         for role, colour in given.items() if colour not in palette]
    if problems:
        raise ValueError("\n".join(problems))


def values(palette, scheme):
    """A scheme's roles with the colours' values."""
    return {role: palette[colour] for role, colour in scheme.items()}


def block(selector, palette, scheme, indent=""):
    return ([f"{indent}:where({selector}) {{"]
            + [f"{indent}  --color-{role}: {palette[colour]}; /* {colour} */"
               for role, colour in scheme.items()]
            + [f"{indent}}}"])


def schemes(comment, root, palette, theme):
    """A comment, the light block, the dark one by the system, and the dark one by choice."""
    return ([f"/* {comment} */"] + block(root, palette, theme["light"])
            + ["", "@media (prefers-color-scheme: dark) {"]
            + block(f"{root}:not([data-scheme='light'])", palette, theme["dark"], "  ") + ["}", ""]
            + block(f"{root}[data-scheme='dark']", palette, theme["dark"]))


def css(palette, logo, themes):
    parts = [["/* Generated by themes/generate.py from palette/palette.json and themes/*.json; "
              "change those. */"],
             schemes("The logo, the same in every theme.", ":root", palette, logo)]
    for name, theme in themes.items():
        if name == DEFAULT:
            parts.append(schemes(f"{name}, also where data-theme names no theme.", ":root",
                                 palette, theme))
        else:
            parts.append(schemes(name, f":root[data-theme='{name}']", palette, theme))
    if CONTRAST in themes:
        parts.append(schemes(f"{CONTRAST} as the mode, over every theme (#23).",
                             ":root[data-contrast='more']", palette, themes[CONTRAST]))
    return "\n\n".join("\n".join(part) for part in parts) + "\n"


def resolved(palette, logo, themes):
    """themes.json: every theme's roles with their values, light and dark, the logo's included,
    the default theme first."""
    data = {name: {scheme: {**values(palette, logo[scheme]), **values(palette, theme[scheme])}
                   for scheme in SCHEMES}
            for name, theme in themes.items()}
    return json.dumps(data, indent=2) + "\n"


def cell(palette, colour):
    return f"![{palette[colour]}]({SWATCHES}/{colour}.svg) `{colour}`"


def table(palette, roles, group, theme):
    rows = ["| Role | For | Light | Dark |", "| --- | --- | --- | --- |"]
    rows += [f"| `--color-{role}` | {what} | {cell(palette, theme['light'][role])} "
             f"| {cell(palette, theme['dark'][role])} |"
             for role, what in roles[group]["roles"].items()]
    return "\n".join(rows)


def tables(palette, roles, logo, themes):
    parts = [f"### {roles[LOGO]['title']}, in every theme", table(palette, roles, LOGO, logo)]
    for name, theme in themes.items():
        parts.append(f"### The theme {name}")
        for group, members in roles.items():
            if group != LOGO:
                parts += [f"#### {members['title']}", table(palette, roles, group, theme)]
        parts += ["#### Contrast", contrast.table(palette, contrast.load(), logo, theme, name)]
    return "\n\n".join(parts)


def readme(palette, roles, logo, themes, text):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError(f"README.md needs {START} and {END} once each")
    before, rest = text.split(START)
    after = rest.split(END)[1]
    return f"{before}{START}\n{tables(palette, roles, logo, themes)}\n{END}{after}"


def main():
    palette, roles, logo, themes = load()
    (HERE / "themes.css").write_text(css(palette, logo, themes))
    (HERE / "themes.json").write_text(resolved(palette, logo, themes))
    page = HERE / "README.md"
    page.write_text(readme(palette, roles, logo, themes, page.read_text()))


if __name__ == "__main__":
    main()
