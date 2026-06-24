import os
import json

base = '.'

files = {
    'config/config.yaml': 'api:\n  host: "0.0.0.0"\n  port: 8000\nkafka:\n  bootstrap_servers: "localhost:9092"\n  media_topic: "media_stream"\n  prompt_topic: "prompt_stream"\n  alerts_topic: "threat_alerts"\ndatabase:\n  url: "postgresql://user:password@localhost:5432/sentinel"\n',
    'config/model_config.yaml': 'fusion:\n  biometric_weight: 0.6\n  cognitive_weight: 0.4\n  block_threshold: 0.75\n  alert_threshold: 0.50\nbiometric:\n  vision_threshold: 0.6\n  audio_threshold: 0.6\ncognitive:\n  injection_threshold: 0.7\n  pii_sensitivity: "high"\n',
    'data/.gitignore': 'raw/*\n!raw/.gitkeep\nprocessed/*\n!processed/.gitkeep\n',
    'data/raw/.gitkeep': '',
    'data/processed/.gitkeep': '',
    'notebooks/01_biometric_training.ipynb': '{"cells":[],"metadata":{},"nbformat":4,"nbformat_minor":5}',
    'notebooks/02_cognitive_firewall.ipynb': '{"cells":[],"metadata":{},"nbformat":4,"nbformat_minor":5}',
    'notebooks/03_fusion_core_testing.ipynb': '{"cells":[],"metadata":{},"nbformat":4,"nbformat_minor":5}',
    'src/__init__.py': '',
    'src/biometric_engine/__init__.py': '',
    'src/cognitive_engine/__init__.py': '',
    'src/fusion_core/__init__.py': '',
    'src/pipeline/__init__.py': '',
    'src/api/__init__.py': '',
    'tests/__init__.py': ''
}

for filepath, content in files.items():
    full_path = os.path.join(base, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

print('Boilerplate files created successfully.')
