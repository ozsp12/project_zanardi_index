"""Export the English edition's ten editable TikZ plates as vector PDF and PNG."""

from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper_translated"
OUT = ROOT / "assets" / "figures"


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        run(["pdflatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode",
             f"-output-directory={tmp}", "plates.tex"], check=True, cwd=PAPER)
        run(["pdfseparate", str(work / "plates.pdf"), str(work / "fig%d.pdf")], check=True)
        if len(list(work.glob("fig*.pdf"))) != 10:
            raise ValueError("Expected ten figures in plates.pdf")
        for n in range(1, 11):
            stem = work / f"fig{n}"
            run(["pdftoppm", "-singlefile", "-png", "-gray", "-r", "600",
                 str(stem.with_suffix(".pdf")), str(stem)], check=True)
            for ext in [".pdf", ".png"]:
                source = stem.with_suffix(ext)
                copyfile(source, OUT / source.name)


if __name__ == "__main__":
    main()
