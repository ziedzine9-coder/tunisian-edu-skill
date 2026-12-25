#!/usr/bin/env python3
"""Find how something is said in Tunisian: search the Barcha English<->Tunisian pairs and word frequencies.

Usage:
  python3 lookup.py "don't understand"       # English -> Tunisian sentences
  python3 lookup.py ما فهمتش                  # Tunisian -> English
  python3 lookup.py --freq علاش لماذا برشا    # how often each word appears in the Tunisian corpus
"""
import argparse, pathlib, re, sys

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="+")
    ap.add_argument("--freq", action="store_true", help="print corpus counts of each word instead")
    ap.add_argument("-n", type=int, default=15, help="max results")
    a = ap.parse_args()
    if a.freq:
        freq = {}
        for line in (DATA / "tn_freq.tsv").read_text(encoding="utf-8").splitlines():
            if not line.startswith("#"):
                w, _, n = line.partition("\t")
                freq[w] = int(n)
        for w in a.query:
            print(f"{w}\t{freq.get(w, 0)}")
        return
    q = " ".join(a.query).lower()
    arabic = bool(re.search(r"[\u0600-\u06FF]", q))
    hits = []
    for line in (DATA / "barcha_pairs.tsv").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            continue
        kind, en, tn = (line.split("\t") + ["", ""])[:3]
        if (q in tn) if arabic else (q in en.lower()):
            hits.append((len(en), kind, en, tn))
    for _, kind, en, tn in sorted(hits)[: a.n]:
        print(f"[{kind}] {en}  →  {tn}")
    if not hits:
        print("no match", file=sys.stderr)


if __name__ == "__main__":
    main()
