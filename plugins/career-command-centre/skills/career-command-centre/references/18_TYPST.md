# Typst für Codex und ChatGPT

In diesem Branch ist Typst die Standardausgabe. Jede Bewerbung erhält eine editierbare `Lebenslauf.typ` und bei einem vollständigen Paket eine `Anschreiben.typ`. Die Produktionsinstallation und die Claude-Variante bleiben separat.

## Projekt und Vorlagen

Öffne in Texpile den gemeinsamen Projektordner `Bewerbungen`. Die Importe beginnen am Projektstamm. Ein einzelner Unterordner reicht dafür nicht aus.

```text
Bewerbungen/
  Vorlagen/
    Kontaktdaten.typ
    styles/
      Gestaltung.typ
      Layout_Lebenslauf.typ
      Layout_Anschreiben.typ
  Lauf-01/
    Firma/
      Lebenslauf.typ
      Anschreiben.typ
```

Beim ersten Lauf ohne `Vorlagen` kopiert der Builder die zentralen Layouts aus `assets/templates/typst`. Er legt fehlende Kontaktdaten im Standardordner einmalig aus den bestätigten Kandidatendaten als `name` und `zeilen` an. Bestehende Dateien bleiben erhalten. Für Änderungen an den Kontaktdaten die zentrale Datei und die bestätigten Eingaben abgleichen. Pro Person ein eigenes Projekt verwenden.

Für einen vollständigen Briefkopf kann das private Modul so aufgebaut sein, mit bestätigten Angaben anstelle der Beispieldaten.

```typst
#let kontaktdaten = (
  name: "Kim Muster",
  strasse: "Beispielweg", hausnummer: "1",
  plz: "01234", wohnort: "Dresden",
  telefon: "0123 45678", email: "kim@example.test",
)
```

Für eine eigene Vorlage `--typst-dir Bewerbungen/MeineVorlagen` ergänzen. Dort muss `Kontaktdaten.typ` vorhanden sein. Die Layoutmodule dürfen im gleichen Ordner oder in `styles` liegen. Als Ausgangspunkt die mitgelieferten Module verwenden. Die Funktionssignaturen für `lebenslauf`, `profil`, `station`, `projekt`, `eintrag`, `qualifikation` und `anschreiben` sowie relative Importe beachten. Bei undatierten Projekten muss `projekt` den Wert `none` unterstützen. Eigene Hauptdokumente mit Beispieltext werden nicht automatisch konvertiert. Nur vertrauenswürdige Module innerhalb des Projektstamms verwenden.

## Erstellen und prüfen

Aus dem Skill-Ordner mit Python und der Typst-CLI (getestet mit 0.15.1, Standardschrift PT Sans) ausführen. Für jeden neuen Stand einen eigenen Zielordner verwenden.

```sh
python scripts/validate_contract.py application-pack input.json
python scripts/build_application_pack.py --input input.json --project-root Bewerbungen --output-dir Bewerbungen/Lauf-01/Firma
python scripts/validate_run.py --run-dir Bewerbungen/Lauf-01 --result Bewerbungen/Lauf-01/Run_Result.json
```

- Die Eingabe folgt [dem Schema](../schemas/application_pack.schema.json). Für deutschsprachige Unterlagen `document_settings.language` auf `de-DE` setzen. [Marktregeln](10_MARKET_LOCALISATION.md) anwenden. Ohne Sprachangabe gelten die bisherigen englischen Textregeln.
- Stellenbezogen `page_target` auf 2 oder 3 setzen. Beide Ergebnisse sind gleichwertig. Eine Seite nur auf gesonderten Wunsch mit Wert 1. Typst bricht selbst um. `page_break_before` bleibt für Word verfügbar.
- Für den Basislebenslauf `role` und `document_settings.page_target` auf `null` setzen, `cv_only` auf `true` und `cover_letter.enabled` auf `false`. Eine positive Seitenzahl setzt eine ausdrückliche Obergrenze. Im Laufbericht unter `request.application_packs_requested` den Eintrag `cv_base` verwenden. Im Career Passport bleibt die Rollen-ID leer (`null`).
- Unter `experience` pro Arbeitgeber `projects` mit `title`, `evidence_ids` und belegten `bullets` verwenden. `role` und `dates` sind optional. Fehlende Zeiträume weglassen. `qualifications` verwendet `text`, `institution`, `dates` und `evidence_ids`.
- Für den Brief `recipient` mit Zeilenumbrüchen, optional `subject` und `reference` setzen. Datum, Anrede, vier bis sechs Absätze, Gruß und Unterschrift aus den geprüften Angaben übernehmen.
- Für Word statt `--project-root` und `--typst-dir` die Option `--format docx` verwenden. Es gelten die [Word-Prüfungen](05_DOCUMENT_FACTORY.md).

`typst eval` wertet die Quellen im Speicher aus. Die technische Prüfung umfasst Syntax, Importe, Textabgleich und Seitenzahl. Sie erzeugt kein PDF. Prüfsummen binden die Hauptdateien, Berichte und zentralen Module an den geprüften Stand. Nach Änderungen erneut prüfen. Den Laufbericht vor dem letzten Befehl für den aktuellen Lauf erstellen.

`READY` im Typst-Manifest bestätigt die technische Prüfung. Der Agent liest zusätzlich die Befunde unter `review` im CV-Bericht, prüft Sprache, Grammatik, Belege und Bezug zur Stelle und bewertet die Qualität nach den gemeinsamen Regeln. Die Typografie und den PDF-Export übernimmt der Nutzer. Bei fehlender CLI, fehlender Schrift oder fehlenden Modulen bleibt das Ergebnis unvollständig. Auch in ChatGPT müssen die Projektdateien und die CLI verfügbar sein. Keine automatische Word-Ersatzausgabe.

Nur die angeforderten Hauptdateien ausgeben und für die erste Einrichtung die erforderlichen zentralen Module zugänglich machen. Eingabedaten, Beleglisten und Prüfberichte intern halten. Keine privaten Kontaktdaten in das Plugin übernehmen.
