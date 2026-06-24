import re

class PIIMasker:
    def __init__(self):
        # Basic regex patterns for mock PII masking
        self.patterns = {
            "email": r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
            "phone": r'\d{3}[-.]?\d{3}[-.]?\d{4}'
        }

    def mask(self, text: str) -> str:
        masked_text = text
        for pii_type, pattern in self.patterns.items():
            masked_text = re.sub(pattern, f"[REDACTED {pii_type.upper()}]", masked_text)
        return masked_text
