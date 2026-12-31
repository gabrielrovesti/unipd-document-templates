#import "unipd-doc.typ": *

#show: unipd-doc.with(
  title: "Metodi per l’analisi dei dati",
  subtitle: "Appunti delle lezioni",
  author: "Nome Cognome",
  date: "Anno accademico 2026/2027",
  course: "Analisi dei dati",
  teacher: "Prof. Nome Cognome",
  department: "Dipartimento di Matematica «Tullio Levi-Civita»",
  abstract: [
    Questo documento mostra gli elementi del modello: titoli, riquadri, formule,
    tabelle, codice e bibliografia. Sostituisci il testo con i tuoi appunti.
  ],
  keywords: "regressione, minimi quadrati, validazione",
  lang: "it", // "en" per l'inglese
)

= Regressione lineare

== Il modello

Dati $n$ punti $(x_i, y_i)$, cerchiamo la retta che minimizza la somma dei quadrati
degli scarti. Il criterio risale a Legendre e Gauss @stigler1981.

#definition(title: "Minimi quadrati")[
  Lo stimatore dei minimi quadrati è il vettore $hat(beta)$ che risolve
  $ hat(beta) = op("arg min", limits: #true)_(beta in RR^p) norm(y - X beta)^2. $ <eq-ols>
]

Se $X$ ha rango pieno, la soluzione di @eq-ols è unica.

#theorem(title: "Equazioni normali")[
  Se $X^top X$ è invertibile, allora $hat(beta) = (X^top X)^(-1) X^top y$.
]
#proof[
  Il gradiente di $norm(y - X beta)^2$ è $-2 X^top (y - X beta)$; ponendolo uguale
  a zero si ottiene la tesi.
]

#example[
  Con i punti $(0, 1)$, $(1, 3)$ e $(2, 5)$ la retta è $y = 2x + 1$ e gli scarti sono nulli.
]

#warning(title: "Condizionamento")[
  Non invertire $X^top X$ al calcolatore: usa una fattorizzazione QR.
]

== Implementazione

#figure(
  ```python
  import numpy as np

  def ols(X, y):
      """Minimi quadrati tramite fattorizzazione QR."""
      Q, R = np.linalg.qr(X)
      return np.linalg.solve(R, Q.T @ y)
  ```,
  kind: raw, supplement: [Listato],
  caption: [Stima dei coefficienti.],
)

= Confronto tra metodi

La @tab-metodi riassume i costi computazionali @golub2013.

#figure(
  table(
    columns: (auto, auto, 1fr), align: (left, left, left),
    table.header[Metodo][Costo][Quando usarlo],
    [Equazioni normali], [$O(n p^2)$], [Problemi piccoli e ben condizionati],
    [QR], [$O(n p^2)$], [Scelta predefinita],
    [Gradiente stocastico], [$O(p)$ per passo], [Dati che non stanno in memoria],
  ),
  caption: [Metodi per la regressione lineare.],
) <tab-metodi>

#note[
  I tre livelli di titolo usano `=`, `==` e `===`. I riquadri disponibili sono
  `definition`, `theorem`, `lemma`, `example`, `note` e `warning`.
]

== Validazione

+ Dividi i dati in insieme di addestramento e di verifica.
+ Stima $hat(beta)$ sul primo.
+ Misura l’errore sul secondo.

#bibliography("refs.bib", title: "Bibliografia", style: "ieee")
