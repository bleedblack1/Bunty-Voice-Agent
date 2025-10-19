"""Prompt Templates"""

class PromptTemplates:
    def __init__(self):
        self.templates = {
            'greeting': "Hello! I'm bunty, your voice assistant. What would you like to order today?",
            'ask_quantity': "Great choice! {item_name} costs rupees {price}. How many would you like?",
            'item_not_found': "Sorry, I couldn't find '{user_input}' in our menu. Could you try again?",
            'ask_location': "Perfect! Where should I deliver your order? Please provide your complete address.",
            'ask_payment': "How would you like to pay? You can choose cash, card, or UPI.",
            'order_summary': """Let me confirm your order:
• Item: {item_name}
• Quantity: {quantity}
• Total: ₹{total_price}
• Location: {location}
• Payment: {payment_mode}

Should I place this order? Please say yes to confirm or no to cancel.""",
            'order_success': "Awesome! Your order {order_number} has been placed successfully. Total amount is rupees {total_amount}. Thank you!",
            'cancelled': "Order cancelled. Say 'bunty' to start a new order.",
            'error': "Sorry, I didn't understand that. Could you please repeat?",
            'invalid_quantity': "I didn't catch that. Please tell me how many items you need.",
            'invalid_payment': "Please choose from cash, card, or UPI for payment.",
        }
    
    def get(self, key, **kwargs):
        template = self.templates.get(key, self.templates['error'])
        try:
            return template.format(**kwargs)
        except KeyError:
            return template
