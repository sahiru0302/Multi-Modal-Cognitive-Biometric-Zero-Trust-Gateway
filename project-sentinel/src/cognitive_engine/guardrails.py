from .prompt_shield import PromptShield
from .pii_masker import PIIMasker
from typing import Dict, Any

class Guardrails:
    def __init__(self):
        self.shield = PromptShield()
        self.masker = PIIMasker()

    def process_request(self, prompt: str) -> Dict[str, Any]:
        masked_prompt = self.masker.mask(prompt)
        shield_results = self.shield.analyze_prompt(prompt) # analyze original or masked?
        
        return {
            "original_prompt": prompt,
            "masked_prompt": masked_prompt,
            "shield_analysis": shield_results,
            "cognitive_risk_score": shield_results["injection_risk_score"]
        }
