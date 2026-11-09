#!/usr/bin/env python3
"""Build the bilingual study PDF and append the unchanged original questions."""

from pathlib import Path
import subprocess
import tempfile

import fitz  # PyMuPDF


ROOT = Path(__file__).resolve().parent
STEM = "wireless_communication_bilingual"
SOURCES = [
    ("L5-1", "6603_Lecture5_additional examples_1.pdf", ["Q1-Q2", "Q3-Q5"]),
    ("L5-2", "6603_Lecture5_additional examples_2.pdf", ["Q1-Q2", "Q3-Q4", "Q5", "Q6-Q8"]),
    ("L6", "6603_Lecture6_additional examples.pdf", ["Q1", "Q2", "Q3"]),
]


def build() -> None:
    work = ROOT / "work"
    work.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pdf-build-", dir=work) as tmp:
        tmp = Path(tmp)
        for run in range(2):
            result = subprocess.run(
                ["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                 f"-output-directory={tmp}", str(ROOT / f"{STEM}.tex")],
                cwd=ROOT, capture_output=True, text=True,
            )
            if result.returncode:
                raise RuntimeError(f"XeLaTeX run {run + 1} failed:\n{result.stdout[-8000:]}")

        log = (tmp / f"{STEM}.log").read_text()
        if "Missing character:" in log or "Overfull \\hbox" in log or "Overfull \\vbox" in log:
            raise RuntimeError("Inspect the typesetting log: missing glyphs or overflowing content.")
        document = fitz.open(tmp / f"{STEM}.pdf")
        main_count = len(document)
        toc = document.get_toc()
        toc.append([1, "Original questions / 手写原题附录", main_count + 1])
        appendix_index = 0
        for group, filename, descriptions in SOURCES:
            source = fitz.open(ROOT / "source" / filename)
            if len(source) != len(descriptions):
                raise ValueError(f"Unexpected page count in {filename}")
            toc.append([2, f"{group} / {filename}", len(document) + 1])
            for source_index, original in enumerate(source):
                appendix_index += 1
                width, height = original.rect.width, original.rect.height
                page = document.new_page(width=width, height=height + 36)
                # Extra margins keep the source scan complete; nothing is cropped.
                page.show_pdf_page(fitz.Rect(0, 18, width, height + 18), source,
                                   source_index, rotate=original.rotation)
                page.insert_text(
                    (14, 12),
                    f"ORIGINAL QUESTIONS  |  {group}  |  {descriptions[source_index]}"
                    f"  |  source page {source_index + 1}/{len(source)}",
                    fontsize=8, fontname="helv", color=(0.1, 0.21, 0.29),
                )
                page.insert_text((14, height + 30), filename, fontsize=7,
                                 fontname="helv", color=(0.3, 0.38, 0.43))
                page.insert_text((width - 190, height + 30),
                                 f"Appendix {appendix_index}/9  |  PDF page {len(document)}",
                                 fontsize=7, fontname="helv", color=(0.3, 0.38, 0.43))
                toc.append([3, f"{group}: {descriptions[source_index]} (original)", len(document)])
            source.close()
        document.set_toc(toc)
        document.set_page_labels([{"startpage": 0, "prefix": "", "style": "D", "firstpagenum": 1}])
        document.set_metadata({
            "title": "Wireless Communication - Lecture 5-6 Bilingual Exercises",
            "author": "Study edition",
            "subject": "16 question groups, 20 multiple-choice responses; English and Chinese worked solutions",
            "keywords": "CDMA, OFDMA, AWGN, SIC, ALOHA, bilingual, wireless communication",
            "creator": "XeLaTeX and PyMuPDF",
        })
        staged = tmp / "complete.pdf"
        document.save(staged, garbage=4, deflate=True)
        total = len(document)
        document.close()
        destination = ROOT / f"{STEM}.pdf"
        staged.replace(destination)
        print(f"Built {destination.name}: {main_count} study pages + {appendix_index} original pages = {total} pages")


if __name__ == "__main__":
    build()
