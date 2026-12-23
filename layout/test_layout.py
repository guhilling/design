"""The rule of layout/README.md, held in layout.css: only running text has a greatest width."""
import pathlib
import re
import unittest

HERE = pathlib.Path(__file__).resolve().parent
CSS = re.sub(r"/\*.*?\*/", "", (HERE / "layout.css").read_text(), flags=re.S)
RULES = [(s.strip(), b) for s, b in re.findall(r"([^{}]+)\{([^{}]*)\}", CSS)]


class LayoutTest(unittest.TestCase):
    def test_only_running_text_has_a_greatest_width(self):
        limited = {}
        for selector, body in RULES:
            for value in re.findall(r"max-(?:inline-size|width):\s*([^;]+);", body):
                if value not in ("100%", "none"):
                    limited[selector.split(">")[0].strip()] = value
        self.assertEqual(limited, {":where(.layout-text)": "var(--layout-text)"})

    def test_a_site_s_own_rule_wins(self):
        for selector, _ in RULES:
            with self.subTest(selector=selector):
                self.assertEqual(re.sub(r":where\((?:[^()]|\([^()]*\))*\)|[\s>]", "", selector), "")

    def test_the_readme_names_every_class(self):
        readme = (HERE / "README.md").read_text()
        for name in set(re.findall(r"\.(layout-[a-z]+)", CSS)):
            with self.subTest(name=name):
                self.assertIn(f"| `{name}` |", readme)


if __name__ == "__main__":
    unittest.main()
