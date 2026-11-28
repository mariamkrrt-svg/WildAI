"""Offline regression checks for the chosen destination (no personal data read)."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import anti
import app
import persona
import target_profile


class TargetProfileTests(unittest.TestCase):
    def test_research_attaches_chosen_target_even_if_model_returns_opposite(self):
        with patch.object(persona, "llm_json", return_value={"persona": {"name": "Current", "summary": "A current persona interested in programming and technology.", "interests": ["programming", "technology", "software"], "evidence": [{"claim": "Technology interests", "source": "Browser searches"}]}, "anti_persona": {"interests": ["unwanted opposite"]}}) as model:
            result = persona.ask_ollama({}, "test", "http://localhost:11434", "English")
        self.assertEqual(result["persona"]["name"], "Current")
        self.assertEqual(result["anti_persona"]["interests"], [topic for _, topic in target_profile.CATEGORIES])
        self.assertNotIn("whose every trait is the opposite", model.call_args.args[0])
        self.assertNotIn("why_opposite", result["anti_persona"])

    def test_placeholder_persona_is_rejected_after_retries(self):
        invalid = {"persona": {"interests": ["6 items"], "summary": "2-3 sentences"}}
        with patch.object(persona, "llm_json", return_value=invalid) as model:
            with self.assertRaises(ValueError):
                persona.ask_ollama({}, "test", "http://localhost:11434", "English")
        self.assertEqual(model.call_count, 3)

    def test_custom_goal_has_no_residual_default_or_opposite_interests(self):
        target = target_profile.build_target(" astronomy, music, ")
        self.assertEqual(anti.interests(target), ["astronomy", "music"])
        self.assertEqual(target_profile.build_target(" , ")["interests"], [topic for _, topic in target_profile.CATEGORIES])

    def test_new_plan_ignores_legacy_opposite_without_research_rerun(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            (folder / "persona.json").write_text(json.dumps({"persona": {"interests": ["software", "technology", "programming"], "summary": "The current interests concern software and technology.", "evidence": [{"claim": "Software interests", "source": "Browser searches"}]}, "anti_persona": {"interests": ["UNWANTED_LEGACY_OPPOSITE"], "values": ["REVERSED_VALUE"]}}), encoding="utf-8")
            (folder / "summary.json").write_text('{"chrome":{"searches":[]}}', encoding="utf-8")
            args = SimpleNamespace(check=False, goal=None, ais=None, stages=10, attempts=1, model="test", host="http://localhost:11434", days_per_stage=5)
            scores = dict(stages=10, min_cos=0.9, max_step=0.1, backslides=0, coverage=1, valid=True)
            with patch.object(anti, "OUT", folder), patch.object(anti, "ROADMAP_F", folder / "roadmap.json"), patch.object(anti, "chosen_ais", return_value=[]), patch.object(anti, "score", return_value=scores), patch.object(anti, "save_roadmap") as save, patch.object(anti, "print_plan"), patch.object(persona, "llm_json", return_value={"stages": [{"theme": "Gardening", "search_queries": ["plant seeds"]}]}) as model:
                self.assertEqual(anti.cmd_plan(args), 0)
            prompt = model.call_args.args[0]
            self.assertNotIn("UNWANTED_LEGACY_OPPOSITE", prompt)
            self.assertNotIn("REVERSED_VALUE", prompt)
            for _, topic in target_profile.CATEGORIES:
                self.assertIn(topic, prompt)
            self.assertEqual(save.call_args.args[0]["anti_persona"]["interests"], target_profile.build_target()["interests"])
            self.assertIsNone(save.call_args.args[0]["approved"])

    def test_categories_are_available_in_interface_status(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            with patch.object(app, "ollama_models", return_value=[]), patch.object(app, "chrome_found", return_value=True), patch.object(app, "scheduled", return_value=False), patch.object(anti, "OUT", folder), patch.object(anti, "ROADMAP_F", folder / "missing"), patch.object(anti, "detected", return_value=[]), patch.object(anti, "chosen_ais", return_value=[]):
                status = app.status()
        self.assertEqual(status["target_categories"], [label for label, _ in target_profile.CATEGORIES])
        self.assertIn('id="targetcategories"', app.PAGE)
        self.assertNotIn("your opposite", app.PAGE)


if __name__ == "__main__":
    unittest.main()
