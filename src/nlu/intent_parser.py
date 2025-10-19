"""Intent Parser"""
from typing import Dict

class IntentParser:
    def __init__(self):
        self.intent_patterns = {
            'place_order': ['order', 'want', 'need', 'get', 'buy', 'give', 'like'],
            'confirm': ['yes', 'yeah', 'yep', 'sure', 'ok', 'okay', 'confirm', 'correct'],
            'cancel': ['no', 'nope', 'cancel', 'stop', 'exit', 'quit', 'abort'],
            'help': ['help', 'what can you do', 'commands'],
        }
    
    def parse_intent(self, text: str) -> Dict:
        text_lower = text.lower().strip()
        intent_result = {'type': 'unknown', 'confidence': 0.0, 'original_text': text}
        
        for intent_type, keywords in self.intent_patterns.items():
            for keyword in keywords:
                if keyword in text_lower:
                    intent_result['type'] = intent_type
                    intent_result['confidence'] = 1.0 if text_lower == keyword else 0.9
                    return intent_result
        
        return intent_result
    
    def is_affirmative(self, text: str):
        return self.parse_intent(text)['type'] == 'confirm'
    
    def is_negative(self, text: str):
        return self.parse_intent(text)['type'] == 'cancel'
