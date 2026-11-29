"""Offline tests: no API call needed. Run with: python -m unittest discover tests"""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import deal_coach as dc  # noqa: E402

FIXTURE = json.loads((ROOT / "tests" / "fixtures" / "model_response_deal_b.json").read_text(encoding="utf-8"))


def response_with_scores(scores: dict) -> dict:
    data = copy.deepcopy(FIXTURE)
    for key, value in scores.items():
        data["elements"][key]["score"] = value
    return data


class ScorecardTests(unittest.TestCase):
    def test_total_and_max(self):
        card = dc.build_scorecard(copy.deepcopy(FIXTURE), "examples/deal_b.md")
        self.assertEqual(card["score"], 12)
        self.assertEqual(card["max_score"], 16)
        self.assertEqual(len(card["elements"]), 8)

    def test_risk_medium_when_total_twelve(self):
        card = dc.build_scorecard(copy.deepcopy(FIXTURE), "deal_b.md")
        self.assertEqual(card["risk"], "medium")

    def test_risk_high_when_champion_missing(self):
        card = dc.build_scorecard(response_with_scores({"champion": 0}), "x.md")
        self.assertEqual(card["risk"], "high")

    def test_risk_low_when_strong(self):
        all_two = {key: 2 for key, _ in dc.ELEMENTS}
        card = dc.build_scorecard(response_with_scores(all_two), "x.md")
        self.assertEqual(card["score"], 16)
        self.assertEqual(card["risk"], "low")

    def test_invalid_score_rejected(self):
        with self.assertRaises(ValueError):
            dc.validate(response_with_scores({"metrics": 3}))

    def test_missing_element_rejected(self):
        data = copy.deepcopy(FIXTURE)
        del data["elements"]["competition"]
        with self.assertRaises(ValueError):
            dc.validate(data)

    def test_next_steps_capped_at_three(self):
        data = copy.deepcopy(FIXTURE)
        data["next_steps"].append("fourth step")
        self.assertEqual(len(dc.validate(data)["next_steps"]), 3)

    def test_markdown_contains_key_parts(self):
        md = dc.render_markdown(dc.build_scorecard(copy.deepcopy(FIXTURE), "examples/deal_b.md"))
        self.assertIn("**Score:** 12 / 16", md)
        self.assertIn("| Paper Process | 0 (missing) |", md)
        self.assertIn("## Top 3 next steps", md)
        # elements scored 2 do not get a question line
        self.assertNotIn("- **Champion:**", md)

    def test_pipe_in_text_is_escaped(self):
        data = copy.deepcopy(FIXTURE)
        data["elements"]["metrics"]["evidence"] = "a | b"
        md = dc.render_markdown(dc.build_scorecard(data, "x.md"))
        self.assertIn("a \\| b", md)

    def test_tool_schema_lists_all_elements(self):
        props = dc.scorecard_tool()["input_schema"]["properties"]["elements"]["properties"]
        self.assertEqual(set(props), {key for key, _ in dc.ELEMENTS})


if __name__ == "__main__":
    unittest.main()
