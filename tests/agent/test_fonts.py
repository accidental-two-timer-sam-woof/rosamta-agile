"""S24 Report missing fonts (#39). Acceptance tests drafted with an agent (Claude Code) and edited by the PO, written before the code.

Decisions these tests fix:
- An installed font is a font file in the user's font folder (~/Library/Fonts on macOS, ~/.local/share/fonts on Linux) whose file name contains the family name, ignoring case, spaces, dashes and underscores.
- System-wide font folders (/usr/share/fonts, /Library/Fonts) are not checked in this story, so a font installed there is reported as missing.
- A missing font is only a warning: a line starting with "warning:" on stderr, exit code 0, and the files are still written. Rosamta never installs the font.
- The warning names the family and the enabled outputs whose template uses the font module, and it also appears in the "warnings" list of --json.
"""

import json
import sys
from pathlib import Path

from helpers import RosamtaCase

MISSING = "Rosamta Nonexistent Mono"


def user_font_folder(home: Path) -> Path:
    if sys.platform == "darwin":
        return home / "Library" / "Fonts"
    return home / ".local" / "share" / "fonts"


class MissingFontTest(RosamtaCase):
    def setUp(self):
        super().setUp()
        self.set_tags("gui")  # turns on the alacritty output
        self.edit("modules/font.toml", 'family = "JetBrains Mono"', f'family = "{MISSING}"')

    def test_warning_names_family_and_alacritty(self):
        code, out, err = self.run_cli("apply")
        lines = [l for l in err.splitlines() if MISSING in l]
        self.assertEqual(len(lines), 1, err)
        self.assertTrue(lines[0].startswith("warning:"))
        self.assertIn("alacritty", lines[0])

    def test_apply_still_succeeds(self):
        code, out, err = self.run_cli("apply")
        self.assertEqual(code, 0)
        self.assertTrue(self.target(".config/alacritty/alacritty.toml").exists())

    def test_outputs_without_the_font_are_not_named(self):
        code, out, err = self.run_cli("apply")
        lines = [l for l in err.splitlines() if MISSING in l]
        self.assertEqual(len(lines), 1, err)
        self.assertNotIn("bash", lines[0])
        self.assertNotIn("zsh", lines[0])

    def test_json_has_the_warning(self):
        code, out, err = self.run_cli("--json", "apply")
        warnings = json.loads(out)["warnings"]
        self.assertTrue(any(MISSING in w and "alacritty" in w for w in warnings), warnings)

    def test_rosamta_does_not_install_the_font(self):
        self.run_cli("apply")
        folder = user_font_folder(self.home)
        self.assertFalse(folder.exists() and any(folder.iterdir()))

    def test_no_warning_when_no_enabled_output_uses_the_font(self):
        self.set_tags()
        code, out, err = self.run_cli("apply")
        self.assertNotIn(MISSING, err)


class InstalledFontTest(RosamtaCase):
    def setUp(self):
        super().setUp()
        self.set_tags("gui")
        self.edit("modules/font.toml", 'family = "JetBrains Mono"', f'family = "{MISSING}"')

    def test_font_file_in_user_folder_counts_as_installed(self):
        folder = user_font_folder(self.home)
        folder.mkdir(parents=True)
        (folder / "RosamtaNonexistentMono-Regular.ttf").write_bytes(b"")
        code, out, err = self.run_cli("apply")
        self.assertEqual(code, 0)
        self.assertNotIn(MISSING, err)
