"""Conversation Manager"""
from typing import Dict
from .state_machine import StateMachine, ConversationState
from .prompt_templates import PromptTemplates
from ..database.db_manager import DatabaseManager
from ..nlu.intent_parser import IntentParser
from ..nlu.entity_extractor import EntityExtractor

class ConversationManager:
    def __init__(self, db_manager: DatabaseManager):
        self.state_machine = StateMachine()
        self.db_manager = db_manager
        self.intent_parser = IntentParser()
        self.entity_extractor = EntityExtractor()
        self.prompts = PromptTemplates()
        self.context = {}
        self.retry_count = 0
        self.max_retries = 3
        print("🤖 Conversation Manager initialized")
    
    def start_conversation(self):
        self.reset_context()
        self.state_machine.transition(ConversationState.WAITING_FOR_ITEM)
        return self.prompts.get('greeting')
    
    def process_user_input(self, user_text: str):
        intent = self.intent_parser.parse_intent(user_text)
        current_state = self.state_machine.current_state
        
        if intent['type'] == 'cancel':
            self.state_machine.transition(ConversationState.CANCELLED)
            self.reset_context()
            return self.prompts.get('cancelled')
        
        if current_state == ConversationState.WAITING_FOR_ITEM:
            return self._handle_item_input(user_text)
        elif current_state == ConversationState.WAITING_FOR_QUANTITY:
            return self._handle_quantity_input(user_text)
        elif current_state == ConversationState.WAITING_FOR_LOCATION:
            return self._handle_location_input(user_text)
        elif current_state == ConversationState.WAITING_FOR_PAYMENT:
            return self._handle_payment_input(user_text)
        elif current_state == ConversationState.CONFIRMING_ORDER:
            return self._handle_confirmation(intent)
        
        return self.prompts.get('error')
    
    def _handle_item_input(self, user_text):
        all_items = self.db_manager.get_all_items()
        item_names = [item.name for item in all_items]
        item_name = self.entity_extractor.extract_item_name(user_text, item_names)
        
        if item_name:
            item = self.db_manager.search_item_by_name(item_name)
            if item:
                self.context['item'] = item.name
                self.context['item_id'] = item.id
                self.context['item_price'] = item.price
                self.state_machine.transition(ConversationState.WAITING_FOR_QUANTITY)
                return self.prompts.get('ask_quantity', item_name=item.name, price=item.price)
        
        return self.prompts.get('item_not_found', user_input=user_text)
    
    def _handle_quantity_input(self, user_text):
        quantity = self.entity_extractor.extract_quantity(user_text)
        if quantity and quantity > 0:
            self.context['quantity'] = quantity
            self.state_machine.transition(ConversationState.WAITING_FOR_LOCATION)
            return self.prompts.get('ask_location')
        return self.prompts.get('invalid_quantity')
    
    def _handle_location_input(self, user_text):
        location = self.entity_extractor.extract_location(user_text)
        if location:
            self.context['location'] = location
            self.state_machine.transition(ConversationState.WAITING_FOR_PAYMENT)
            return self.prompts.get('ask_payment')
        return "Please provide a complete delivery address."
    
    def _handle_payment_input(self, user_text):
        payment_mode = self.entity_extractor.extract_payment_mode(user_text)
        if payment_mode:
            self.context['payment_mode'] = payment_mode
            self.state_machine.transition(ConversationState.CONFIRMING_ORDER)
            return self._generate_order_summary()
        return self.prompts.get('invalid_payment')
    
    def _handle_confirmation(self, intent):
        if intent['type'] == 'confirm':
            try:
                order = self.db_manager.create_order(
                    location=self.context['location'],
                    payment_mode=self.context['payment_mode']
                )
                self.db_manager.add_item_to_order(
                    order_id=order.id,
                    item_id=self.context['item_id'],
                    quantity=self.context['quantity']
                )
                self.state_machine.transition(ConversationState.ORDER_PLACED)
                return self.prompts.get('order_success', 
                    order_number=order.order_number,
                    total_amount=order.final_amount)
            except Exception as e:
                print(f"❌ Error: {e}")
                return "Sorry, there was an error placing your order."
        
        self.state_machine.transition(ConversationState.CANCELLED)
        self.reset_context()
        return "Order cancelled."
    
    def _generate_order_summary(self):
        total_price = self.context['item_price'] * self.context['quantity']
        return self.prompts.get('order_summary',
            item_name=self.context['item'],
            quantity=self.context['quantity'],
            total_price=total_price,
            location=self.context['location'],
            payment_mode=self.context['payment_mode'])
    
    def reset_context(self):
        self.context = {}
        self.retry_count = 0
        self.state_machine.reset()
