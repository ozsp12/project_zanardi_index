# Italian–English text comparison

[Italian text](../../paper_original_text/italian.txt) · [Raw OCR](../../paper_original_text/italian_ocr.txt) · [English text](../../paper_translated/english.txt) · [Scores](scores.csv) · [Term pairs](term_pairs.csv)

The [translation review](../translation_review.pdf) compares 151 prose units and all 96 numbered equations against the Italian facsimile. The report distinguishes semantic judgments from the lexical measures below. Its [LaTeX source](../../src/translation_review.tex) contains the individual findings. Compile twice with pdfLaTeX.

The comparison uses 21 blocks covering printed pages 431–465. The blocks follow the Italian pagination, with adjustments for figure captions and sentences crossing page boundaries. They approximate the original layout. The English file omits the translator's notes and the added bibliography. It retains mathematical expressions in TeX notation.

| Measure | Result | Interpretation |
| --- | ---: | --- |
| Italian term coverage | 94.50% | 1,133 of 1,199 glossary occurrences have a possible English equivalent in the same block. |
| Symmetric term overlap | 91.96% | Twice the paired count divided by the sum of 1,199 Italian and 1,265 English occurrences. |
| Literal token overlap | 18.03% | The ordered matches total 1,491 across 7,857 Italian and 8,683 English tokens. |

These scores describe lexical overlap. They cannot establish semantic accuracy, correct negation or mathematical equivalence. The [68 glossary groups](../../src/terms.csv) were chosen for this paper and cover only a subset of the text. An English term anywhere within a block can count toward an Italian occurrence even if it appears in a different sentence. Each pair of counts contributes its smaller count. This prevents counting the same occurrence twice. The table of pairs includes unmatched counts in both directions. Capitals are ignored only for this glossary calculation.

For the literal measure, the script removes page markers and TeX command names and extracts letter runs and decimal digit runs separately. It compares token bytes in UTF-8 without changing case or accents. The numerator is twice the sum of the longest common subsequence lengths within blocks. The denominator is the total token count in both texts. Punctuation and whitespace are excluded. Shared numbers and bibliographic material can increase this score.

## Reproduction

Run `python src/compare_texts.py` at the repository root with Python 3.10 or later. This reads the two TXT files and the glossary directly. It writes the score and pair tables plus [SHA-256 checksums](inputs.csv). The percentages above describe the archived texts. Review the CSV files after any text edits.

To rebuild the reading copies, run `python src/prepare_italian.py` and `python src/prepare_english.py` before comparing. These commands replace the respective working files. The Italian preparation script uses the archived OCR, with selected manual corrections, including the first page, captions and line breaks. Mathematical notation and tables in the OCR are especially unreliable. Consult the [scan](../../paper_original/Zanardi_1964.pdf) and [numerical comparison](../reproduction.pdf) for those passages.

The optional `python src/ocr_italian.py` regenerates the raw extraction with PyMuPDF and Tesseract. The archived run used PyMuPDF 1.26.6, Tesseract 5.5.0 and [ita.traineddata](https://github.com/tesseract-ocr/tessdata_fast/blob/main/ita.traineddata) from tessdata_fast (Git blob edbffbe0e51892b240630b5eeabededa7e7c9c4f). Different OCR versions can change page breaks and require reviewing the cleanup rules.
