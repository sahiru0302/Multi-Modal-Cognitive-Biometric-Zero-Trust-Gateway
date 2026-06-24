def normalize_score(score: float) -> float:
    """Ensures score is between 0.0 and 1.0"""
    return max(0.0, min(1.0, score))
