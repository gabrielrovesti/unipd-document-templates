#import "@preview/touying:0.8.1": *
#import "unipd-slides.typ": *

#show: unipd-theme.with(
  aspect-ratio: "16-9", // oppure "4-3"
  lang: "it",
  config-info(
    title: [Titolo della presentazione],
    short-title: [Titolo breve],
    subtitle: [Sottotitolo facoltativo],
    author: [Nome Cognome],
    institution: [Dipartimento di Matematica «Tullio Levi-Civita»],
    date: [15 gennaio 2027],
  ),
)

#title-slide()

== Indice

#components.adaptive-columns(outline(title: none, depth: 1))

= Contesto

== Una slide, un’idea

- Il titolo dice la conclusione, non l’argomento
- Tre punti al massimo #pause
- Questo compare al secondo clic

#pause

#note[Usa `#pause` tra un passaggio e l’altro.]

== Due colonne

#slide(composer: (1fr, 1fr))[
  *Prima*

  - Quattro rossi diversi
  - Sigillo del 2006
][
  *Dopo*

  - Un solo rosso, `#B20E10`
  - Logo del 2026
]

= Contenuti

== Formule e riquadri

#definition(title: "Minimi quadrati")[
  $ hat(beta) = op("arg min", limits: #true)_beta norm(y - X beta)^2 $
]

#warning[Una formula per slide è già tanto.]

== Codice

```python
def fibonacci(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

== Tabelle

#align(center, table(
  columns: 3, align: (left, right, right),
  table.header[Metodo][Accuratezza][Tempo (s)],
  [Riferimento], [0,71], [12,4],
  [*Proposto*], [*0,88*], [*9,1*],
))

#focus-slide[La frase che il pubblico deve ricordare.]

#closing-slide[
  Nome Cognome \
  #link("mailto:nome.cognome@studenti.unipd.it")
]
