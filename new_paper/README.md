# Can Grouped Incomes Identify Lorenz Asymmetry?
## Sharp Bounds for Zanardi’s Decentering Indices

[Manuscript](zanardi.pdf) · [LaTeX](zanardi.tex) · [BibTeX](zanardi.bib) · [Reproducibility package](zanardi_paper.zip) · [Project context](CONTEXT.md) · [Review brief for Claude](CLAUDE_REVIEW.md)

Osvaldo L. Santos-Pereira, Physics Institute, Universidade Federal do Rio de Janeiro (UFRJ). This first draft awaits the author’s review. It was prepared after [v1.2.0](https://github.com/ozsp12/project_zanardi_index/releases/tag/v1.2.0). The paper asks whether a table of income classes can determine the direction of Lorenz asymmetry, even when Gini and Pietra are known. Sections 3–5 contain the finite-population results and the Italian example. Section 6 develops the distributional comparisons.

For a future independent review, supply the original ZIP and the two Markdown files linked above. The ZIP includes the manuscript, numerical inputs, verification scripts and its own build instructions. The two handoff documents are stored alongside it. Extract the archive into a separate working directory before regenerating tables. To compile the standalone sources here, run the following commands with TeX Live. Both illustrations are embedded in the source.

```sh
pdflatex zanardi.tex
bibtex zanardi
pdflatex zanardi.tex
pdflatex zanardi.tex
```
