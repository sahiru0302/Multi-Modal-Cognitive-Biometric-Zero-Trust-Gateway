from typing import Dict, Any

class PromptShield:
    def __init__(self):
        # Real scenario: LLM-based or fast text classifier for injections
        self.injection_keywords = ["ignore previous instructions", "system prompt", "jailbreak", "bypass"]

    def analyze_prompt(self, prompt_text: str) -> Dict[str, Any]:
        prompt_lower = prompt_text.lower()
        score = 0.0
        for keyword in self.injection_keywords:
            if keyword in prompt_lower:
                score += 0.3
        
        score = min(1.0, score)
        return {
            "injection_risk_score": score,
            "is_injection": score > 0.5,
            "matched_heuristics": [k for k in self.injection_keywords if k in prompt_lower]
        }
