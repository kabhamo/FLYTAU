from flask import Blueprint, jsonify
from services.customer_service import get_customer_by_id

customer_bp = Blueprint("customer_bp", __name__, url_prefix="/customers")

def _customer_to_dict(c):
    return {
        "customer_id": c.customer_id,
        "customer_type": c.customer_type,
        "full_name_en": c.full_name_en,
        "email": c.email,
        "phone": c.phone,
    }

@customer_bp.get("/<int:customer_id>")
def get_customer_route(customer_id: int):
    customer = get_customer_by_id(customer_id)

    if not customer:
        return jsonify({"success": False, "error": "Customer not found"}), 404

    return jsonify({"success": True, "customer": _customer_to_dict(customer)}), 200

# ===== Add yours =====
