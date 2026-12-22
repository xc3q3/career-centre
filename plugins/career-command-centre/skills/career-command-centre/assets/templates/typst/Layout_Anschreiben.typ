#import "Gestaltung.typ": *

#let anschreiben(
  name: "", adresse: "", kontakt: "", empfaenger: [],
  ort: "", datum: "", betreff: "", referenz: none,
  gruss: "Mit freundlichen Grüßen", signatur: none, anlagen: "Anlagen",
  body,
) = {
  set document(title: betreff + " – " + name, author: name)
  set page(paper: "a4", margin: (left: 25mm, right: 20mm, top: 16mm, bottom: 17mm))
  set text(font: schrift, size: schrift-text, fill: textfarbe, hyphenate: false)
  set par(leading: zeilenabstand, spacing: 1em + zeilenabstand, justify: false)

  // Briefkopf und Anschriftzone nach dem Raster der DIN 5008, Form B.
  block(height: 29mm, width: 100%)[
    #align(right)[
      #text(size: schrift-name, weight: "bold", fill: akzent, name) \
      #text(size: schrift-kontakt, fill: grau)[#adresse \ #kontakt]
    ]
    #line(length: 100%, stroke: linie)
  ]
  block(height: 17.7mm, spacing: 0pt, inset: (top: 2mm),
    text(size: 9pt, fill: grau)[#name#if adresse != "" [ · #adresse]])
  block(height: 27.3mm, width: 80mm, spacing: 0pt, empfaenger)
  align(right, text(size: schrift-nebentext, fill: grau)[#if ort != "" [#ort, ]#datum])
  block(above: 5mm, below: 10mm)[
    #text(size: schrift-ueberschrift, weight: "bold", fill: akzent, betreff)
    #if referenz != none { block(above: 2.5mm, text(size: schrift-nebentext, fill: grau, referenz)) }
  ]
  body
  block(breakable: false)[
    #gruss
    #v(10mm)
    #if signatur == none { name } else { signatur }
    #if anlagen != none { v(5mm); strong(anlagen) }
  ]
}
