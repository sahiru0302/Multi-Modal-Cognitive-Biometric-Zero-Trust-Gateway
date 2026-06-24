# Project Sentinel

End-to-End Multimodal Deepfake and Cognitive Firewall Scaffold.

## Architecture

1. **Biometric Engine**: Detects deepfakes via video (rPPG) and audio frequency analysis.
2. **Cognitive Engine**: Detects prompt injection and masks PII in text payloads.
3. **Fusion Core**: Aggregates biometric and cognitive risk scores to make an Allow/Flag/Block decision.
4. **API**: FastAPI backend exposing the engines.
5. **Dashboard**: Next.js frontend to visualize security events.

## Setup

1. Install Python dependencies:
   `ash
   pip install -r requirements.txt
   `
2. Run the API:
   `ash
   uvicorn src.api.main:app --reload
   `
3. Run the Frontend (in dashboard):
   `ash
   npm install
   npm run dev
   `

Note: The machine learning models in src/biometric_engine and src/cognitive_engine are currently mocked to provide a runnable scaffolding.
