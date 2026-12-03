#let saig-current-section = context {
  let prior = query(selector(heading.where(level: 1)).before(here()))
  let upcoming = query(selector(heading.where(level: 1)).after(here()))
  let selected = none

  if upcoming.len() > 0 and upcoming.first().location().page() == here().page() {
    selected = upcoming.first()
  } else if prior.len() > 0 {
    selected = prior.last()
  }

  if selected == none {
    [RESEARCH NOTE]
  } else {
    selected.body
  }
}

#let saig-header = context [
  #set text(font: "DM Mono", size: 7.2pt, fill: rgb("#4F747D"))
  #grid(
    columns: (1fr, 1.4fr, 1fr),
    align(left)[
      #link("https://sustainableaigroup.com/")[Sustainable AI Group]
    ],
    align(center)[#saig-current-section],
    align(right)[Page #counter(page).display("1")]
  )
  #v(5pt)
  #line(length: 100%, stroke: 0.55pt + rgb("#E6ECED"))
]

#let saig-footer = none

#set page(
  header: saig-header,
  footer: saig-footer,
  numbering: none,
)

#set par(justify: false, leading: 0.72em)

// Refined long-document typography.
#show figure.caption: set text(font: "DM Sans", size: 9pt, fill: rgb("#5D7076"))
#show table: set table(
  inset: (x: 7pt, y: 6pt),
  stroke: (x, y) => (
    bottom: 0.5pt + rgb("#D5DFE1")
  ),
  fill: (x, y) => {
    if y == 0 {
      rgb("#F5F1E9")
    } else if calc.even(y) {
      rgb("#F7F9F9")
    } else {
      white
    }
  }
)

#show table: it => block(
  above: 9pt,
  below: 12pt,
  radius: 4pt,
  clip: true,
)[
  #set text(font: "DM Sans", size: 8.6pt)
  #set par(justify: false, leading: 0.55em)
  #set align(left)
  #it
]

// Callouts in the SAIG palette. Redefines Quarto's callout() (this file is included
// after the template), styled by title: key takeaways in orange, recommendations in
// teal, case boxes in dusty teal.
#let _saig-plain(c) = {
  if type(c) == str { c }
  else if c.has("text") { c.text }
  else if c.has("children") { c.children.map(_saig-plain).join("") }
  else if c.has("body") { _saig-plain(c.body) }
  else { "" }
}
#let callout(body: [], title: "Callout", background_color: none, icon: none, icon_color: none, body_background_color: none) = {
  let t = _saig-plain(title)
  let style = if t.contains("Key takeaway") {
    (bar: rgb("#B8663B"), fill: rgb("#FBF5EF"), ink: rgb("#B8663B"), label: true, breakable: false)
  } else if t.contains("Recommendations") {
    (bar: rgb("#2B6572"), fill: rgb("#EEF4F5"), ink: rgb("#2B6572"), label: true, breakable: false)
  } else {
    (bar: rgb("#4B9DA3"), fill: rgb("#F5F8F8"), ink: rgb("#033845"), label: false, breakable: false)
  }
  block(
    breakable: style.breakable, width: 100%, fill: style.fill,
    stroke: (left: 3pt + style.bar), radius: (right: 5pt),
    inset: (left: 12pt, right: 12pt, top: 9pt, bottom: 10pt), above: 12pt, below: 14pt,
  )[
    #if style.label {
      text(font: "DM Mono", size: 7.6pt, tracking: 0.9pt, fill: style.ink)[#upper(t)]
    } else {
      text(font: "Inter", size: 9.8pt, weight: "semibold", fill: style.ink)[#title]
    }
    #v(5pt, weak: true)
    #body
  ]
}

// Long tables continue across pages (header row repeats) instead of jumping
// to the next page and leaving their heading behind.
#show figure.where(kind: "quarto-float-tbl"): set block(breakable: true)
#show figure.caption.where(position: top): it => block(sticky: true, it)

// Wide (column-page-right) tables widen only on the web; in the PDF they keep the
// text width. Overrides marginalia's wideblock, which Quarto uses for those divs.
#let wideblock(side: "both", ..args, body) = body
#show figure.caption: set align(left)
