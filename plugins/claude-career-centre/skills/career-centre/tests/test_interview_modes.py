import unittest
from pathlib import Path

class InterviewRoutes(unittest.TestCase):
    def test_four_modes(self):
        root=Path(__file__).resolve().parents[1]
        entry=(root/'SKILL.md').read_text()
        guide=(root/'references/11_INTERVIEW_STUDIO.md').read_text()
        for doc in [entry,guide]:
            self.assertIn("Teach me · Practise with me · Interview me · Final hour",doc)
            self.assertNotIn("60–100 words",doc)
        for rule in ["counterexample", "one fresh understanding check", "no partial readiness score", "no automatic sync", "role and mode", "120 words"]:
            self.assertIn(rule, guide)
        self.assertNotIn("show two natural entry choices", guide)
        self.assertIn("End this mock without a score and switch modes?", entry)
        self.assertLess(entry.index("End this mock"), entry.index("A final-hour summary"))

    def test_ownership_and_rehearsal(self):
        root = Path(__file__).resolve().parents[1]
        entry = (root / 'SKILL.md').read_text()
        safety = (root / 'references/03_EVIDENCE_SAFETY.md').read_text()
        guide = (root / 'references/11_INTERVIEW_STUDIO.md').read_text()
        for doc in (entry, safety):
            self.assertIn('unconfirmed purpose', doc)
        for doc in (entry, guide):
            self.assertIn('separate unscored practice', doc)
            self.assertIn('before giving a model answer', doc)
        rubric = (root / 'references/12_INTERVIEW_RUBRICS.md').read_text()
        self.assertIn('ownership accuracy', rubric)
        self.assertIn('70% is the ceiling', entry)

    def test_final_hour_preserves_the_evidence_boundary(self):
        root = Path(__file__).resolve().parents[1]
        for path in ('SKILL.md', 'references/17_INTERVIEW_COUNTDOWN.md'):
            brief = (root / path).read_text().split('**1 hour**.')[-1].split('For Final hour,')[-1].split('\n\n')[0]
            self.assertIn('unconfirmed link', brief)
            self.assertIn('confirmed', brief)
