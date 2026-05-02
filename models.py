from database import db
from datetime import datetime

# Pooja Days Table
class PoojaDay(db.Model):
    __tablename__ = "pooja_days"

    id = db.Column(db.Integer, primary_key=True)
    day_number = db.Column(db.Integer, nullable=False)
    pooja_date = db.Column(db.Date, nullable=False)
    weekday = db.Column(db.String(50))
    english_name = db.Column(db.Text)
    total_slots = db.Column(db.Integer, default=75)


# Services Table
class Service(db.Model):
    __tablename__ = "services"

    id = db.Column(db.Integer, primary_key=True)
    service_name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    gst = db.Column(db.Float, default=18)


# Bookings Table
class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.String(50), unique=True)

    customer_name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(100))

    subtotal = db.Column(db.Float)
    gst_amount = db.Column(db.Float)
    total_amount = db.Column(db.Float)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# Booking Items
class BookingItem(db.Model):
    __tablename__ = "booking_items"

    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey("bookings.id"))
    service_id = db.Column(db.Integer, db.ForeignKey("services.id"))
    pooja_day_id = db.Column(db.Integer, db.ForeignKey("pooja_days.id"))

    quantity = db.Column(db.Integer)
    total = db.Column(db.Float)


# Devotees Table
class Devotee(db.Model):
    __tablename__ = "devotees"

    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey("bookings.id"))

    devotee_name = db.Column(db.String(100))
    spouse_name = db.Column(db.String(100))
    gothram = db.Column(db.String(100))