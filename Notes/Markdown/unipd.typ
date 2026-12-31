// UniPD core for Typst — palette, fonts, logo, covers, callouts.
// Master copy: brand/unipd.typ. The copies next to each template are written
// by tools/sync.py: edit the master, not the copies.

// BEGIN TOKENS
#let unipd-colors = (
  red: rgb("#B20E10"),
  black: rgb("#000000"),
  red-dark: rgb("#75000F"),
  red-tint: rgb("#F8E8EC"),
  ink: rgb("#1D1D1D"),
  grey-dark: rgb("#4A4A49"),
  grey: rgb("#6B6B6A"),
  grey-line: rgb("#D2D2D1"),
  grey-tint: rgb("#F5F5F5"),
)
// END TOKENS

#let unipd-fonts = (
  heading: ("Inter", "Arial"),
  body: "Libertinus Serif", // embedded in the Typst compiler
  mono: "DejaVu Sans Mono", // embedded in the Typst compiler
)

// Interface strings. Add a language by adding a key.
#let unipd-strings = (
  it: (
    university: "Università degli Studi di Padova",
    contents: "Indice", figures: "Elenco delle figure", tables: "Elenco delle tabelle",
    listings: "Elenco dei listati",
    abstract: "Sommario", keywords: "Parole chiave", bibliography: "Bibliografia",
    acknowledgements: "Ringraziamenti", chapter: "Capitolo", appendix: "Appendice",
    supervisor: "Relatrice/Relatore", cosupervisor: "Correlatrice/Correlatore", candidate: "Laureanda/o",
    student-id: "Matricola", academic-year: "Anno accademico", teacher: "Docente",
    definition: "Definizione", theorem: "Teorema", lemma: "Lemma", example: "Esempio",
    note: "Nota", warning: "Attenzione", proof: "Dimostrazione", exercise: "Esercizio",
    solution: "Soluzione", points: "punti", point: "punto", max-points: "Punti", total: "Totale",
    name: "Nome e cognome", grade: "Voto", duration: "Durata", thanks: "Grazie per l’attenzione",
  ),
  en: (
    university: "University of Padua",
    contents: "Contents", figures: "List of figures", tables: "List of tables",
    listings: "List of listings",
    abstract: "Abstract", keywords: "Keywords", bibliography: "Bibliography",
    acknowledgements: "Acknowledgements", chapter: "Chapter", appendix: "Appendix",
    supervisor: "Supervisor", cosupervisor: "Co-supervisor", candidate: "Candidate",
    student-id: "Student ID", academic-year: "Academic year", teacher: "Lecturer",
    definition: "Definition", theorem: "Theorem", lemma: "Lemma", example: "Example",
    note: "Note", warning: "Warning", proof: "Proof", exercise: "Exercise",
    solution: "Solution", points: "points", point: "point", max-points: "Points", total: "Total",
    name: "Full name", grade: "Grade", duration: "Duration", thanks: "Thank you",
  ),
)
// Pass `lang` in headings: a plain string, unlike `context`, works as a PDF bookmark.
#let unipd-t(key, lang: auto) = {
  let pick(l) = unipd-strings.at(l, default: unipd-strings.en).at(key)
  if lang == auto { context pick(text.lang) } else { pick(lang) }
}

// ---------------------------------------------------------------- logo ---
// The official logo, whole and undistorted. The guidelines set a minimum
// height of 12 mm in print, so smaller sizes are refused.
#let unipd-logo(variant: "red", height: 18mm) = {
  assert(variant in ("red", "white", "black"), message: "logo variant: red, white or black")
  let file = (
    red: "assets/unipd-logo.svg",
    white: "assets/unipd-logo-white.svg",
    black: "assets/unipd-logo-black.svg",
  ).at(variant)
  context {
    assert(height.to-absolute() >= 12mm, message: "the logo guidelines forbid heights below 12 mm")
    image(file, height: height, alt: "Università di Padova")
  }
}

// ----------------------------------------------------------- red panel ---
// Red gradient with fine construction lines (circle, axes, niche), to be used
// as a page background or a band. The drawing is this project's own.
#let unipd-panel(width: 100%, height: 100%) = block(
  width: width, height: height, clip: true, spacing: 0pt,
  fill: gradient.linear(unipd-colors.red, unipd-colors.red-dark, angle: 25deg),
  align(top + left, layout(size => {
    let r = calc.max(size.width, size.height) * 0.42
    let cx = size.width - r * 0.55
    let cy = size.height * 0.62
    let s = 0.6pt + white.transparentize(80%)
    let at(dx, dy, it) = place(top + left, dx: dx, dy: dy, it)
    for k in (1.0, 0.8, 0.42) {
      at(cx - r * k, cy - r * k, circle(radius: r * k, stroke: s))
    }
    for k in (-0.42, 0.0, 0.42) {
      // start below the logo, whose clear space must stay empty
      let top = calc.max(0pt, cy - r * 0.8)
      at(cx + r * k, top, line(length: size.height - top, angle: 90deg, stroke: s))
    }
    for k in (-0.8, 0.42) {
      at(0pt, cy + r * k, line(length: size.width, stroke: s))
    }
  })),
)

// ---------------------------------------------------------- page number ---
// Thin red rule with the number beside it, as in the official guidelines.
#let unipd-folio(body) = stack(
  dir: ltr, spacing: 7pt,
  line(length: 16pt, angle: 90deg, stroke: 0.6pt + unipd-colors.red),
  text(font: unipd-fonts.heading, size: 8pt, fill: unipd-colors.grey, body),
)

// ------------------------------------------------------------ callouts ---
// Told apart by their label, not only by colour.
#let unipd-callout(label, title: none, tone: "plain", body) = block(
  width: 100%, breakable: true,
  inset: (x: 12pt, y: 10pt),
  fill: if tone == "alert" { unipd-colors.red-tint } else { unipd-colors.grey-tint },
  stroke: (left: 2pt + if tone == "quiet" { unipd-colors.grey } else { unipd-colors.red }),
  {
    text(font: unipd-fonts.heading, size: 0.85em, weight: "bold",
      fill: if tone == "quiet" { unipd-colors.grey-dark } else { unipd-colors.red }, label)
    if title != none {
      text(font: unipd-fonts.heading, size: 0.85em, weight: "semibold", [ · #title])
    }
    parbreak()
    body
  },
)
#let unipd-numbered(key) = (title: none, body) => {
  let c = counter("unipd-" + key)
  c.step()
  unipd-callout([#unipd-t(key) #context c.display()], title: title, body)
}
#let definition = unipd-numbered("definition")
#let theorem = unipd-numbered("theorem")
#let lemma = unipd-numbered("lemma")
#let example = unipd-numbered("example")
#let note(title: none, body) = unipd-callout(unipd-t("note"), title: title, tone: "quiet", body)
#let warning(title: none, body) = unipd-callout(unipd-t("warning"), title: title, tone: "alert", body)
#let proof(body) = block(width: 100%)[_#unipd-t("proof")._ #body #h(1fr) $square$]

// ---------------------------------------------------------- base rules ---
#let unipd-base(lang: "it", size: 11pt, body) = {
  set text(font: unipd-fonts.body, size: size, lang: lang, fill: unipd-colors.ink)
  set par(justify: true, leading: 0.68em, spacing: 1.05em)
  set list(marker: ([•], [–], [·]), indent: 0.4em)
  set enum(indent: 0.4em)
  show heading: set text(font: unipd-fonts.heading, weight: "semibold", hyphenate: false)
  show heading: set par(justify: false)
  show heading: set block(above: 1.7em, below: 0.85em)
  show heading.where(level: 1): set text(size: 1.55em, fill: unipd-colors.red)
  show heading.where(level: 2): set text(size: 1.2em)
  show heading.where(level: 3): set text(size: 1.02em, fill: unipd-colors.grey-dark)

  show link: set text(fill: unipd-colors.red)
  show ref: set text(fill: unipd-colors.red)

  show raw: set text(font: unipd-fonts.mono, size: 0.92em)
  show raw.where(block: true): it => block(
    width: 100%, fill: unipd-colors.grey-tint, inset: 10pt,
    stroke: (left: 2pt + unipd-colors.grey-line), breakable: true,
    { set align(left); set par(justify: false, leading: 0.55em); it },
  )

  set table(
    stroke: (_, y) => (
      top: if y == 0 { 1pt + unipd-colors.red } else if y == 1 { 0.6pt + unipd-colors.red } else { 0.4pt + unipd-colors.grey-line },
      bottom: 0.6pt + unipd-colors.grey-line,
    ),
    inset: (x: 0.7em, y: 0.55em),
  )
  show table: set par(justify: false)
  show table.cell.where(y: 0): set text(font: unipd-fonts.heading, size: 0.88em, weight: "semibold")

  set figure(gap: 0.9em)
  show figure: set block(breakable: false, above: 1.6em, below: 1.6em)
  show figure.where(kind: table): set figure.caption(position: top)
  show figure.caption: it => block(width: 88%, {
    set text(size: 0.88em, fill: unipd-colors.grey-dark)
    set par(justify: false)
    text(font: unipd-fonts.heading, weight: "semibold", fill: unipd-colors.red,
      size: 0.92em, [#it.supplement #context it.counter.display(it.numbering)])
    h(0.6em)
    it.body
  })
  set math.equation(numbering: "(1)")
  show math.equation: set text(font: "New Computer Modern Math")

  show outline.entry.where(level: 1): set text(weight: "semibold")
  show outline.entry.where(level: 1): set block(above: 1.1em)
  body
}
