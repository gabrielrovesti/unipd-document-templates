// UniPD report: compact heading, no cover. For homework, lab reports, projects.
#import "unipd.typ": *

#let masthead(title: none, subtitle: none, authors: (), date: none, course: none, department: none, logo: true) = {
  set par(justify: false)
  set text(font: unipd-fonts.heading)
  grid(
    columns: (auto, 1fr), align: (left + horizon, right + horizon),
    if logo { unipd-logo(height: 16mm) },
    text(size: 8.5pt, fill: unipd-colors.grey-dark, [*#course* \ #department]),
  )
  v(1mm)
  line(length: 100%, stroke: 0.6pt + unipd-colors.red)
  v(3mm)
  block(text(size: 21pt, weight: "bold", fill: unipd-colors.red, hyphenate: false, title))
  if subtitle != none { block(text(size: 12pt, fill: unipd-colors.grey-dark, subtitle)) }
  // authors: names, or (name: .., id: ..)
  let who = authors.map(a => if type(a) == dictionary [#a.name (#a.id)] else [#a])
  grid(columns: (1fr, auto), column-gutter: 10mm, text(size: 9.5pt, who.join(", ")), text(size: 9.5pt, date))
  v(5mm)
}

#let report(
  title: none, subtitle: none, authors: (), date: none, course: none, department: none,
  abstract: none, lang: "it", logo: true, columns: 1,
  body,
) = {
  set document(title: title, author: authors.map(a => if type(a) == dictionary { a.name } else { a }))
  show: unipd-base.with(lang: lang, size: 10.5pt)
  set heading(numbering: "1.1")
  show heading.where(level: 1): set text(size: 0.88em)
  set page(
    paper: "a4", margin: (x: 24mm, top: 22mm, bottom: 24mm), columns: columns,
    footer: context unipd-folio([#counter(page).display() / #counter(page).final().first()]),
  )
  place(top, scope: "parent", float: true, clearance: 8mm, {
    masthead(title: title, subtitle: subtitle, authors: authors, date: date,
      course: course, department: department, logo: logo)
    if abstract != none {
      block(width: 100%, inset: (x: 12pt, y: 10pt), fill: unipd-colors.grey-tint, {
        text(font: unipd-fonts.heading, size: 0.85em, weight: "bold", unipd-t("abstract"))
        parbreak()
        abstract
      })
    }
  })
  body
}
