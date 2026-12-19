"""Compare two UTF-8 texts. Only the bilingual metric uses the glossary."""
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
IT = ROOT / "paper_original_text/italian.txt"
EN = ROOT / "paper_translated/english.txt"
TERMS = Path(__file__).with_name("terms.csv")
OUT = ROOT / "assets/translation"


def blocks(path):
    text = path.read_bytes().decode("utf8")
    parts = re.split(r"(?m)^=== (\d+)(?:-(\d+))? ===\r?\n", text)
    if parts[0].strip():
        raise ValueError("Missing initial page marker")
    result = []
    for i in range(1, len(parts), 3):
        start, end, contents = parts[i:i+3]
        result.append((int(start), int(end or start), contents))
    pages = [p for a, b, _ in result for p in range(a, b+1)]
    if pages != list(range(431, 466)):
        raise ValueError(f"Missing, duplicate or unordered pages in {path.name}")
    return result


def tokens(text):
    # Exact UTF-8 byte strings. Ignore TeX command names and punctuation.
    return [t.encode("utf8") for t in re.findall(r"[^\W\d_]+|\d+", re.sub(r"\\[A-Za-z]+", " ", text))]


def lcs(left, right):
    """Length of the longest ordered subsequence of byte-identical tokens."""
    prev = [0]*(len(right)+1)
    for a in left:
        row = [0]
        for j, b in enumerate(right):
            row.append(prev[j]+1 if a == b else max(prev[j+1], row[-1]))
        prev = row
    return prev[-1]


def percent(a, b):
    return f"{100*a/b:.2f}" if b else ""


def save(name, rows):
    with (OUT/name).open("w", newline="", encoding="utf8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def compare(it, en, terms):
    pages = {a: text for a, b, text in blocks(it) if a == b}
    scores, pairs = [], []
    for a, b, target in blocks(en):
        key = f"{a}-{b}" if a != b else str(a)
        source = "\n".join(pages[p] for p in range(a, b+1))
        left, right = tokens(source), tokens(target)
        counts = [Counter(t.decode().casefold() for t in seq) for seq in (left, right)]
        result = dict(pages=key, it_tokens=len(left), en_tokens=len(right),
                      exact_ordered=lcs(left, right), it_terms=0, en_terms=0, paired=0)
        for entry in terms:
            x, y = [sum(counts[j][word] for word in entry[language].split("|"))
                    for j, language in enumerate(("italian", "english"))]
            if x+y:
                pairs.append(dict(pages=key, **entry, it_count=x, en_count=y,
                                  paired=min(x, y), it_unpaired=max(x-y, 0), en_unpaired=max(y-x, 0)))
                result["it_terms"] += x
                result["en_terms"] += y
                result["paired"] += min(x, y)
        scores.append(result)
    scores.append({k: "TOTAL" if k == "pages" else sum(row[k] for row in scores)
                   for k in scores[0]})
    for row in scores:
        row["exact_dice_pct"] = percent(2*row["exact_ordered"], row["it_tokens"]+row["en_tokens"])
        row["it_coverage_pct"] = percent(row["paired"], row["it_terms"])
        row["term_dice_pct"] = percent(2*row["paired"], row["it_terms"]+row["en_terms"])
    return scores, pairs


def main():
    with TERMS.open(encoding="utf8") as f:
        terms = list(csv.DictReader(f))
    for lang in ("italian", "english"):
        forms = [s for t in terms for s in t[lang].split("|")]
        if len(set(forms)) != len(forms):
            raise ValueError("Repeated glossary form in " + lang)
    scores, pairs = compare(IT, EN, terms)
    OUT.mkdir(parents=True, exist_ok=True)
    save("scores.csv", scores)
    save("term_pairs.csv", pairs)
    save("inputs.csv", [dict(file=str(p.relative_to(ROOT)), sha256=sha256(p.read_bytes()).hexdigest())
                        for p in (IT, EN, TERMS)])
    print(scores[-1])


if __name__ == "__main__":
    main()
