---
lang: ca
mainfont: Inter
header-includes: |
  ```{=typst}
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
  ```
---

# Cartró 1

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Pero a Tu Lado**   | **Envia'm un àngel** | **Billie Jean**      | **Festa Major**      | **Never Gonna Give** |
|                      |                      |                      |                      | **You Up**           |
|                      |                      |                      |                      |                      |
| Los Secretos         | Sau                  | Michael Jackson      | La Trinca            | Rick Astley          |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **All I Want for**   | **La Bicicleta**     | **Hijo de la Luna**  | **L'Estaca**         | **Qui n'ha begut**   |
| **Christmas Is You** |                      |                      |                      |                      |
|                      |                      |                      |                      |                      |
| Mariah Carey         | Carlos Vives &       | Mecano               | Lluís Llach          | Mishima              |
|                      | Shakira              |                      |                      |                      |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Como Camarón**     | **Al Mar!**          | **Smells Like Teen** | **19 Días y 500**    | **Son of Man**       |
|                      |                      | **Spirit**           | **Noches**           |                      |
|                      |                      |                      |                      |                      |
| Estopa               | Manel                | Nirvana              | Joaquín Sabina       | Phil Collins         |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 2

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Uptown Funk**      | **Every Breath You** | **Quan somrius**     | **Stayin' Alive**    | **S'ha acabat**      |
|                      | **Take**             |                      |                      |                      |
|                      |                      |                      |                      |                      |
| Mark Ronson ft.      | The Police           | Doctor Prats, Buhos  | Bee Gees             | Els Pets             |
| Bruno Mars           |                      | & Els Catarres       |                      |                      |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Sin Ti No Soy**    | **Take On Me**       | **La Flaca**         | **Corren**           | **Devuélveme a Mi**  |
| **Nada**             |                      |                      |                      | **Chica**            |
|                      |                      |                      |                      |                      |
| Amaral               | a-ha                 | Jarabe de Palo       | Gossos               | Hombres G            |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **En s'estiu**       | **Wonderwall**       | **Escuela de Calor** | **Zapatillas**       | **La Gavina**        |
|                      |                      |                      |                      |                      |
| Antònia Font         | Oasis                | Radio Futura         | El Canto del Loco    | Marina Rossell       |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 3

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Princesas**        | **Eye of the Tiger** | **Cadillac**         | **Hotel California** | **La Copa de la**    |
|                      |                      | **Solitario**        |                      | **Vida**             |
|                      |                      |                      |                      |                      |
| Pereza               | Survivor             | Loquillo             | Eagles               | Ricky Martin         |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Què volen**        | **Llença't**         | **Blinding Lights**  | **Alegria**          | **Livin' On a**      |
| **aquesta gent**     |                      |                      |                      | **Prayer**           |
|                      |                      |                      |                      |                      |
| Maria del Mar Bonet  | Lax'n'Busto          | The Weeknd           | Antònia Font         | Bon Jovi             |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Dancing Queen**    | **Caminando por la** | **El meu avi**       | **Soldadito**        | **Vaig aprendre**    |
|                      | **Vida**             |                      | **Marinero**         |                      |
|                      |                      |                      |                      |                      |
| ABBA                 | Melendi              | Port-Bo              | Fito y Fitipaldis    | Manu Guix            |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 4

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Sweet Child O'**   | **I Will Survive**   | **Músic de Carrer**  | **La Camisa Negra**  | **Boig per Tu**      |
| **Mine**             |                      |                      |                      |                      |
|                      |                      |                      |                      |                      |
| Guns N' Roses        | Gloria Gaynor        | Txarango             | Juanes               | Sau                  |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Rolling in the**   | **Pantalons curts**  | **Macarena**         | **Aserejé**          | **Mr. Brightside**   |
| **Deep**             |                      |                      |                      |                      |
|                      |                      |                      |                      |                      |
| Adele                | Els Pets             | Los Del Rio          | Las Ketchup          | The Killers          |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Rayando el Sol**   | **Si et quedes amb** | **Paraules d'Amor**  | **Don't Stop**       | **La Lola**          |
|                      | **mi**               |                      | **Believin'**        |                      |
|                      |                      |                      |                      |                      |
| Maná                 | Sopa de Cabra        | Joan Manuel Serrat   | Journey              | Café Quijano         |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 5

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Entre Dos**        | **Jenifer**          | **Shape of You**     | **Mil Calles**       | **L'Empordà**        |
| **Tierras**          |                      |                      | **Llevan Hacia Ti**  |                      |
|                      |                      |                      |                      |                      |
| Héroes del Silencio  | Els Catarres         | Ed Sheeran           | La Guardia           | Sopa de Cabra        |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **I Wanna Dance**    | **La gent que**      | **Benvolgut**        | **A Quién Le**       | **Africa**           |
| **with Somebody**    | **estimo**           |                      | **Importa**          |                      |
|                      |                      |                      |                      |                      |
| Whitney Houston      | Oques Grasses & Rita | Manel                | Alaska y Dinarama    | Toto                 |
|                      | Payés                |                      |                      |                      |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Insurrección**     | **Like a Prayer**    | **Al vent**          | **La Incondicional** | **Levitating**       |
|                      |                      |                      |                      |                      |
| El Último de la Fila | Madonna              | Raimon               | Luis Miguel          | Dua Lipa             |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 6

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Corren**           | **Hijo de la Luna**  | **Macarena**         | **Ja no ens passa**  | **Wake Me Up**       |
|                      |                      |                      |                      | **Before You Go-Go** |
|                      |                      |                      |                      |                      |
| Gossos               | Mecano               | Los Del Rio          | Els Amics de les     | Wham!                |
|                      |                      |                      | Arts                 |                      |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **País petit**       | **Mil Calles**       | **Shape of You**     | **Al vent**          | **La Flama**         |
|                      | **Llevan Hacia Ti**  |                      |                      |                      |
|                      |                      |                      |                      |                      |
| Lluís Llach          | La Guardia           | Ed Sheeran           | Raimon               | Obrint Pas           |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Y.M.C.A.**         | **Don't Stop**       | **Don't Stop Me**    | **Mediterráneo**     | **Me Gustas Tú**     |
|                      | **Believin'**        | **Now**              |                      |                      |
|                      |                      |                      |                      |                      |
| Village People       | Journey              | Queen                | Joan Manuel Serrat   | Manu Chao            |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 7

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Quan somrius**     | **Zapatillas**       | **La Chica de Ayer** | **Sultans of Swing** | **Blinding Lights**  |
|                      |                      |                      |                      |                      |
| Doctor Prats, Buhos  | El Canto del Loco    | Nacha Pop            | Dire Straits         | The Weeknd           |
| & Els Catarres       |                      |                      |                      |                      |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Pero a Tu Lado**   | **Like a Prayer**    | **Never Gonna Give** | **Músic de Carrer**  | **Don't Stop Me**    |
|                      |                      | **You Up**           |                      | **Now**              |
|                      |                      |                      |                      |                      |
| Los Secretos         | Madonna              | Rick Astley          | Txarango             | Queen                |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **La Incondicional** | **Camins**           | **Bon dia**          | **La Lola**          | **Vaig aprendre**    |
|                      |                      |                      |                      |                      |
| Luis Miguel          | Sopa de Cabra        | Els Pets             | Café Quijano         | Manu Guix            |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 8

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Princesas**        | **Levitating**       | **Mediterráneo**     | **Boig per Tu**      | **Rosas**            |
|                      |                      |                      |                      |                      |
| Pereza               | Dua Lipa             | Joan Manuel Serrat   | Sau                  | La Oreja de Van Gogh |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Envia'm un àngel** | **Si et quedes amb** | **Sweet Child O'**   | **Me Gustas Tú**     | **Girls Just Want**  |
|                      | **mi**               | **Mine**             |                      | **to Have Fun**      |
|                      |                      |                      |                      |                      |
| Sau                  | Sopa de Cabra        | Guns N' Roses        | Manu Chao            | Cyndi Lauper         |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **En s'estiu**       | **Y.M.C.A.**         | **All I Want for**   | **Llença't**         | **Rayando el Sol**   |
|                      |                      | **Christmas Is You** |                      |                      |
|                      |                      |                      |                      |                      |
| Antònia Font         | Village People       | Mariah Carey         | Lax'n'Busto          | Maná                 |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 9

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Ja no ens passa**  | **Son of Man**       | **I Will Survive**   | **La Camisa Negra**  | **Dancing Queen**    |
|                      |                      |                      |                      |                      |
| Els Amics de les     | Phil Collins         | Gloria Gaynor        | Juanes               | ABBA                 |
| Arts                 |                      |                      |                      |                      |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Rosas**            | **Rolling in the**   | **Qui n'ha begut**   | **L'Empordà**        | **Benvolgut**        |
|                      | **Deep**             |                      |                      |                      |
|                      |                      |                      |                      |                      |
| La Oreja de Van Gogh | Adele                | Mishima              | Sopa de Cabra        | Manel                |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Stayin' Alive**    | **Escuela de Calor** | **Sin Ti No Soy**    | **Paraules d'Amor**  | **La Bicicleta**     |
|                      |                      | **Nada**             |                      |                      |
|                      |                      |                      |                      |                      |
| Bee Gees             | Radio Futura         | Amaral               | Joan Manuel Serrat   | Carlos Vives &       |
|                      |                      |                      |                      | Shakira              |
+----------------------+----------------------+----------------------+----------------------+----------------------+

```{=typst}
#pagebreak()
```

# Cartró 10

+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Mr. Brightside**   | **Hotel California** | **Pantalons curts**  | **La Flama**         | **Take On Me**       |
|                      |                      |                      |                      |                      |
| The Killers          | Eagles               | Els Pets             | Obrint Pas           | a-ha                 |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **Every Breath You** | **Devuélveme a Mi**  | **Wake Me Up**       | **La Chica de Ayer** | **Bamboléo**         |
| **Take**             | **Chica**            | **Before You Go-Go** |                      |                      |
|                      |                      |                      |                      |                      |
| The Police           | Hombres G            | Wham!                | Nacha Pop            | Gipsy Kings          |
+----------------------+----------------------+----------------------+----------------------+----------------------+
| **L'Estaca**         | **La gent que**      | **Camins**           | **Cadillac**         | **Caminando por la** |
|                      | **estimo**           |                      | **Solitario**        | **Vida**             |
|                      |                      |                      |                      |                      |
| Lluís Llach          | Oques Grasses & Rita | Sopa de Cabra        | Loquillo             | Melendi              |
|                      | Payés                |                      |                      |                      |
+----------------------+----------------------+----------------------+----------------------+----------------------+
