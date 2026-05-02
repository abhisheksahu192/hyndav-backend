from flask import Blueprint, jsonify
from models import PoojaDay, BookingItem
from database import db

pooja_bp = Blueprint("pooja", __name__)

@pooja_bp.route("/", methods=["GET"])
def get_pooja_days():
    days = PoojaDay.query.all()

    result = []
    for day in days:
        booked = db.session.query(db.func.sum(BookingItem.quantity))\
            .filter(BookingItem.pooja_day_id == day.id).scalar() or 0

        available = day.total_slots - booked

        result.append({
            "id": day.id,
            "day": day.day_number,
            "date": str(day.pooja_date),
            "name": day.english_name,
            "total_slots": day.total_slots,
            "booked": booked,
            "available": available
        })

    return jsonify(result)