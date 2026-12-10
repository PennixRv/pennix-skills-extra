import contextlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("verify_collection", ROOT / "scripts/verify_collection.py")
verifier = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verifier)


class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        shutil.copytree(ROOT / "skills", self.root / "skills")
        for name in ("collection.json", "LICENSE", "UPSTREAM.md", "README.md"):
            shutil.copyfile(ROOT / name, self.root / name)
        self.manifest = json.loads((self.root / "collection.json").read_text())
        self.member = self.root / self.manifest["skills"]["codebase-design"]["path"]

    def verify(self):
        with patch.object(verifier, "ROOT", self.root), contextlib.redirect_stdout(io.StringIO()):
            verifier.main()

    def replace(self, path, old, new):
        text = path.read_text()
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_delivered_collection_without_host_dependencies(self):
        # 安装目录没有主集合、Trellis、Git 元数据或宿主工具，源码校验仍应成立。
        with patch.object(Path, "home", side_effect=AssertionError("host state accessed")):
            self.verify()

    def test_renamed_support_file_is_rejected(self):
        (self.member / "DESIGN-IT-TWICE.md").rename(self.member / "INTERFACES.md")
        with self.assertRaisesRegex(ValueError, "link"):
            self.verify()

    def test_support_file_links_are_checked_recursively(self):
        self.replace(self.member / "DESIGN-IT-TWICE.md", "(DEEPENING.md)", "(MISSING.md)")
        with self.assertRaisesRegex(ValueError, "link"):
            self.verify()

    def test_reference_style_and_encoded_links(self):
        (self.member / "extra notes.md").write_text("Notes.\n", encoding="utf-8")
        skill = self.member / "SKILL.md"
        with skill.open("a") as stream:
            stream.write('\n[Notes][notes]\n\n[notes]: extra%20notes.md "Notes"\n')
        self.verify()
        (self.member / "extra notes.md").unlink()
        with self.assertRaisesRegex(ValueError, "link"):
            self.verify()

    def test_links_cannot_escape_the_installable_directory(self):
        skill = self.member / "SKILL.md"
        with skill.open("a") as stream:
            stream.write("\n[Other Skill](../prototype/SKILL.md)\n")
        with self.assertRaisesRegex(ValueError, "link"):
            self.verify()

    def test_code_examples_and_external_urls_are_not_local_links(self):
        skill = self.member / "SKILL.md"
        with skill.open("a") as stream:
            stream.write("\n```md\n[Example](absent.md)\n$not-a-skill\n```\n"
                         "\n`[Example](absent.md)`\n[External](https://example.com/not-local.md)\n")
        self.verify()

    def test_renamed_skill_invocation_is_rejected(self):
        skill = self.root / self.manifest["skills"]["improve-codebase-architecture"]["path"] / "SKILL.md"
        self.replace(skill, "$codebase-design", "$old-codebase-design")
        with self.assertRaisesRegex(ValueError, "Skill reference"):
            self.verify()

    def test_bucket_index_link_is_checked(self):
        index = self.root / "skills/engineering/README.md"
        self.replace(index, "(codebase-design/SKILL.md)", "(old-codebase-design/SKILL.md)")
        with self.assertRaisesRegex(ValueError, "link"):
            self.verify()

    def test_wrong_provenance_is_rejected(self):
        note = self.member / "UPSTREAM.md"
        original = note.read_text()
        for old, new in (
            ("mattpocock/skills@", "other/skills@"),
            ("49dd158d1076134a641b33efb035946536778336", "0" * 40),
            ("skills/engineering/codebase-design", "skills/engineering/prototype"),
        ):
            with self.subTest(new=new):
                note.write_text(original.replace(old, new), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "provenance"):
                    self.verify()
        note.write_text(original, encoding="utf-8")

    def test_fused_method_source_is_checked(self):
        note = self.root / self.manifest["skills"]["writing-shape"]["path"] / "UPSTREAM.md"
        self.replace(note, "skills/in-progress/writing-beats/SKILL.md", "skills/in-progress/other/SKILL.md")
        with self.assertRaisesRegex(ValueError, "provenance"):
            self.verify()

    def test_complete_license_is_required(self):
        for content in ("", "MIT License\n"):
            with self.subTest(content=content):
                (self.member / "LICENSE").write_text(content, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "license"):
                    self.verify()

    def test_description_and_body_are_required(self):
        skill = self.member / "SKILL.md"
        original = skill.read_text()
        for text in (
            original.replace(original.splitlines()[2], "description: ''"),
            "---\nname: codebase-design\ndescription: Design\n---\n",
        ):
            with self.subTest(text=text[:80]):
                skill.write_text(text, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "description|instructions"):
                    self.verify()

    def test_duplicate_yaml_and_json_keys_are_rejected(self):
        skill = self.member / "SKILL.md"
        self.replace(skill, "name: codebase-design", "name: codebase-design\nname: other")
        with self.assertRaisesRegex(ValueError, "duplicate YAML"):
            self.verify()
        shutil.copyfile(ROOT / self.manifest["skills"]["codebase-design"]["path"] / "SKILL.md", skill)
        manifest = self.root / "collection.json"
        self.replace(manifest, '"schema": 1,', '"schema": 1, "schema": 1,')
        with self.assertRaisesRegex(ValueError, "duplicate JSON"):
            self.verify()

    def test_noncanonical_manifest_path_is_rejected(self):
        self.manifest["skills"]["codebase-design"]["path"] = "skills//engineering/codebase-design"
        (self.root / "collection.json").write_text(json.dumps(self.manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "path"):
            self.verify()

    def test_symlink_support_is_rejected(self):
        support = self.member / "DEEPENING.md"
        support.unlink()
        support.symlink_to(self.member / "DESIGN-IT-TWICE.md")
        with self.assertRaisesRegex(ValueError, "link|special file"):
            self.verify()

    def test_default_discovery_cannot_be_disabled(self):
        skill = self.member / "SKILL.md"
        self.replace(skill, "name: codebase-design", "name: codebase-design\ndisable-model-invocation: true")
        with self.assertRaisesRegex(ValueError, "discovery"):
            self.verify()

    def test_agent_policy_cannot_disable_default_discovery(self):
        agent = self.member / "agents/openai.yaml"
        with agent.open("a") as stream:
            stream.write("\npolicy:\n  allow_implicit_invocation: false\n")
        with self.assertRaisesRegex(ValueError, "discovery"):
            self.verify()

    def test_empty_agent_metadata_is_rejected(self):
        (self.member / "agents/openai.yaml").write_text("", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "agent description"):
            self.verify()

    def test_missing_dependency_instructions_have_actionable_alternatives(self):
        for name, entry in self.manifest["skills"].items():
            with self.subTest(name=name):
                text = (self.root / entry["path"] / "SKILL.md").read_text()
                self.assertTrue("不可用" in text, "missing dependency fallback")
                self.assertTrue("项目" in text, "missing project authority")
        retro = (self.root / self.manifest["skills"]["retro"]["path"] / "SKILL.md").read_text()
        self.assertIn("当前对话", retro)
        teach = (self.root / self.manifest["skills"]["teach"]["path"] / "SKILL.md").read_text()
        self.assertIn("浏览器", teach)
        self.assertIn("未验证", teach)
        for name in ("writing-fragments", "writing-shape"):
            text = (self.root / self.manifest["skills"][name]["path"] / "SKILL.md").read_text()
            self.assertIn("主 Agent", text)
            self.assertIn("编辑工具不可用", text)

    def test_missing_yaml_has_an_actionable_nonzero_exit(self):
        result = subprocess.run(
            [sys.executable, "-S", str(ROOT / "scripts/verify_collection.py")],
            capture_output=True, text=True, timeout=10,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("PyYAML", result.stderr)
        self.assertIn("verify-collection", result.stderr)


if __name__ == "__main__":
    unittest.main()
