// UniPD notes and handouts: red cover, contents, running header.
#import "unipd.typ": *

#let unipd-cover(
  title: none, subtitle: none, author: none, date: none,
  course: none, department: none, teacher: none,
) = page(margin: 0pt, header: none, footer: none, background: unipd-panel(), {
  set text(font: unipd-fonts.heading, fill: white)
  set par(justify: false)
  pad(x: 25mm, top: 28mm, bottom: 25mm, {
    unipd-logo(variant: "white", height: 24mm)
    v(36mm)
    block(width: 100%, text(size: 30pt, weight: "medium", hyphenate: false, title))
    if subtitle != none { block(width: 80%, above: 8mm, text(size: 14pt, subtitle)) }
    v(8mm)
    if author != none { text(size: 12pt, author); linebreak() }
    if date != none { text(size: 10pt, date) }
    v(1fr)
    set text(size: 10pt)
    if course != none { strong(course); linebreak() }
    if teacher != none [#unipd-t("teacher"): #teacher #linebreak()]
    department
  })
})

#let unipd-doc(
  title: none, subtitle: none, author: none, date: none,
  course: none, department: none, teacher: none,
  abstract: none, keywords: none,
  show-cover: true, table-of-contents: true,
  list-of-figures: false, list-of-tables: false,
  lang: "it", paper-size: "a4",
  body,
) = {
  set document(title: title, author: if author == none { () } else { author })
  show: unipd-base.with(lang: lang)
  set heading(numbering: "1.1")
  set page(
    paper: paper-size,
    margin: (top: 28mm, bottom: 26mm, x: 27mm),
    header: context {
      set text(font: unipd-fonts.heading, size: 8pt, fill: unipd-colors.grey)
      // no running header on pages that open a chapter
      let opens = query(heading.where(level: 1)).any(h => h.location().page() == here().page())
      if not opens [#title #h(1fr) #course]
    },
    footer: context unipd-folio(counter(page).display("1")),
  )

  if show-cover {
    unipd-cover(title: title, subtitle: subtitle, author: author, date: date,
      course: course, department: department, teacher: teacher)
    counter(page).update(1)
  }
  if abstract != none {
    heading(numbering: none, outlined: false, unipd-t("abstract", lang: lang))
    abstract
    if keywords != none [ #parbreak() *#unipd-t("keywords"):* #keywords ]
  }
  if table-of-contents { outline(title: unipd-t("contents", lang: lang), indent: auto) }
  if list-of-figures { outline(title: unipd-t("figures", lang: lang), target: figure.where(kind: image)) }
  if list-of-tables { outline(title: unipd-t("tables", lang: lang), target: figure.where(kind: table)) }
  if table-of-contents or abstract != none { pagebreak(weak: true) }

  body
}
