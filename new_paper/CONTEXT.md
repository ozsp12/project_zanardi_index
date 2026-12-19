# Project context and restart point

**19 December 2026 · First draft awaiting author review.** Work is paused. The author has yet to read the consolidated article. The decision on a separate repository, submission venue and further development remains open. No Zenodo deposit is planned at this stage. The research release [v1.2.0](https://github.com/ozsp12/project_zanardi_index/tree/v1.2.0) at commit [3122d65](https://github.com/ozsp12/project_zanardi_index/commit/3122d653b8868c83693c7aed3085acd46a14a9e5ddb650693ba6831ec34a4f17) remains the reference version. This directory holds subsequent work on the manuscript.

## How the question arose

The project began with Giampaolo Zanardi’s [1964 article](../paper_original/Zanardi_1964.pdf). The [English edition](../paper_translated/main.pdf) preserves 96 numbered equations and reconstructs ten figures in TikZ. The [translation audit](../assets/translation_review.pdf) and [numerical reproduction](../assets/reproduction.pdf) document the editorial decisions and the discrepancies between the printed and recomputed values. Zanardi’s national interpolation yields a first signed index of 0.1202 at printed precision. Recomputing with unrounded cumulative shares gives 0.1228. Agreement in sign between those calculations led to a question about what the observed counts and amounts alone imply.

The [population study](../assets/distributions.pdf) compares uniform, exponential, lognormal, Pareto I and gamma laws. A uniform and a Pareto distribution with equal means, Gini and Pietra have opposite signs of decentering. The [literature review](../review/zanardi_review.pdf) relates the first signed index to the Lorenz asymmetry coefficient and constructs a stronger example preserving all eleven Italian classes. The [bounds note](../bounds/zanardi_bounds.pdf) develops the general identification argument. The [article](zanardi.pdf) consolidates these results and gives a direct real-variable proof of the gamma bound.

## What the example establishes

The [historical inputs](../assets/table1_printed.csv) comprise 1,137,533 declarations and a total of 959,416,177 thousand lire. The mean lies inside the third class. Fixing Pietra fixes the aggregate deficit below the mean in that class. At fixed deficit the minimum Gini is affine in the unknown count below the mean, while the supremum is independent of that count. Endpoint attainability requires a separate check. The paper assumes integer frequencies and real incomes. The numerical example treats printed totals as exact, excludes finite endpoints and allows no ties at the mean.

The chosen auxiliary coefficients are hypothetical. Use the exact definitions in Section 5, since rounding the conditioning values can change the admissible integer counts. The range from 4,282 through 100,000 yields 95,719 pairs. The sign changes between 20,731 and 20,732, so zero is absent. The two illustrative populations at 10,000 and 100,000 establish sign reversal. The lower extremal construction at 4,282 is a different population. None recovers the historical microdata.

## Where to resume

Start with Sections 3–5 and the [review brief](CLAUDE_REVIEW.md). The first build produced 15 pages, 59 numbered equations, five tables, two figures and 13 references. All 15 unit tests passed. The independent distribution calculations compared 12 cases across 11 quantities with a maximum absolute discrepancy of approximately 6.52e-15. The verification programs check specific examples and small grids. The proofs still require independent review.

Bibliographic priority remains unresolved. In particular, seek the full texts of G. Zanardi (1965), *L’asimmetria statistica delle curve di concentrazione*, and A. Tarsitano (1988), *Measuring asymmetry of the Lorenz curve*. Check the relationship to grouped Gini bounds and later terminology before making any originality claim. Monetary grids, rounded aggregates and a Brazilian income-tax application remain possible extensions. The author can decide on these after reviewing the draft. The MIT license in [src](../src/LICENSE) applies only to Python files there. Revisit redistribution rights before any independent archival deposit.
