#import "Gestaltung.typ": *

// Speichert die gewählte Ausgabe für Titelzeilen und Einrückungen.
#let ats-modus = state("lebenslauf-ats", false)
#let projekt-grenzhoehe = 70mm  // Bis zu dieser Höhe bleibt ein Projekt zusammen.

// Name, Beruf und Kontakt auf Seite 1. Im ATS-Modus entfallen Foto und Linie.
#let kopf(name, beruf, kontakt, ats, foto: none) = {
  let angaben = [
    #block(below: 2.5mm, text(size: schrift-name, weight: "bold", fill: akzent, name))
    #block(above: 0pt, below: 2.5mm, text(size: 12pt, fill: akzent, beruf))
    #block(above: 0pt, text(size: schrift-kontakt, fill: grau, kontakt))
  ]
  if ats or foto == none {
    block(breakable: false, angaben)
  } else {
    grid(columns: (1fr, 32mm), column-gutter: 5mm, align: (left + horizon, right + top),
      angaben, image("/" + foto, width: 32mm, height: 40mm, fit: "contain", alt: "Bewerbungsfoto"))
  }
  if not ats { block(above: 2.5mm, line(length: 100%, stroke: linie)) }
}

// Zeigt auf Folgeseiten Titel und Zeitraum der fortgesetzten Station oder des Projekts.
#let fortsetzung = context {
  let seite = here().page()
  let starts = query(<einsatz>)
  let enden = query(<einsatz-ende>)
  for (start, ende) in starts.zip(enden) {
    if start.location().page() < seite and seite <= ende.location().page() {
      text(size: schrift-nebentext, fill: grau)[#start.value · #if text.lang == "de" [Fortsetzung] else [continued]]
    }
  }
}

// Grundlayout für den Lebenslauf und mit anlage: true für die separate Projektliste.
#let lebenslauf(name, beruf, kontakt, body, foto: none, anlage: false, ats: false) = {
  // Die Exportoption --input ausgabe=ats oder standard hat Vorrang vor dem Schalter im Dokument.
  let ausgabe = sys.inputs.at("ausgabe", default: if ats { "ats" } else { "standard" })
  assert(ausgabe in ("standard", "ats"))
  let ats = ausgabe == "ats"
  let art = if anlage { "projektliste" } else { "lebenslauf" }
  set document(title: (if anlage { "Projektliste" } else { "Lebenslauf" }) + " – " + name)
  // Papierformat, Seitenränder und im Standardmodus Kopf- und Fußzeile.
  set page(paper: "a4", margin: (x: 18mm, top: 18mm, bottom: 19mm),
    header: if not ats { fortsetzung },
    footer: if not ats { context [
      #line(length: 100%, stroke: linie)
      #v(1mm)
      #text(size: 8.5pt, fill: grau)[#name #h(1fr) #counter(page).display("1 / 1", both: true)]
    ] })
  // Grundschrift, Zeilenabstand und Abstand zwischen Absätzen.
  set text(font: schrift, size: schrift-text, fill: textfarbe, hyphenate: false)
  set par(leading: zeilenabstand, spacing: 1.6mm)
  // Hält die Abschnittsüberschrift beim folgenden Inhalt.
  show heading: it => block(sticky: true, above: 5mm, below: 2.5mm,
    text(size: schrift-ueberschrift, weight: "bold", fill: akzent, it.body))
  // Hält jeden Stichpunkt beim Seitenwechsel zusammen.
  show list: it => {
    for punkt in it.children {
      block(above: 1.6mm, below: 1.6mm, breakable: false,
        grid(columns: (3.5mm, 1fr), [•], punkt.body))
    }
  }
  // Die Markierungen <pruefung> machen die Inhalte für automatische Prüfungen auslesbar.
  [#metadata((art: art, name: name, beruf: beruf, kontakt: kontakt, foto: foto)) <pruefung>]
  kopf(name, beruf, kontakt, ats, foto: foto)
  ats-modus.update(ats)
  body
}

// Das Kurzprofil bleibt direkt im Lebenslauf editierbar.
#let profil(body, titel: "Berufliches Profil") = [
  #metadata((art: "profil", titel: titel, inhalt: body)) <pruefung>
  #heading(level: 2, titel)
  #body
]

// Setzt das Datum rechts neben den Titel, im ATS-Modus direkt dahinter in Klammern.
#let titelzeile(titel, datum, groesse, farbe, ehemals: none) = context {
  let links = text(size: groesse, weight: "bold", fill: farbe, titel)
  if ehemals != none {
    links = [#links #text(size: schrift-nebentext, weight: "regular", fill: akzent)[(vormals #ehemals)]]
  }
  if datum == none or datum == "" { return links }
  let rechts = text(size: schrift-nebentext, number-width: "tabular", fill: grau, datum)
  if ats-modus.get() {
    [#links #box[(#rechts)]]
  } else {
    set text(top-edge: measure(text(size: groesse, "H")).height)
    grid(columns: (1fr, 31mm), column-gutter: 3mm, align: (left, right), links, rechts)
  }
}

// Gemeinsames Layout für Stationen und Projekte. Im Lebenslauf #station oder #projekt verwenden.
#let einsatz(art, titel, datum, body, rolle: none, ort: none, aktuell: false,
  ehemals: none, projektinfo: none) = context {
  let ats = ats-modus.get()
  let datumsrand = if ats or datum == none or datum == "" { 0mm } else { 22mm }
  let projekt = art == "projekt"
  // Baut den Block mit Titel und Beschreibung. Anfang und Ende steuern die Fortsetzungszeile.
  let eintrag(teilbar) = block(width: 100%, breakable: teilbar,
    above: if projekt { 0mm } else if aktuell { 2.5mm } else { 6mm },
    inset: (left: if projekt { if ats { 2mm } else { 4mm } } else { 0mm }), [
      #block(sticky: true, below: 1.5mm)[
        #metadata(if datum == none or datum == "" { titel } else { [#titel (#datum)] }) <einsatz>
        #metadata((art: art, titel: titel, datum: datum, rolle: rolle, ort: ort, ehemals: ehemals, projektinfo: projektinfo, inhalt: body)) <pruefung>
        #titelzeile(titel, datum, if projekt { schrift-text } else if aktuell { 13pt } else { 12pt },
          if projekt { textfarbe } else { akzent }, ehemals: ehemals)
        #if rolle != none { block(above: if aktuell { 1.5mm } else { 1mm }, strong(rolle)) }
        #if ort != none { block(above: 1mm, text(fill: grau, ort)) }
      ]
      #if body != [] { block(inset: (right: datumsrand), body) }
      #if projektinfo != none {
        block(above: 2mm, below: 0pt, sticky: true, text(size: schrift-nebentext, fill: grau, projektinfo))
      }
      #metadata(titel) <einsatz-ende>
    ])
  // Misst das Projekt in der verfügbaren Breite. Nur oberhalb der Grenzhöhe darf es umbrechen.
  if projekt {
    block(above: 3mm, below: 4.5mm, layout(size => {
      let hoehe = measure(eintrag(false), width: size.width).height
      eintrag(hoehe > projekt-grenzhoehe)
    }))
  } else {
    eintrag(true)
  }
}

// Arbeitgeber mit Zeitraum und Position. aktuell: true hebt den aktuellen Arbeitgeber hervor.
// Optional zeigt ehemals frühere Firmennamen und projektinfo den Hinweis vor der Projektliste.
#let station(unternehmen, zeitraum, rolle, body, ort: none, aktuell: false,
  ehemals: none, projektinfo: none) = {
  einsatz("station", unternehmen, zeitraum, body, rolle: rolle, ort: ort, aktuell: aktuell,
    ehemals: ehemals, projektinfo: projektinfo)
}

// Eingerücktes Projekt unter einem Arbeitgeber, optional mit eigener Rolle.
#let projekt(titel, zeitraum, body, rolle: none) = {
  einsatz("projekt", titel, zeitraum, body, rolle: rolle)
}

// Kurzer Eintrag mit fetter Bezeichnung, z. B. #eintrag("CAD:")[Siemens NX].
#let eintrag(titel, body) = block(above: 2.5mm, below: 2.5mm)[
  #metadata((art: "eintrag", titel: titel, inhalt: body)) <pruefung>
  #set par(linebreaks: "optimized")
  #set text(costs: (runt: 1000%))
  *#titel* #body
]

// Ausbildung oder Weiterbildung mit Zeitraum und Institution auf derselben Seite.
#let qualifikation(titel, datum, institution) = block(above: 2mm, breakable: false)[
  #metadata((art: "qualifikation", titel: titel, datum: datum, inhalt: institution)) <pruefung>
  #titelzeile(titel, datum, schrift-text, akzent)
  #block(above: 1mm, text(size: schrift-nebentext, fill: grau, institution))
]
