"""Export the canonical Markdown manuscript to PDF and editable Word.

Requires Pandoc, XeLaTeX and Noto Serif/Sans CJK SC fonts.
Intermediate TeX and logs stay in a work directory outside the repository.
"""
from pathlib import Path
import argparse
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--work-dir", type=Path,
                    default=ROOT.parents[2] / "work" / "presentation-build")
args = parser.parse_args()
args.work_dir.mkdir(parents=True, exist_ok=True)
md = ROOT / "Speech_Draft_v1_zh.md"

def run(arguments):
    subprocess.run(arguments, check=True, cwd=ROOT)

common = ["pandoc", str(md), "--from=markdown+tex_math_dollars",
          "--resource-path", str(ROOT), "--standalone", "--metadata", "lang=zh-CN"]

run(common + ["--output", str(ROOT / "Speech_Draft_v1_zh.docx")])

# Insert page breaks only in the export via a Lua filter; Markdown remains clean.
with tempfile.TemporaryDirectory(prefix="export-", dir=args.work_dir) as task_dir:
    task = Path(task_dir)
    lua = task / "pagebreaks.lua"
    lua.write_text('''function Header(el)
  local title = pandoc.utils.stringify(el.content)
  if el.level == 2 and (title:match("^第二人") or title:match("^第三人")
      or title == "参考文献速查") then
    return {pandoc.RawBlock('latex', '\\\\clearpage'), el}
  end
end
''', encoding="utf-8")
    tex = task / "manuscript.tex"
    run(common + ["--to=latex", "--lua-filter", str(lua), "--output", str(tex),
                  "--variable", "documentclass=article", "--variable", "fontsize=11pt",
                  "--variable", "geometry:margin=20mm", "--variable", "mainfont=Noto Serif CJK SC",
                  "--variable", "sansfont=Noto Sans CJK SC",
                  "--variable", "colorlinks=true", "--variable", "urlcolor=teal",
                  "--include-in-header", str(ROOT / "source" / "pdf_header.tex")])
    command = ["xelatex", "-interaction=nonstopmode", "-halt-on-error",
               "-output-directory", str(task), str(tex)]
    for _ in range(2):
        result = subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True)
        (args.work_dir / "xelatex.log").write_text(result.stdout, encoding="utf-8")
        if result.returncode:
            raise RuntimeError(f"XeLaTeX failed; see {args.work_dir / 'xelatex.log'}")
    log = (task / "manuscript.log").read_text(encoding="utf-8")
    (args.work_dir / "manuscript.log").write_text(log, encoding="utf-8")
    if "Missing character:" in log or "Overfull \\hbox" in log:
        raise RuntimeError(f"Font or layout issue; see {args.work_dir / 'manuscript.log'}")
    (ROOT / "Speech_Draft_v1_zh.pdf").write_bytes((task / "manuscript.pdf").read_bytes())

print("Exported PDF and Word from the canonical Markdown manuscript.")
