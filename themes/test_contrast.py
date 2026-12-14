"""The contrast check: every pair in pairs.json meets its floor in every theme and scheme, the
roles that must differ do, and pairs.json itself makes sense. A deliberately bad theme shows that
the check fails."""
import copy
import json
import unittest

import contrast
import generate


class ContrastTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.palette, cls.roles, cls.logo, cls.themes = generate.load(contrast_must_pass=False)
        cls.pairs = contrast.load()

    def bad(self, scheme, **roles):
        """hilling, with some roles of one scheme changed."""
        theme = copy.deepcopy(self.themes["hilling"])
        theme[scheme].update({role.replace("_", "-"): colour for role, colour in roles.items()})
        return contrast.problems(self.palette, self.pairs, self.logo, {"bad": theme})

    def test_the_ratio_is_wcags(self):
        self.assertAlmostEqual(contrast.ratio("#ffffff", "#000000"), 21.0)
        self.assertEqual(round(contrast.ratio("#0067a6", "#ffffff"), 1), 6.0)
        self.assertEqual(contrast.ratio("#0067a6", "#ffffff"), contrast.ratio("#ffffff", "#0067a6"))

    def test_a_ratio_just_below_its_floor_is_not_shown_as_the_floor(self):
        self.assertEqual(contrast.shown(4.47, 4.5), "4.47")
        self.assertEqual(contrast.shown(4.496, 4.5), "4.49")
        self.assertEqual(contrast.shown(4.47), "4.5")
        self.assertEqual(contrast.shown(6.04, 4.5), "6.0")

    def test_every_theme_passes(self):
        self.assertEqual(contrast.problems(self.palette, self.pairs, self.logo, self.themes), [])

    def test_text_below_its_floor_fails(self):
        self.assertEqual(self.bad("light", text="mid-grey"), [
            "bad, light: text on background is 2.4:1, below 4.5:1 for text",
            "bad, light: text on surface is 2.1:1, below 4.5:1 for text",
        ])

    def test_a_line_below_its_floor_fails(self):
        self.assertEqual(self.bad("dark", box_accent="light-blue"), [
            "bad, dark: box-accent on box-surface is 1.4:1, below 3.0:1 for line",
            "bad, dark: box-accent on box-background is 1.5:1, below 3.0:1 for line",
        ])

    def test_an_error_in_the_accents_hue_fails(self):
        problems = self.bad("light", accent="red", on_accent="white", link="red")
        self.assertIn("bad, light: error and accent are 0° apart in hue, under 30°: an error must "
                      "not look like the brand's accent", problems)
        self.assertIn("bad, light: error and link are 0° apart in hue, under 30°: an error must not "
                      "look like a link", problems)

    def test_an_error_close_to_the_accents_hue_fails_across_a_group_boundary(self):
        # The dark orange is "Orange" and the red "Red" in the palette's overview, 16° apart.
        problems = self.bad("light", accent="logo-dot-dark", on_accent="white")
        self.assertIn("bad, light: error and accent are 16° apart in hue, under 30°: an error must "
                      "not look like the brand's accent", problems)

    def test_hue_distance(self):
        self.assertEqual(contrast.hue_distance("#ffffff", "#656565"), 0)
        self.assertEqual(contrast.hue_distance("#ffffff", "#b42318"), 180)
        self.assertEqual(round(contrast.hue_distance("#b42318", "#0067a6")), 144)

    def test_hue_is_oklchs_as_the_palettes_steps_are_solved(self):
        # The palette's hues are OKLCH angles (palette/hues.json), and doc/architecture.md says
        # where the red and the orange steps differ enough: the check measures the same way.
        palette = json.loads((contrast.HERE.parent / "palette" / "palette.json").read_text())
        self.assertGreaterEqual(contrast.hue_distance(palette["red-light"], palette["orange-light"]), 30)
        self.assertLess(contrast.hue_distance(palette["red-strong"], palette["orange-strong"]), 30)

    def test_an_exempt_pair_does_not_fail(self):
        self.assertEqual(self.bad("light", surface="white", border="white"), [])

    def test_the_high_contrast_theme_is_held_to_wcag_aaa(self):
        # hilling's grey text (5.8:1) passes everyone's 4.5:1, not the strict theme's 7:1.
        hilling = self.themes["hilling"]
        problems = contrast.problems(self.palette, self.pairs, self.logo, {"high-contrast": hilling})
        self.assertIn("high-contrast, light: text-muted on background is 5.8:1, below 7.0:1 for text",
                      problems)
        self.assertEqual(contrast.problems(self.palette, self.pairs, self.logo, {"other": hilling}), [])

    def test_a_strict_pair_is_no_longer_exempt_for_the_strict_theme(self):
        # hilling's borders are exempt (1.1:1); the high-contrast theme's must reach 3:1.
        problems = contrast.problems(self.palette, self.pairs, self.logo,
                                     {"high-contrast": self.themes["hilling"]})
        self.assertIn("high-contrast, light: border on background is 1.1:1, below 3.0:1 for border",
                      problems)
        checked, exempt, floors = contrast.rules(self.pairs, "high-contrast")
        self.assertNotIn(("border", "background"), [(p["front"], p["back"]) for p in exempt])
        self.assertEqual((floors["text"], floors["line"]), (7.0, 4.5))

    def test_the_high_contrast_tables_show_its_floors(self):
        table = contrast.table(self.palette, self.pairs, self.logo, self.themes["high-contrast"],
                               "high-contrast")
        self.assertIn("| `text` on `background` |  | 7.0:1 |", table)
        self.assertIn("| `border` on `background` | lines and frames, which must be seen | 3.0:1 |", table)

    def test_a_strict_floor_below_everyones_is_refused(self):
        pairs = copy.deepcopy(self.pairs)
        pairs["strict"]["floors"]["text"] = 3.0
        self.assertEqual(contrast.check_pairs(pairs, self.roles),
                         ["pairs.json: the strict floor text is below everyone's"])

    def test_a_strict_pair_needs_a_known_role_and_floor(self):
        pairs = copy.deepcopy(self.pairs)
        pairs["strict"]["pairs"].append({"front": "bordr", "back": "background", "floor": "huge"})
        self.assertEqual(contrast.check_pairs(pairs, self.roles), [
            "pairs.json: unknown role bordr",
            "pairs.json: the strict bordr on background has no floor huge",
        ])

    def test_a_strict_pair_already_checked_for_everyone_is_refused(self):
        pairs = copy.deepcopy(self.pairs)
        pairs["strict"]["pairs"].append({"front": "text", "back": "background", "floor": "text"})
        self.assertEqual(contrast.check_pairs(pairs, self.roles),
                         ["pairs.json: the strict text on background is checked for every theme already"])

    def test_without_a_strict_section_every_theme_has_everyones_rules(self):
        pairs = {key: value for key, value in self.pairs.items() if key != "strict"}
        self.assertEqual(contrast.check_pairs(pairs, self.roles), [])
        self.assertEqual(contrast.rules(pairs, "high-contrast"),
                         (pairs["pairs"], pairs["exempt"], pairs["floors"]))

    def test_every_exemption_says_why_and_who_decided(self):
        for pair in self.pairs["exempt"]:
            with self.subTest(pair=pair):
                self.assertTrue(pair.get("reason"))
                self.assertTrue(pair.get("decided"))

    def test_pairs_json_names_only_roles_that_exist(self):
        pairs = copy.deepcopy(self.pairs)
        pairs["pairs"].append({"front": "txet", "back": "background", "floor": "text"})
        pairs["differ"].append({"roles": ["error", "acent"], "reason": "typo"})
        self.assertEqual(contrast.check_pairs(pairs, self.roles), [
            "pairs.json: unknown role txet",
            "pairs.json: unknown role acent",
        ])

    def test_pairs_json_names_only_floors_that_exist(self):
        pairs = copy.deepcopy(self.pairs)
        pairs["pairs"].append({"front": "text", "back": "band", "floor": "huge"})
        self.assertEqual(contrast.check_pairs(pairs, self.roles),
                         ["pairs.json: text on band has no floor huge"])

    def test_a_pair_is_either_checked_or_exempt(self):
        pairs = copy.deepcopy(self.pairs)
        pairs["exempt"].append({"front": "text", "back": "background", "reason": "r", "decided": "d"})
        self.assertEqual(contrast.check_pairs(pairs, self.roles),
                         ["pairs.json: text on background is both checked and exempt"])

    def test_an_exemption_without_a_reason_is_refused(self):
        pairs = copy.deepcopy(self.pairs)
        pairs["exempt"].append({"front": "band-gap", "back": "background", "decided": "d"})
        self.assertEqual(contrast.check_pairs(pairs, self.roles),
                         ["pairs.json: the exemption band-gap on background needs a reason and "
                          "who decided it"])

    def test_a_malformed_entry_is_refused_with_a_message(self):
        pairs = copy.deepcopy(self.pairs)
        pairs["pairs"].append({"front": "text", "back": "band"})
        pairs["differ"].append({"roles": ["error"], "reason": "r"})
        self.assertEqual(contrast.check_pairs(pairs, self.roles), [
            "pairs.json: a pair needs front, back and floor: {'front': 'text', 'back': 'band'}",
            "pairs.json: a differ rule needs two roles and a reason: {'roles': ['error'], 'reason': 'r'}",
        ])

    def test_the_repositorys_pairs_json_is_sound(self):
        self.assertEqual(contrast.check_pairs(self.pairs, self.roles), [])


if __name__ == "__main__":
    unittest.main()
