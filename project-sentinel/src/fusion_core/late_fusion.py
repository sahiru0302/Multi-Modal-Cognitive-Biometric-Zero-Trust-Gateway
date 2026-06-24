from typing import Dict, Any

class LateFusionModel:
    def __init__(self, biometric_weight: float = 0.6, cognitive_weight: float = 0.4):
        self.b_weight = biometric_weight
        self.c_weight = cognitive_weight

    def fuse_scores(self, biometric_score: float, cognitive_score: float) -> float:
        """Calculates weighted sum of risks."""
        return (biometric_score * self.b_weight) + (cognitive_score * self.c_weight)
