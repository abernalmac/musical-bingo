# 🎶 Bingo Musical

A musical bingo for parties, with songs in English, Spanish and Catalan.

**▶ Play:** https://abernalmac.github.io/musical-bingo/

**📄 Bingo cards (10 cards, one per page):** [`cards/bingo-cards.pdf`](cards/bingo-cards.pdf)

## How it works

1. Print the [cards PDF](cards/bingo-cards.pdf) and give one card to each player (10 cards for about 8 players).
2. Open the web app on a laptop connected to a speaker and press **Començar**.
3. Each round, a random song plays for **16 seconds** with an animated equalizer. Then there are **3 seconds** of suspense, and the title and artist appear while the song resumes from where it stopped. After 7 seconds the song fades out over 1 second and the next one starts automatically. A song never plays twice in a game.
4. If a song is on your card, cross it out.
5. Each card has **15 songs in 3 rows of 5**, like a classic 90-ball bingo ticket. **LÍNIA** (first prize): one complete row of 5. **BINGO** (main prize): all 15 songs.
6. When someone shouts, press **🔍 Comprovar cartró** to pause the game and check their card number. The app highlights played songs and complete rows. After a valid line, press *Línia cantada!* and the game moves on to BINGO.
7. Other controls: **⏸ Pausa** (or the space bar), **📜 Cançons sonades** (history of played songs), and **⏹ Finalitzar** (ends the game and shows the full list).

The game state is saved in the browser, so if the page is reloaded you can continue the game.

## Audio

The app plays the official 30-second previews from the Apple iTunes Search API. No audio files are stored in this repo. If a preview URL has expired, the app gets a fresh one. If a song still can't be played, it is skipped and doesn't count.

## Expected game length (10 cards, ~26 s per song)

- First LÍNIA: about song 43 (~19 min)
- BINGO: about song 77 (~33 min)

## Rebuild cards / PDF

```bash
./build.sh            # songs.json → cards (markdown + json) → PDF (pandoc + typst)
./build.sh --resolve  # also re-query iTunes for preview URLs
```

To change the songs, edit `tools/candidates.py` and the `EXCLUDE`/`DISPLAY` lists in `tools/build_songs.py`. The card layout and seed are in `tools/make_cards.py`. Each card has 15 songs (3×5) in a 5/5/5 language mix, every song appears on 1–2 cards, and two cards share at most 4 songs. The PDF uses the bundled Inter font (`cards/fonts`, SIL OFL).

## Song list (90: 30 per language)

### 🇬🇧 English

| # | Song | Artist |
|---|---|---|
| 1 | Take On Me | a-ha |
| 2 | Dancing Queen | ABBA |
| 3 | Rolling in the Deep | Adele |
| 4 | Stayin' Alive | Bee Gees |
| 5 | Livin' On a Prayer | Bon Jovi |
| 6 | Girls Just Want to Have Fun | Cyndi Lauper |
| 7 | Sultans of Swing | Dire Straits |
| 8 | Levitating | Dua Lipa |
| 9 | Hotel California | Eagles |
| 10 | Shape of You | Ed Sheeran |
| 11 | I Will Survive | Gloria Gaynor |
| 12 | Sweet Child O' Mine | Guns N' Roses |
| 13 | Don't Stop Believin' | Journey |
| 14 | Like a Prayer | Madonna |
| 15 | All I Want for Christmas Is You | Mariah Carey |
| 16 | Uptown Funk | Mark Ronson ft. Bruno Mars |
| 17 | Billie Jean | Michael Jackson |
| 18 | Smells Like Teen Spirit | Nirvana |
| 19 | Wonderwall | Oasis |
| 20 | Son of Man | Phil Collins |
| 21 | Don't Stop Me Now | Queen |
| 22 | Never Gonna Give You Up | Rick Astley |
| 23 | Eye of the Tiger | Survivor |
| 24 | Mr. Brightside | The Killers |
| 25 | Every Breath You Take | The Police |
| 26 | Blinding Lights | The Weeknd |
| 27 | Africa | Toto |
| 28 | Y.M.C.A. | Village People |
| 29 | Wake Me Up Before You Go-Go | Wham! |
| 30 | I Wanna Dance with Somebody | Whitney Houston |

### 🇪🇸 Español

| # | Song | Artist |
|---|---|---|
| 1 | A Quién Le Importa | Alaska y Dinarama |
| 2 | Sin Ti No Soy Nada | Amaral |
| 3 | La Lola | Café Quijano |
| 4 | La Bicicleta | Carlos Vives & Shakira |
| 5 | Zapatillas | El Canto del Loco |
| 6 | Insurrección | El Último de la Fila |
| 7 | Como Camarón | Estopa |
| 8 | Soldadito Marinero | Fito y Fitipaldis |
| 9 | Bamboléo | Gipsy Kings |
| 10 | Devuélveme a Mi Chica | Hombres G |
| 11 | Entre Dos Tierras | Héroes del Silencio |
| 12 | La Flaca | Jarabe de Palo |
| 13 | Mediterráneo | Joan Manuel Serrat |
| 14 | 19 Días y 500 Noches | Joaquín Sabina |
| 15 | La Camisa Negra | Juanes |
| 16 | Mil Calles Llevan Hacia Ti | La Guardia |
| 17 | Rosas | La Oreja de Van Gogh |
| 18 | Aserejé | Las Ketchup |
| 19 | Cadillac Solitario | Loquillo |
| 20 | Macarena | Los Del Rio |
| 21 | Pero a Tu Lado | Los Secretos |
| 22 | La Incondicional | Luis Miguel |
| 23 | Me Gustas Tú | Manu Chao |
| 24 | Rayando el Sol | Maná |
| 25 | Hijo de la Luna | Mecano |
| 26 | Caminando por la Vida | Melendi |
| 27 | La Chica de Ayer | Nacha Pop |
| 28 | Princesas | Pereza |
| 29 | Escuela de Calor | Radio Futura |
| 30 | La Copa de la Vida | Ricky Martin |

### 🏴 Català

| # | Song | Artist |
|---|---|---|
| 1 | Alegria | Antònia Font |
| 2 | En s'estiu | Antònia Font |
| 3 | Quan somrius | Col·lectiva (Altres Cançons de Nadal, 2000) |
| 4 | Ja no ens passa | Els Amics de les Arts |
| 5 | Jenifer | Els Catarres |
| 6 | Bon dia | Els Pets |
| 7 | Pantalons curts | Els Pets |
| 8 | S'ha acabat | Els Pets |
| 9 | Corren | Gossos |
| 10 | Paraules d'Amor | Joan Manuel Serrat |
| 11 | Festa Major | La Trinca |
| 12 | Llença't | Lax'n'Busto |
| 13 | L'Estaca | Lluís Llach |
| 14 | País petit | Lluís Llach |
| 15 | Al Mar! | Manel |
| 16 | Benvolgut | Manel |
| 17 | Vaig aprendre | Manu Guix |
| 18 | Què volen aquesta gent | Maria del Mar Bonet |
| 19 | La Gavina | Marina Rossell |
| 20 | Qui n'ha begut | Mishima |
| 21 | La Flama | Obrint Pas |
| 22 | La gent que estimo | Oques Grasses & Rita Payés |
| 23 | El meu avi | Port-Bo |
| 24 | Al vent | Raimon |
| 25 | Boig per Tu | Sau |
| 26 | Envia'm un àngel | Sau |
| 27 | Camins | Sopa de Cabra |
| 28 | L'Empordà | Sopa de Cabra |
| 29 | Si et quedes amb mi | Sopa de Cabra |
| 30 | Músic de Carrer | Txarango |
