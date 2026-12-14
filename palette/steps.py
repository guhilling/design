"""The palette's steps, solved from hues.json (#10). Standard library only.

A step is a WCAG luminance, the same in every hue, so that a theme built from steps meets its
contrast floors whichever hue it picks (doc/architecture.md). For each hue and step this finds
the colour of that hue (OKLCH, Björn Ottosson's) with that luminance and as much chroma as the
step allows and sRGB can show. An anchor is a colour taken as it is instead: the logo's colours
are printed on business cards.

hues.json gives each hue a `hue` in degrees, one per step, or the name of an anchor whose hue
it takes; without one, the hue of its anchor, and a row with two anchors must say which. `chroma` and `luminance` override the step's own, for all steps (a number) or per step.
"""
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def _linear(channel):
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def _gamma(channel):
    return 12.92 * channel if channel <= 0.0031308 else 1.055 * channel ** (1 / 2.4) - 0.055


def _channels(colour):
    return [_linear(int(colour[i:i + 2], 16) / 255) for i in (1, 3, 5)]


def luminance(colour):
    """WCAG's relative luminance."""
    r, g, b = _channels(colour)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    """WCAG's contrast ratio."""
    high, low = sorted([luminance(a), luminance(b)], reverse=True)
    return (high + 0.05) / (low + 0.05)


def oklch(colour):
    """Lightness, chroma and hue in degrees."""
    r, g, b = _channels(colour)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    lightness = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b_ = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return lightness, math.hypot(a, b_), math.degrees(math.atan2(b_, a)) % 360


def linear(lightness, chroma, hue):
    """Linear sRGB of an OKLCH colour; outside 0..1 where sRGB cannot show it."""
    a, b = chroma * math.cos(math.radians(hue)), chroma * math.sin(math.radians(hue))
    l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)


def hex_of(channels):
    return "#" + "".join(f"{round(_gamma(min(1.0, max(0.0, c))) * 255):02x}" for c in channels)


def _in_gamut(channels):
    return all(-1e-7 <= c <= 1 + 1e-7 for c in channels)


def _lightness_for(chroma, hue, target):
    """The lightness at which this chroma and hue have the target luminance: luminance grows with
    lightness, so a bisection finds it."""
    low, high = 0.0, 1.0
    for _ in range(60):
        middle = (low + high) / 2
        r, g, b = linear(middle, chroma, hue)
        if 0.2126 * r + 0.7152 * g + 0.0722 * b < target:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def solve(hue, target, most):
    """The colour of this hue with the target luminance and the most chroma, up to `most`, that
    sRGB can show at that luminance."""
    def fits(chroma):
        return _in_gamut(linear(_lightness_for(chroma, hue, target), chroma, hue))
    chroma = most
    if not fits(chroma):
        low, high = 0.0, most
        for _ in range(40):
            middle = (low + high) / 2
            low, high = (middle, high) if fits(middle) else (low, middle)
        chroma = low
    return hex_of(linear(_lightness_for(chroma, hue, target), chroma, hue))


def _per_step(row, key, names):
    """A row's `key` as a value per step: a number holds for every step; a dict names steps."""
    given = row.get(key, {})
    if not isinstance(given, dict):
        return {name: given for name in names}
    for name in given:
        if name not in names:
            raise ValueError(f"{row['name']}: no step {name}")
    return given


def anchored(row, names):
    """The anchor's name for each step of the row that has one."""
    return _per_step(row, "anchors", names)


def against(colours, hue, on):
    """What a contract term is measured on: white, black, or another step of the same hue."""
    return {"white": "#ffffff", "black": "#000000"}.get(on) or colours[f"{hue}-{on}"]


def palette(definition):
    """Every hue's steps, `<hue>-<step>`, in hues.json's order."""
    names = [step["name"] for step in definition["steps"]]
    colours = {}
    for row in definition["hues"]:
        anchors = {}
        for step, anchor in anchored(row, names).items():
            if anchor not in definition["anchors"]:
                raise ValueError(f"{row['name']}: no anchor {anchor}")
            anchors[step] = definition["anchors"][anchor]
        if isinstance(row.get("hue"), str):
            if row["hue"] not in definition["anchors"]:
                raise ValueError(f"{row['name']}: no anchor {row['hue']}")
            hues = {name: oklch(definition["anchors"][row["hue"]])[2] for name in names}
        elif "hue" in row:
            hues = _per_step(row, "hue", names)
            missing = [name for name in names if name not in hues and name not in anchors]
            if missing:
                raise ValueError(f"{row['name']}: no hue for {', '.join(missing)}")
        elif len(set(anchors.values())) > 1:
            raise ValueError(f"{row['name']}: two anchors, so its hue must name one")
        elif anchors:
            hues = {name: oklch(next(iter(anchors.values())))[2] for name in names}
        else:
            raise ValueError(f"{row['name']}: no hue")
        chroma = _per_step(row, "chroma", names)
        targets = _per_step(row, "luminance", names)
        for step in definition["steps"]:
            name = step["name"]
            colours[f"{row['name']}-{name}"] = anchors.get(name) or solve(
                hues[name], targets.get(name, step["luminance"]), chroma.get(name, step["chroma"]))
    return colours


def load():
    return json.loads((HERE / "hues.json").read_text())
