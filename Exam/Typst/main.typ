#import "exam.typ": *

// typst compile main.typ
// typst compile --input solutions=true main.typ soluzioni.pdf
#show: exam.with(
  course: "Analisi matematica 1",
  title: "Primo appello",
  date: "25 gennaio 2027",
  duration: "2 ore",
  department: "Dipartimento di Matematica «Tullio Levi-Civita»",
  instructions: [Motiva ogni risposta. Non sono ammessi appunti né calcolatrici.],
  solutions: sys.inputs.at("solutions", default: "false") == "true",
)

#exercise(title: "Limiti", points: 8)[
  Calcola $ lim_(x -> 0) (sin(3x) - 3x) / x^3. $
]
#solution(space: 5cm)[
  Dallo sviluppo $sin t = t - t^3 / 6 + o(t^3)$ con $t = 3x$ si ottiene $-27/6 = -9/2$.
]

#exercise(title: "Integrali", points: 10)[
  Considera $f(x) = x e^(-x)$.
  + Trova una primitiva di $f$.
  + Calcola $integral_0^infinity f(x) dif x$.
]
#solution(space: 6cm)[
  Per parti, una primitiva è $-(x + 1) e^(-x)$; l’integrale vale $1$.
]

#exercise(title: "Serie", points: 12)[
  Studia la convergenza di $sum_(n=1)^infinity (-1)^n / sqrt(n)$, semplice e assoluta.
]
#solution(space: 6cm)[
  Converge per il criterio di Leibniz; non converge assolutamente, perché $sum n^(-1/2)$ diverge.
]
