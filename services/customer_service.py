from extensions import db
from models.customer import Customer

def get_customer_by_id(customer_id: int) -> Customer | None:
    # SQLAlchemy 2 style (works well with Flask-SQLAlchemy)
    return db.session.get(Customer, customer_id)

# ===== Add yours =====