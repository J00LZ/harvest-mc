import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "mdbook-exercise.py"


class ExercisePreprocessorTests(unittest.TestCase):
    def test_renderer_support(self):
        for renderer, expected in (("html", 0), ("test", 1)):
            result = subprocess.run([sys.executable, str(SCRIPT), "supports", renderer])
            self.assertEqual(result.returncode, expected)

    def test_build_renders_exercises_and_preserves_markdown(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "src").mkdir()
            (root / "book.toml").write_text(
                '[book]\ntitle = "Test"\n'
                '[preprocessor.exercise]\n'
                f'command = {json.dumps(f"{sys.executable} {SCRIPT}")}\n'
                'before = ["links"]\n'
                '[output.html]\n',
                encoding="utf-8",
            )
            (root / "src" / "SUMMARY.md").write_text(
                "# Summary\n\n- [Main](main.md)\n  - [Child](child.md)\n",
                encoding="utf-8",
            )
            (root / "src" / "main.md").write_text(
                "# Main\n\n"
                "````markdown\n> [!EXERCISE]\n> Not an exercise.\n````\n\n"
                "> [!EXERCISE]\n> **Try** [the child](child.md).\n>\n"
                "> ```rust\n> let x = 1;\n> ```\n>\n"
                "> {{#playground example.rs editable}}\n"
                "A **following** paragraph.\n\n"
                "> [!NOTE]\n> An ordinary note.\n\n"
                "> [!EXERCISE]\n> Second exercise.\n",
                encoding="utf-8",
            )
            (root / "src" / "child.md").write_text(
                "# Child\n\n> [!EXERCISE]\n> Nested chapter.\n",
                encoding="utf-8",
            )
            (root / "src" / "example.rs").write_text(
                'fn main() { println!("playground"); }\n', encoding="utf-8"
            )
            subprocess.run(["mdbook", "build", str(root)], check=True, capture_output=True)
            main = (root / "book" / "main.html").read_text(encoding="utf-8")
            child = (root / "book" / "child.html").read_text(encoding="utf-8")
            self.assertEqual(main.count('<div class="exercise">'), 2)
            self.assertIn('<p class="exercise-title"><svg', main)
            self.assertIn('aria-hidden="true" focusable="false">', main)
            self.assertIn("</svg>Exercise</p>", main)
            self.assertIn('<strong>Try</strong> <a href="child.html">the child</a>', main)
            self.assertIn("let x = 1;", main)
            self.assertIn('class="language-rust editable">fn main() { println!("playground"); }', main)
            self.assertIn("A <strong>following</strong> paragraph.", main)
            self.assertIn("[!EXERCISE]", main)
            self.assertIn('class="blockquote-tag blockquote-tag-note"', main)
            self.assertIn('<div class="exercise">', child)
            self.assertIn("Nested chapter.", child)


if __name__ == "__main__":
    unittest.main()
