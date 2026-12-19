"""Optional regeneration of the Italian OCR, with the Tesseract ita model."""
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]
SCAN = ROOT / "paper_original/Zanardi_1964.pdf"
OUTPUT = ROOT / "paper_original_text/italian_ocr.txt"


def page_text(n):
    x = 454 * (n % 2)
    # One PDF spread holds two printed pages. Exclude running heads and gutter.
    with fitz.open(SCAN) as doc:
        page = doc[(n-430)//2]
        clip = fitz.Rect(x+16, 35, x+442, 627)
        matrix = fitz.Matrix(300/72, 300/72).prerotate(90 if n in (461, 464) else 0)
        image = page.get_pixmap(matrix=matrix, clip=clip, colorspace=fitz.csGRAY)
    result = subprocess.run(["tesseract", "stdin", "stdout", "-l", "ita", "--dpi", "300"],
                            input=image.tobytes("png"), stdout=subprocess.PIPE,
                            env=dict(os.environ, OMP_THREAD_LIMIT="1"), check=True)
    return f"=== {n} ===\n" + result.stdout.decode("utf8").strip() + "\n"


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        OUTPUT.write_text("\n".join(pool.map(page_text, range(431, 466))), encoding="utf8")
