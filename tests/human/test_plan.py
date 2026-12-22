import json
from helpers import RosamtaCase


class PlanTest(RosamtaCase):
    def preview_items(self):
        _, out, _ = self.run_cli("--json", "preview")
        return json.loads(out)["items"]

    def test_drift_skips(self):
        self.run_cli("apply")
        path = self.target(".config/rosamta/shellrc.bash")
        path.write_text(path.read_text() + "\nalias gp='git pull'\n")
        items = self.preview_items()
        bash = next(i for i in items if i["output"] == "bash")
        self.assertEqual(bash["action"], "skip")
        self.assertEqual(bash["reason"], "edited by hand since the last apply (drift)")

    def test_drift_overwrite(self):
        self.run_cli("apply")
        path = self.target(".config/rosamta/shellrc.bash")
        path.write_text(path.read_text() + "\nalias gp='git pull'\n")
        _, out, _ = self.run_cli("--json", "preview", "--overwrite", "bash")
        items = json.loads(out)["items"]
        bash = next(i for i in items if i["output"] == "bash")
        self.assertEqual(bash["action"], "write")
        self.assertEqual(bash["reason"], "drifted, overwritten on request")

    def test_pre_existing_file_skips(self):
        path = self.target(".config/rosamta/shellrc.bash")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# a file i made before ever using rosamta\n")
        items = self.preview_items()
        bash = next(i for i in items if i["output"] == "bash")
        self.assertEqual(bash["action"], "skip")
        self.assertEqual(bash["reason"], "file exists and the manifest does not allow taking it over")

    def test_removed_output_is_removed(self):
        self.run_cli("apply")
        self.edit("profiles.toml", 'outputs = ["bash", "zsh"]', 'outputs = ["bash"]')
        items = self.preview_items()
        old = next(i for i in items if i["output"] == "(old output)")
        self.assertEqual(old["action"], "remove")
        self.assertEqual(old["reason"], "no longer enabled")