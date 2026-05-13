from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(Integer, ForeignKey("users.id"))
    restaurant_id = Column(Integer, ForeignKey("users.id"))

    status = Column(String, default="pending")
    # pending → accepted → preparing → picked_up → delivered