// Pandoc template: turns notes.md into the same document as Notes/Typst.
#import "unipd-doc.typ": *
#let horizontalrule = line(length: 100%, stroke: 0.5pt + unipd-colors.grey-line)
$if(highlighting-definitions)$
$highlighting-definitions$
$endif$
#show: unipd-doc.with(
  title: [$title$],
$if(subtitle)$  subtitle: [$subtitle$],
$endif$$if(author)$  author: "$for(author)$$author$$sep$, $endfor$",
$endif$$if(date)$  date: [$date$],
$endif$$if(course)$  course: [$course$],
$endif$$if(teacher)$  teacher: [$teacher$],
$endif$$if(department)$  department: [$department$],
$endif$$if(abstract)$  abstract: [$abstract$],
$endif$  table-of-contents: $if(toc)$true$else$false$endif$,
  show-cover: $if(no-cover)$false$else$true$endif$,
  lang: "$if(lang)$$lang$$else$it$endif$",
)

$body$
$if(bibliography)$

#bibliography(($for(bibliography)$"$bibliography$",$endfor$), style: "ieee", title: unipd-t("bibliography", lang: "$if(lang)$$lang$$else$it$endif$"))
$endif$
