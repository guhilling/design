"""themes.css and README.md's tables say what the themes say (generate.py writes them), every
theme fills every role in both schemes from the palette, the theme hilling is what hilling.it
shows today, and the theme taskfest what TaskFest's web front end shows."""
import json
import unittest

import generate

# What hilling.it sets today (src/styles/site.css on main, 2026-12-12; its colour page lists
# them: https://github.com/guhilling/hilling-it-website/blob/main/doc/colours.md), light and dark. Written out rather than read from the palette, so that a changed palette
# value or a role pointing at the wrong colour fails here.
HILLING_IT = {
    # The page.
    "background": ("#ffffff", "#000000"),
    "surface": ("#f2f2f2", "#383838"),
    "border": ("#f2f2f2", "#383838"),
    "text": ("#000000", "#f2f2f2"),
    "text-muted": ("#656565", "#a9a9a9"),
    "heading": ("#000000", "#ffffff"),
    "link": ("#0067a6", "#a6d8f5"),
    "focus": ("#0067a6", "#a6d8f5"),
    "accent": ("#0067a6", "#a6d8f5"),
    "on-accent": ("#ffffff", "#000000"),
    "error": ("#b42318", "#f04438"),
    # The front page's Kontakt and a course's facts: the logo's blue in both schemes.
    "brand": ("#0067a6", "#0067a6"),
    "on-brand": ("#ffffff", "#ffffff"),
    # The photo's and the badges' frames, and the project card framed like them.
    "frame": ("#ffffff", "#f2f2f2"),
    "frame-heading": ("#000000", "#000000"),
    "frame-text-muted": ("#656565", "#656565"),
    # Cards and the course list, in the other scheme.
    "box-surface": ("#0067a6", "#f2f2f2"),
    "box-background": ("#0067a6", "#ffffff"),
    "box-border": ("#0067a6", "#f2f2f2"),
    "box-text": ("#ffffff", "#000000"),
    "box-text-muted": ("#ffffff", "#000000"),
    "box-heading": ("#ffffff", "#000000"),
    "box-link": ("#ffffff", "#0067a6"),
    "box-focus": ("#ffffff", "#000000"),
    "box-accent": ("#a6d8f5", "#0067a6"),
    "box-pill": ("#ffffff", "#0067a6"),
    "box-on-pill": ("#000000", "#ffffff"),
    # The header's grey pill and its entries.
    "nav-pill": ("#f2f2f2", "#f2f2f2"),
    "nav-text": ("#000000", "#000000"),
    "nav-current": ("#0067a6", "#000000"),
    "nav-on-current": ("#ffffff", "#a6d8f5"),
    "nav-hover": ("#a6d8f5", "#a6d8f5"),
    "nav-on-hover": ("#000000", "#000000"),
    # The footer and the front page's band, and the grey between them.
    "band": ("#000000", "#000000"),
    "band-stripe": ("#000000", "#000000"),  # no stripes
    "band-text": ("#f2f2f2", "#f2f2f2"),
    "band-muted": ("#a9a9a9", "#a9a9a9"),
    "band-line": ("#0067a6", "#a6d8f5"),    # the accent
    "band-gap": ("#f2f2f2", "#f2f2f2"),
}

# What TaskFest's web front end sets today (frontend/src/App.css in guhilling/ai-assisted-todolist,
# main, 2026-12-13), light and dark, for the roles it takes (#14). Its other roles are hilling's.
TASKFEST = {
    "background": ("#ffffff", "#000000"),        # --bg, and --surface: the page itself
    "surface": ("#f2f2f2", "#383838"),           # --surface-raised
    "border": ("#f2f2f2", "#383838"),
    "text": ("#000000", "#f2f2f2"),
    "text-muted": ("#656565", "#a9a9a9"),        # and --field-edge, --importance-low
    "accent": ("#0067a6", "#a6d8f5"),            # and --importance-medium
    "on-accent": ("#ffffff", "#000000"),         # --accent-contrast
    # The pale red in dark: on charcoal, where an upload problem and "Delete" show, it has 3.9:1,
    # the light red 3.1:1 (Gunnar, 2026-12-10:
    # https://github.com/guhilling/ai-assisted-todolist/blob/main/doc/decisions/frontend.md).
    "error": ("#b42318", "#f3685e"),             # --danger
    # TaskFest's colour is green: the logo's, darker where it must be read on white.
    "brand": ("#58791d", "#7eae2a"),             # --brand-strong
    "on-brand": ("#ffffff", "#000000"),          # --accent-contrast on --brand-strong
}

# The logo, the same in every theme (its colours are printed on business cards, #6).
LOGO = {
    "logo-name": ("#0067a6", "#ffffff"),
    "logo-tld": ("#7eae2a", "#7eae2a"),
    "logo-it": ("#ffffff", "#ffffff"),
    "logo-dot": ("#f28b4b", "#000000"),
    "logo-dot-on-dark": ("#000000", "#000000"),
}


class ThemesTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.palette, cls.roles, cls.logo, cls.themes = generate.load(contrast_must_pass=False)

    def test_the_css_is_current(self):
        self.assertEqual(generate.css(self.palette, self.logo, self.themes),
                         (generate.HERE / "themes.css").read_text())

    def test_the_json_is_current(self):
        self.assertEqual(generate.resolved(self.palette, self.logo, self.themes),
                         (generate.HERE / "themes.json").read_text())

    def test_the_json_has_every_role_with_its_value_the_logos_included(self):
        data = json.loads(generate.resolved(self.palette, self.logo, self.themes))
        self.assertEqual(list(data), list(self.themes))
        for scheme, index in (("light", 0), ("dark", 1)):
            with self.subTest(scheme=scheme):
                hilling = data["hilling"][scheme]
                self.assertEqual({role: hilling[role] for role in HILLING_IT},
                                 {role: pair[index] for role, pair in HILLING_IT.items()})
                self.assertEqual({role: hilling[role] for role in self.logo[scheme]},
                                 generate.values(self.palette, self.logo[scheme]))

    def test_the_tables_are_current(self):
        text = (generate.HERE / "README.md").read_text()
        self.assertEqual(generate.readme(self.palette, self.roles, self.logo, self.themes, text), text)

    def test_hilling_is_what_hilling_it_shows_today(self):
        for scheme, index in (("light", 0), ("dark", 1)):
            values = generate.values(self.palette, self.themes["hilling"][scheme])
            with self.subTest(scheme=scheme):
                self.assertEqual(values, {role: pair[index] for role, pair in HILLING_IT.items()})

    def test_taskfest_is_what_taskfest_shows_today(self):
        for scheme, index in (("light", 0), ("dark", 1)):
            values = generate.values(self.palette, self.themes["taskfest"][scheme])
            with self.subTest(scheme=scheme):
                self.assertEqual({role: values[role] for role in TASKFEST},
                                 {role: pair[index] for role, pair in TASKFEST.items()})

    def test_taskfest_differs_from_hilling_only_where_taskfest_does(self):
        for scheme in ("light", "dark"):
            hilling, taskfest = self.themes["hilling"][scheme], self.themes["taskfest"][scheme]
            with self.subTest(scheme=scheme):
                self.assertLessEqual({role for role in hilling if hilling[role] != taskfest[role]},
                                     set(TASKFEST))

    def test_the_logo_is_the_logos(self):
        for scheme, index in (("light", 0), ("dark", 1)):
            with self.subTest(scheme=scheme):
                self.assertEqual(generate.values(self.palette, self.logo[scheme]),
                                 {role: pair[index] for role, pair in LOGO.items()})

    def test_hilling_comes_first_and_is_the_default(self):
        self.assertEqual(next(iter(self.themes)), "hilling")

    def test_every_theme_fills_every_role_in_both_schemes(self):
        for name, theme in self.themes.items():
            for scheme in generate.SCHEMES:
                with self.subTest(theme=name, scheme=scheme):
                    self.assertEqual(list(theme[scheme]), generate.role_names(self.roles))

    def test_the_logo_fills_its_roles_in_both_schemes(self):
        self.assertEqual(list(self.logo["light"]), list(self.logo["dark"]))
        self.assertEqual(list(self.logo["light"]), list(self.roles["logo"]["roles"]))

    def test_a_theme_without_stripes_leaves_band_stripe_and_band_line_out(self):
        theme = generate.filled({"light": {"band": "black", "accent": "logo-blue"},
                                 "dark": {"band": "black", "accent": "light-blue", "band-line": "white"}})
        self.assertEqual(theme["light"]["band-stripe"], "black")
        self.assertEqual(theme["light"]["band-line"], "logo-blue")
        self.assertEqual(theme["dark"]["band-line"], "white")
        for name in ("hilling", "taskfest", "christmas", "sea", "wood", "high-contrast"):
            self.assertNotIn("band-stripe", json.loads((generate.HERE / f"{name}.theme.json").read_text())["light"])

    def test_a_role_missing_from_a_theme_is_refused(self):
        roles = {"page": {"title": "The page", "roles": {"text": "text", "background": "the page"}}}
        theme = {"light": {"text": "black"}, "dark": {"text": "white", "background": "black"}}
        with self.assertRaisesRegex(ValueError, r"hilling, light: missing background"):
            generate.check(self.palette, roles, {"light": {}, "dark": {}}, {"hilling": theme})

    def test_a_role_the_roles_do_not_know_is_refused(self):
        roles = {"page": {"title": "The page", "roles": {"text": "text"}}}
        theme = {"light": {"text": "black", "txet": "black"}, "dark": {"text": "white"}}
        with self.assertRaisesRegex(ValueError, r"hilling, light: unknown txet"):
            generate.check(self.palette, roles, {"light": {}, "dark": {}}, {"hilling": theme})

    def test_a_colour_not_in_the_palette_is_refused(self):
        roles = {"page": {"title": "The page", "roles": {"text": "text"}}}
        theme = {"light": {"text": "black"}, "dark": {"text": "#ffffff"}}
        with self.assertRaisesRegex(ValueError, r"hilling, dark: text is #ffffff, not a palette colour"):
            generate.check(self.palette, roles, {"light": {}, "dark": {}}, {"hilling": theme})

    def test_a_theme_without_a_scheme_is_refused(self):
        roles = {"page": {"title": "The page", "roles": {"text": "text"}}}
        theme = {"light": {"text": "black"}, "drak": {"text": "white"}}
        with self.assertRaisesRegex(ValueError, r"hilling: no dark scheme"):
            generate.check(self.palette, roles, {"light": {}, "dark": {}}, {"hilling": theme})

    def test_themes_without_the_default_are_refused(self):
        roles = {"page": {"title": "The page", "roles": {"text": "text"}}}
        theme = {"light": {"text": "black"}, "dark": {"text": "white"}}
        with self.assertRaisesRegex(ValueError, r"no theme hilling"):
            generate.check(self.palette, roles, {"light": {}, "dark": {}}, {"snow": theme})

    def test_a_group_without_a_title_is_refused(self):
        roles = {"page": {"roles": {"text": "text"}}}
        theme = {"light": {"text": "black"}, "dark": {"text": "white"}}
        with self.assertRaisesRegex(ValueError, r"group page has no title"):
            generate.check(self.palette, roles, {"light": {}, "dark": {}}, {"hilling": theme})

    def test_a_readme_without_the_markers_is_refused(self):
        with self.assertRaisesRegex(ValueError, r"<!-- themes:start -->"):
            generate.readme(self.palette, self.roles, self.logo, self.themes, "# Themes\n")

    def test_the_css_sets_each_theme_light_and_dark_hilling_wherever_no_other_applies(self):
        # Every selector in :where(), so that a site's own rule wins over a theme. hilling on
        # :root, so that a missing, empty or unknown data-theme still gets every role; the
        # themes after it override it. Dark by the system unless data-scheme says light, and by
        # data-scheme="dark" whatever the system says.
        palette = {"white": "#ffffff", "black": "#000000"}
        logo = {"light": {"logo-dot": "black"}, "dark": {"logo-dot": "white"}}
        themes = {
            "hilling": {"light": {"text": "black"}, "dark": {"text": "white"}},
            "snow": {"light": {"text": "white"}, "dark": {"text": "black"}},
        }
        self.assertEqual(generate.css(palette, logo, themes), """\
/* Generated by themes/generate.py from palette/palette.json and themes/*.json; change those. */

/* The logo, the same in every theme. */
:where(:root) {
  --color-logo-dot: #000000; /* black */
}

@media (prefers-color-scheme: dark) {
  :where(:root:not([data-scheme='light'])) {
    --color-logo-dot: #ffffff; /* white */
  }
}

:where(:root[data-scheme='dark']) {
  --color-logo-dot: #ffffff; /* white */
}

/* hilling, also where data-theme names no theme. */
:where(:root) {
  --color-text: #000000; /* black */
}

@media (prefers-color-scheme: dark) {
  :where(:root:not([data-scheme='light'])) {
    --color-text: #ffffff; /* white */
  }
}

:where(:root[data-scheme='dark']) {
  --color-text: #ffffff; /* white */
}

/* snow */
:where(:root[data-theme='snow']) {
  --color-text: #ffffff; /* white */
}

@media (prefers-color-scheme: dark) {
  :where(:root[data-theme='snow']:not([data-scheme='light'])) {
    --color-text: #000000; /* black */
  }
}

:where(:root[data-theme='snow'][data-scheme='dark']) {
  --color-text: #000000; /* black */
}
""")

    def test_the_high_contrast_mode_comes_last_over_every_theme(self):
        # data-contrast="more" shows high-contrast whatever data-theme names: its blocks come
        # after every theme's, all of them in :where(), so the later one wins.
        palette = {"white": "#ffffff", "black": "#000000"}
        logo = {"light": {}, "dark": {}}
        themes = {
            "hilling": {"light": {"text": "black"}, "dark": {"text": "white"}},
            "high-contrast": {"light": {"text": "black"}, "dark": {"text": "white"}},
            "snow": {"light": {"text": "white"}, "dark": {"text": "black"}},
        }
        css = generate.css(palette, logo, themes)
        mode = css.index("/* high-contrast as the mode, over every theme (#23). */")
        self.assertGreater(mode, css.index("/* snow */"))
        self.assertEqual(css[mode:], """\
/* high-contrast as the mode, over every theme (#23). */
:where(:root[data-contrast='more']) {
  --color-text: #000000; /* black */
}

@media (prefers-color-scheme: dark) {
  :where(:root[data-contrast='more']:not([data-scheme='light'])) {
    --color-text: #ffffff; /* white */
  }
}

:where(:root[data-contrast='more'][data-scheme='dark']) {
  --color-text: #ffffff; /* white */
}
""")

    def test_a_strict_theme_that_does_not_exist_is_refused(self):
        # A typo would hold nothing to the strict floors, and the mode would ship unchecked.
        pairs = {"floors": {}, "strict": {"themes": ["high-contrst"]}}
        self.assertEqual(generate.check_strict(pairs, {"hilling": {}, "high-contrast": {}}), [
            "pairs.json: the strict theme high-contrst does not exist",
            "high-contrast is the high-contrast mode, but pairs.json does not hold it to the strict floors",
        ])

    def test_the_repositorys_high_contrast_theme_is_strict(self):
        self.assertEqual(generate.check_strict(generate.contrast.load(), self.themes), [])

    def test_without_the_high_contrast_theme_there_is_no_mode(self):
        themes = {"hilling": {"light": {"text": "black"}, "dark": {"text": "white"}}}
        self.assertNotIn("data-contrast", generate.css({"black": "#000000", "white": "#ffffff"},
                                                       {"light": {}, "dark": {}}, themes))


if __name__ == "__main__":
    unittest.main()
