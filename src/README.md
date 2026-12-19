# Computing Zanardi’s indices

Run the numerical reconstruction from the repository root with Python 3.10 or later. The calculations and tests use only the standard library.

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

The first command typesets the historical comparison using [report.tex](report.tex). The annotations in this template discuss the 1952 example. The second compiles [plates.tex](../translated_paper/plates.tex), separates the vector pages with `pdfseparate` and renders the PNGs with `pdftoppm` at 600 dpi. Both commands use temporary build directories.
