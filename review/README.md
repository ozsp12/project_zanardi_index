# Lorenz asymmetry and grouped incomes

The [literature review](zanardi_review.pdf) relates Zanardi’s decentering indices to later measures of Lorenz asymmetry and examines the distributional results of the [population study](../assets/distributions.pdf). Its bibliography distinguishes explicit precedents from results obtained by changing variables or combining earlier identities. The search covers publicly available material. The full texts of Zanardi (1965) and Tarsitano (1988) remain to be examined before any claim of priority.

## A counterexample for the national table

The [Python construction](zanardi_witness.py) preserves every count and total in [Table 1](../assets/table1_printed.csv). It changes the number of recipients below the mean in the third class from 10,000 to 100,000 and compensates for the resulting change in pairwise dispersion. Both hypothetical populations have the same Pietra and Gini coefficients. Both signed indices change from negative to positive. The script checks class membership, totals and exact equality using rational arithmetic, computing Gini independently from pairwise differences and the area under the Lorenz polygon. The [companion note](../bounds/) characterizes all compatible pairs under these constraints.

## Reproduction

Run the following commands in this directory with Python 3.10 or later, pdfLaTeX and BibTeX. The script uses the standard library. The [manuscript](zanardi_review.tex) and [bibliography](zanardi_review.bib) compile independently of the numerical check.

```sh
python zanardi_witness.py
pdflatex zanardi_review.tex
bibtex zanardi_review
pdflatex zanardi_review.tex
pdflatex zanardi_review.tex
```
