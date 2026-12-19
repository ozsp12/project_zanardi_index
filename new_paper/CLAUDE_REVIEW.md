# Independent review request for Claude

Please act as a mathematical referee for *Can Grouped Incomes Identify Lorenz Asymmetry? Sharp Bounds for Zanardi’s Decentering Indices*. Read the PDF and LaTeX source in the accompanying ZIP before comparing your findings with CONTEXT.md. Review the existing draft without editing the original files. Return a report in English and provide any independent verification code separately. Do not publish, submit or change the repository.

## Mathematical review

1. Reconstruct the estimand from the Lorenz polygon and check the correspondence with equations (20), (55) and (76)–(87) of [Zanardi (1964)](https://github.com/ozsp12/project_zanardi_index/blob/v1.2.0/paper_original/Zanardi_1964.pdf). Examine the distinction between a smooth tangent, a corner and a segment at the mean. Verify the inverse map and its failure at centering.
2. Derive the feasible count and deficit set independently. Test zero-size blocks, open and closed endpoints, ties, degenerate classes, unbounded upper classes and the stationary point of the second index. Check whether every extremum claimed as attained has a valid construction.
3. Audit the block dispersion lemma, the cancellation of count dependence in the upper Gini limit and the upper-equality test. Treat all three signs of the central class excess and the Gini-only case. Attempt to break the proof using small populations. Distinguish failures due to a monetary grid from failures under the stated real-income model.
4. Recompute the national example from the supplied class counts and totals. Check the sign threshold, the number of distinct pairs, the exclusion of zero and the two constructions with equal Gini and Pietra. Use exact rational inputs where possible. Verify the Gini normalization directly from unordered pairs.
5. Check the five population families, the reflection argument and the gamma proof, including the two inverse branches, the hyperbolic inequality, the strict monotonicity and both limiting values. Assess whether the population section supports the central identification question or would work better as an appendix.

## Reproduction and sources

Extract the ZIP into a clean directory and follow its README. Compile with pdfLaTeX and BibTeX, execute both exact-arithmetic scripts, regenerate the CSV tables and run the test suite. Record versions, commands, results and any unavailable steps. Keep the original CSVs for comparison. Distinguish reproducing the supplied computations from an independent check.

Compare the claims with the literature on Lorenz asymmetry and grouped Gini bounds. Check the bibliographic leads in CONTEXT.md. Give page, equation, DOI or stable URL for every material precedent. Separate verified overlap, possible overlap and inaccessible texts. Avoid inferring priority from an unsuccessful search.

## Requested report

Lead with your recommendation and the strongest supporting reason. Rank findings as blocking, major or minor. For each, identify the section and exact equation or table, explain the issue, supply a proof or counterexample when applicable and propose the smallest correction. Close with a claim-by-claim assessment, reproducibility results and a short list of decisions for the author. State explicitly which checks you could not complete.
