"""Offline checks for the handbook's local links, anchors and SVG files."""

from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DOCS = ("README.md", "README.en.md")


def without_code_blocks(text):
    result = []
    fence = None
    for line in text.splitlines():
        match = re.match(r"^\s*([~`]{3,})", line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is None:
            result.append(line)
    return "\n".join(result)


class DocumentationTests(unittest.TestCase):
    def test_local_links(self):
        for name in DOCS:
            doc = ROOT / name
            text = without_code_blocks(doc.read_text(encoding="utf-8"))
            targets = re.findall(r"\]\(([^)\s]+)\)", text)
            targets += re.findall(r'(?:href|src)="([^"]+)"', text)
            for target in targets:
                url = urlsplit(target)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(document=name, target=target):
                    destination = doc.parent / unquote(url.path) if url.path else doc
                    self.assertTrue(destination.exists(), f"Missing {destination}")
                    if not url.path and re.fullmatch(
                        r"(?:part-\d+|section-\d+|core-principles|collaboration-practices|model-selection|project-practice|minimal-agent|generation|context|agent-engineering|pricing|performance|references)",
                        url.fragment,
                    ):
                        self.assertIn(f'id="{url.fragment}"', text)

    def test_svg_files(self):
        for svg in ROOT.rglob("*.svg"):
            with self.subTest(file=str(svg.relative_to(ROOT))):
                self.assertEqual(ET.parse(svg).getroot().tag, "{http://www.w3.org/2000/svg}svg")


if __name__ == "__main__":
    unittest.main()
