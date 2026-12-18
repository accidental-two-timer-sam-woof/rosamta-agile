"""S25 Show this machine's profile and enabled outputs (#59). Written before the code.

Decisions these tests fix (PO to confirm in the PR):
- The command is `rosamta status`.
- The default profile counts as a profile: status lists it and every matching profile,
  each on a line with the outputs that profile enables. Profiles that do not match are not listed.
- When no profile matches, status says "no profile matched", the words `preview` already uses.
- In the `--json` document, `profiles` maps each listed profile to its outputs, and
  `outputs` lists every enabled output once.
- status writes no file, not even the Host ID that `apply` saves on its first run.
"""

import json

from helpers import RosamtaCase

PROFILES = """
[default]
outputs = ["bash"]

[[profile]]
name = "personal"
host_ids = ["laptop-1"]
outputs = ["zsh"]

[[profile]]
name = "desktop"
tags = ["gui"]
outputs = ["alacritty"]

[[profile]]
name = "fish-users"
tags = ["fish"]
outputs = ["fish"]
"""


class StatusTest(RosamtaCase):
    def setUp(self):
        super().setUp()
        self.write("profiles.toml", PROFILES)
        self.settings = self.home / ".config" / "rosamta" / "local.toml"

    def machine(self, host_id, *tags):
        """Write this machine's local settings: its Host ID and tags."""
        self.settings.parent.mkdir(parents=True, exist_ok=True)
        self.settings.write_text(f'host_id = "{host_id}"\ntags = [' + ", ".join(f'"{t}"' for t in tags) + "]\n")

    def assertOnOneLine(self, out, *words):
        """Some line of `out` has all of `words`, for example a profile and its outputs."""
        self.assertTrue(any(all(word in line for word in words) for line in out.splitlines()), out)

    def test_shows_host_id_tags_and_each_matching_profile(self):
        self.machine("laptop-1", "gui")
        code, out, _ = self.run_cli("status")
        self.assertEqual(code, 0)
        self.assertIn("laptop-1", out)
        self.assertIn("gui", out)
        self.assertOnOneLine(out, "default", "bash")
        self.assertOnOneLine(out, "personal", "zsh")
        self.assertOnOneLine(out, "desktop", "alacritty")
        self.assertNotIn("fish", out)

    def test_says_the_default_profile_is_used_when_no_profile_matches(self):
        self.machine("other-host")
        code, out, _ = self.run_cli("status")
        self.assertEqual(code, 0)
        self.assertIn("no profile matched", out)
        self.assertOnOneLine(out, "default", "bash")
        for word in ("personal", "desktop", "fish", "zsh", "alacritty"):
            self.assertNotIn(word, out)

    def test_json_is_one_document_with_host_id_tags_profiles_and_outputs(self):
        self.machine("laptop-1", "gui")
        code, out, _ = self.run_cli("--json", "status")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["host_id"], "laptop-1")
        self.assertEqual(data["tags"], ["gui"])
        self.assertEqual(data["profiles"], {"default": ["bash"], "personal": ["zsh"], "desktop": ["alacritty"]})
        self.assertEqual(sorted(data["outputs"]), ["alacritty", "bash", "zsh"])

    def test_writes_nothing_and_exits_0(self):
        code, _, _ = self.run_cli("status")
        self.assertEqual(code, 0)
        self.assertEqual([path for path in self.home.rglob("*") if path.is_file()], [])

    def test_does_not_save_the_host_id_like_apply_does(self):
        self.settings.parent.mkdir(parents=True)
        self.settings.write_text('tags = ["gui"]\n')
        code, _, _ = self.run_cli("status")
        self.assertEqual(code, 0)
        self.assertEqual(self.settings.read_text(), 'tags = ["gui"]\n')
