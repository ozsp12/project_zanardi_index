# Numerical results and editorial reports

The [population study](distributions.pdf) derives the indices for five continuous distributions. Its [data guide](distributions/) describes the matched comparisons and independent numerical checks. The [translation review](translation_review.pdf) examines the original prose and equations, while the [lexical comparison](translation/) quantifies textual overlap. The historical calculations below use the published income classes.

## Reproduction of Tables 1 and 2

[Comparison PDF](reproduction.pdf) · [Relative indices](indices.csv) · [Figures](figures/) · [Reproduction instructions](../src/README.md)

The reference is [Zanardi (1964)](../paper_original/Zanardi_1964.pdf), pp. 460–464. Income amounts and class boundaries are in thousands of lire. The transcription uses decimal points and retains trailing zeros and apparent inconsistencies.

| Numerical material | Printed values | Calculated values | Cell comparisons |
| --- | --- | --- | --- |
| National classes, p. 461 | [Table 1](table1_printed.csv) | [Table 1](table1.csv) | [49 checks](table1_comparison.csv) |
| Quadratic interpolation and tangent, pp. 460–461 | [Working](interpolation_printed.csv) | [All three methods](interpolation_comparison.csv) | [Differences](interpolation_comparison.csv) |
| National and regional measures, p. 464 | [Table 2](table2_printed.csv) | [Table 2](table2.csv) | [By method](table2_comparison.csv) |

Table 1 uses the eleven class counts and sums. All 22 cumulative totals and both grand totals agree. Seven of the 49 derived entries differ at the stated precision. For example, the third cumulative income share is 515,624,275 / 959,416,177 = 0.53743546…, printed as 0.5377. The calculated table includes the squares of all population shares. Only the three printed squares enter the comparison.

Table 2 uses the original groups for Italy. For Piedmont and Lucania it uses the published mean and coefficients, since regional class frequencies and sums are absent. The regional estimates are therefore conditional on those inputs. The three reference means in block 2 of the national column read 843.088 in print. The national totals give 843.418 to three decimal places.

## Comparison methods

| CSV method | Starting quantities and operation |
| --- | --- |
| `groups` | Use all eleven counts and sums. Fit a quadratic to the first three cumulative endpoints without intermediate rounding. |
| `printed_shares` | Fit the same quadratic to the three printed share pairs without intermediate rounding. Used in the interpolation file. |
| `staged` | Start with the same printed share pairs and the national mean obtained from class totals. Apply the intermediate precision conventions below. |
| `coefficients` | Start with the published mean and three coefficients. Solve for the tangent and evaluate all measures. |
| `coordinates` | Start with the published mean and tangent coordinates. Bypass the fit. |
| `local` | Evaluate each formula separately using the printed operands, including the printed numerator and denominator for each relative measure. |

The staged calculation truncates the three pairwise products of population shares and the two nonconstant terms in the expression for the tangent ordinate to four decimal places. It rounds the squares, the three terms of the first numerator, the determinants, their ratios, the tangent abscissa and its square to four places. For the second table, it rounds the mean, partial means, absolute deviation, absolute indices and conditional maxima to three places, and the two partial-mean ratios and the reciprocal of the upper ratio to four. Ties are rounded away from zero.

This is one possible reconstruction of the arithmetic. Zanardi did not specify a complete rounding protocol. It reproduces 25 of 25 calculated interpolation entries, excluding the three repeated input shares. It also reproduces 23 of 27 national entries in Table 2, including all four relative indices. The differences are the three reference means and the first absolute index, 202.758 against 202.757 in print.

Each comparison reports the published value, the computation and its signed difference from print to twelve decimal places, and the result at the printed precision. The status is `match`, `different` or `input`. Inputs have empty comparison fields. The tests use exact fractions before formatting. A difference can propagate to multiple entries through the same tangent point.

## Regional discrepancies

For Piedmont, equation (78) gives 2 × 780.832 − 389.947 = 1,171.717. The published denominator of 1,433.130 explains the printed ratio of 0.0897. Substituting the maximum from equation (78) gives 0.1097.

For Lucania, equation (96) applied to the printed tangent gives 1,126.150 for the upper mean, compared with 1,122.856 in print. Even using the printed absolute index and maximum, −13.825 / 365.946 gives −0.0378, compared with −0.0387. The coordinate calculation gives −0.0355 because it also recalculates the numerator.

## Figures

The [figure catalogue](figures/) identifies the subject of each drawing and links all four formats. The PDFs retain the paths and mathematical labels of the TikZ drawings. The PNGs are raster exports at 600 dpi. The [sources and 1,200 dpi TIFFs](../paper_translated/figures/) remain with the English edition.

| Figure | Vector PDF | PNG | TikZ |
| --- | --- | --- | --- |
| 1 | [fig1.pdf](figures/fig1.pdf) | [fig1.png](figures/fig1.png) | [fig1.tex](../paper_translated/figures/fig1.tex) |
| 2 | [fig2.pdf](figures/fig2.pdf) | [fig2.png](figures/fig2.png) | [fig2.tex](../paper_translated/figures/fig2.tex) |
| 3 | [fig3.pdf](figures/fig3.pdf) | [fig3.png](figures/fig3.png) | [fig3.tex](../paper_translated/figures/fig3.tex) |
| 4 | [fig4.pdf](figures/fig4.pdf) | [fig4.png](figures/fig4.png) | [fig4.tex](../paper_translated/figures/fig4.tex) |
| 5 | [fig5.pdf](figures/fig5.pdf) | [fig5.png](figures/fig5.png) | [fig5.tex](../paper_translated/figures/fig5.tex) |
| 6 | [fig6.pdf](figures/fig6.pdf) | [fig6.png](figures/fig6.png) | [fig6.tex](../paper_translated/figures/fig6.tex) |
| 7 | [fig7.pdf](figures/fig7.pdf) | [fig7.png](figures/fig7.png) | [fig7.tex](../paper_translated/figures/fig7.tex) |
| 8 | [fig8.pdf](figures/fig8.pdf) | [fig8.png](figures/fig8.png) | [fig8.tex](../paper_translated/figures/fig8.tex) |
| 9 | [fig9.pdf](figures/fig9.pdf) | [fig9.png](figures/fig9.png) | [fig9.tex](../paper_translated/figures/fig9.tex) |
| 10 | [fig10.pdf](figures/fig10.pdf) | [fig10.png](figures/fig10.png) | [fig10.tex](../paper_translated/figures/fig10.tex) |

## Population comparisons

The [analytical note](distributions.pdf) uses continuous models with mean one. In [comparison.csv](distributions/comparison.csv), G and H in the match column denote common Gini (1/3) and common Pietra (1/4). Reference rows include the exponential and Pareto pair with Gini 1/2 and two additional gamma checks. The parameter is the upper bound for a uniform distribution starting at zero, the exponential rate, the lognormal log standard deviation, the Pareto exponent or the gamma shape. The [errors](distributions/absolute_errors.csv) give absolute discrepancies in the same column order. See the [reproduction instructions](../src/README.md#population-distributions).
