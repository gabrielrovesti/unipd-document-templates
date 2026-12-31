#import "poster.typ": *

#show: poster.with(
  title: "Un titolo che dice il risultato",
  authors: "Nome Cognome, Nome Cognome",
  affiliation: "Dipartimento di Ingegneria dell’informazione",
  contact: "nome.cognome@unipd.it",
  event: "Nome del convegno, Padova 2027",
  // paper: "a1", size: 31pt,
)

#poster-key[Scrivi qui, in una frase, ciò che chi passa deve ricordare.]

#poster-block[Problema][
  Che cosa non si sapeva, e perché conta. Tre o quattro righe bastano: il poster
  avvia una conversazione, non sostituisce l’articolo.

  - Prima osservazione
  - Seconda osservazione
  - Terza osservazione
]

#poster-block[Metodo][
  #figure(
    image("figures/schema.svg", width: 100%, alt: "Tre fasi in sequenza: raccolta, analisi, verifica"),
    caption: [Fasi del lavoro.],
  )
  Il modello minimizza
  $ cal(L)(theta) = 1/n sum_(i=1)^n (y_i - f_theta (x_i))^2 + lambda norm(theta)^2. $
]

#colbreak()

#poster-block[Risultati][
  #figure(
    table(
      columns: (1fr, auto, auto), align: (left, right, right),
      table.header[Metodo][Accuratezza][Tempo (s)],
      [Riferimento], [0,71], [12,4],
      [*Proposto*], [*0,88*], [*9,1*],
    ),
    caption: [Confronto su dati di esempio.],
  )
  #figure(
    image("figures/results.svg", width: 100%, alt: "Accuratezza: riferimento 0,71, senza filtro 0,79, proposto 0,88"),
    caption: [Il metodo proposto è il più accurato.],
  )
  Descrivi la differenza principale e quanto è solida.
]

#poster-block[Conclusioni][
  + Primo risultato.
  + Secondo risultato.
  + Limite principale e prossimo passo.
]

#poster-block[Riferimenti][
  #set text(size: 0.8em)
  N. Cognome, «Titolo dell’articolo», _Rivista_, 2026.
]
