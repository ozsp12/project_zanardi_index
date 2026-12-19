"""Build the three-page comparison using the audit CSV files and pdfLaTeX."""
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory

from reproduce import ASSETS, FUNDAMENTALS, REGIONS, decimal, number, read

LABELS = r"""c_0 c_1 c_2 p_a q_a A A_s A_d S_A {}_1S {}_2S
A_{(A)} A_{(A_s)} A_{(A_d)} \max\,S_A \max\,{}_1S {}_1S_{S_A} \max\,{}_2S {}_2S_{S_A}
A' A_s' A_d' S_A' {}_1S' {}_1S'_{S_A} {}_2S' {}_2S'_{S_A}""".split()


def display(row):
    if row["status"] == "input":
        return row["printed"] + r"^{\dagger}"
    value = row["at_precision"]
    return r"\diff{" + value + "}" if row["status"] == "different" else value


def line(label, cells):
    return label + " & " + " & ".join("$" + x + "$" if x else "" for x in cells) + r" \\"


def class_rows():
    checks = {(r["group"], r["quantity"]): r for r in read("table1_comparison")}
    for i, r in enumerate(read("table1")):
        label = r["class_thousand_lire"]
        ints = [f"{int(r[k]):,}".replace(",", r"\,") for k in ("f", "S", "cum_f", "cum_S") if r[k]]
        if label == "Total":
            yield r"\midrule " + line(label, ints + [""]*5)
            continue
        cols = [display(checks[label, k]) for k in ("p", "q")]
        cols.append(display(checks[label, "p_squared"]) if i < 3 else r"\text{--}")
        yield line(label.replace("-", "--").replace(" and over", "+"), ints + cols)


def interpolation_rows():
    rows = {(r["quantity"], r["method"]): r for r in read("interpolation_comparison")}
    for key in ("D", "D0", "D1", "D2", "c0", "c1", "c2", "p_a", "q_a"):
        if key in ("c0", "p_a"):
            yield r"\addlinespace[3pt]"
        label = key[0] + "_" + key[1] if len(key) == 2 else key
        vals = [rows[key, "groups"]["printed"]]
        vals += [decimal(number(rows[key, mode]["computed"]), 8)
                 for mode in ("groups", "printed_shares")]
        yield line("$"+label+"$", vals+[display(rows[key, "staged"])])


def main():
    data = {(r["region"], r["quantity"], r["method"]): r for r in read("table2_comparison")}
    printed = read("table2_printed")
    names = dict(zip((r["quantity"] for r in printed), LABELS, strict=True))
    values, indices = [], []
    for j, r in enumerate(printed):
        k = r["quantity"]
        if j in (5, 9, 11, 19, 23):
            values.append(r"\midrule")
        cells = []
        for region in REGIONS:
            mode = "groups" if region == "National" else "coefficients"
            cells.extend([r[region], display(data[region, k, mode])])
        values.append(line("$"+names[k]+"$", cells))
    for region in REGIONS:
        if region != REGIONS[0]:
            indices.append(r"\midrule")
        for i, k in enumerate(FUNDAMENTALS):
            modes = ["groups", "staged"] if region == "National" else [None, None]
            modes += ["coefficients", "coordinates", "local"]
            cells = [data[region, k, "local"]["printed"]]
            cells += [display(data[region, k, mode]) if mode else r"\text{--}" for mode in modes]
            indices.append(line((region if i == 0 else "")+" & $"+names[k]+"$", cells))

    template = Path(__file__).with_suffix(".tex").read_text(encoding="utf-8")
    for key, rows in dict(CLASSES=class_rows(), STEPS=interpolation_rows(),
                          VALUES=values, INDICES=indices).items():
        template = template.replace("%"+key+"%", "\n".join(rows))
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        (work / "report.tex").write_text(template, encoding="utf-8")
        run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
             "report.tex"], check=True, cwd=work)
        copyfile(work / "report.pdf", ASSETS / "reproduction.pdf")


if __name__ == "__main__":
    main()
