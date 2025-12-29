from extensions import db

# Customer Entity

class Customer(db.Model):
    __tablename__ = "customer"

    customer_id = db.Column(db.Integer, primary_key=True)
    customer_type = db.Column(db.Enum("GUEST", "REGISTERED"), nullable=False)

    full_name_en = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(254), nullable=False, unique=True)
    phone = db.Column(db.String(30), nullable=False)