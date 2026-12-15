"""Pruebas de estructura, materiales, enlaces internos y cobertura de escenarios."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return path.read_text(encoding="utf-8-sig")


class Paquete(unittest.TestCase):
    def test_identidad(self):
        s = read(ROOT/"SKILL.md")
        front, body = s.split("---\n")[1:3]
        self.assertRegex(front, r"(?m)^name: visual-craft-workflow$")
        self.assertIn("description:", front)
        self.assertIn("author: ARG-NILLS", front)
        version = re.search(r'version: "([^"]+)"', front).group(1)
        self.assertIn(version,read(ROOT/"CHANGELOG.md"))
        self.assertLess(len(body.split()), 1600)
        self.assertIn("MIT", read(ROOT/"LICENSE"))

    def test_guias_y_enlaces(self):
        main = read(ROOT/"SKILL.md")
        refs = list((ROOT/"references").glob("*.md"))
        self.assertGreaterEqual(len(refs), 7)
        for f in refs:
            self.assertIn(f.relative_to(ROOT).as_posix(), main)
            for heading in ["Activación","Insumos","Método","Entregable","Comprobaciones"]:
                self.assertIn("## "+heading,read(f), f.name)
        for f in [*ROOT.glob("*.md"),*refs]:
            text = read(f)
            self.assertNotRegex(text,r"(?i)(?:[A-Z]:[\\/](?:Users|Documentos|OneDrive)|/Users/|/home/[^/]+/)")
            for href in re.findall(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"',text):
                url = next(k for k in href if k)
                if url.startswith(("https://","mailto:")):
                    continue
                name, _, anchor = url.partition("#")
                path = (f.parent/name).resolve() if name else f
                self.assertTrue(path.is_relative_to(ROOT) and path.is_file(),(f.name,url))
                if anchor and path.suffix == ".md":
                    heads = re.findall(r"(?m)^#+\s+(.+)$",read(path))
                    # GitHub conserva el selector de presentación U+FE0F en las anclas.
                    anchors = [re.sub(r"[^\w \ufe0f-]", "", x.lower()).replace(" ", "-") for x in heads]
                    self.assertIn(anchor, anchors, (f.name, url))

    def test_contratos(self):
        suite = json.loads(read(ROOT/"evals/evals.json"))
        self.assertEqual(suite["skill_name"], "visual-craft-workflow")
        tests = suite["evals"]
        self.assertGreaterEqual(len(tests),13)
        self.assertEqual(len(tests),len({r["id"] for r in tests}))
        self.assertTrue(any(r["reference"] is None for r in tests))
        self.assertEqual({p.relative_to(ROOT).as_posix() for p in (ROOT/"references").glob("*.md")},
                         {r["reference"] for r in tests if r["reference"]})
        for r in tests:
            self.assertTrue(all(r.get(key) for key in ("prompt","route","expected_output","avoid")))

    def test_imagenes(self):
        images = list((ROOT/"assets").glob("*.png"))
        self.assertGreaterEqual(len(images),2)
        for path in images:
            self.assertTrue(path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"),path.name)

    def test_demo(self):
        readme = read(ROOT / "README.md")
        for name, header in [("recorrido.gif", b"GIF8"), ("Visual-Craft-Workflow-ejemplo.webm", b"\x1a\x45\xdf\xa3")]:
            with (ROOT / "assets" / name).open("rb") as source:
                self.assertEqual(source.read(4), header, name)
            self.assertIn("assets/" + name, readme)

    def test_version_y_descargas(self):
        readme = read(ROOT / "README.md")
        version = re.search(r'version: "([^"]+)"', read(ROOT / "SKILL.md")).group(1)
        self.assertIn("/releases/tag/v" + version + '"', readme)
        for name in ["visual-craft-workflow.zip", "Visual-Craft-Workflow-para-chat.md", "Visual-Craft-Workflow-ejemplo.webm"]:
            self.assertIn("/releases/latest/download/" + name, readme)


if __name__ == "__main__":
    unittest.main()
