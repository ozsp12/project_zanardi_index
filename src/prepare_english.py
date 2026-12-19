"""Export the article from main.tex. Keep mathematical expressions in TeX notation."""
from pathlib import Path
import re

PAPER = Path(__file__).resolve().parents[1] / "paper_translated"


def render(tex):
    abstract = tex.split(r"\begin{abstract}")[1].split(r"\end{abstract}")[0]
    title = re.search(r"\\title\{(.+)\}", tex)[1].replace(r"\\[0.5em]\large", "\n")
    author = re.search(r"\\author\{(.+)\}", tex)[1].replace(r"\\\small", "\n")
    text = tex[tex.index(r"\section{The asymmetry"):tex.index(r"\pdfbookmark")]
    text = text.replace("% Original pages 431--432", "")
    text = text.replace("% Original pages 440--441", "").replace(
        r"\section{Decentering}", "% Original pages 440--441\n" + r"\section{Decentering}")
    text = "% Original pages 431--432\n"+author+"\n\n"+title+"\n\nSummary\n"+abstract+text
    text = re.sub(r"% Original pages? (\d+)(?:--(\d+))?", lambda m: "=== "+m[1]+("-"+m[2] if m[2] else "")+" ===", text)
    text = text.replace("=== 436-438 ===", "=== 436-439 ===")
    text = re.sub(r"\\E\{(\d+)\}\{(.*)\}$", r"[\1] \2", text, flags=re.M)
    text = text.replace(r"[93] \begin{aligned", "[93]").replace(r"\end{aligned}}", "")
    text = re.sub(r"\\Fig\{(\d+)\}\{(.*)\}", r"Figure \1. \2", text)
    text = re.sub(r"\\(?:ref|R)\{(?:fig:|tab:)?(\d+)\}", r"(\1)", text)
    text = re.sub(r"\\para\{(\d+)\}", r"\1.", text)
    text = re.sub(r"\\(?:cite|label)\{[^}]*\}", "", text)
    text = re.sub(r"(?m)^\\(?:setlength|resizebox|parbox|multicolumn\{2\}).*$", "", text)
    text = re.sub(r"\\multicolumn\{4\}\{@\{\}l\}\{(.*)\}\\\\.*", r"\1", text)
    text = re.sub(r"\\begin\{tabular\}.*", "", text).replace(r"\end{tabular}}", "")
    text = re.sub(r"\\(?:begin|end)\{(?:center|enumerate|table|tabular|align\*)\}(?:\[!htbp\])?", "", text)
    text = re.sub(r"\\(?:small|itshape|noindent|clearpage|newpage|centering|FloatBarrier|toprule|midrule|bottomrule|footnotesize)\b", "", text)
    text = text.replace(r"\idx{1}", "₁S").replace(r"\idx{2}", "₂S")
    for _ in range(3):
        text = re.sub(r"\\(?:section|textit|textbf|emph|caption|text)\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\footnote\{(.*?)\}(?=[.,\s]|$)", r" [\1]", text)
    text = text.replace(r"\item ", "• ").replace("~", " ").replace(chr(96)*2, "“")
    text = re.sub(r"\\\\ *$", "", text, flags=re.M).replace(" & ", " | ")
    text = text.replace(" ,", ",").replace("Foscari''", "Foscari”")
    text = re.sub(r"(?m)^=== ", r"\n=== ", text)
    # Source-page comments in the edition occasionally follow a float or
    # a sentence that crosses the printed page boundary.
    for figure, before in [(1, "Figure 2."), (4, "=== 442-443 ==="), (9, "=== 462-463 ===")]:
        caption = next(line for line in text.splitlines() if line.startswith(f"Figure {figure}."))
        text = text.replace(caption, "")
        if before.startswith("==="):
            text = text.replace(before, before+"\n"+caption+"\n")
        else:
            text = text.replace(before, caption+"\n\n"+before)
    for marker, start in [("=== 459 ===", "the equation of the arc,"),
                          ("=== 460-461 ===", "and all the decentering indices summarised")]:
        text = text.replace(marker, "").replace(start, "\n"+marker+"\n"+start)
    return re.sub(r"\n{3,}", "\n\n", text).strip()+"\n"


if __name__ == "__main__":
    (PAPER/"english.txt").write_text(render((PAPER/"main.tex").read_text(encoding="utf8")), encoding="utf8")
