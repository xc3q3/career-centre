"""Write editable Typst sources and inspect the paged document without exporting it."""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from document_content import PLACEHOLDERS, contact_text, cv_lines, letter_details, letter_lines, missing_text
from review_cv_text import review_text

DEFAULTS = Path(__file__).resolve().parents[1] / "assets" / "templates" / "typst"


def quote(value):
    """Keep candidate content in literal strings, never evaluate it as Typst markup."""
    if value is None:
        return "none"
    return json.dumps(value, ensure_ascii=False)


def prepare_templates(root, selected, data):
    folder = selected or root / "Vorlagen"
    if not folder.is_relative_to(root) or folder == root:
        raise ValueError("Choose a template folder inside the Typst project root.")
    if selected is None and not folder.exists():
        shutil.copytree(DEFAULTS, folder / "styles")
    styles = folder / "styles" if (folder / "styles").is_dir() else folder
    required = ["Layout_Lebenslauf.typ", "Gestaltung.typ"]
    if data["cover_letter"]["enabled"]:
        required.append("Layout_Anschreiben.typ")
    for filename in required:
        if not (styles / filename).is_file():
            raise ValueError(f"Missing template: {styles / filename}")
    contact = folder / "Kontaktdaten.typ"
    if selected is not None and not contact.is_file():
        raise ValueError(f"Missing private contact file: {contact}")
    if not contact.exists():
        person = data["candidate"]
        lines = "".join(f"    {quote(contact_text(c))},\n" for c in person["contact"])
        with contact.open("x", encoding="utf-8") as file:
            file.write(f"#let kontaktdaten = (\n  name: {quote(person['name'])},\n"
                       f"  zeilen: (\n{lines}  ),\n)\n")
    return styles, contact


def imports(root, styles, contact, kind, lang):
    module = "/" + (styles / f"Layout_{kind}.typ").relative_to(root).as_posix()
    address = "/" + contact.relative_to(root).as_posix()
    return [
        f"#import {quote(module)}: *",
        f"#import {quote(address)}: kontaktdaten",
        f"#set text(lang: {quote(lang)})",
        '#let k = kontaktdaten',
        '#let kontakt = if "zeilen" in k { k.zeilen.join(" · ") } else { (k.wohnort, k.telefon, k.email).join(" · ") }',
    ]


def cv_source(data, header):
    person = data["candidate"]
    out = header + [
        "#let ats = false",
        f"#show: lebenslauf.with(k.name, {quote(person.get('headline', ''))}, kontakt, ats: ats)",
    ]
    for section in data["cv"]["sections"]:
        out.append("")
        title = quote(section["heading"])
        kind = section["type"]
        if kind == "paragraphs" and section is data["cv"]["sections"][0]:
            out.append(f"#profil(titel: {title})[")
            out.extend(f"  #text({quote(item['text'])})\n" for item in section["items"])
            out.append("]")
            continue
        out.append(f"#heading(level: 2, {title})")
        for item in section["items"]:
            if kind == "experience":
                out.append(f"#station({quote(item['company'])}, {quote(item['dates'])}, "
                           f"{quote(item['role'])}, ort: {quote(item.get('location'))}, "
                           f"aktuell: {str(item.get('current') is True).lower()})[")
                out.extend(f"  - #text({quote(b['text'])})" for b in item["bullets"])
                out.append("]")
                for project in item.get("projects", []):
                    out.append(f"#projekt({quote(project['title'])}, {quote(project.get('dates'))}, "
                               f"rolle: {quote(project.get('role'))})[")
                    out.extend(f"  - #text({quote(b['text'])})" for b in project["bullets"])
                    out.append("]")
            elif kind == "qualifications":
                out.append(f"#qualifikation({quote(item['text'])}, {quote(item['dates'])}, "
                           f"{quote(item['institution'])})")
            elif kind == "skills":
                key, sep, value = item["text"].partition(": ")
                out.append(f"#eintrag({quote(key + ':')})[#text({quote(value)})]" if sep
                           else f"#block[#text({quote(key)})]")
            else:
                prefix = "- " if kind == "bullets" else "\n"
                out.append(f"{prefix}#text({quote(item['text'])})")
    return "\n".join(out) + "\n"


def letter_source(data, header, lang):
    cover = data["cover_letter"]
    recipient, subject = letter_details(data)
    out = header + [
        '#let adresse = if "strasse" in k { (k.strasse + " " + k.hausnummer, k.plz + " " + k.wohnort).join(" · ") } else { "" }',
        "#show: anschreiben.with(",
        "  name: k.name, adresse: adresse,",
        '  kontakt: if "zeilen" in k { kontakt } else { (k.telefon, k.email).join(" · ") },',
        '  ort: k.at("wohnort", default: ""),',
        f"  datum: {quote(cover['date'])},",
        f"  empfaenger: {quote(recipient)}.split(\"\\n\").join(linebreak()),",
        f"  betreff: {quote(subject)}, referenz: {quote(cover.get('reference') or None)},",
    ]
    if lang != "de" or cover["closing"] != "Mit freundlichen Grüßen":
        out.append(f"  gruss: {quote(cover['closing'])},")
    if cover["signature"] != data["candidate"]["name"]:
        out.append(f"  signatur: {quote(cover['signature'])},")
    if lang != "de":
        out.append("  anlagen: none,")
    out.extend([")", "", f"#text({quote(cover['salutation'])})"])
    out.extend(f"\n#text({quote(item['text'])})" for item in cover["paragraphs"])
    return "\n".join(out) + "\n"


def inspect_source(path, root, *, ats=False):
    # Instrument the include in memory only. The actual .typ remains editable.
    probe = (
        '#show text: it => [#metadata(it.text) <cc-text>#it]\n'
        f'#include {quote(path.relative_to(root).as_posix())}\n'
        '#context [#metadata(counter(page).final().first()) <cc-pages>]'
    )
    expr = '(pages: query(<cc-pages>).last().value, text: query(<cc-text>).map(t => t.value).join(""))'
    cmd = ["typst", "eval", "--root", str(root), "--in", "-", "--diagnostic-format", "short"]
    if ats:
        cmd.extend(["--input", "ausgabe=ats"])
    proc = subprocess.run([*cmd, expr], cwd=root, input=probe, capture_output=True,
                          encoding="utf-8", timeout=60)
    if proc.returncode:
        raise ValueError(proc.stderr.strip() or "Typst evaluation failed")
    result = json.loads(proc.stdout)
    return result["pages"], result["text"], proc.stderr.strip()


def check(path, root, data, *, cv):
    settings = data["document_settings"]
    lines = list(cv_lines(data) if cv else letter_lines(data))
    errors = []
    report = {"source_typst": path.name, "errors": errors, "warnings": [], "passed": False}
    if cv:
        report["review"] = review_text("\n".join(filter(None, lines)), source=path.name,
                                       language=settings.get("language", "en"))
    try:
        count, text, warnings = inspect_source(path, root)
        report["page_count"] = count
        if warnings:
            report["warnings"].append(warnings)
            if "unknown font family" in warnings or "missing glyph" in warnings:
                errors.append("Required font or glyph unavailable.")
        lowered = text.casefold()
        for placeholder in PLACEHOLDERS:
            if placeholder in lowered:
                errors.append(f"Unresolved placeholder detected: {placeholder}")
        missing = missing_text(lines, text)
        if missing:
            errors.append(f"Missing document text: {missing[:5]}")
        limit = settings.get("page_target")
        if not cv:
            if count != 1:
                errors.append(f"Cover letter needs one page, found {count}.")
        elif data["role"] is None:
            if limit and count > limit:
                errors.append(f"CV base exceeds {limit} pages.")
        elif count not in ((1,) if limit == 1 else (2, 3)):
            errors.append(f"Expected {'1' if limit == 1 else '2–3'} CV pages, found {count}.")
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        errors.append(str(exc))
    report["passed"] = not errors
    return report


def build(data, out, root, selected):
    if not out.is_relative_to(root) or root == out or root == Path(root.anchor):
        raise ValueError("Output must be a subdirectory of the Typst project root.")
    if out.is_relative_to(selected or root / "Vorlagen"):
        raise ValueError("Keep the application folder separate from templates.")
    styles, contacts = prepare_templates(root, selected, data)
    lang = data["document_settings"].get("language", "en").lower().split("-")[0]
    cv = out / "Lebenslauf.typ"
    cv.write_text(cv_source(data, imports(root, styles, contacts, "Lebenslauf", lang)), encoding="utf-8")
    cover = None
    if data["cover_letter"]["enabled"]:
        cover = out / "Anschreiben.typ"
        header = imports(root, styles, contacts, "Anschreiben", lang)
        cover.write_text(letter_source(data, header, lang), encoding="utf-8")
    return cv, cover, styles, contacts
