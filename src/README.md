# Computing Zanardi’s indices

Run the numerical reconstruction from the repository root with Python 3.10 or later. The historical reconstruction and its original tests use only the standard library. The separate population extension has additional dependencies.

```sh
python src/reproduce.py
python src/test_zanardi.py
```

The first command reads the three files ending in `_printed.csv` and writes six derived CSV files in [assets](../assets/README.md). The second checks the definitions, interpolation, signed values, scale invariance, invalid inputs and the published example. A successful test run means the implementation reproduces the documented calculations, including differences from print.

## Using the functions

With `src` on the Python import path, supply the arithmetic mean and the point of unit slope, or fit a local parabola to three successive class endpoints.

```python
from zanardi import indices, from_groups

national = indices("843.418", "0.6914", "0.4288")
print(float(national["S1_rel"]), float(national["S2_rel"]))

# Example with Lorenz curve q = p². Each pair gives a count and a class sum.
example = from_groups([(1, 1), (1, 3), (1, 5), (1, 7)], start=0)
assert example["S1_rel"] == -1 / 4
```

[zanardi.py](zanardi.py) implements equations (76)–(96) using rational arithmetic. Use decimal strings to retain the intended precision. The two signed absolute measures are `S1` and `S2`. Suffixes `_max`, `_cond_max`, `_rel` and `_cond_rel` denote the theoretical maximum, conditional maximum, relative measure and conditional relative measure. Income quantities have the same unit as the mean. All relative measures are dimensionless.

For grouped data, use positive integer frequencies and nonnegative class income sums, sorted by class mean. The zero-based `start` selects three cumulative endpoints, excluding the origin. Choose a window spanning the unit-slope point as in Section II.11. A strictly convex local fit and an admissible interior tangent are required. Perfect equality gives no unique tangent point. The program declines to select one in that case.

[reproduce.py](reproduce.py) evaluates equation (93) independently by Cramer's rule and checks it against divided differences. It also implements the rounding experiment separately from the exact functions. The section on [comparison methods](../assets/README.md#comparison-methods) describes each input set.

## PDF and figures

After computing the CSV files, run these optional commands with pdfLaTeX, Latin Modern, TikZ, the standalone class and Poppler utilities available.

```sh
python src/report.py
python src/export_figures.py
```

The first command typesets the historical comparison using [report.tex](report.tex). The annotations in this template discuss the 1952 example. The second compiles [plates.tex](../paper_translated/plates.tex), separates the vector pages with `pdfseparate` and renders the PNGs with `pdftoppm` at 600 dpi. Both commands use temporary build directories.

## Population distributions

[distributions.py](distributions.py) evaluates the closed forms in the [analytical note](../assets/distributions.pdf). Use Python 3.10 or later and install mpmath for the formulas and SciPy for the independent numerical checks. From the repository root run

```sh
python -m pip install mpmath scipy
python src/compare_distributions.py
python -m unittest discover -s src
```

The functions are `uniform(a,b)`, `exponential(rate)`, `lognormal(sigma,location)`, `pareto(alpha,minimum)` and `gamma(k,scale)`. The lognormal location and standard deviation refer to log income. Pareto type I requires a finite mean. The returned keys include mean, tangent coordinates p and q, Gini G, Pietra H, relative Z1 and Z2, conditional Z1_cond and Z2_cond and signed absolute S1 and S2. Use `mp.workdps(50)` for the precision of the comparison script. Increase precision near degenerate limits. The closed forms assume a unique interior unit-slope point.

[compare_distributions.py](compare_distributions.py) writes the [estimates](../assets/distributions/comparison.csv) and [absolute errors](../assets/distributions/absolute_errors.csv). The [field guide](../assets/distributions/) identifies the parameters used in each panel. [test_distributions.py](test_distributions.py) adds six tests for reflection, the exponential special case, signs, matched targets, scale and domain restrictions to the nine [historical tests](test_zanardi.py). The following example can be run from the repository root.

```python
from mpmath import mp
from src.distributions import uniform, pareto

with mp.workdps(50):
    u, p = uniform(0, 2), pareto(2, '0.5')
    for key in ('G', 'H'):
        assert mp.almosteq(u[key], p[key])
    for key in ('Z1', 'Z2'):
        assert mp.almosteq(u[key], -p[key])
```

The [LaTeX manuscript](distributions.tex) uses its own [BibTeX database](distributions.bib). To compile the note, run `pdflatex distributions.tex`, `bibtex distributions` and two further pdfLaTeX passes inside this directory. Copy the PDF to `assets/`. The TikZ figure is embedded in the source. Numerical values in the typeset table are rounded to five decimal places from the CSV.

## Text and editorial review

[ocr_italian.py](ocr_italian.py) extracts the scan. [prepare_italian.py](prepare_italian.py) and [prepare_english.py](prepare_english.py) build the reading copies. [compare_texts.py](compare_texts.py) uses [terms.csv](terms.csv) to calculate the [lexical measures](../assets/translation/). The [translation review](translation_review.tex) records the editorial assessment of individual passages and equations. The [MIT license](LICENSE) covers the Python files.
