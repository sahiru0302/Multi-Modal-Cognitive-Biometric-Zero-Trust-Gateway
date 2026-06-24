from .late_fusion import LateFusionModel
from typing import Dict, Any

class DecisionEngine:
    def __init__(self, config: Dict[str, Any]):
        fusion_cfg = config.get("fusion", {})
        self.fusion_model = LateFusionModel(
            biometric_weight=fusion_cfg.get("biometric_weight", 0.6),
            cognitive_weight=fusion_cfg.get("cognitive_weight", 0.4)
        )
        self.block_threshold = fusion_cfg.get("block_threshold", 0.75)
        self.alert_threshold = fusion_cfg.get("alert_threshold", 0.50)

    def evaluate(self, biometric_result: Dict[str, Any], cognitive_result: Dict[str, Any]) -> Dict[str, Any]:
        b_score = max(
            biometric_result.get("vision_risk_score", 0.0),
            biometric_result.get("audio_risk_score", 0.0)
        )
        c_score = cognitive_result.get("cognitive_risk_score", 0.0)
        
        final_score = self.fusion_model.fuse_scores(b_score, c_score)
        
        action = "ALLOW"
        if final_score >= self.block_threshold:
            action = "BLOCK"
        elif final_score >= self.alert_threshold:
            action = "FLAG"

        return {
            "final_risk_score": round(final_score, 3),
            "action": action,
            "components": {
                "biometric_max_score": b_score,
                "cognitive_score": c_score
            }
        }
