"""Entity Extractor"""
import re
from typing import Optional, List
from fuzzywuzzy import fuzz

class EntityExtractor:
    def __init__(self):
        self.quantity_map = {
            'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
            'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10
        }
        self.payment_keywords = {
            'cash': ['cash', 'cod'],
            'card': ['card', 'credit', 'debit'],
            'upi': ['upi', 'paytm', 'phonepe', 'gpay', 'google pay']
        }
    
    def extract_quantity(self, text: str) -> Optional[int]:
        text_lower = text.lower()
        numbers = re.findall(r'\b\d+\b', text)
        if numbers:
            return int(numbers[0])
        for word, num in self.quantity_map.items():
            if word in text_lower:
                return num
        if text_lower.startswith('a ') or text_lower.startswith('an '):
            return 1
        return None
    
    def extract_item_name(self, text: str, available_items: List[str], threshold=70) -> Optional[str]:
        text_lower = text.lower()
        best_match = None
        best_score = 0
        
        for item in available_items:
            if item.lower() in text_lower:
                return item
            score = fuzz.partial_ratio(item.lower(), text_lower)
            if score > best_score and score >= threshold:
                best_score = score
                best_match = item
        
        return best_match
    
    def extract_location(self, text: str) -> Optional[str]:
        location = text.strip()
        if len(location) > 10:
            return location
        return None
    
    def extract_payment_mode(self, text: str) -> Optional[str]:
        text_lower = text.lower()
        for payment_type, keywords in self.payment_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    return payment_type
        return None
