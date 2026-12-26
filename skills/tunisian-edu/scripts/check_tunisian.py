#!/usr/bin/env python3
"""Check a text written in Tunisian dialect: flag MSA (fusha) words and suggest Tunisian ones.

Usage:
  python3 check_tunisian.py script.txt            # report
  python3 check_tunisian.py script.txt --fix      # print the text with "strong" suggestions applied
  echo "لماذا يجب أن ننتبه؟" | python3 check_tunisian.py -
  python3 check_tunisian.py script.txt --json     # machine-readable report

Curriculum terms listed in data/edu_terms.txt are never flagged.
Each suggestion shows how often it appears in the Barcha Tunisian corpus (data/tn_freq.tsv),
as evidence that Tunisians really write it that way.
"""
import argparse, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent.parent / "data"
DIAC = re.compile(r"[\u064B-\u065F\u0670\u0640]")
WORD = re.compile(r"[\u0621-\u064A\u064B-\u065F\u0670\u0640\u0671-\u06D3\u06A4\u06A8\u06AD\u06AF]+")
PREFIXES = ["و", "ف"]          # conjunctions
PREFIXES2 = ["ب", "ل", "ك"]    # prepositions


def strip(w):
    return DIAC.sub("", w).replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي").replace("ة", "ه")


def load():
    lex = {}
    for line in (HERE / "msa2tn.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        msa, tn = parts[0].strip(), parts[1].strip()
        level = parts[2].strip() if len(parts) > 2 else "hint"
        note = parts[3].strip() if len(parts) > 3 else ""
        if msa.endswith("ـ"):
            continue  # prefix entries are documentation only
        lex[strip(msa)] = {"msa": msa, "tn": tn.split("|"), "level": level, "note": note}
    freq = {}
    fp = HERE / "tn_freq.tsv"
    if fp.exists():
        for line in fp.read_text(encoding="utf-8").splitlines():
            if line.startswith("#"):
                continue
            w, _, n = line.partition("\t")
            freq[strip(w)] = freq.get(strip(w), 0) + int(n or 0)
    keep = set()
    ep = HERE / "edu_terms.txt"
    if ep.exists():
        keep = {strip(l.strip()) for l in ep.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}
    return lex, freq, keep


def count(freq, phrase):
    words = [strip(w) for w in phrase.replace("...", " ").split() if w and w != "ش"]
    if not words:
        return 0
    return min(freq.get(w, 0) for w in words)


def analyse(text, lex, freq, keep):
    toks = [(m.start(), m.end(), m.group()) for m in WORD.finditer(text)]
    hits, i = [], 0
    maxlen = max(len(k.split()) for k in lex)
    while i < len(toks):
        found = None
        for n in range(min(maxlen, len(toks) - i), 0, -1):
            span = toks[i:i + n]
            raw = " ".join(t[2] for t in span)
            key = strip(raw)
            if key in keep:
                break
            cands = [("", key)]
            first = key.split(" ", 1)
            common = n == 1 and key not in lex and freq.get(key, 0) >= 50  # e.g. كانت is a word, not ك + انت
            for p in ([] if common else PREFIXES):
                if first[0].startswith(p) and len(first[0]) > 2:
                    cands.append((p, " ".join([first[0][1:]] + first[1:])))
            for pre, k in ([] if common else list(cands)):
                f0 = k.split(" ", 1)
                for p in PREFIXES2:
                    if f0[0].startswith(p) and len(f0[0]) > 2:
                        cands.append((pre + p, " ".join([f0[0][1:]] + f0[1:])))
            for pre, k in cands:
                if k in lex and k not in keep:
                    found = (n, pre, lex[k])
                    break
            if found:
                break
        if found:
            n, pre, e = found
            s, en = toks[i][0], toks[i + n - 1][1]
            hits.append({"start": s, "end": en, "text": text[s:en], "prefix": pre, "msa": e["msa"], "level": e["level"],
                         "suggestions": [{"tn": t, "corpus_count": count(freq, t)} for t in e["tn"]], "note": e["note"]})
            i += n
        else:
            i += 1
    def known(w):
        w = strip(w)
        forms = {w} | {w[len(p):] for p in ("و", "ف", "ب", "ل", "ك", "ال", "وال", "بال", "لل", "فال") if w.startswith(p)}
        return any(f in freq or f in keep or ("ال" + f) in keep for f in forms)
    unknown = sorted({t[2] for t in toks if len(strip(t[2])) > 2 and not known(t[2])})
    return hits, len(toks), unknown


def fix(text, hits):
    out, last = [], 0
    for h in hits:
        tn = h["suggestions"][0]["tn"]
        if h["level"] != "strong" or tn.startswith("(") or "..." in tn:
            continue
        out.append(text[last:h["start"]])
        out.append(h["prefix"] + tn)
        last = h["end"]
    out.append(text[last:])
    return "".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="text file, or - for stdin")
    ap.add_argument("--fix", action="store_true", help="print the text with strong suggestions applied")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    text = sys.stdin.read() if a.file == "-" else pathlib.Path(a.file).read_text(encoding="utf-8")
    lex, freq, keep = load()
    hits, ntok, unknown = analyse(text, lex, freq, keep)
    if a.fix:
        sys.stdout.write(fix(text, hits))
        return
    strong = [h for h in hits if h["level"] == "strong"]
    score = 100 * (1 - len(strong) / max(1, ntok))
    if a.json:
        print(json.dumps({"words": ntok, "tunisian_score": round(score, 1), "hits": hits, "not_in_corpus": unknown}, ensure_ascii=False, indent=1))
        return
    print(f"{ntok} words · {len(strong)} MSA to replace · {len(hits) - len(strong)} to check · Tunisian score {score:.0f}/100\n")
    for h in hits:
        sug = " | ".join(f"{s['tn']} ({s['corpus_count']})" for s in h["suggestions"])
        mark = "✗" if h["level"] == "strong" else "?"
        line = text.count("\n", 0, h["start"]) + 1
        print(f"{mark} line {line}: {h['text']}  →  {h['prefix'] + ' + ' if h['prefix'] else ''}{sug}" + (f"   [{h['note']}]" if h["note"] else ""))
    if unknown:
        print(f"\nnot found in the Tunisian corpus (check spelling or register): {' · '.join(unknown[:30])}")


if __name__ == "__main__":
    main()
