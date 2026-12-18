import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from whistleblower_guide.core import (analyze, chart_svg, demo_case,
                                      evidence_checklist, recommend_channels,
                                      retaliation_risk)
from whistleblower_guide.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

def keys_of(lang, nxt=None):
    start = PAGE.index(lang + ":{") + len(lang) + 2
    end = PAGE.index(nxt + ":{") if nxt else PAGE.index("}};")
    return set(re.findall(r'(?<![A-Za-z0-9_])(\w+):"', PAGE[start:end]))

class TestGuide(unittest.TestCase):
    def test_demo(self):
        r = analyze(demo_case())
        self.assertEqual(r["top_channel"], "audit_body")
        self.assertEqual(r["channels"][0]["score"], 100)
        self.assertEqual(r["risk"]["score"], 67)
        self.assertEqual(r["risk"]["level"], "high")
        self.assertEqual(r["checklist"]["percent"], 50)
        self.assertIn("does not guarantee protection or anonymity", r["disclaimer"]["en"])
        self.assertIn("não garante", r["disclaimer"]["pt"])
        self.assertIn("no garantiza", r["disclaimer"]["es"])
    def test_immediate_danger_first(self):
        case = dict(demo_case(), fact_type="safety", immediate_danger=True)
        self.assertEqual(recommend_channels(case)[0]["channel"], "law_enforcement")
    def test_anonymity_and_compromised_internal(self):
        case = dict(demo_case(), fact_type="harassment", sector="private")
        ranked = {c["channel"]: c["score"] for c in recommend_channels(case)}
        self.assertLess(ranked["internal_ethics"], ranked["ombudsman"])
        open_case = dict(case, anonymity="open", implicated_manager=False, internal_trust=True)
        ranked2 = {c["channel"]: c["score"] for c in recommend_channels(open_case)}
        self.assertGreater(ranked2["internal_ethics"], ranked["internal_ethics"])
    def test_press_is_last_resort(self):
        scores = {c["channel"]: c["score"] for c in recommend_channels(demo_case())}
        self.assertLess(scores["press"], scores["audit_body"])
    def test_risk_levels_and_mitigations(self):
        calm = {"fact_type": "other", "anonymity": "open"}
        self.assertEqual(retaliation_risk(calm)["level"], "low")
        hot = dict(demo_case(), prior_threats=True, precarious_contract=True)
        risk = retaliation_risk(hot)
        self.assertEqual(risk["level"], "very_high")
        self.assertIn("seek_legal_advice_first", risk["mitigations"])
        self.assertIn("verify_official_channel", risk["mitigations"])
    def test_checklist(self):
        k = evidence_checklist(demo_case())
        self.assertEqual((k["done"], k["total"]), (4, 8))
        self.assertIn("witnesses", k["missing"])
        self.assertIn("do_not_take_originals", k["warnings"])
    def test_errors(self):
        for bad in [{}, {"fact_type": "nope"},
                    {"fact_type": "fraud", "sector": "moon"},
                    {"fact_type": "fraud", "anonymity": "invisible"},
                    {"fact_type": "fraud", "evidence": ["stolen_originals"]},
                    {"fact_type": "fraud", "small_team": "yes"}]:
            with self.assertRaises(ValueError):
                analyze(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_case()), chart_svg(demo_case()))
        self.assertIn("audit_body", chart_svg(demo_case()))
        self.assertIn("#f97316", chart_svg(demo_case()))
    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1546-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "#f97316"]:
            self.assertIn(needle, PAGE)
        en, pt, es = keys_of("en", "pt"), keys_of("pt", "es"), keys_of("es")
        self.assertEqual(en, pt)
        self.assertEqual(en, es)
        self.assertGreater(len(en), 60)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif",
                         "15460", "/api/guide"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/caso.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["case"])["top_channel"], "audit_body")

if __name__ == "__main__":
    unittest.main()
