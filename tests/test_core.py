import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from iso27001_asset_risk.core import analyze, score_asset, risk_level

class TestAssetRisk(unittest.TestCase):
    def test_risk_levels(self):
        self.assertEqual(risk_level(25), "Critical")
        self.assertEqual(risk_level(12), "High")
        self.assertEqual(risk_level(6), "Medium")
        self.assertEqual(risk_level(1), "Low")
    def test_score_and_clamp(self):
        s = score_asset({"name":"x","likelihood":9,"impact":5,"confidentiality":5})
        self.assertEqual(s["risk_score"], 25)
        self.assertEqual(s["cia_criticality"], 5)
    def test_analyze_gaps_and_order(self):
        r = analyze({"assets":[
            {"name":"a","owner":"IT","classification":"Internal","likelihood":1,"impact":1},
            {"name":"b","likelihood":5,"impact":5}]})
        self.assertEqual(r["top_risks"][0], "b")
        self.assertEqual(r["assets_without_owner"], ["b"])
        self.assertEqual(r["counts_by_level"]["Critical"], 1)
    def test_empty(self):
        self.assertEqual(analyze({"assets":[]})["average_risk"], 0)
if __name__ == "__main__":
    unittest.main()
