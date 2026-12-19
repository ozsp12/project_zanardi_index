# Zanardi’s indices of asymmetry for concentration curves

[Sharp bounds](bounds/zanardi_bounds.pdf) · [Literature review](review/zanardi_review.pdf) · [Population study](assets/distributions.pdf) · [Italian original](paper_original/Zanardi_1964.pdf) · [English translation](paper_translated/main.pdf) · [Translation review](assets/translation_review.pdf) · [LaTeX source](paper_translated/main.tex) · [BibTeX](paper_translated/references.bib)

In 1964, Giampaolo Zanardi proposed two families of indices to measure what he called *scentramento*, translated here as *decentering*. He showed how two distributions can have the same mean absolute deviation relative to the mean while attaining their greatest vertical distance from the line of equality at different population shares. The distinction matters when comparing populations with similar levels of inequality.

## The geometry of decentering

Let $q=L(p)$ denote the Lorenz curve of a continuous income distribution with positive mean. At the point $A=(p_a,q_a)$ where the tangent is parallel to the line of equality, $p_a$ is the proportion of recipients whose income does not exceed the mean and $q_a$ is their share of total income. The curve is centered in Zanardi’s sense when $A$ lies on the line $p+q=1$. Zanardi’s two relative indices, given in equations (20) and (55), are

$$
{}_{1}S' = p_a+q_a-1,
\qquad
{}_{2}S' = \frac{q_a}{p_a}-\frac{1-p_a}{1-q_a}.
$$

The first compares the population share below or at the mean with the income share above it. The second compares the slopes of the two chords meeting at $A$, taking the reciprocal of the slope of the upper chord. Both indices vanish under the centering condition. The conditional indices measure the observed displacement relative to its maximum at a fixed ratio of mean absolute deviation to twice the mean. In the national example in Table 2, recipients with income at or below the mean account for 69.14% of the population and receive 42.88% of total income. The first index is therefore $0.6914+0.4288-1=0.1202$. Both indices are positive for Piedmont and negative for Lucania.

## Population distributions

The [analytical note](assets/distributions.pdf) derives both families of indices for uniform, exponential, lognormal, Pareto type I and gamma distributions. Reflection across the line $p+q=1$ preserves the Gini and Pietra coefficients and reverses the signs of both relative indices. A uniform law on $[0,2]$ and a Pareto law with minimum $1/2$ and exponent $2$ illustrate the result. Both have mean one, Gini $1/3$ and Pietra $1/4$, yet the first Zanardi index changes from $-1/4$ to $1/4$ and the second from $-1/6$ to $1/6$. The [comparison tables and field definitions](assets/distributions/) and [numerical checks](assets/distributions/absolute_errors.csv) accompany the [implementation](src/README.md#population-distributions). The [historical release](https://github.com/ozsp12/project_zanardi_index/releases/tag/v1.0.0) remains available separately.

## What grouped incomes identify

Zanardi estimated the point of maximum separation from the equality line by interpolation. The [literature review](review/) asks how much of that estimate follows from the published classes alone. Its counterexample preserves all eleven national class frequencies and income totals, as well as the Gini and Pietra coefficients, while reversing the signs of both indices. The two hypothetical populations illustrate the information lost when a class straddles the mean. An interpolation rule selects one location for the split within that class.

The [mathematical note](bounds/) characterizes every attainable pair for finite populations with real incomes and exact class totals. At fixed Pietra, both indices increase with the number of people below the mean in the class containing it. The minimum feasible Gini varies linearly with this count, while the supremum is independent of it. In the Italian example, the two hypothetical auxiliary coefficients leave 95,719 distinct pairs, with both signs represented. The note gives constructive proofs of sharpness and specifies which endpoints are attainable. These results extend the computational reconstruction. The [version history](CHANGELOG.md) records the scope of the final release, v1.2.0.

## Numerical reproduction

The [Python implementation](src/README.md) reconstructs [Tables 1 and 2](assets/reproduction.pdf) from the published Italian income data. The eleven national classes give relative indices of 0.1228 and 0.0813 when the calculation retains full precision. Using the printed cumulative shares and rounding intermediate results reproduces Zanardi’s 0.1202 and 0.0799. The [comparison files](assets/README.md) trace the differences and identify the inputs available for Piedmont and Lucania. Run `python src/reproduce.py` from the repository root to regenerate the CSV tables with Python 3.10 or later.

## The edition

The [original paper](paper_original/) preserves the Italian scan. The [translated paper](paper_translated/) contains the English text, 96 numbered equations, two tables and [ten figures](paper_translated/figures/). Each figure pairs an editable TikZ source with a grayscale TIFF at 1,200 dpi. The PDF uses the vector drawings directly. [Individual vector PDFs and 600 dpi PNGs](assets/README.md#figures) are available for inspection. The editorial notes discuss the apparent interchange of Figures 9 and 10 on page 462 and other discrepancies in the printed text. The [Italian text](paper_original_text/italian.txt) and [English text](paper_translated/english.txt) support a [comparison of terminology and literal token overlap](assets/translation/README.md) by source page. The [bibliography](paper_translated/references.bib) includes the source article and the eleven works cited in its footnotes. The translated notes retain Zanardi’s page references. The bibliography on page 430 belongs to the preceding article by Gaetano Panizzon.

<details>
<summary>Compiling the translation and exporting the figures</summary>

Run these commands from the repository root with a standard TeX Live installation.

```sh
cd paper_translated
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

To regenerate the ten TIFF files, run `sh export_tiff.sh` from the same directory with a TIFF-enabled version of Poppler’s `pdftoppm`. To obtain one vector drawing per page, run `pdflatex plates.tex`.

</details>

## Citation and rights

Giampaolo Zanardi introduced the indices in 1964. Cite the article below for their definition and the [software record](CITATION.cff) for the computational reconstruction by Osvaldo L. Santos-Pereira, who also prepared the English edition and the TikZ drawings with AI assistance. The [MIT license](src/LICENSE) applies only to the Python files in `src/`. It grants no rights to the original article, its transcription, the translation, the figures, tables, reports or other editorial material. No permission to redistribute the historical material is asserted here.

## Original publication

Zanardi, G. (1964). [Della asimmetria condizionata delle curve di concentrazione. Lo scentramento](paper_original/Zanardi_1964.pdf). *Rivista Italiana di Economia, Demografia e Statistica*, **18**(3–4), 431–466. The page range follows a [later bibliographic citation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7614289/). The archived copy ends on page 465.

## About the Author

**Dr. Osvaldo L. Santos-Pereira**  
Repository maintainer for the English edition. Physics Institute, Universidade Federal do Rio de Janeiro (UFRJ), Rio de Janeiro, Brazil.

<a href="mailto:olsp@if.ufrj.br">✉</a> **E-mail** [olsp@if.ufrj.br](mailto:olsp@if.ufrj.br)  
<a href="https://ozsp12.github.io/">🌐</a> **Academic website** [https://ozsp12.github.io/](https://ozsp12.github.io/)  
<a href="http://lattes.cnpq.br/6730251976463283">🎓</a> **Lattes CV** [http://lattes.cnpq.br/6730251976463283](http://lattes.cnpq.br/6730251976463283)  
<a href="https://orcid.org/0000-0003-2231-517X"><img src="https://cdn.simpleicons.org/orcid/A6CE39" height="22" alt="ORCID" align="absmiddle"></a> **ORCID** [https://orcid.org/0000-0003-2231-517X](https://orcid.org/0000-0003-2231-517X)  
<a href="https://scholar.google.com/citations?user=HIZp0X8AAAAJ&amp;hl=en"><img src="https://cdn.simpleicons.org/googlescholar/4285F4" height="22" alt="Google Scholar" align="absmiddle"></a> **Google Scholar** [https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en](https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en)  
<a href="https://www.researchgate.net/profile/Osvaldo-Santos-Pereira"><img src="https://cdn.simpleicons.org/researchgate/00CCBB" height="22" alt="ResearchGate" align="absmiddle"></a> **ResearchGate** [https://www.researchgate.net/profile/Osvaldo-Santos-Pereira](https://www.researchgate.net/profile/Osvaldo-Santos-Pereira)  
<a href="https://github.com/ozsp12"><img src="https://cdn.simpleicons.org/github/888888" height="22" alt="GitHub" align="absmiddle"></a> **GitHub** [https://github.com/ozsp12](https://github.com/ozsp12)  
<a href="https://br.linkedin.com/in/ozsp12">in</a> **LinkedIn** [https://br.linkedin.com/in/ozsp12](https://br.linkedin.com/in/ozsp12)  
<a href="https://substack.com/@olsp1982"><img src="https://cdn.simpleicons.org/substack/FF6719" height="22" alt="Substack" align="absmiddle"></a> **Substack** [https://substack.com/@olsp1982](https://substack.com/@olsp1982)  
<a href="https://medium.com/@ozsp12"><img src="https://cdn.simpleicons.org/medium/888888" height="22" alt="Medium" align="absmiddle"></a> **Medium** [https://medium.com/@ozsp12](https://medium.com/@ozsp12)  
<a href="https://www.youtube.com/@ozlsp12"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Education)** [https://www.youtube.com/@ozlsp12](https://www.youtube.com/@ozlsp12)  
<a href="https://www.youtube.com/@olsp1982"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Research)** [https://www.youtube.com/@olsp1982](https://www.youtube.com/@olsp1982)  
<a href="https://x.com/ozsp12"><img src="https://cdn.simpleicons.org/x/888888" height="22" alt="X" align="absmiddle"></a> **X** [https://x.com/ozsp12](https://x.com/ozsp12)
