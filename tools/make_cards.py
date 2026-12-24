"""Generate bingo cards (markdown + JSON) from docs/songs.json.

Each card is a 4x4 grid of 16 distinct songs with a balanced language mix
(6/5/5, rotating which language gets 6). Songs are spread evenly across cards
and no two cards share more than MAX_OVERLAP songs, so cards feel different.
"""
import json
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
N_CARDS = 10
SIZE = 4
MAX_OVERLAP = 7
SEED = 20261224
LANGS = ["en", "es", "ca"]
LANG_LABEL = {"en": "EN", "es": "ES", "ca": "CA"}

songs = json.load(open(ROOT / "docs" / "songs.json", encoding="utf-8"))
by_id = {s["id"]: s for s in songs}


def make_cards(rng):
    usage = {s["id"]: 0 for s in songs}
    cards = []
    for c in range(N_CARDS):
        quota = {l: 5 for l in LANGS}
        quota[LANGS[c % 3]] = 6
        for _ in range(500):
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
    return f"**{song['title']}**", f"*{song['artist']}*"


def grid_table(ids):
    width = 22
    sep = "+" + "+".join(["-" * (width + 2)] * SIZE) + "+"
    lines = [sep]
    for r in range(SIZE):
        row = [by_id[i] for i in ids[r * SIZE:(r + 1) * SIZE]]
        for part in range(2):
            texts = [cell(s)[part] for s in row]
            # wrap long text over several lines so the grid table stays valid
            wrapped = [wrap(t, width) for t in texts]
            height = max(len(w) for w in wrapped)
            for k in range(height):
                lines.append("| " + " | ".join((w[k] if k < len(w) else "").ljust(width) for w in wrapped) + " |")
            if part == 0:
                lines.append("| " + " | ".join(" " * width for _ in row) + " |")
        lines.append(sep)
    return "\n".join(lines)


def wrap(text, width):
    # keep markdown emphasis markers balanced on every line
    mark = "**" if text.startswith("**") else "*"
    inner = text[len(mark):-len(mark)]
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


def to_markdown(cards):
    parts = [
        "---",
        "lang: ca",
        "papersize: a4",
        "margin:",
        "  x: 1.5cm",
        "  y: 1.5cm",
        "fontsize: 11pt",
        "mainfont: DejaVu Sans",
        "header-includes: |",
        "  ```{=typst}",
        "  #set table(columns: (1fr,) * 4, rows: 5cm, inset: 8pt,",
        "    stroke: 2pt + rgb(\"#6a1b9a\"),",
        "    fill: (x, y) => if calc.even(x + y) { rgb(\"#f3e5f5\") } else { white })",
        "  #show table.cell: set align(center + horizon)",
        "  #show table.cell: set par(justify: false)",
        "  #show table.cell: set text(size: 13pt)",
        "  #set page(numbering: none, footer: none)",
        "  #show heading.where(level: 1): set align(center)",
        "  #show heading.where(level: 1): set text(size: 26pt, fill: rgb(\"#6a1b9a\"))",
        "  ```",
        "---",
        "",
    ]
    for n, ids in enumerate(cards, 1):
        mix = ", ".join(f"{sum(by_id[i]['lang'] == l for i in ids)} {LANG_LABEL[l]}" for l in LANGS)
        if n > 1:
            parts += ["```{=typst}", "#pagebreak()", "```", ""]
        parts += [
            f"# Bingo Musical · Cartró {n}",
            "",
            f"Jugador/a: ______________________________ \u2003 Cartró nº **{n}** \u2003 ({mix})",
            "",
            grid_table(ids),
            "",
            "**Com es juga:** sona un fragment de 16 s; si la cançó és al teu cartró, ratlla-la. "
            "Primer premi: **LÍNIA** (una fila horitzontal completa). "
            "Premi gros: **BINGO** (tot el cartró). Crida-ho en veu alta abans que soni la següent cançó!",
            "",
        ]
    return "\n".join(parts)


def main():
    rng = random.Random(SEED)
    cards, usage = make_cards(rng)
    assert len({tuple(sorted(c)) for c in cards}) == N_CARDS
    assert all(len(set(c)) == SIZE * SIZE for c in cards)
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
