import os

base = '.'

files = {
    'deployment/Dockerfile': '''\
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
COPY config/ config/

EXPOSE 8000

CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
''',

    'deployment/docker-compose.yml': '''\
version: '3.8'

services:
  api:
    build:
      context: ..
      dockerfile: deployment/Dockerfile
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=production
    volumes:
      - ../config:/app/config

  frontend:
    # Assuming Next.js app will be built here, or run via dev server
    image: node:18-alpine
    working_dir: /app
    volumes:
      - ../dashboard:/app
    command: sh -c "npm install && npm run dev"
    ports:
      - "3000:3000"
    depends_on:
      - api
''',

    'deployment/k8s-spec.yml': '''\
apiVersion: apps/v1
kind: Deployment
metadata:
  name: sentinel-api
spec:
  replicas: 2
  selector:
    matchLabels:
      app: sentinel-api
  template:
    metadata:
      labels:
        app: sentinel-api
    spec:
      containers:
      - name: sentinel-api
        image: sentinel-api:latest
        ports:
        - containerPort: 8000
---
apiVersion: v1
kind: Service
metadata:
  name: sentinel-api-service
spec:
  selector:
    app: sentinel-api
  ports:
    - protocol: TCP
      port: 80
      targetPort: 8000
  type: LoadBalancer
''',

    'tests/test_fusion.py': '''\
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
''',
    
    'README.md': '''\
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
'''
}

for filepath, content in files.items():
    full_path = os.path.join(base, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

print('Deployment scripts, tests, and README created.')
