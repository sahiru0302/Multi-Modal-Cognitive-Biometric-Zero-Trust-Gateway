import os

base = '.'

files = {
    'src/biometric_engine/utils.py': '''\
def normalize_score(score: float) -> float:
    \"\"\"Ensures score is between 0.0 and 1.0\"\"\"
    return max(0.0, min(1.0, score))
''',

    'src/biometric_engine/vision_detector.py': '''\
import random
from typing import Dict, Any

class VisionDetector:
    def __init__(self):
        # In a real scenario, this would load a PyTorch/TensorFlow model for rPPG
        print("Initializing VisionDetector (Mock)")

    def analyze_frame(self, frame_data: bytes) -> Dict[str, Any]:
        \"\"\"
        Mocks analyzing a video frame for deepfake artifacts using rPPG.
        Returns a risk score between 0.0 (real) and 1.0 (fake).
        \"\"\"
        # Mock logic: return a random score, leaning towards safe
        score = random.uniform(0.0, 0.4) if random.random() > 0.2 else random.uniform(0.6, 1.0)
        return {
            "vision_risk_score": round(score, 3),
            "artifacts_detected": score > 0.6,
            "details": "Mock rPPG analysis completed."
        }
''',

    'src/biometric_engine/audio_detector.py': '''\
import random
from typing import Dict, Any

class AudioDetector:
    def __init__(self):
        # Real scenario: load a model for MFCC extraction and frequency analysis
        print("Initializing AudioDetector (Mock)")

    def analyze_audio(self, audio_data: bytes) -> Dict[str, Any]:
        \"\"\"
        Mocks analyzing audio clips for AI-generated voice patterns.
        \"\"\"
        score = random.uniform(0.0, 0.3) if random.random() > 0.15 else random.uniform(0.7, 0.95)
        return {
            "audio_risk_score": round(score, 3),
            "synthetic_voice_probability": round(score, 3),
            "details": "Mock audio frequency analysis completed."
        }
''',

    'src/cognitive_engine/prompt_shield.py': '''\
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
''',

    'src/cognitive_engine/pii_masker.py': '''\
import re

class PIIMasker:
    def __init__(self):
        # Basic regex patterns for mock PII masking
        self.patterns = {
            "email": r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
            "phone": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        }

    def mask(self, text: str) -> str:
        masked_text = text
        for pii_type, pattern in self.patterns.items():
            masked_text = re.sub(pattern, f"[REDACTED {pii_type.upper()}]", masked_text)
        return masked_text
''',

    'src/cognitive_engine/guardrails.py': '''\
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
''',

    'src/fusion_core/late_fusion.py': '''\
from typing import Dict, Any

class LateFusionModel:
    def __init__(self, biometric_weight: float = 0.6, cognitive_weight: float = 0.4):
        self.b_weight = biometric_weight
        self.c_weight = cognitive_weight

    def fuse_scores(self, biometric_score: float, cognitive_score: float) -> float:
        \"\"\"Calculates weighted sum of risks.\"\"\"
        return (biometric_score * self.b_weight) + (cognitive_score * self.c_weight)
''',

    'src/fusion_core/decision_engine.py': '''\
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
''',

    'src/pipeline/kafka_consumer.py': '''\
class MockKafkaConsumer:
    def __init__(self, topic: str):
        self.topic = topic
        print(f"Mock Kafka Consumer connected to {topic}")

    def consume(self):
        # Yield mock messages
        import time
        import random
        while True:
            time.sleep(2)
            yield {
                "id": f"msg-{random.randint(1000,9999)}",
                "type": self.topic,
                "payload": "mock_data_payload"
            }
''',

    'src/pipeline/kafka_producer.py': '''\
class MockKafkaProducer:
    def __init__(self, topic: str):
        self.topic = topic
        print(f"Mock Kafka Producer ready for {topic}")

    def send(self, message: dict):
        print(f"[KAFKA PRODUCE -> {self.topic}] {message}")
        return True
'''
}

for filepath, content in files.items():
    full_path = os.path.join(base, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

print('Engine and Pipeline files created successfully.')
