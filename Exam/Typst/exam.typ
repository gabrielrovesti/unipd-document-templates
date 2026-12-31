// UniPD exam sheet: student box, points table, optional solutions.
#import "unipd.typ": *

#let show-solutions = state("unipd-solutions", false)
#let points = state("unipd-points", ())

#let pt-label(n) = [#n #unipd-t(if n == 1 { "point" } else { "points" })]

#let exercise(title: none, points: 0, body) = {
  counter("unipd-exercise").step()
  state("unipd-points", ()).update(p => p + (points,))
  block(above: 1.8em, below: 0.8em, sticky: true, grid(
    columns: (1fr, auto),
    text(font: unipd-fonts.heading, weight: "bold", fill: unipd-colors.red,
      [#unipd-t("exercise") #context counter("unipd-exercise").display()#if title != none [ · #title]]),
    text(font: unipd-fonts.heading, size: 0.85em, fill: unipd-colors.grey-dark, pt-label(points)),
  ))
  body
}

// Leaves `space` blank on the student copy, prints the answer on the solved one.
#let solution(space: 4cm, body) = context {
  if show-solutions.get() {
    unipd-callout(unipd-t("solution"), body)
  } else { v(space) }
}

#let exam(
  title: none, course: none, department: none, date: none, duration: none,
  instructions: none, solutions: false, lang: "it", logo: true, body,
) = {
  set document(title: title)
  show: unipd-base.with(lang: lang)
  show-solutions.update(solutions)
  set enum(numbering: "a)")
  set math.equation(numbering: none)
  set page(
    paper: "a4", margin: (x: 22mm, top: 20mm, bottom: 24mm),
    footer: context unipd-folio([#counter(page).display() / #counter(page).final().first()]),
  )
  {
    set text(font: unipd-fonts.heading)
    set par(justify: false)
    grid(
      columns: (auto, 1fr), align: (left + horizon, right + horizon),
      if logo { unipd-logo(height: 16mm) },
      text(size: 8.5pt, fill: unipd-colors.grey-dark, department),
    )
    line(length: 100%, stroke: 0.6pt + unipd-colors.red)
    block(above: 5mm, text(size: 18pt, weight: "bold", fill: unipd-colors.red,
      [#course#if solutions [ — #unipd-t("solution")]]))
    text(size: 10pt, [#title · #date#if duration != none [ · #unipd-t("duration"): #duration]])
    v(2mm)
    let field(key, w: 100%) = box(width: w, stroke: (bottom: 0.5pt + unipd-colors.grey), inset: (bottom: 3pt),
      text(size: 9pt, fill: unipd-colors.grey-dark, [#unipd-t(key):]))
    grid(columns: (2fr, 1fr), column-gutter: 8mm, field("name"), field("student-id"))
    v(2mm)
    context {
      let p = points.final()
      set text(size: 9pt)
      align(right, table(
        columns: p.len() + 2, align: center,
        table.header(unipd-t("exercise"), ..range(1, p.len() + 1).map(str), unipd-t("total")),
        unipd-t("max-points"), ..p.map(str), str(p.sum(default: 0)),
        unipd-t("grade"), ..p.map(_ => []), [],
      ))
    }
  }
  if instructions != none { note(instructions) }
  body
}
