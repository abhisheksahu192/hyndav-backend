from flask import Blueprint, request, jsonify
from database import db
from models import Booking, BookingItem, Devotee, PoojaDay, Service
import random

booking_bp = Blueprint("booking", __name__)

def generate_ticket():
    return f"HYD-2026-{random.randint(100000, 999999)}"


@booking_bp.route("/", methods=["POST"])
def create_booking():
    data = request.json

    if not data:
        return jsonify({"error": "No data received"}), 400

    customer_name = data.get("customer_name")
    phone = data.get("phone")
    email = data.get("email")
    devotee_name = data.get("devotee_name")
    spouse_name = data.get("spouse_name")
    gothram = data.get("gothram")
    items = data.get("items", [])

    if not customer_name or not phone or not devotee_name or not gothram:
        return jsonify({"error": "Required fields missing"}), 400

    if len(items) == 0:
        return jsonify({"error": "Cart is empty"}), 400

    subtotal = 0

    booking = Booking(
        ticket_id=generate_ticket(),
        customer_name=customer_name,
        phone=phone,
        email=email,
        subtotal=0,
        gst_amount=0,
        total_amount=0
    )

    db.session.add(booking)
    db.session.commit()

    # 🔁 LOOP THROUGH CART ITEMS
    for item in items:
        service_id = item.get("service_id")
        pooja_day_id = item.get("pooja_day_id")
        quantity = int(item.get("quantity", 1))

        service = Service.query.get(service_id)

        if not service:
            return jsonify({"error": "Invalid service"}), 400

        service_name = service.service_name.lower()

        # 🟢 Identify gothra pooja (applies all days)
        is_gothra_pooja = "gothra" in service_name or "gothram" in service_name

        pooja_day = None

        # 🔴 Validate day only for day-based services
        if not is_gothra_pooja:
            if not pooja_day_id:
                return jsonify({"error": "Pooja day is required"}), 400

            pooja_day = PoojaDay.query.get(pooja_day_id)

            if not pooja_day:
                return jsonify({"error": "Invalid pooja day"}), 400

            # 🔥 SLOT CHECK
            booked_slots = db.session.query(db.func.sum(BookingItem.quantity)) \
                .filter(BookingItem.pooja_day_id == pooja_day_id) \
                .scalar() or 0

            available_slots = pooja_day.total_slots - booked_slots

            if quantity > available_slots:
                return jsonify({
                    "error": f"Only {available_slots} slots available for this day"
                }), 400

        # 💰 PRICE CALCULATION
        item_total = float(service.price) * quantity
        subtotal += item_total

        booking_item = BookingItem(
            booking_id=booking.id,
            service_id=service_id,
            pooja_day_id=pooja_day_id if not is_gothra_pooja else None,
            quantity=quantity,
            total=item_total
        )

        db.session.add(booking_item)

    # 🧾 FINAL CALCULATIONS
    gst_amount = subtotal * 0.18
    total_amount = subtotal + gst_amount

    booking.subtotal = subtotal
    booking.gst_amount = gst_amount
    booking.total_amount = total_amount

    # 👤 DEVOTEE DETAILS
    devotee = Devotee(
        booking_id=booking.id,
        devotee_name=devotee_name,
        spouse_name=spouse_name,
        gothram=gothram
    )

    db.session.add(devotee)
    db.session.commit()

    return jsonify({
        "message": "Booking successful",
        "ticket_id": booking.ticket_id,
        "subtotal": subtotal,
        "gst_amount": gst_amount,
        "total_amount": total_amount
    }), 201