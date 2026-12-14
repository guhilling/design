"""palette.json, palette.css, the swatches, the overview and README.md's tables say what hues.json
and aliases.json say (generate.py writes them)."""
import json
import unittest

import generate


class PaletteTest(unittest.TestCase):

    def setUp(self):
        self.definition, self.colours, self.aliases, self.palette = generate.load()

    def test_palette_json_is_current(self):
        self.assertEqual(generate.palette_json(self.palette), (generate.HERE / "palette.json").read_text())

    def test_palette_json_holds_todays_names_then_the_steps(self):
        self.assertEqual(list(self.palette), list(self.aliases) + list(self.colours))
        self.assertEqual(self.palette["logo-blue"], "#0067a6")
        self.assertEqual(self.palette["blue-strong"], "#0067a6")

    def test_a_step_and_an_alias_never_share_a_name(self):
        self.assertFalse(set(self.colours) & set(self.aliases))

    def test_the_css_is_current(self):
        self.assertEqual(generate.css(self.palette), (generate.HERE / "palette.css").read_text())

    def test_the_tables_are_current(self):
        text = (generate.HERE / "README.md").read_text()
        self.assertEqual(generate.readme(self.definition, self.colours, self.aliases, text), text)

    def test_every_one_of_todays_names_says_what_it_is_for(self):
        self.assertEqual(list(self.aliases), list(generate.USES))

    def test_the_steps_table_marks_the_anchors(self):
        tables = generate.steps_tables(self.definition, self.colours)
        self.assertIn("`#0067a6` logo-blue", tables)
        self.assertIn("`#572b87` vfl-violet", tables)
        self.assertIn("≥ 7:1 on black | 7.97:1 (green)", tables)

    def test_the_swatches_are_current(self):
        folder = generate.HERE / "swatches"
        self.assertEqual(sorted(path.name for path in folder.iterdir()),
                         sorted(f"{name}.svg" for name in self.palette))
        for name, value in self.palette.items():
            self.assertEqual(generate.swatch(value), (folder / f"{name}.svg").read_text(), name)

    def test_the_overview_is_current(self):
        self.assertEqual(generate.overview(self.definition, self.colours, self.aliases),
                         (generate.HERE / "overview.svg").read_text())

    def test_the_overview_needs_no_aliases(self):
        # Today's names go once the sites have moved to the steps.
        self.assertIn("The steps", generate.overview(self.definition, self.colours, {}))

    def test_a_colour_is_grouped_by_its_hue(self):
        self.assertEqual(generate.group("#ffffff"), "White and greys")
        self.assertEqual(generate.group("#656565"), "White and greys")
        self.assertEqual(generate.group("#111111"), "White and greys")
        self.assertEqual(generate.group("#b42318"), "Red")
        self.assertEqual(generate.group("#f28b4b"), "Orange")
        self.assertEqual(generate.group("#7eae2a"), "Green")
        self.assertEqual(generate.group("#a6d8f5"), "Blue")
        self.assertEqual(generate.group("#8e44ad"), "Purple")
        self.assertEqual(generate.group("#e0218a"), "Red")

    def test_the_groups_go_greys_first_then_by_hue_each_from_light_to_dark(self):
        palette = {"blue": "#0067a6", "black": "#111111", "red": "#b42318", "white": "#ffffff",
                   "light-red": "#f04438", "green": "#7eae2a"}
        self.assertEqual(generate.groups(palette), {
            "White and greys": ["white", "black"],
            "Red": ["light-red", "red"],
            "Green": ["green"],
            "Blue": ["blue"],
        })
        self.assertEqual(list(generate.groups(palette)), ["White and greys", "Red", "Green", "Blue"])

    def test_contrast_is_wcags(self):
        self.assertEqual(generate.contrast("#ffffff", "#000000"), "21.0")
        self.assertEqual(generate.contrast("#0067a6", "#ffffff"), "6.0")


if __name__ == "__main__":
    unittest.main()
