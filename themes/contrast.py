"""The contrast check: python3 themes/contrast.py prints every pair of every theme.

pairs.json says which role is drawn on which, and the floor it needs: WCAG 2's 4.5:1 for text,
3:1 for lines, shapes and a form field's edge. Every theme, in both schemes, must meet every
floor; the logo's roles count too. The exemptions are pairs that stay below a floor on purpose,
each with its reason and who decided it (a new one is Gunnar's to decide). Besides contrast, the
roles under "differ" must be at least MIN_HUE_DISTANCE apart in hue (or one of them a grey and
the other not), so that a red theme cannot show its errors in the brand's red. generate.py refuses to write themes.css while anything fails, and so does CI.
"""
import colorsys
import functools
import importlib.util
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

_spec = importlib.util.spec_from_file_location("palette_generate",
                                               HERE.parent / "palette" / "generate.py")
_palette = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_palette)
GREYS = _palette.GREYS
MIN_HUE_DISTANCE = 30  # degrees; red #b42318 and the dark orange #be510e are 19 apart


@functools.cache
def load():
    return json.loads((HERE / "pairs.json").read_text())


def hue(colour):
    """The hue in degrees, or None for a grey (as the palette's overview groups them)."""
    if _palette.group(colour) == GREYS:
        return None
    r, g, b = (int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return colorsys.rgb_to_hls(r, g, b)[0] * 360


def hue_distance(a, b):
    """How far apart two colours are in hue, in degrees: 0 for two greys, 180 for a grey and a
    colour."""
    ha, hb = hue(a), hue(b)
    if ha is None or hb is None:
        return 0 if ha == hb else 180
    return min(abs(ha - hb), 360 - abs(ha - hb))


def ratio(a, b):
    high, low = sorted([_palette.luminance(a), _palette.luminance(b)], reverse=True)
    return (high + 0.05) / (low + 0.05)


def shown(value, floor=None):
    """A ratio to one decimal, as hilling.it's colour page gives them; to two where one decimal
    would round a ratio below its floor up to the floor (4.47 is 4.47, not 4.5)."""
    if floor is not None and value < floor <= round(value, 1):
        return f"{math.floor(value * 100) / 100:.2f}"
    return f"{value:.1f}"


def check_pairs(pairs, roles):
    """What is wrong with pairs.json itself: unknown roles or floors, a pair both checked and
    exempt, an exemption without its reason or decision."""
    shape = [f"pairs.json: a pair needs front, back and floor: {p}"
             for p in pairs["pairs"] if not {"front", "back", "floor"} <= set(p)]
    shape += [f"pairs.json: an exemption needs front and back: {p}"
              for p in pairs["exempt"] if not {"front", "back"} <= set(p)]
    shape += [f"pairs.json: a differ rule needs two roles and a reason: {rule}"
              for rule in pairs["differ"] if len(rule.get("roles", [])) != 2 or not rule.get("reason")]
    if shape:
        return shape
    known = {role for group in roles.values() for role in group["roles"]}
    named = ([p["front"] for p in pairs["pairs"] + pairs["exempt"]]
             + [p["back"] for p in pairs["pairs"] + pairs["exempt"]]
             + [role for rule in pairs["differ"] for role in rule["roles"]])
    problems = [f"pairs.json: unknown role {role}" for role in dict.fromkeys(named)
                if role not in known]
    problems += [f"pairs.json: {p['front']} on {p['back']} has no floor {p['floor']}"
                 for p in pairs["pairs"] if p["floor"] not in pairs["floors"]]
    checked = {(p["front"], p["back"]) for p in pairs["pairs"]}
    problems += [f"pairs.json: {p['front']} on {p['back']} is both checked and exempt"
                 for p in pairs["exempt"] if (p["front"], p["back"]) in checked]
    problems += [f"pairs.json: the exemption {p['front']} on {p['back']} needs a reason and who "
                 f"decided it" for p in pairs["exempt"] if not (p.get("reason") and p.get("decided"))]
    return problems


def colours(palette, logo, theme, scheme):
    """Every role's value in one scheme of a theme, the logo's included."""
    return {role: palette[name] for role, name in {**logo[scheme], **theme[scheme]}.items()}


def problems(palette, pairs, logo, themes):
    """Every pair below its floor and every pair of roles that should differ but does not."""
    found = []
    for name, theme in themes.items():
        for scheme in ("light", "dark"):
            values = colours(palette, logo, theme, scheme)
            for p in pairs["pairs"]:
                floor = pairs["floors"][p["floor"]]
                value = ratio(values[p["front"]], values[p["back"]])
                if value < floor:
                    found.append(f"{name}, {scheme}: {p['front']} on {p['back']} is {shown(value, floor)}:1, "
                                 f"below {floor:.1f}:1 for {p['floor']}")
            for rule in pairs["differ"]:
                a, b = rule["roles"]
                distance = hue_distance(values[a], values[b])
                if distance < MIN_HUE_DISTANCE:
                    found.append(f"{name}, {scheme}: {a} and {b} are {distance:.0f}° apart in hue, "
                                 f"under {MIN_HUE_DISTANCE}°: {rule['reason']}")
    return found


def table(palette, pairs, logo, theme):
    """The pairs of one theme with their ratios, light and dark, the exemptions after them."""
    light = colours(palette, logo, theme, "light")
    dark = colours(palette, logo, theme, "dark")
    rows = ["| Pair | For | Floor | Light | Dark |", "| --- | --- | --- | --- | --- |"]
    for p in pairs["pairs"]:
        floor = pairs["floors"][p["floor"]]
        rows.append(f"| `{p['front']}` on `{p['back']}` | {p.get('for', '')} | {floor:.1f}:1 "
                    f"| {shown(ratio(light[p['front']], light[p['back']]))}:1 "
                    f"| {shown(ratio(dark[p['front']], dark[p['back']]))}:1 |")
    for p in pairs["exempt"]:
        rows.append(f"| `{p['front']}` on `{p['back']}` | exempt: {p['reason']} ({p['decided']}) "
                    f"| none | {shown(ratio(light[p['front']], light[p['back']]))}:1 "
                    f"| {shown(ratio(dark[p['front']], dark[p['back']]))}:1 |")
    return "\n".join(rows)


def main():
    import generate
    palette, roles, logo, themes = generate.load(contrast_must_pass=False)
    for name, theme in themes.items():
        print(f"{name}\n{table(palette, load(), logo, theme)}\n")


if __name__ == "__main__":
    main()
