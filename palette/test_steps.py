"""The steps (steps.py, from hues.json): every step of every hue meets its contract, the anchors
are exact, and the solver does what doc/architecture.md says."""
import json
import unittest

import steps

HERE = steps.HERE


class ConversionTest(unittest.TestCase):

    def test_oklch_is_bjorn_ottossons(self):
        # Reference values from https://bottosson.github.io/posts/oklab/ (sRGB red, white, black).
        lightness, chroma, hue = steps.oklch("#ff0000")
        self.assertAlmostEqual(lightness, 0.62796, places=4)
        self.assertAlmostEqual(chroma, 0.25768, places=4)
        self.assertAlmostEqual(hue, 29.23, places=1)
        self.assertAlmostEqual(steps.oklch("#ffffff")[0], 1.0, places=4)
        self.assertAlmostEqual(steps.oklch("#ffffff")[1], 0.0, places=4)
        self.assertAlmostEqual(steps.oklch("#000000")[0], 0.0, places=4)

    def test_a_colour_survives_the_way_there_and_back(self):
        for colour in ("#0067a6", "#7eae2a", "#f28b4b", "#572b87", "#656565"):
            self.assertEqual(steps.hex_of(steps.linear(*steps.oklch(colour))), colour)

    def test_luminance_and_contrast_are_wcags(self):
        self.assertEqual(steps.luminance("#ffffff"), 1.0)
        self.assertEqual(steps.luminance("#000000"), 0.0)
        self.assertAlmostEqual(steps.ratio("#ffffff", "#000000"), 21.0)
        self.assertAlmostEqual(steps.ratio("#0067a6", "#ffffff"), 6.02, places=2)


class SolverTest(unittest.TestCase):

    def test_a_solved_colour_has_the_luminance_and_the_hue_asked_for(self):
        colour = steps.solve(250, 0.12, 0.1)
        self.assertAlmostEqual(steps.luminance(colour), 0.12, delta=0.002)
        self.assertAlmostEqual(steps.oklch(colour)[2], 250, delta=1)
        self.assertAlmostEqual(steps.oklch(colour)[1], 0.1, delta=0.005)

    def test_the_chroma_is_cut_to_what_srgb_can_show(self):
        # No bright yellow reaches a strong step: it keeps its luminance and loses chroma.
        colour = steps.solve(100, 0.12, 0.3)
        self.assertAlmostEqual(steps.luminance(colour), 0.12, delta=0.002)
        self.assertLess(steps.oklch(colour)[1], 0.12)

    def test_no_chroma_is_a_grey(self):
        colour = steps.solve(0, 0.37, 0)
        self.assertEqual(colour[1:3] * 3, colour[1:])


class DefinitionTest(unittest.TestCase):

    def setUp(self):
        self.definition = json.loads((HERE / "hues.json").read_text())

    def define(self, **hue):
        definition = json.loads(json.dumps(self.definition))
        definition["hues"] = [{"name": "test", **hue}]
        return definition

    def test_a_step_the_palette_does_not_have_is_refused(self):
        with self.assertRaisesRegex(ValueError, "test: no step night"):
            steps.palette(self.define(hue=10, chroma={"night": 0.1}))

    def test_an_anchor_that_is_not_defined_is_refused(self):
        with self.assertRaisesRegex(ValueError, "test: no anchor mauve"):
            steps.palette(self.define(anchors={"soft": "mauve"}))

    def test_a_hue_without_a_hue_or_an_anchor_is_refused(self):
        with self.assertRaisesRegex(ValueError, "test: no hue"):
            steps.palette(self.define())

    def test_a_hue_for_only_some_steps_is_refused(self):
        with self.assertRaisesRegex(ValueError, "test: no hue for tint, light, soft, deep"):
            steps.palette(self.define(hue={"strong": 30}))

    def test_a_row_with_two_anchors_must_name_the_one_whose_hue_it_takes(self):
        with self.assertRaisesRegex(ValueError, "test: two anchors, so its hue must name one"):
            steps.palette(self.define(anchors={"strong": "vfl-violet-light", "deep": "vfl-violet"}))
        colours = steps.palette(self.define(hue="vfl-violet",
                                            anchors={"strong": "vfl-violet-light", "deep": "vfl-violet"}))
        self.assertAlmostEqual(steps.oklch(colours["test-light"])[2], steps.oklch("#572b87")[2], delta=1)

    def test_a_hue_naming_an_unknown_anchor_is_refused(self):
        with self.assertRaisesRegex(ValueError, "test: no anchor mauve"):
            steps.palette(self.define(hue="mauve"))

    def test_an_anchor_for_every_step_is_named_per_step(self):
        self.assertEqual(steps.anchored({"name": "test", "anchors": "logo-blue"}, ["tint", "strong"]),
                         {"tint": "logo-blue", "strong": "logo-blue"})

    def test_without_its_own_hue_a_row_takes_its_anchors(self):
        colours = steps.palette(self.define(anchors={"strong": "logo-blue"}))
        self.assertEqual(colours["test-strong"], "#0067a6")
        self.assertAlmostEqual(steps.oklch(colours["test-light"])[2], steps.oklch("#0067a6")[2], delta=1)


class PaletteTest(unittest.TestCase):

    def setUp(self):
        self.definition = json.loads((HERE / "hues.json").read_text())
        self.colours = steps.palette(self.definition)
        self.names = [step["name"] for step in self.definition["steps"]]

    def test_every_step_of_every_hue_meets_its_contract(self):
        for hue in self.definition["hues"]:
            for step in self.definition["steps"]:
                for term in step["contract"]:
                    with self.subTest(hue=hue["name"], step=step["name"], on=term["on"]):
                        # Unrounded: 5.996:1 misses a floor of 6:1.
                        ratio = steps.ratio(self.colours[f"{hue['name']}-{step['name']}"],
                                            steps.against(self.colours, hue["name"], term["on"]))
                        self.assertGreaterEqual(ratio, term["ratio"])

    def test_the_anchors_are_exact(self):
        self.assertEqual(self.colours["orange-soft"], "#f28b4b")
        self.assertEqual(self.colours["green-soft"], "#7eae2a")
        self.assertEqual(self.colours["blue-strong"], "#0067a6")
        self.assertEqual(self.colours["violet-strong"], "#84329d")
        self.assertEqual(self.colours["violet-deep"], "#572b87")

    def test_the_logos_anchors_are_the_logos_colours(self):
        # The logo's colours are printed on business cards: an anchor that drifted from them
        # would be a different colour under the same name.
        aliases = json.loads((HERE / "aliases.json").read_text())
        for name in ("logo-dot", "logo-green", "logo-blue"):
            self.assertEqual(self.definition["anchors"][name], aliases[name], name)

    def test_every_hue_has_every_step_in_order(self):
        for hue in self.definition["hues"]:
            self.assertEqual([name for name in self.colours if name.startswith(hue["name"] + "-")],
                             [f"{hue['name']}-{name}" for name in self.names])

    def test_a_solved_step_has_its_luminance(self):
        anchored = {f"{hue['name']}-{step}" for hue in self.definition["hues"]
                    for step in hue.get("anchors", {})}
        targets = {hue["name"]: hue.get("luminance", {}) for hue in self.definition["hues"]}
        for hue in self.definition["hues"]:
            for step in self.definition["steps"]:
                name = f"{hue['name']}-{step['name']}"
                if name in anchored:
                    continue
                target = targets[hue["name"]].get(step["name"], step["luminance"])
                # Within half an 8-bit level: near white, one level of a grey moves its
                # luminance by about 0.007.
                with self.subTest(name):
                    self.assertAlmostEqual(steps.luminance(self.colours[name]), target, delta=0.004)

    def test_the_greys_are_grey(self):
        for name in self.names:
            colour = self.colours[f"grey-{name}"]
            self.assertEqual(colour[1:3] * 3, colour[1:], name)

    def test_the_red_and_the_orange_are_30_degrees_apart_where_a_dark_page_shows_errors(self):
        # A theme's error on dark pages is light; on light pages strong, where the red is sRGB
        # red's own hue and an orange theme needs another error colour (doc/architecture.md).
        # OKLCH's hue, which themes/contrast.py measures too.
        def apart(step):
            gap = abs(steps.oklch(self.colours[f"red-{step}"])[2] - steps.oklch(self.colours[f"orange-{step}"])[2])
            return min(gap, 360 - gap)
        self.assertGreaterEqual(apart("light"), 30)
        self.assertLess(apart("strong"), 30)


if __name__ == "__main__":
    unittest.main()
