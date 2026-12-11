"""package.json is what the sites install (doc/releases.md): every file it exports must exist and
be in the package, or a site's build fails only after it has moved to the new tag."""
import json
import pathlib
import unittest

HERE = pathlib.Path(__file__).resolve().parent


class PackageTest(unittest.TestCase):
    def setUp(self):
        self.package = json.loads((HERE / "package.json").read_text())

    def test_every_export_exists(self):
        for name, target in self.package["exports"].items():
            with self.subTest(export=name):
                self.assertTrue((HERE / target).is_file(), f"{name} -> {target} does not exist")

    def test_every_export_is_in_the_package(self):
        files = self.package["files"]
        for name, target in self.package["exports"].items():
            path = target.removeprefix("./")
            with self.subTest(export=name):
                self.assertTrue(
                    any(path == f or path.startswith(f.rstrip("/") + "/") for f in files),
                    f"{target} is exported but not in files",
                )

    def test_nothing_builds_on_install(self):
        # A git dependency runs prepare on install, which would need this repository's tools on
        # every site's machine and in its CI. Generated files are committed instead.
        scripts = self.package.get("scripts", {})
        for hook in ("prepare", "preinstall", "install", "postinstall"):
            self.assertNotIn(hook, scripts)


if __name__ == "__main__":
    unittest.main()
