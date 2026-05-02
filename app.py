from flask import Flask
from config import Config
from database import db
from flask_cors import CORS

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)

db.init_app(app)

# Import routes
from routes.pooja_routes import pooja_bp
from routes.service_routes import service_bp
from routes.booking_routes import booking_bp

app.register_blueprint(pooja_bp, url_prefix="/api/pooja")
app.register_blueprint(service_bp, url_prefix="/api/services")
app.register_blueprint(booking_bp, url_prefix="/api/bookings")

@app.route("/")
def home():
    return {"message": "Hyndav Backend Running 🚀"}

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)