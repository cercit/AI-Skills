"""Cut documents into pieces for a RAG helper, and test the pieces before you pay for any AI.

    python text_cutter.py sample/leave_policy.md
    python text_cutter.py my_notes/ --method natural --size 1100 --out pieces.jsonl
    python text_cutter.py sample/leave_policy.md --compare "How many sick days do I get?" "Can a father take leave?"

Three ways to cut:
  fixed     every N letters, repeating the last few. Simple. May cut a sentence in half.
  natural   headings first, then paragraphs, then sentences. Good first choice.
  parent    search in small pieces, hand over the whole section. For policies and contracts.

Reads .md and .txt, and .pdf if you run: pip install pymupdf4llm
Everything stays on your computer. The search here matches words, not meaning.
"""
import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path


def tidy(text):
    text = text.replace("\r\n", "\n")
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)              # pictures
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)          # links: keep the words
    text = re.sub(r"(?m)^\s*[*-]?\s*https?://\S+\s*$", "", text)  # lines that are only an address
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def read(path):
    if path.suffix.lower() == ".pdf":
        try:
            import pymupdf4llm
        except ImportError:
            sys.exit("To read PDFs, first run: pip install pymupdf4llm")
        return tidy(pymupdf4llm.to_markdown(str(path)))
    return tidy(path.read_text(encoding="utf-8-sig", errors="replace"))


def sections(text):
    """[(heading, words under it)]. A text without headings is one section."""
    out, heading, buf, code = [], "", [], False
    for line in text.split("\n"):
        code ^= line.lstrip().startswith("```")
        m = None if code else re.match(r"^#{1,6}\s+(.*)", line)
        if m:
            out.append((heading, "\n".join(buf).strip()))
            heading, buf = re.sub(r"[*_`]", "", m.group(1)).strip(), []
        else:
            buf.append(line)
    out.append((heading, "\n".join(buf).strip()))
    return [(h, b) for h, b in out if b]


def cut_fixed(text, size, overlap):
    step = max(1, size - overlap)
    return [text[i:i + size] for i in range(0, max(1, len(text) - overlap), step)]


def cut_natural(text, size):
    """Paragraphs, then sentences, then words, joined again while they fit."""
    small = []
    for para in re.split(r"\n\s*\n", text):
        if len(para) <= size:
            small.append((para, "\n\n"))
            continue
        for sentence in re.split(r"(?<=[.!?])\s+|\n", para):
            while len(sentence) > size:
                cut = sentence.rfind(" ", 0, size)
                cut = cut if cut > 0 else size
                small.append((sentence[:cut], " "))
                sentence = sentence[cut:].strip()
            small.append((sentence, " "))
    out = []
    for part, join in small:
        if not part.strip():
            continue
        if out and len(out[-1]) + len(join) + len(part) <= size:
            out[-1] += join + part
        else:
            out.append(part)
    return out


def cut(text, method, size, overlap):
    """[{heading, text, give}]: 'text' is searched, 'give' goes to the AI."""
    if method == "fixed":
        return [{"heading": "", "text": p, "give": p} for p in cut_fixed(text, size, overlap)]
    out = []
    for h, body in sections(text):
        top = f"{h}\n" if h else ""
        for p in cut_natural(body, size if method == "natural" else max(80, size // 4)):
            out.append({"heading": h, "text": top + p, "give": top + (body if method == "parent" else p)})
    return out


STOP = set("""a an and are as at be but by can do does did for from get give has have how i if in into is it its
me my of on or our so than that the their them then there these they this to up was we what when where which who
will with you your""".split())


def words(text):
    return [re.sub(r"(?<=\w{3})(ies|ing|es|ed|s|y)$", "", w) for w in re.findall(r"\w+", text.lower()) if w not in STOP]


def search(pieces, question, top=3):
    """The closest pieces by shared words (TF-IDF), as [(score 0 to 1, piece)]."""
    docs = [Counter(words(p["text"])) for p in pieces]
    seen = Counter(w for d in docs for w in d)
    def vec(c):
        v = {w: n * (math.log((len(docs) + 1) / (1 + seen[w])) + 1) for w, n in c.items()}
        size = math.sqrt(sum(x * x for x in v.values())) or 1
        return {w: x / size for w, x in v.items()}
    q = vec(Counter(words(question)))
    scored = [(sum(q.get(w, 0) * x for w, x in vec(d).items()), i) for i, d in enumerate(docs)]
    return [(s, pieces[i]) for s, i in sorted(scored, key=lambda x: (-x[0], x[1]))[:top] if s > 0]


def broken(pieces):
    """Pieces that start or end in the middle of a sentence."""
    return sum(not re.search(r"[.!?:;|)\"'`]\s*$", p["text"]) or bool(re.match(r"[a-z,;]", p["text"])) for p in pieces)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("path", type=Path, help="a file, or a folder of .md, .txt and .pdf files")
    a.add_argument("--method", choices=["fixed", "natural", "parent"], default="natural")
    a.add_argument("--size", type=int, default=600, help="most letters in a piece (default 600)")
    a.add_argument("--overlap", type=int, default=60, help="letters repeated, only for 'fixed' (default 60)")
    a.add_argument("--out", type=Path, help="save the pieces, one JSON object a line")
    a.add_argument("--compare", nargs="+", metavar="QUESTION", help="try all three ways with your questions")
    o = a.parse_args()
    if o.size < 80 or not 0 <= o.overlap < o.size:
        a.error("--size must be 80 or more, and --overlap smaller than --size")
    if not o.path.exists():
        a.error(f"I can't find {o.path}")
    files = [o.path] if o.path.is_file() else sorted(f for f in o.path.rglob("*") if f.suffix.lower() in (".md", ".txt", ".pdf"))
    texts = [(f.name, read(f)) for f in files]
    def pieces(method):
        return [{"source": n, "number": i + 1, **p} for n, t in texts for i, p in enumerate(cut(t, method, o.size, o.overlap))]
    if not pieces(o.method):
        sys.exit("Nothing to cut: no .md, .txt or .pdf with text was found.")

    if o.compare:
        for m in ("fixed", "natural", "parent"):
            ps = pieces(m)
            print(f"\n== {m}: {len(ps)} pieces, {broken(ps)} cut in mid-sentence")
            for q in o.compare:
                hit = search(ps, q, 1)
                shown = " ".join(hit[0][1]["give"].split())[:170] if hit else "nothing found"
                print(f"   {q}\n     {hit[0][0]:.2f}  {shown}" if hit else f"   {q}\n     {shown}")
        return
    ps = pieces(o.method)
    size = [len(p["text"]) for p in ps]
    print(f"{len(files)} file(s), {len(ps)} pieces. Letters: shortest {min(size)}, middle {sorted(size)[len(size) // 2]}, "
          f"longest {max(size)}. Cut in mid-sentence: {broken(ps)}")
    if o.out:
        o.out.write_text("".join(json.dumps(p, ensure_ascii=False) + "\n" for p in ps), encoding="utf-8")
        print(f"Saved: {o.out}")
    else:
        for p in ps[:3]:
            print(f"\n--- {p['source']} #{p['number']}\n{p['text']}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
