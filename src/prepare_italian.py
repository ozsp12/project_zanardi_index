"""Prepare a readable working copy from the archived OCR of this specific scan."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "paper_original_text"
CAPTIONS = {
    439: "Fig. 1 - Nuovo orientamento della curva di concentrazione\n\nFig. 2 - Forme della curva di concentrazione",
    449: "Fig. 5 - L'indice di scentramento destro d\n\nFig. 6 - L'indice di scentramento sinistro s",
    450: "Fig. 7 - L'indice di scentramento ₂S′\n\nFig. 8 - L'indice di scentramento ₂S′",
    462: "Fig. 9 - L'indice di scentramento ₂S′ SA\n\nFig. 10 - Lo scentramento della curva di concentrazione relativa alla distribuzione dei redditi di cui alla tab. 1",
}


def clean(n, text):
    if n in CAPTIONS:
        return CAPTIONS[n]
    if n == 431:
        text = """GIAMPAOLO ZANARDI
Istituto Universitario di Economia e Commercio “Ca’ Foscari”, Venezia

DELLA ASIMMETRIA CONDIZIONATA DELLE CURVE DI CONCENTRAZIONE
LO SCENTRAMENTO

Sommario

I. L'asimmetria delle curve di concentrazione.

1) Posizione del problema. 2) Caratteristiche e proprietà della curva di concentrazione. 3) Diverso orientamento della curva di concentrazione. 4) Concetto di simmetria matematica, di simmetria statistica, di centramento.

II. Lo scentramento. Come le misure di alcuni segmenti possono fornire indici di scentramento della curva di concentrazione.

1) L'indice relativo di scentramento ₁S′. 2) L'indice assoluto di scentramento ₁S. 3) L'indice relativo condizionato di scentramento ₁S′ SA. 4) La rappresentazione grafica degli indici ₁S′ e ₁S′ SA. 5) L'indice relativo di scentramento ₂S′. 6) Rappresentazione grafica dell'indice ₂S′. 7) La condizione di centramento della curva di concentrazione e l'indice assoluto di scentramento ₂S. 8) L'indice relativo condizionato di scentramento ₂S′ SA. 9) Prospetto dei risultati ottenuti. 10) Significato economico degli indici descritti. 11) Come si procede praticamente al calcolo degli stessi. 12) Applicazione.

Capitolo I
L'ASIMMETRIA DELLE CURVE DI CONCENTRAZIONE

1. È noto che le distribuzioni statistiche possono essere rappresentate anche da curve di concentrazione. Queste, per uno stesso fenomeno, possono assumere forme mutevoli nello spazio e nel tempo, allo stesso modo che forme mutevoli possono assumere le altre curve rappresentative delle distribuzioni statistiche."""
    elif n not in (434, 461, 464):
        first, _, rest = text.partition("\n")
        if "ZANARDI" in first or "CURVE" in first or first.startswith("IAS CIADA"):
            text = rest.strip()
    if n == 441:
        text = "Fig. 3 - Scarto semplice medio e curva di concentrazione\n\nAllo scopo" + text.split("Allo scopo", 1)[1]
    if n == 442:
        text = "Fig. 4 - Gli indici di scentramento ₁S′ e ₁S′ SA\n\nche rappresenta la condizione di centramento della curva di concentrazione.\n\nUn indice" + text.split("Un indice", 1)[1]
    if n == 440:
        text = text.replace("le-misure", "le misure").replace("sepmenti", "segmenti")
        text = text.replace("Ss\n\nI:-Si-è-visto-al-capitolo-precedente “chele", "1. Si è visto al capitolo precedente che le").replace("centtrate", "centrate")
    if n in (433, 465):
        text = re.sub(r"\n+(28|30)\s*$", "", text)
    if n in (461, 464):
        return text.strip()
    text = re.sub(r"(?<=[a-zà-ù])-\s*\n[ ‘]*(?=[a-zà-ù])", "", text)
    return re.sub(r"(?<=[a-zà-ù,])\n(?=[a-zà-ù])", " ", text).strip()


if __name__ == "__main__":
    chunks = re.split(r"^=== (\d+) ===\n", (FOLDER/"italian_ocr.txt").read_text(encoding="utf8"), flags=re.M)
    pages = {int(n): t.strip() for n, t in zip(chunks[1::2], chunks[2::2])}
    if list(pages) != list(range(431, 466)):
        raise ValueError("Expected pages 431–465")
    result = "\n\n".join(f"=== {n} ===\n{clean(n, t)}" for n, t in pages.items())
    (FOLDER/"italian.txt").write_text(result+"\n", encoding="utf8")
