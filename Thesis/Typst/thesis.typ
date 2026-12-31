// UniPD thesis: title page, front matter in roman numerals, numbered chapters.
#import "unipd.typ": *

#let title-page(
  title: none, subtitle: none, author: none, student-id: none,
  supervisor: none, cosupervisor: none,
  department: none, degree: none, academic-year: none, logo: true,
) = page(margin: 28mm, header: none, footer: none, {
  set text(font: unipd-fonts.heading)
  set par(justify: false)
  set align(center)
  if logo { unipd-logo(height: 26mm); v(12mm) }
  text(size: 13pt, unipd-t("university"))
  v(1mm)
  text(size: 10.5pt, fill: unipd-colors.grey-dark, [#department \ #degree])
  v(1fr)
  text(size: 24pt, weight: "bold", fill: unipd-colors.red, hyphenate: false, title)
  if subtitle != none { block(above: 7mm, text(size: 14pt, fill: unipd-colors.grey-dark, subtitle)) }
  v(2fr)
  let person(key, value) = {
    text(size: 9pt, fill: unipd-colors.grey, unipd-t(key))
    linebreak()
    value
  }
  grid(
    columns: (1fr, 1fr), align: (left, right),
    {
      person("supervisor", supervisor)
      if cosupervisor != none { parbreak(); person("cosupervisor", cosupervisor) }
    },
    {
      person("candidate", author)
      if student-id != none { linebreak(); text(size: 9pt, [#unipd-t("student-id") #student-id]) }
    },
  )
  v(14mm)
  line(length: 100%, stroke: 0.6pt + unipd-colors.red)
  text(size: 9.5pt, [#unipd-t("academic-year") #academic-year])
})

#let thesis(
  title: none, subtitle: none, author: none, student-id: none,
  supervisor: none, cosupervisor: none,
  department: none, degree: none, academic-year: none,
  dedication: none, abstract: none, acknowledgements: none, keywords: (),
  bibliography: none,
  lang: "it",
  logo: true, // set to false if you are not allowed to use the logo
  two-sided: false, // true for print: chapters open on a right-hand page
  list-of-figures: true, list-of-tables: true,
  body,
) = {
  set document(title: title, author: author, keywords: keywords)
  show: unipd-base.with(lang: lang)
  let open = pagebreak(weak: true, to: if two-sided { "odd" })

  set page(
    paper: "a4",
    margin: if two-sided { (inside: 32mm, outside: 24mm, y: 28mm) } else { (x: 28mm, y: 28mm) },
  )
  set heading(numbering: "1.1", supplement: none)
  // figures, tables and equations are numbered within the chapter
  let within(n, pattern) = numbering(pattern, counter(heading).get().first(), n)
  set figure(numbering: n => within(n, "1.1"))
  set math.equation(numbering: n => within(n, "(1.1)"))

  show heading.where(level: 1): it => {
    open
    for kind in (image, table, raw) { counter(figure.where(kind: kind)).update(0) }
    counter(math.equation).update(0)
    block(above: 0pt, below: 12mm, {
      if it.numbering != none {
        text(size: 10pt, weight: "regular", fill: unipd-colors.grey,
          [#it.supplement #counter(heading).display(it.numbering)])
        v(-1mm)
      }
      text(size: 24pt, weight: "bold", fill: unipd-colors.red, it.body)
    })
  }

  title-page(
    title: title, subtitle: subtitle, author: author, student-id: student-id,
    supervisor: supervisor, cosupervisor: cosupervisor, department: department,
    degree: degree, academic-year: academic-year, logo: logo,
  )

  // front matter
  set page(footer: context unipd-folio(counter(page).display("i")))
  counter(page).update(1)
  if dedication != none {
    open
    v(1fr); align(right, emph(dedication)); v(3fr)
  }
  {
    set heading(numbering: none, outlined: false)
    if abstract != none { heading(unipd-t("abstract", lang: lang)); abstract }
    if acknowledgements != none { heading(unipd-t("acknowledgements", lang: lang)); acknowledgements }
    outline(title: unipd-t("contents", lang: lang), indent: auto, depth: 3)
    if list-of-figures { outline(title: unipd-t("figures", lang: lang), target: figure.where(kind: image)) }
    if list-of-tables { outline(title: unipd-t("tables", lang: lang), target: figure.where(kind: table)) }
  }

  // main matter
  open
  set page(
    footer: context unipd-folio(counter(page).display("1")),
    header: context {
      let here-page = here().page()
      let chapters = query(heading.where(level: 1))
      if chapters.any(h => h.location().page() == here-page) { return }
      let past = chapters.filter(h => h.location().page() < here-page)
      if past.len() == 0 { return }
      set text(font: unipd-fonts.heading, size: 8pt, fill: unipd-colors.grey)
      past.last().body
    },
  )
  counter(page).update(1)
  {
    show heading.where(level: 1): set heading(supplement: unipd-t("chapter"))
    body
  }
  if bibliography != none {
    set std.bibliography(title: unipd-t("bibliography", lang: lang), style: "ieee")
    bibliography
  }
}

// #show: appendix — chapters become Appendix A, B, ...
#let appendix(body) = {
  counter(heading).update(0)
  set heading(numbering: "A.1")
  show heading.where(level: 1): set heading(supplement: unipd-t("appendix"))
  let within(n, pattern) = numbering(pattern, counter(heading).get().first(), n)
  set figure(numbering: n => within(n, "A.1"))
  set math.equation(numbering: n => within(n, "(A.1)"))
  body
}
