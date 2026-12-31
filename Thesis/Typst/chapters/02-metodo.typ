#import "../thesis.typ": *

= Metodo <cap-metodo>

== Modello

La trasformata di Fourier inversa è
$ f(x) = integral_(-infinity)^infinity hat(f)(xi) e^(2 pi i xi x) dif xi. $ <eq-fourier>
L’@eq-fourier è numerata all’interno del capitolo.

#definition(title: "Funzione integrabile")[
  Una funzione misurabile $f$ è integrabile se $integral abs(f) dif mu < infinity$.
]

== Risultati

#figure(
  table(
    columns: 4, align: (left, right, right, right),
    table.header[Parametro][Minimo][Massimo][Media],
    [A], [10,5], [45,2], [27,8],
    [B], [0,12], [0,89], [0,54],
    [C], [42], [128], [86],
  ),
  caption: [Statistiche principali (valori di esempio).],
) <tab-stat>

#figure(
  image("../figures/schema.svg", width: 85%, alt: "Tre fasi in sequenza: raccolta, analisi, verifica"),
  caption: [Fasi del lavoro.],
) <fig-schema>

La @tab-stat riporta i dati e la @fig-schema riassume il procedimento.
