#!/usr/bin/env python3
"""Rebuild data/tn_freq.tsv (Tunisian word frequencies) from a clone of the Barcha corpus.

Usage: python3 build_freq.py /path/to/barcha [--min 5] [--top 80000]
Source: https://github.com/wa3dbk/Barcha (MIT, (c) 2021 Waad Ben Kheder).
Only Tunisian-heavy sources are counted (YouTube comments, Facebook posts, forums); tweets are skipped
because they mix MSA, French, English and Turkish.
"""
import argparse, collections, gzip, pathlib, re, sys

AR_WORD = re.compile(r"[\u0621-\u063A\u0641-\u064A\u0671-\u06D3\u06A4\u06A8\u06AD\u06AF\u067E\u0686]+")
DIACRITICS = re.compile(r"[\u064B-\u065F\u0670\u0640]")  # harakat, superscript alef, tatweel


def normalize(w: str) -> str:
    w = DIACRITICS.sub("", w)
    w = re.sub(r"(.)\1{2,}", r"\1\1", w)  # ههههه -> هه, مقهرررين -> مقهررين
    return w


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("barcha")
    ap.add_argument("--min", type=int, default=5)
    ap.add_argument("--top", type=int, default=80000)
    ap.add_argument("--out", default=str(pathlib.Path(__file__).resolve().parent.parent / "data" / "tn_freq.tsv"))
    a = ap.parse_args()
    root = pathlib.Path(a.barcha) / "texts"
    files = [p for d in ("youtube", "facebook", "forums") for p in sorted((root / d).glob("*.gz"))]
    if not files:
        sys.exit(f"no corpus files under {root}")
    c = collections.Counter()
    for p in files:
        with gzip.open(p, "rt", encoding="utf-8", errors="ignore") as f:
            for line in f:
                c.update(normalize(w) for w in AR_WORD.findall(line) if len(w) > 1)
    rows = [(w, n) for w, n in c.most_common(a.top) if n >= a.min]
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("# word\tcount  (Barcha corpus, MIT, github.com/wa3dbk/Barcha)\n")
        for w, n in rows:
            f.write(f"{w}\t{n}\n")
    print(f"{len(rows)} words -> {a.out}")


if __name__ == "__main__":
    main()
