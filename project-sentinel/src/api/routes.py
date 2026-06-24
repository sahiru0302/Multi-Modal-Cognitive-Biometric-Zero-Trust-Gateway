from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import yaml
import os

from src.biometric_engine.vision_detector import VisionDetector
from src.biometric_engine.audio_detector import AudioDetector
from src.cognitive_engine.guardrails import Guardrails
from src.fusion_core.decision_engine import DecisionEngine

router = APIRouter()

# Load mock config
config_path = os.path.join(os.path.dirname(__file__), '../../config/model_config.yaml')
try:
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
except Exception:
    config = {}

# Initialize mock engines
vision_detector = VisionDetector()
audio_detector = AudioDetector()
guardrails = Guardrails()
decision_engine = DecisionEngine(config)

class AnalyzeRequest(BaseModel):
    media_type: str # "video", "audio", "text"
    payload: str # Mock payload
    
@router.post("/analyze")
async def analyze_input(request: AnalyzeRequest):
    try:
        biometric_res = {}
        cognitive_res = {}
        
        if request.media_type in ["video", "image"]:
            # Mock sending bytes
            biometric_res = vision_detector.analyze_frame(b"mock_frame")
        elif request.media_type == "audio":
            biometric_res = audio_detector.analyze_audio(b"mock_audio")
            
        if request.payload:
            cognitive_res = guardrails.process_request(request.payload)
            
        decision = decision_engine.evaluate(biometric_res, cognitive_res)
        
        return {
            "status": "success",
            "decision": decision,
            "biometric_analysis": biometric_res,
            "cognitive_analysis": cognitive_res
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
