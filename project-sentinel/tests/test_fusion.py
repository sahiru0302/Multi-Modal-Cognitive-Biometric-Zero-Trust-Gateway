import pytest
from src.fusion_core.decision_engine import DecisionEngine

def test_decision_engine_block():
    config = {
        "fusion": {"biometric_weight": 0.5, "cognitive_weight": 0.5, "block_threshold": 0.7, "alert_threshold": 0.4}
    }
    engine = DecisionEngine(config)
    
    # 0.8 * 0.5 + 0.9 * 0.5 = 0.4 + 0.45 = 0.85 (> 0.7) -> BLOCK
    res = engine.evaluate({"vision_risk_score": 0.8}, {"cognitive_risk_score": 0.9})
    assert res["action"] == "BLOCK"
    assert res["final_risk_score"] == 0.85

def test_decision_engine_allow():
    config = {
        "fusion": {"biometric_weight": 0.5, "cognitive_weight": 0.5, "block_threshold": 0.7, "alert_threshold": 0.4}
    }
    engine = DecisionEngine(config)
    
    # 0.1 * 0.5 + 0.2 * 0.5 = 0.05 + 0.1 = 0.15 (< 0.4) -> ALLOW
    res = engine.evaluate({"vision_risk_score": 0.1}, {"cognitive_risk_score": 0.2})
    assert res["action"] == "ALLOW"
    assert res["final_risk_score"] == 0.15
