"""State Machine"""
from enum import Enum

class ConversationState(Enum):
    IDLE = "idle"
    WAITING_FOR_ITEM = "waiting_for_item"
    WAITING_FOR_QUANTITY = "waiting_for_quantity"
    WAITING_FOR_LOCATION = "waiting_for_location"
    WAITING_FOR_PAYMENT = "waiting_for_payment"
    CONFIRMING_ORDER = "confirming_order"
    ORDER_PLACED = "order_placed"
    CANCELLED = "cancelled"

class StateMachine:
    def __init__(self):
        self.current_state = ConversationState.IDLE
        self.previous_state = None
    
    def transition(self, new_state: ConversationState):
        print(f"🔄 State: {self.current_state.value} → {new_state.value}")
        self.previous_state = self.current_state
        self.current_state = new_state
    
    def reset(self):
        self.previous_state = self.current_state
        self.current_state = ConversationState.IDLE
