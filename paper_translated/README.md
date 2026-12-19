# English edition of Zanardi (1964)

[main.pdf](main.pdf) presents the two chapters, 96 numbered equations, ten figures and two tables of the [Italian article](../paper_original/Zanardi_1964.pdf). [main.tex](main.tex) contains the translation and editable tables, [references.bib](references.bib) records the article and the eleven cited works, and [zanardi.sty](zanardi.sty) defines the shared drawing conventions. The editorial notes on page 25 explain the equation readings, numerical discrepancies and the apparent interchange of Figures 9 and 10. The [translation review](../assets/translation_review.pdf) records the findings that informed the final revisions.

## Compiling the edition

Run the following commands from the repository root with a TeX Live installation that includes TikZ and Latin Modern.

```sh
cd paper_translated
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

The article reads the [TikZ sources](figures/) directly. [plates.tex](plates.tex) compiles the diagrams on separate pages and [export_tiff.sh](export_tiff.sh) generates their TIFF copies. From the repository root, `python src/prepare_english.py` extracts [english.txt](english.txt) for the [text comparison](../assets/translation/). It omits the editorial notes and appended bibliography.

## Related calculations

The [historical reproduction](../assets/reproduction.pdf) follows the national and regional examples in Chapter II. The [analytical note](../assets/distributions.pdf) starts from equations (20) and (55) and applies the normalizations in (76)–(87) to five continuous families. Its [LaTeX source](../src/distributions.tex) and [bibliography](../src/distributions.bib) are independent of this edition.
