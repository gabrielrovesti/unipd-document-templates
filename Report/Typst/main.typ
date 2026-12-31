#import "report.typ": *

#show: report.with(
  title: "Misura dell’accelerazione di gravità",
  subtitle: "Relazione di laboratorio",
  authors: ((name: "Nome Cognome", id: "1234567"), (name: "Nome Cognome", id: "7654321")),
  date: "15 gennaio 2027",
  course: "Fisica sperimentale",
  department: "Dipartimento di Fisica e Astronomia «Galileo Galilei»",
  abstract: [
    Descrivi in poche righe che cosa hai misurato, come e con quale risultato.
    I numeri di questo esempio sono inventati.
  ],
  // columns: 2, // per un testo su due colonne
)

= Obiettivo

Stimare $g$ dal periodo di un pendolo semplice di lunghezza $ell$, usando
$ T = 2 pi sqrt(ell / g) quad ==> quad g = (4 pi^2 ell) / T^2. $ <eq-g>

= Procedimento

+ Misurare la lunghezza del filo.
+ Cronometrare 20 oscillazioni, per ridurre l’errore di reazione.
+ Ripetere per ogni lunghezza e applicare l’@eq-g.

#warning[Mantieni l’ampiezza sotto i 10°, altrimenti la formula non vale.]

= Risultati

#figure(
  table(
    columns: (1fr,) * 4, align: right,
    table.header[$ell$ (m)][$T$ (s)][$g$ (m/s²)][$sigma_g$ (m/s²)],
    [0,500], [1,42], [9,79], [0,07],
    [0,750], [1,74], [9,78], [0,06],
    [1,000], [2,01], [9,77], [0,05],
  ),
  caption: [Valori di $g$ per tre lunghezze (dati di esempio).],
) <tab-g>

I valori in @tab-g sono compatibili tra loro entro l’incertezza.

= Conclusioni

Confronta il risultato con il valore atteso e discuti gli errori sistematici.
