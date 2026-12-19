# Population comparisons

The [analytical note](../distributions.pdf) studies how the location of the largest Lorenz gap varies at a given level of inequality. The uniform and Pareto examples have identical means, Gini coefficients and Pietra coefficients. Reflection across the line $p+q=1$ exchanges their tangent points and reverses the signs of both Zanardi indices. Page 4 gives the exact comparison and page 5 reports numerical examples.

[comparison.csv](comparison.csv) contains 12 mean-one cases. [absolute_errors.csv](absolute_errors.csv) retains the first three identifying fields and replaces each of the eleven measurements with its absolute difference from an independent numerical calculation. Match rows across files using the full combination of `match`, `family` and `parameter`. The same uniform and Pareto cases appear in both matched panels by design.

| Field | Interpretation |
| --- | --- |
| `match` | `G` fixes Gini at 1/3. `H` fixes Pietra at 1/4. `reference` includes the exponential and Pareto pair at Gini 1/2 and gamma checks at shapes 1 and 1/2. |
| `family`, `parameter` | Uniform upper bound with lower bound zero, exponential rate, lognormal standard deviation of log income, Pareto I exponent or gamma shape. Remaining parameters enforce mean one. |
| `mean`, `p`, `q` | Population mean, population share through the mean and corresponding share of income. |
| `G`, `H` | Gini coefficient and Pietra coefficient. The latter equals the gap $p-q$. |
| `Z1`, `Z2` | Signed relative indices from Zanardi’s equations (20) and (55). |
| `Z1_cond`, `Z2_cond` | Each relative index divided by $1-H$. |
| `S1`, `S2` | Signed absolute measures in income units, equal to twice the mean times `Z1` and the mean times `Z2`, respectively. |

## Reproduction

Run `python src/compare_distributions.py` from the repository root after installing [the dependencies](../../src/README.md#population-distributions). [distributions.py](../../src/distributions.py) evaluates the analytical expressions with 50 decimal digits of working precision in this run. [compare_distributions.py](../../src/compare_distributions.py) integrates the density and survival functions with SciPy and passes the resulting tangent coordinates to [zanardi.py](../../src/zanardi.py). The program checks all 132 differences against an absolute tolerance of `1e-10` before rewriting either file. Last digits can vary with the numerical libraries.
