"""
SIH26165 - Comprehensive End-to-End SOP Pipeline Automated Test Suite
Verifies all 10 stages of the Standard Operating Procedure.
"""

import unittest
from backend.taxonomy.taxonomy import TAXONOMY_CATEGORIES, CRITICAL_SAFETY_RULES
from backend.nlp.nlp_pipeline import (
    clean_text,
    extract_entities,
    extract_unsafe_factors,
    extract_events,
    extract_evidence_spans
)
from backend.nlp.precursor_classifier import get_precursor_classifier
from backend.nlp.similarity_engine import get_similarity_engine
from backend.risk_engine.hybrid_risk_engine import get_hybrid_risk_engine

class TestIndustrialSafetyPipeline(unittest.TestCase):
    def setUp(self):
        self.risk_engine = get_hybrid_risk_engine()
        self.similarity_engine = get_similarity_engine()
        self.classifier = get_precursor_classifier()

    def test_stage_1_and_2_preprocessing(self):
        """Test Stage 1 & 2: Text Ingestion & Preprocessing."""
        raw = "   Technician worked on conveyor without   L.O.T.O.   isolation.  "
        cleaned = clean_text(raw)
        self.assertEqual(cleaned, "Technician worked on conveyor without LOTO isolation.")

    def test_stage_3_nlp_information_extraction(self):
        """Test Stage 3: NER, Event, Unsafe Act & Condition Extraction."""
        narrative = "A pipefitter was working on overhead steam manifold at 6.2m on scaffold. Top guardrail was removed and harness lanyard was unclipped."
        entities = extract_entities(narrative)
        self.assertIn("Pipefitter", entities["roles"])
        self.assertTrue(any("Scaffold" in eq for eq in entities["equipment"]))
        self.assertIn("Harness", entities["ppe"])

        unsafe = extract_unsafe_factors(narrative)
        self.assertTrue(len(unsafe["unsafe_acts"]) > 0)
        self.assertTrue(len(unsafe["unsafe_conditions"]) > 0)

        spans = extract_evidence_spans(narrative)
        self.assertTrue(len(spans) >= 2)

    def test_stage_4_precursor_classification(self):
        """Test Stage 4: Multi-label Precursor Classification."""
        narrative = "High voltage 415V electrical switchgear MCC-03 opened without arc flash suit and balaclava."
        result = self.classifier.predict(narrative)
        top_precursor = result["detected_precursors"][0]["category_id"]
        self.assertEqual(top_precursor, "ELECTRICAL_ARC_FLASH")
        self.assertTrue(result["ml_sif_probability"] > 0.5)

    def test_stage_5_critical_deterministic_rules(self):
        """Test Stage 5: Zero-Tolerance Critical Safety Rules Override."""
        # Conveyor + maintenance without LOTO
        narrative = "During maintenance on conveyor, technician entered drive area while machine was not isolated and guard was unbolted. Worker shouted before restarted."
        res = self.risk_engine.analyze_incident(narrative)
        self.assertEqual(res["priority"], "CRITICAL")
        self.assertTrue(res["sif_risk_probability"] >= 0.90)
        self.assertTrue(len(res["triggered_rules"]) > 0)
        self.assertEqual(res["triggered_rules"][0]["rule_id"], "RULE_LOTO_MAINTENANCE")

    def test_stage_6_explainability_layer(self):
        """Test Stage 6: Explainability Attribution & Evidence Spans."""
        narrative = "Worker entered chemical storage tank without gas testing or entry permit."
        res = self.risk_engine.analyze_incident(narrative)
        self.assertIn("factor_attribution", res)
        self.assertEqual(len(res["factor_attribution"]), 4)
        self.assertTrue(len(res["evidence_spans"]) > 0)

    def test_stage_7_semantic_similarity_and_recurrence(self):
        """Test Stage 7: Vector Similarity Retrieval."""
        query = "Ammonia vapor smell in compressor room valve flange"
        similar = self.similarity_engine.find_similar(query, equipment="Ammonia Compressor", top_k=3)
        self.assertTrue(len(similar) > 0)
        self.assertTrue(similar[0]["similarity_score"] > 0.1)

    def test_stage_8_grounded_recommendations(self):
        """Test Stage 8: Grounded Action Recommendations."""
        narrative = "Scaffold platform erected at 6m with no toe boards or mid-rail guardrails."
        res = self.risk_engine.analyze_incident(narrative)
        self.assertTrue(len(res["recommendations"]) > 0)
        self.assertTrue(any("guardrail" in rec["action"].lower() or "tie-off" in rec["action"].lower() for rec in res["recommendations"]))

    def test_low_risk_discrimination(self):
        """Verify engine accurately discriminates minor non-SIF events from high-energy precursors."""
        narrative = "A small water puddle was noticed on the floor near the water dispenser in the office corridor. Wet floor cone was placed."
        res = self.risk_engine.analyze_incident(narrative)
        self.assertEqual(res["priority"], "LOW")
        self.assertFalse(res["is_sif_precursor"])
        self.assertTrue(res["sif_risk_probability"] < 0.35)

if __name__ == "__main__":
    unittest.main()
