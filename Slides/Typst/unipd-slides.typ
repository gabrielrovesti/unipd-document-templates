// UniPD slides, built on Touying (https://typst.app/universe/package/touying).
#import "@preview/touying:0.8.1": *
#import "unipd.typ": *

#let heading-font = unipd-fonts.heading

// Content slide: title on top, page number with the red rule at the bottom.
#let slide(title: auto, ..args) = touying-slide-wrapper(self => {
  let header(self) = {
    set align(bottom)
    set text(font: heading-font, size: 1.25em, weight: "semibold", fill: unipd-colors.red)
    if title == auto { utils.display-current-heading(level: self.slide-level, numbered: false) } else { title }
  }
  let footer(self) = {
    set align(horizon)
    set text(font: heading-font, size: 0.55em, fill: unipd-colors.grey)
    grid(
      columns: (auto, 1fr), column-gutter: 1.5em, align: (left, left) .map(a => a + horizon),
      unipd-folio(text(size: 1.1em, context utils.slide-counter.display())),
      [#self.info.short-title #if self.info.author != none [ · #self.info.author]],
    )
  }
  touying-slide(self: utils.merge-dicts(self, config-page(header: header, footer: footer)), ..args)
})

#let red-page(self, ..args) = utils.merge-dicts(
  self,
  config-common(freeze-slide-counter: true),
  config-page(header: none, footer: none, background: unipd-panel(), margin: (x: 18mm, y: 16mm)),
  ..args,
)

// Title slide: reads title, subtitle, author, date, institution from config-info.
#let title-slide(logo: true) = touying-slide-wrapper(self => touying-slide(self: red-page(self), {
  let info = self.info
  set text(font: heading-font, fill: white)
  set par(justify: false)
  if logo { unipd-logo(variant: "white", height: 24mm) }
  v(1fr)
  block(width: 85%, text(size: 1.9em, weight: "medium", info.title))
  if info.subtitle != none { block(width: 85%, above: 0.9em, text(size: 1.05em, info.subtitle)) }
  v(1.2fr)
  set text(size: 0.75em)
  strong(info.author)
  if info.institution != none [ \ #info.institution]
  if info.date != none [ \ #utils.display-info-date(self)]
}))

// Section divider, created by level-1 headings.
#let section-slide(level: 1, numbered: true, body) = touying-slide-wrapper(self => touying-slide(self: red-page(self), {
  set text(font: heading-font, fill: white)
  v(1fr)
  text(size: 1.7em, weight: "medium", utils.display-current-heading(level: level, numbered: numbered))
  v(1.4fr)
  body
}))

// One sentence, full screen.
#let focus-slide(body) = touying-slide-wrapper(self => touying-slide(self: red-page(self), {
  set text(font: heading-font, fill: white, size: 1.6em, weight: "medium")
  set par(justify: false)
  set align(horizon)
  body
}))

#let closing-slide(title: auto, logo: true, body) = touying-slide-wrapper(self => touying-slide(self: red-page(self), {
  set text(font: heading-font, fill: white)
  if logo { unipd-logo(variant: "white", height: 24mm) }
  v(1fr)
  text(size: 1.7em, weight: "medium", if title == auto { unipd-t("thanks") } else { title })
  v(1fr)
  set text(size: 0.8em)
  show link: set text(fill: white)
  body
}))

#let unipd-theme(aspect-ratio: "16-9", lang: "it", size: 20pt, ..args, body) = {
  show: unipd-base.with(lang: lang, size: size)
  set text(font: heading-font)
  set par(justify: false)
  show: touying-slides.with(
    config-page(
      ..utils.page-args-from-aspect-ratio(aspect-ratio),
      margin: (top: 35mm, bottom: 17mm, x: 18mm),
      header-ascent: 9mm, footer-descent: 3mm,
    ),
    config-common(zero-margin-header: false, zero-margin-footer: false, slide-fn: slide, new-section-slide-fn: section-slide),
    config-colors(primary: unipd-colors.red, neutral-darkest: unipd-colors.ink),
    ..args,
  )
  body
}
