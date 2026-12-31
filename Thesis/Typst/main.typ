#import "thesis.typ": *

#show: thesis.with(
  title: "Titolo della tesi",
  subtitle: "Sottotitolo facoltativo",
  author: "Nome Cognome",
  student-id: "1234567",
  supervisor: "Prof. Nome Cognome",
  // cosupervisor: "Dott. Nome Cognome",
  department: "Dipartimento di Matematica «Tullio Levi-Civita»",
  degree: "Corso di laurea magistrale in Informatica",
  academic-year: "2026/2027",
  dedication: [A chi legge.],
  abstract: [
    Riassumi in una pagina il problema, il metodo, i risultati e le conclusioni.
    Il sommario si legge da solo: evita citazioni e sigle non spiegate.
  ],
  acknowledgements: [Ringrazia qui chi ti ha aiutato.],
  keywords: ("parola chiave 1", "parola chiave 2"),
  bibliography: bibliography("refs.bib"),
  lang: "it", // "en" for a thesis in English
)

#include "chapters/01-introduzione.typ"
#include "chapters/02-metodo.typ"

#show: appendix
#include "chapters/a-dettagli.typ"
