# Sharp bounds for Zanardi’s decentering indices

The [mathematical note](zanardi_bounds.pdf) determines which pairs of signed indices are compatible with a finite table of income classes. Only the class containing the mean can conceal the split of the population about that mean. Theorem 1 reduces the problem to the number of people below the mean in this class and their aggregate shortfall. Theorem 2 gives sharp bounds at fixed Pietra. Lemma 1 and Theorem 3 characterize the range of the Gini coefficient for each split. They provide a constructive test of joint feasibility, including whether a boundary value can be attained.

## Interpreting the Italian example

Section 6 applies the results to [Zanardi’s national table](../assets/table1_printed.csv). It treats published totals as exact, permits real incomes, excludes finite class endpoints and assumes no observations equal the mean. The additional Pietra and Gini values in equation (25) come from the [counterexample](../review/). They are hypothetical. Under these constraints the admissible count runs from 4,282 through 100,000, giving 95,719 distinct pairs. The sign changes between counts 20,731 and 20,732. No feasible count yields zero. Section 7 treats ties and explains the limitations of applying these bounds to rounded totals or a monetary grid.

## Reproduction

Run the following commands in this directory with Python 3.10 or later, pdfLaTeX and BibTeX. The [verification script](zanardi_bounds.py) uses standard-library rational arithmetic and integer comparisons for the worked example, checks small grids and reconstructs both conditional extremes. The [LaTeX source](zanardi_bounds.tex) and [BibTeX database](zanardi_bounds.bib) reproduce the note.

```sh
python zanardi_bounds.py
pdflatex zanardi_bounds.tex
bibtex zanardi_bounds
pdflatex zanardi_bounds.tex
pdflatex zanardi_bounds.tex
```
