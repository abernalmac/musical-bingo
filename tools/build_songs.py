"""Build docs/songs.json from tools/resolved.json (output of resolve.py)."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Songs excluded from the final list (duplicates per artist, remixes, covers, less known)
EXCLUDE = {
    ("en", "Happy"), ("en", "Mamma Mia"), ("en", "Another One Bites the Dust"), ("en", "Don't Stop Believin'"),
    ("es", "La Gozadera"), ("es", "Mon Amour"),
    ("ca", "Ningú"), ("ca", "Tanca els Ulls"), ("ca", "Camins"), ("ca", "Al Mar!"), ("ca", "Wa Yeah!"),
}

# Display overrides: (lang, candidate title) -> (title, artist)
DISPLAY = {
    ("en", "Uptown Funk"): ("Uptown Funk", "Mark Ronson ft. Bruno Mars"),
    ("en", "Y.M.C.A."): ("Y.M.C.A.", "Village People"),
    ("en", "Mr. Brightside"): ("Mr. Brightside", "The Killers"),
    ("es", "Despacito"): ("Despacito", "Luis Fonsi & Daddy Yankee"),
    ("es", "Bzrp Music Sessions, Vol. 53"): ("Music Sessions, Vol. 53", "Bizarrap & Shakira"),
    ("es", "Bailando"): ("Bailando", "Enrique Iglesias"),
    ("es", "La Bicicleta"): ("La Bicicleta", "Carlos Vives & Shakira"),
    ("es", "Aserejé"): ("Aserejé", "Las Ketchup"),
    ("es", "Me Gustas Tu"): ("Me Gustas Tú", "Manu Chao"),
    ("ca", "La Gent Que Estimo"): ("La gent que estimo", "Oques Grasses & Rita Payés"),
    ("ca", "Qui n'ha Begut"): ("Qui n'ha begut", "Mishima"),
}

resolved = json.load(open(ROOT / "tools" / "resolved.json", encoding="utf-8"))
songs = []
for r in resolved:
    key = (r["lang"], r["title"])
    if key in EXCLUDE:
        continue
    title, artist = DISPLAY.get(key, (r["title"], r["artist"]))
    songs.append({
        "lang": r["lang"], "title": title, "artist": artist,
        "trackId": r["trackId"], "preview": r["preview"],
        "art": r["art"].replace("100x100bb", "400x400bb"),
    })

order = {"en": 0, "es": 1, "ca": 2}
songs.sort(key=lambda s: (order[s["lang"]], s["artist"].lower(), s["title"].lower()))
for i, s in enumerate(songs, 1):
    s["id"] = i

counts = {l: sum(s["lang"] == l for s in songs) for l in order}
assert counts == {"en": 20, "es": 20, "ca": 20}, counts
(ROOT / "docs").mkdir(exist_ok=True)
json.dump(songs, open(ROOT / "docs" / "songs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(songs)} songs written", counts)
