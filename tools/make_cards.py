"""Generate bingo cards (markdown + JSON) from docs/songs.json.

Each card is a 3x5 grid (classic 90-ball ticket shape) of 15 distinct songs with
a balanced language mix (5 EN / 5 ES / 5 CA). Songs are spread evenly across
cards and no two cards share more than MAX_OVERLAP songs, so cards feel different.
A LÍNIA is one full row of 5; BINGO is the whole card.
"""
import json
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
N_CARDS = 10
ROWS, COLS = 3, 5
PER_LANG = ROWS * COLS // 3
MAX_OVERLAP = 4
SEED = 20261225
LANGS = ["en", "es", "ca"]

songs = json.load(open(ROOT / "docs" / "songs.json", encoding="utf-8"))
by_id = {s["id"]: s for s in songs}


def make_cards(rng):
    usage = {s["id"]: 0 for s in songs}
    cards = []
    for c in range(N_CARDS):
        quota = {l: PER_LANG for l in LANGS}
        for _ in range(2000):
            picked = []
            for lang in LANGS:
                pool = [s["id"] for s in songs if s["lang"] == lang]
                rng.shuffle(pool)
                pool.sort(key=lambda i: usage[i])  # least-used first, random tie-break
                window = pool[: quota[lang] + 3]
                rng.shuffle(window)
                picked += window[: quota[lang]]
            if all(len(set(picked) & set(o)) <= MAX_OVERLAP for o in cards):
                break
        else:
            raise SystemExit("could not satisfy overlap constraint")
        for i in picked:
            usage[i] += 1
        rng.shuffle(picked)
        cards.append(picked)
    return cards, usage


def cell(song):
    return f"**{song['title']}**", song["artist"]


def wrap(text, width):
    # keep markdown emphasis markers balanced on every wrapped line
    mark = "**" if text.startswith("**") else ""
    inner = text[len(mark):len(text) - len(mark)] if mark else text
    out, line = [], ""
    for word in inner.split():
        candidate = f"{line} {word}".strip()
        if len(candidate) + 2 * len(mark) > width and line:
            out.append(f"{mark}{line}{mark}")
            line = word
        else:
            line = candidate
    out.append(f"{mark}{line}{mark}")
    return out


def grid_table(ids):
    width = 20
    sep = "+" + "+".join(["-" * (width + 2)] * COLS) + "+"
    lines = [sep]
    for r in range(ROWS):
        row = [by_id[i] for i in ids[r * COLS:(r + 1) * COLS]]
        for part in range(2):
            wrapped = [wrap(cell(s)[part], width) for s in row]
            height = max(len(w) for w in wrapped)
            for k in range(height):
                lines.append("| " + " | ".join((w[k] if k < len(w) else "").ljust(width) for w in wrapped) + " |")
            if part == 0:
                lines.append("| " + " | ".join(" " * width for _ in row) + " |")
        lines.append(sep)
    return "\n".join(lines)


# Typst styling shared by every page; mirrors the website (Inter, pink-orange
# gradient accent, app-icon logo, soft rounded cells).
TYPST_STYLE = r"""
#let grad = gradient.linear(rgb("#ff7a45"), rgb("#fa2d55"), angle: 35deg)
#let ink = rgb("#0b0b0e")
#let muted = rgb("#86818c")
#let logo = box(width: 30pt, height: 30pt, radius: 8pt, fill: grad,
  align(center + horizon, stack(dir: ltr, spacing: 2.6pt,
    ..(7pt, 13pt, 18pt, 11pt, 6pt).map(h => align(horizon, rect(width: 2.8pt, height: h, radius: 1.4pt, fill: white))))))
// replace pandoc's default document wrapper: we only want our own page setup
#let conf(..args) = {
  set page(paper: "a4", flipped: true, margin: (x: 1.5cm, top: 1.3cm, bottom: 1.4cm),
    footer: align(center, text(size: 8.5pt, fill: muted, tracking: 0.04em)[abernalmac.github.io/musical-bingo]))
  set text(font: "Inter", fill: ink, lang: "ca", hyphenate: false)
  set par(justify: false)
  args.pos().last()
}
#show heading.where(level: 1): it => block(below: 18pt, grid(columns: (1fr, auto), align: horizon,
  grid(columns: 2, column-gutter: 11pt, align: horizon, logo,
    text(size: 22pt, weight: 800, tracking: -0.03em)[Bingo Musical]),
  box(fill: grad, radius: 99pt, inset: (x: 16pt, y: 8pt),
    text(size: 13pt, weight: 700, fill: white, tracking: 0.02em, it.body))))
#show figure: set block(above: 0pt, below: 0pt)
#set table(stroke: none, inset: 0pt, rows: 4.85cm, column-gutter: 8pt, row-gutter: 8pt)
#show table.cell: it => box(width: 100%, height: 100%, radius: 12pt, inset: 12pt,
  fill: rgb("#f7f4f6"), stroke: 0.8pt + rgb("#ebe4e8"),
  align(center + horizon, {
    set text(size: 10pt, weight: 500, fill: muted)
    set par(leading: 0.5em)
    show strong: set text(size: 13.5pt, weight: 700, fill: ink, tracking: -0.01em)
    it.body
  }))
"""


def to_markdown(cards):
    parts = [
        "---",
        "lang: ca",
        "mainfont: Inter",
        "header-includes: |",
        "  ```{=typst}",
        *("  " + l for l in TYPST_STYLE.strip().splitlines()),
        "  ```",
        "---",
        "",
    ]
    for n, ids in enumerate(cards, 1):
        if n > 1:
            parts += ["```{=typst}", "#pagebreak()", "```", ""]
        parts += [f"# Cartró {n}", "", grid_table(ids), ""]
    return "\n".join(parts)


def main():
    rng = random.Random(SEED)
    cards, usage = make_cards(rng)
    assert len({tuple(sorted(c)) for c in cards}) == N_CARDS
    assert all(len(set(c)) == ROWS * COLS for c in cards)
    json.dump([{"card": n, "songs": ids} for n, ids in enumerate(cards, 1)],
              open(ROOT / "docs" / "cards.json", "w", encoding="utf-8"), indent=1)
    (ROOT / "cards").mkdir(exist_ok=True)
    (ROOT / "cards" / "cards.md").write_text(to_markdown(cards), encoding="utf-8")
    overlaps = [len(set(a) & set(b)) for i, a in enumerate(cards) for b in cards[i + 1:]]
    print("usage min/max:", min(usage.values()), max(usage.values()),
          "| unused:", sum(v == 0 for v in usage.values()),
          "| max overlap:", max(overlaps))


if __name__ == "__main__":
    main()
