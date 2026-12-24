# 🎶 Bingo Musical

A musical bingo for parties, with songs in English, Spanish and Catalan.

**▶ Play:** https://abernalmac.github.io/musical-bingo/

**📄 Bingo cards (10 cards, one per page):** [`cards/bingo-cards.pdf`](cards/bingo-cards.pdf)

## How it works

1. Print the [cards PDF](cards/bingo-cards.pdf) and give one card to each player (10 cards for about 8 players).
2. Open the web app on a laptop connected to a speaker and press **Començar**.
3. Each round, a random song plays for **16 seconds** with a spinning-vinyl animation. Then there are **3 seconds** of suspense, and the title and artist appear. After 7 seconds the next song starts automatically. A song never plays twice in a game.
4. If a song is on your card, cross it out.
5. **LÍNIA** (first prize): one complete horizontal row. **BINGO** (main prize): the full card.
6. When someone shouts, press **🔍 Comprovar cartró** to pause the game and check their card number. The app highlights played songs and complete rows. After a valid line, press *Línia cantada!* and the game moves on to BINGO.
7. Other controls: **⏸ Pausa** (or the space bar), **📜 Cançons sonades** (history of played songs), and **⏹ Finalitzar** (ends the game and shows the full list).

The game state is saved in the browser, so if the page is reloaded you can continue the game.

## Audio

The app plays the official 30-second previews from the Apple iTunes Search API. No audio files are stored in this repo. If a preview URL has expired, the app gets a fresh one. If a song still can't be played, it is skipped and doesn't count.

## Expected game length (10 cards, ~26 s per song)

- First LÍNIA: about song 23 (~10 min)
- BINGO: about song 52 (~22 min)

## Rebuild cards / PDF

```bash
./build.sh            # songs.json → cards (markdown + json) → PDF (pandoc + typst)
./build.sh --resolve  # also re-query iTunes for preview URLs
```

To change the songs, edit `tools/candidates.py` and the `EXCLUDE`/`DISPLAY` lists in `tools/build_songs.py`. The card layout and seed are in `tools/make_cards.py`. Each card has 16 songs in a 6/5/5 language mix, every song appears on 1–3 cards, and two cards share at most 7 songs.

## Song list (60: 20 per language)

### 🇬🇧 English

| # | Song | Artist |
|---|---|---|
| 1 | Take On Me | a-ha |
| 2 | Dancing Queen | ABBA |
| 3 | Stayin' Alive | Bee Gees |
| 4 | Livin' On a Prayer | Bon Jovi |
| 5 | Girls Just Want to Have Fun | Cyndi Lauper |
| 6 | Levitating | Dua Lipa |
| 7 | Shape of You | Ed Sheeran |
| 8 | I Will Survive | Gloria Gaynor |
| 9 | All I Want for Christmas Is You | Mariah Carey |
| 10 | Uptown Funk | Mark Ronson ft. Bruno Mars |
| 11 | Billie Jean | Michael Jackson |
| 12 | Don't Stop Me Now | Queen |
| 13 | Never Gonna Give You Up | Rick Astley |
| 14 | Eye of the Tiger | Survivor |
| 15 | Mr. Brightside | The Killers |
| 16 | Blinding Lights | The Weeknd |
| 17 | Africa | Toto |
| 18 | Y.M.C.A. | Village People |
| 19 | Wake Me Up Before You Go-Go | Wham! |
| 20 | I Wanna Dance with Somebody | Whitney Houston |

### 🇪🇸 Español

| # | Song | Artist |
|---|---|---|
| 21 | A Quién Le Importa | Alaska y Dinarama |
| 22 | Sin Ti No Soy Nada | Amaral |
| 23 | Music Sessions, Vol. 53 | Bizarrap & Shakira |
| 24 | La Lola | Café Quijano |
| 25 | La Bicicleta | Carlos Vives & Shakira |
| 26 | Zapatillas | El Canto del Loco |
| 27 | Bailando | Enrique Iglesias |
| 28 | Como Camarón | Estopa |
| 29 | Soldadito Marinero | Fito y Fitipaldis |
| 30 | Bamboléo | Gipsy Kings |
| 31 | Devuélveme a Mi Chica | Hombres G |
| 32 | La Camisa Negra | Juanes |
| 33 | Rosas | La Oreja de Van Gogh |
| 34 | Aserejé | Las Ketchup |
| 35 | Macarena | Los Del Rio |
| 36 | Despacito | Luis Fonsi & Daddy Yankee |
| 37 | Me Gustas Tú | Manu Chao |
| 38 | Hijo de la Luna | Mecano |
| 39 | Caminando por la Vida | Melendi |
| 40 | La Copa de la Vida | Ricky Martin |

### Català

| # | Song | Artist |
|---|---|---|
| 41 | Alegria | Antònia Font |
| 42 | Volcans | Buhos |
| 43 | Caminem Lluny | Doctor Prats |
| 44 | Ja no ens passa | Els Amics de les Arts |
| 45 | Jenifer | Els Catarres |
| 46 | Bon dia | Els Pets |
| 47 | Ulls d'avellana | Ginestà |
| 48 | Corren | Gossos |
| 49 | Jo Mai Mai | Joan Dausà |
| 50 | Paraules d'Amor | Joan Manuel Serrat |
| 51 | Llença't | Lax'n'Busto |
| 52 | L'Estaca | Lluís Llach |
| 53 | Benvolgut | Manel |
| 54 | Escriurem | Miki Núñez |
| 55 | Qui n'ha begut | Mishima |
| 56 | La Flama | Obrint Pas |
| 57 | La gent que estimo | Oques Grasses & Rita Payés |
| 58 | Boig per Tu | Sau |
| 59 | L'Empordà | Sopa de Cabra |
| 60 | Músic de Carrer | Txarango |
