from flask import Blueprint, jsonify
from models import Service

service_bp = Blueprint("services", __name__)

@service_bp.route("/", methods=["GET"])
def get_services():
    services = Service.query.all()

    return jsonify([
        {
            "id": s.id,
            "name": s.service_name,
            "price": s.price,
            "gst": s.gst
        }
        for s in services
    ])