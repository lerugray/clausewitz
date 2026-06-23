#!/usr/bin/env python3
"""Deterministic On War (Vom Kriege) corpus extractor for the `clausewitz` register persona.

Fetches the public-domain Graham/Maude English translation of Clausewitz's *On War* from
Project Gutenberg, strips the PG boilerplate + front matter (memoir/preface/notes/TOC),
and chunks the treatise body into completion records {"text": ...} on paragraph boundaries.
No LLM — pure text processing, so it costs no model tokens.
"""
import json
import os
import re
import sys
import urllib.request

# Gutenberg "On War" (Graham translation, ed. Maude) — ebook #1946 is the COMPLETE work.
# (Verified: #1946 Title == "On War". Earlier-guessed 47476/47477 were unrelated books and
#  are NOT used — they false-matched on the word "war".)
SOURCES = [
    "https://www.gutenberg.org/cache/epub/1946/pg1946.txt",
]
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(_ROOT, "corpus", "clausewitz-v1-completion.jsonl")
RAW = os.path.join(_ROOT, "corpus", "raw")

UA = {"User-Agent": "Mozilla/5.0 (corpus-extract)"}


def fetch(url):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8", errors="replace")
    except Exception as e:  # noqa
        print(f"  fetch FAILED {url}: {e}", file=sys.stderr)
        return None


def strip_gutenberg(text):
    # Cut PG header/footer.
    m = re.search(r"\*\*\* START OF (THE|THIS) PROJECT GUTENBERG.*?\*\*\*", text, re.S)
    if m:
        text = text[m.end():]
    m = re.search(r"\*\*\* END OF (THE|THIS) PROJECT GUTENBERG", text)
    if m:
        text = text[:m.start()]
    return text


def trim_frontmatter(text):
    # Start the corpus at the first "BOOK I" heading (skips memoir/preface/TOC/notice).
    m = re.search(r"\n\s*BOOK\s+(I|ONE|1)\b", text)
    if m:
        return text[m.start():]
    # fallback: first CHAPTER I
    m = re.search(r"\n\s*CHAPTER\s+(I|1)\b", text)
    return text[m.start():] if m else text


def is_apparatus(par):
    """Drop obvious editorial apparatus, headings, and figure/footnote lines."""
    p = par.strip()
    if not p:
        return True
    # Pure headings / structural markers
    if re.fullmatch(r"(BOOK|CHAPTER|SECTION|PART)\s+[IVXLC0-9]+\.?.*", p, re.I) and len(p) < 80:
        return True
    if re.fullmatch(r"[IVXLC]+\.?", p):
        return True
    # Footnote/translator markers
    if p.startswith("[") and p.endswith("]") and len(p) < 200:
        return True
    if re.match(r"^\*\s", p) or p.startswith("Footnote"):
        return True
    # Lines that are mostly non-letters (figures, rules)
    letters = sum(c.isalpha() for c in p)
    if letters < max(20, 0.5 * len(p)):
        return True
    return False


def clean_par(par):
    par = re.sub(r"\s+", " ", par).strip()
    # drop inline footnote brackets like [1] or [Footnote: ...]
    par = re.sub(r"\[\s*Footnote.*?\]", "", par, flags=re.S)
    par = re.sub(r"\[\d+\]", "", par)
    return par.strip()


def chunk(text, lo=180, hi=380):
    """Accumulate cleaned paragraphs into records of ~lo-hi words on paragraph boundaries."""
    paras = re.split(r"\n\s*\n", text)
    recs, buf, wc = [], [], 0
    for raw in paras:
        if is_apparatus(raw):
            continue
        p = clean_par(raw)
        if not p or is_apparatus(p):
            continue
        w = len(p.split())
        buf.append(p)
        wc += w
        if wc >= lo:
            recs.append(" ".join(buf))
            buf, wc = [], 0
    if wc >= 60 and buf:  # keep a substantial tail
        recs.append(" ".join(buf))
    # split any over-long records that overran a single huge paragraph
    out = []
    for r in recs:
        words = r.split()
        if len(words) <= hi * 1.6:
            out.append(r)
        else:
            for i in range(0, len(words), hi):
                out.append(" ".join(words[i:i + hi]))
    return out


def main():
    import os
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    all_records, vols_used = [], []
    for url in SOURCES:
        raw = fetch(url)
        if not raw:
            continue
        if "clausewitz" not in raw.lower() and "on war" not in raw.lower():
            print(f"  skip (not On War?): {url}", file=sys.stderr)
            continue
        eid = re.search(r"(\d+)\.txt", url).group(1)
        open(f"{RAW}/pg{eid}.txt", "w").write(raw)
        body = trim_frontmatter(strip_gutenberg(raw))
        recs = chunk(body)
        print(f"  {url.split('/')[-1]}: {len(recs)} records, {sum(len(r.split()) for r in recs)} words")
        all_records.extend(recs)
        vols_used.append(eid)
    if not all_records:
        print("NO RECORDS — all fetches failed or none matched On War", file=sys.stderr)
        sys.exit(1)
    with open(OUT, "w") as f:
        for r in all_records:
            f.write(json.dumps({"text": r}, ensure_ascii=False) + "\n")
    total_words = sum(len(r.split()) for r in all_records)
    print(f"\nWROTE {len(all_records)} records / {total_words} words -> {OUT}")
    print(f"volumes used: {vols_used}")
    print("--- sample record ---")
    print(all_records[len(all_records) // 2][:300])


if __name__ == "__main__":
    main()
