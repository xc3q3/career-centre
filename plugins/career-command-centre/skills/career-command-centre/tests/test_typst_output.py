"""Synthetic integration cases. Never read a user's project or contact module."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "tests" / "fixtures")]

from contracts import validate_application_pack
from factory import application_pack, run_result
from review_cv_text import review_text
from typst_output import DEFAULTS, check, inspect_source
from validate_run import validate_run


def sample():
    data = application_pack()
    data["document_settings"]["language"] = "de-DE"
    data["candidate"].update(name="Kim Muster", headline="Konstruktion und Entwicklung",
                             contact=[{"text": "Dresden", "url": None},
                                      {"text": "kim@example.test", "url": None}])
    data["role"]["identity"].update(company="Beispiel GmbH", title="Konstrukteur")
    evidence = [data["evidence"][0]["evidence_id"]]
    sections = data["cv"]["sections"]
    station = next(s for s in sections if s["type"] == "experience")["items"][0]
    station["projects"] = [
        {"title": 'Kühler #1 [Prototyp] "A" & B', "role": "Konstruktion",
         "dates": "01/2021 – 09/2021", "evidence_ids": evidence,
         "bullets": [{"text": "Prüfung der Bauteile bei 80 % Last.", "evidence_ids": evidence}]},
        {"title": "Motorträger", "evidence_ids": evidence,
         "bullets": [{"text": "Abstimmung mit der Fertigung.", "evidence_ids": evidence}]},
    ]
    sections.append({"heading": "Weiterbildung", "type": "qualifications", "page_break_before": False,
                     "items": [{"text": "Werkstoffkunde", "dates": "2023", "institution": "Akademie",
                                "evidence_ids": evidence}]})
    data["cover_letter"].update(
        date="17.08.2026", recipient="Personalabteilung\nBeispielweg 5\n01234 Dresden",
        salutation="Sehr geehrte Damen und Herren,", reference="Ref. 782",
        closing="Mit freundlichen Grüßen", signature="Kim Muster",
        paragraphs=[{"text": line, "evidence_ids": evidence} for line in [
            "Ihre neue Produktlinie verbindet Konstruktion und Fertigung.",
            "Ich habe die Bauteile in enger Abstimmung mit der Fertigung entwickelt.",
            "Diese Erfahrung möchte ich für die Bauraumprüfung bei Ihnen einsetzen.",
            "Gern erläutere ich Ihnen mein Vorgehen im persönlichen Gespräch.",
        ]])
    return data


class ContentTests(unittest.TestCase):
    def test_project_evidence_and_cover(self):
        data = sample()
        self.assertEqual(validate_application_pack(data), [])
        experience = next(s for s in data["cv"]["sections"] if s["type"] == "experience")
        experience["items"][0]["projects"][0]["evidence_ids"] = ["unknown"]
        data["cover_letter"]["paragraphs"][0]["text"] = "Hiermit bewerbe ich mich."
        errors = " ".join(validate_application_pack(data))
        self.assertIn("unknown evidence", errors)
        self.assertIn("opening is generic", errors)

    def test_german_review_only_when_requested(self):
        text = "Ausbildung\nBerufserfahrung\nKenntnisse\nHohe Einsatzbereitschaft"
        report = review_text(text, language="de-DE")
        self.assertIn("experience", report["metrics"]["headings_found"])
        self.assertIn("specificity", [f["category"] for f in report["findings"]])
        self.assertNotIn("experience", review_text(text)["metrics"]["headings_found"])


@unittest.skipUnless(shutil.which("typst"), "Typst CLI required for integration")
class TypstPackTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.pack = self.root / "Run" / "Bewerbung"
        self.data = sample()

    def build(self, *args, success=True):
        source = self.root / "input.json"
        source.write_text(json.dumps(self.data), encoding="utf-8")
        cmd = [sys.executable, "-B", str(ROOT / "scripts/build_application_pack.py"),
               "--input", str(source), "--output-dir", str(self.pack)]
        if "docx" not in args:
            cmd += ["--project-root", str(self.root)]
        result = subprocess.run([*cmd, *args], text=True, capture_output=True)
        reports = [p.read_text()[:700] for p in self.pack.glob("*Validation.json")]
        self.assertEqual(result.returncode, 0 if success else 1, (result.stderr, result.stdout[:200], reports))
        return json.loads(result.stdout)

    def validate(self, manifest):
        result = run_result()
        result["request"]["application_packs_requested"] = [manifest["role_id"] or "cv_base"]
        if not manifest["role_id"]:
            result["roles"] = []
        result["files"] = ["Bewerbung/" + manifest["cv"]]
        result["validation_reports"] = ["Bewerbung/" + n for n in manifest["structural_reports"]]
        path = self.pack.parent / "Run_Result.json"
        path.write_text(json.dumps(result), encoding="utf-8")
        return validate_run(self.pack.parent, path)

    def test_default_and_word_same_content(self):
        manifest = self.build()
        self.assertEqual(manifest["status"], "READY")
        self.assertEqual(manifest["visual_qa"], "user")
        self.assertEqual(sorted(p.name for p in self.pack.glob("*.typ")), ["Anschreiben.typ", "Lebenslauf.typ"])
        self.assertFalse(any(self.root.rglob("*.pdf")))
        self.assertFalse(any(self.root.rglob("*.docx")))
        self.assertTrue(self.validate(manifest)["passed"])
        for ats in (True, False):
            count, text, warnings = inspect_source(self.pack / manifest["cv"], self.root, ats=ats)
            self.assertIn(count, (2, 3))
            self.assertIn("Motorträger", text)
            self.assertNotIn("Motorträger()", text.replace(" ", ""))
            self.assertIn('Kühler #1 [Prototyp] "A" & B', text)
        _, letter, _ = inspect_source(self.pack / manifest["cover_letter"], self.root)
        self.assertEqual(letter.count("Mit freundlichen Grüßen"), 1)
        self.assertIn("Bewerbung als Konstrukteur", letter)
        self.assertNotIn("Re:", letter)
        self.pack = self.root / "Word"
        word = self.build("--format", "docx")
        from docx import Document
        for key, fragment in (("cv", "Motorträger"), ("cover_letter", "Bewerbung als Konstrukteur")):
            paragraphs = Document(self.pack / word[key]).paragraphs
            self.assertTrue(any(fragment in p.text for p in paragraphs))

    def test_external_layout_and_changed_dependencies(self):
        external = self.root / "Eigene Vorlage"
        shutil.copytree(DEFAULTS, external)
        contacts = external / "Kontaktdaten.typ"
        text = ('#let kontaktdaten = (name:"Kim Muster", strasse:"Weg", hausnummer:"1", '
                'plz:"01234", wohnort:"Dresden", telefon:"123", email:"kim@example.test")')
        contacts.write_text(text)
        manifest = self.build("--typst-dir", str(external))
        self.assertTrue(self.validate(manifest)["passed"])
        self.assertEqual(contacts.read_text(), text)
        self.assertFalse((self.root / "Vorlagen").exists())
        (external / "Gestaltung.typ").unlink()
        self.assertFalse(self.validate(manifest)["passed"])
        self.assertIn("Gestaltung.typ", str(self.build("--typst-dir", str(external), success=False)))

    def test_cv_base_unlimited_and_explicit_limit(self):
        self.data["role"] = None
        self.data["cover_letter"]["enabled"] = False
        self.data["document_settings"].update(cv_only=True, page_target=None)
        section = next(s for s in self.data["cv"]["sections"] if s["type"] == "experience")
        for i in range(24):
            original = section["items"][0]
            section["items"].append(dict(original, company=f"Firma {i}", projects=[]))
        manifest = self.build()
        self.assertIsNone(manifest["cover_letter"])
        self.assertTrue(self.validate(manifest)["passed"])
        self.assertGreaterEqual(json.loads((self.pack / manifest["structural_reports"][0]).read_text())["page_count"], 4)
        self.data["document_settings"]["page_target"] = 3
        self.assertEqual(self.build(success=False)["status"], "PARTIAL")

    def test_faults_do_not_pass(self):
        manifest = self.build()
        source = self.pack / manifest["cv"]
        original = source.read_text()
        with patch.dict(os.environ, {"PATH": ""}):
            self.assertFalse(check(source, self.root, self.data, cv=True)["passed"])
        for changed in ("#let broken =", original.replace("Motorträger", "Anderes Projekt")):
            source.write_text(changed)
            self.assertFalse(check(source, self.root, self.data, cv=True)["passed"])
            self.assertFalse(self.validate(manifest)["passed"])

    def test_placeholder_and_broken_report(self):
        manifest = self.build()
        report = self.pack / manifest["structural_reports"][0]
        report.write_text("{")
        self.assertFalse(self.validate(manifest)["passed"])
        self.data["cover_letter"]["date"] = "TT.MM.JJJJ"
        self.assertEqual(self.build(success=False)["status"], "PARTIAL")
        self.assertIn("Unresolved placeholder", (self.pack / manifest["structural_reports"][1]).read_text())

    def test_two_and_three_pages(self):
        self.data = application_pack(cv_only=True)
        section = next(s for s in self.data["cv"]["sections"] if s["type"] == "experience")
        counts = set()
        for i in range(10):
            manifest = self.build()
            counts.add(json.loads((self.pack / manifest["structural_reports"][0]).read_text())["page_count"])
            if 3 in counts:
                break
            original = section["items"][0]
            section["items"].append(dict(original, company=f"Firma {i}", projects=[]))
        self.assertEqual(counts, {2, 3})
