"""Build the v3 review outline from its canonical LaTeX source.

Requires XeLaTeX and Noto Serif/Sans CJK SC fonts. Intermediate files and logs
stay outside the repository under work/presentation-outline-build by default.
"""
from pathlib import Path
import argparse
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work-dir", type=Path,
                        default=ROOT.parents[2] / "work" / "presentation-outline-build")
    args = parser.parse_args()
    args.work_dir.mkdir(parents=True, exist_ok=True)
    source = ROOT / "Survey_Outline_v3_zh.tex"
    logs = []
    with tempfile.TemporaryDirectory(prefix="outline-", dir=args.work_dir) as tmp:
        task = Path(tmp)
        command = ["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                   "-no-shell-escape", "-output-directory", str(task), str(source)]
        for run in range(2):
            result = subprocess.run(command, cwd=ROOT, text=True,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            logs.append(f"Pass {run + 1}\n{result.stdout}")
            (args.work_dir / "xelatex.log").write_text("\n".join(logs), encoding="utf-8")
            if result.returncode:
                raise RuntimeError(f"XeLaTeX failed; see {args.work_dir / 'xelatex.log'}")
        log = (task / f"{source.stem}.log").read_text(encoding="utf-8")
        (args.work_dir / "outline.log").write_text(log, encoding="utf-8")
        if "Missing character:" in log or "Overfull \\hbox" in log:
            raise RuntimeError(f"Font or layout issue; see {args.work_dir / 'outline.log'}")
        target = source.with_suffix(".pdf")
        shutil.copyfile(task / target.name, target)
    print(f"Built {target.name} from {source.name}.")


if __name__ == "__main__":
    main()
