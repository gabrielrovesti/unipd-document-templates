// UniPD conference poster. A0 portrait by default; any Typst paper size works.
#import "unipd.typ": *

#let poster-block(title, body) = block(width: 100%, above: 0pt, below: 1.5em, breakable: false, {
  block(width: 100%, below: 0.7em, stroke: (bottom: 2pt + unipd-colors.red), inset: (bottom: 0.35em),
    text(font: unipd-fonts.heading, size: 1.3em, weight: "bold", fill: unipd-colors.red, title))
  body
})

// The one sentence a passer-by should remember.
#let poster-key(body) = block(width: 100%, below: 1.5em, fill: unipd-colors.red, inset: 1.1em, {
  set text(font: unipd-fonts.heading, size: 1.4em, weight: "semibold", fill: white)
  set par(justify: false)
  body
})

#let poster(
  title: none, authors: none, affiliation: none, contact: none, event: none,
  paper: "a0", flipped: false, columns: 2, size: 44pt, lang: "it", logo: true, body,
) = {
  set document(title: title)
  show: unipd-base.with(lang: lang, size: size)
  set page(paper: paper, flipped: flipped, margin: 0pt)
  set par(justify: false)
  show table: set text(size: 0.95em)
  let m = 1.7em

  grid(
    rows: (auto, 1fr, auto),
    block(width: 100%, {
      layout(space => {
        let head = pad(x: m, y: m * 0.9, {
          set text(font: unipd-fonts.heading, fill: white)
          if logo { unipd-logo(variant: "white", height: 4.2em) }
          block(above: 1.6em, width: 88%, text(size: 2.7em, weight: "bold", hyphenate: false, title))
          block(above: 1em, text(size: 1.15em, authors))
          block(above: 0.6em, text(size: 0.9em, affiliation))
        })
        let h = measure(block(width: space.width, head)).height
        place(top + left, unipd-panel(height: h))
        block(width: space.width, head)
      })
    }),
    pad(x: m, top: m, std.columns(columns, gutter: m, body)),
    block(width: 100%, fill: unipd-colors.grey-tint, inset: (x: m, y: 0.7em),
      text(font: unipd-fonts.heading, size: 0.75em, fill: unipd-colors.grey-dark, [#contact #h(1fr) #event])),
  )
}
