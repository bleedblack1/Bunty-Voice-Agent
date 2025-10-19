"""Database Manager"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from typing import List, Optional
import uuid
from .models import Base, Item, Order, OrderItem

class DatabaseManager:
    def __init__(self, db_url: str):
        self.engine = create_engine(db_url, echo=False)
        Base.metadata.create_all(self.engine)
        self.SessionLocal = sessionmaker(bind=self.engine)
    
    def get_session(self):
        return self.SessionLocal()
    
    # ========================================================================
    # ITEM OPERATIONS
    # ========================================================================
    
    def add_item(self, name: str, price: float, description: str = "", 
                 category: str = "general", stock_quantity: int = 100):
        session = self.get_session()
        try:
            item = Item(name=name.lower(), price=price, description=description,
                       category=category, stock_quantity=stock_quantity, available=True)
            session.add(item)
            session.commit()
            session.refresh(item)
            return item
        finally:
            session.close()
    
    def search_item_by_name(self, item_name: str) -> Optional[Item]:
        session = self.get_session()
        try:
            return session.query(Item).filter(
                Item.name.ilike(f"%{item_name.lower()}%"),
                Item.available == True
            ).first()
        finally:
            session.close()
    
    def get_all_items(self, available_only: bool = True) -> List[Item]:
        session = self.get_session()
        try:
            query = session.query(Item)
            if available_only:
                query = query.filter(Item.available == True)
            return query.all()
        finally:
            session.close()
    
    def get_item_by_id(self, item_id: int) -> Optional[Item]:
        session = self.get_session()
        try:
            return session.query(Item).filter(Item.id == item_id).first()
        finally:
            session.close()
    
    def update_item_stock(self, item_id: int, quantity: int):
        session = self.get_session()
        try:
            item = session.query(Item).filter(Item.id == item_id).first()
            if item:
                item.stock_quantity -= quantity
                if item.stock_quantity <= 0:
                    item.available = False
                    item.stock_quantity = 0
                session.commit()
                return True
            return False
        finally:
            session.close()
    
    # ========================================================================
    # ORDER OPERATIONS
    # ========================================================================
    
    def create_order(self, location: str, payment_mode: str, 
                    customer_name: str = None, customer_phone: str = None):
        session = self.get_session()
        try:
            order_number = f"ORD-{uuid.uuid4().hex[:8].upper()}"
            order = Order(order_number=order_number, location=location,
                         payment_mode=payment_mode.lower(), status='pending')
            session.add(order)
            session.commit()
            session.refresh(order)
            return order
        finally:
            session.close()
    
    def add_item_to_order(self, order_id: int, item_id: int, quantity: int):
        session = self.get_session()
        try:
            item = session.query(Item).filter(Item.id == item_id).first()
            if not item:
                raise ValueError("Item not found")
            
            subtotal = item.price * quantity
            order_item = OrderItem(order_id=order_id, item_id=item_id,
                                  quantity=quantity, unit_price=item.price,
                                  subtotal=subtotal)
            session.add(order_item)
            
            order = session.query(Order).filter(Order.id == order_id).first()
            order.total_amount += subtotal
            order.final_amount = order.total_amount
            
            # Update item stock
            item.stock_quantity -= quantity
            if item.stock_quantity <= 0:
                item.available = False
            
            session.commit()
            session.refresh(order_item)
            return order_item
        finally:
            session.close()
    
    def get_order_by_id(self, order_id: int):
        session = self.get_session()
        try:
            return session.query(Order).filter(Order.id == order_id).first()
        finally:
            session.close()
    
    def get_order_by_number(self, order_number: str):
        session = self.get_session()
        try:
            return session.query(Order).filter(Order.order_number == order_number).first()
        finally:
            session.close()
    
    def get_all_orders(self, limit: int = 100):
        """Get all orders with limit"""
        session = self.get_session()
        try:
            return session.query(Order).order_by(Order.created_at.desc()).limit(limit).all()
        finally:
            session.close()
    
    def update_order_status(self, order_id: int, new_status: str):
        session = self.get_session()
        try:
            order = session.query(Order).filter(Order.id == order_id).first()
            if order:
                order.status = new_status
                session.commit()
                return True
            return False
        finally:
            session.close()
    
    def cancel_order(self, order_id: int):
        session = self.get_session()
        try:
            order = session.query(Order).filter(Order.id == order_id).first()
            if order:
                # Restore stock
                for order_item in order.items:
                    item = session.query(Item).filter(Item.id == order_item.item_id).first()
                    if item:
                        item.stock_quantity += order_item.quantity
                        item.available = True
                order.status = 'cancelled'
                session.commit()
                return True
            return False
        finally:
            session.close()
    
    # ========================================================================
    # STATISTICS
    # ========================================================================
    
    def get_total_orders(self):
        session = self.get_session()
        try:
            return session.query(Order).count()
        finally:
            session.close()
    
    def get_total_revenue(self):
        session = self.get_session()
        try:
            result = session.query(Order).filter(Order.status == 'delivered').all()
            return sum(order.final_amount for order in result)
        finally:
            session.close()
    
    def get_popular_items(self, limit: int = 10):
        session = self.get_session()
        try:
            from sqlalchemy import func
            result = session.query(
                Item.name,
                func.sum(OrderItem.quantity).label('total_quantity')
            ).join(OrderItem).group_by(Item.name).order_by(
                func.sum(OrderItem.quantity).desc()
            ).limit(limit).all()
            return result
        finally:
            session.close()
