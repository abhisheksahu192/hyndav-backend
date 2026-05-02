from app import app
from database import db
from models import PoojaDay, Service
from datetime import date, timedelta

with app.app_context():
    db.drop_all()
    db.create_all()

    start_date = date(2026, 7, 15)

    pooja_names = [
        "Vishnu Sahasranama Parayanam & Havanam",
        "Ganapati Mantra Havanam, Rajashyamal Avaranaarchana, Shiva Sahasranama Parayanam",
        "Sri Lalitha Sahasranama Parayanam, Chandi Avaranaarchana",
        "Ekadasha Rudra Parayanam, Rudra Sukt Havanam, Navagraha Stotram, Ashtottara Parayanam",
        "Tricha Shoura Aruna Havanam, Surya Namaskarams",
        "Rudra Chamaka Homams, Medha Dakshinamurti Avaranaarchana",
        "Subrahmanya Sahasranama Parayanam, Subrahmanya Avaranaarchana",
        "Vishnu Mantra Homam, Varahi Avaranaarchana",
        "Guru Stotra Parayanam, Rushi Stotrams, Rama Sahasranamam, Ganapati Avaranaarchana",
        "Lalitha Sukta Parayanam, Sri Chakrarchana, Durga Sahasranama Parayanam",
        "Elinani Shani, Ardhaashtama Shani, Ashtama Shani Homam"
    ]

    weekdays = [
        "Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "Monday",
        "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"
    ]

    for i in range(11):
        db.session.add(PoojaDay(
            day_number=i + 1,
            pooja_date=start_date + timedelta(days=i),
            weekday=weekdays[i],
            english_name=pooja_names[i],
            total_slots=75
        ))

    db.session.add(Service(
        service_name="Yagam Participation",
        description="Participation in Sri Nava Chandi Sahitha Atirudra Yagam. One slot is valid for two adults/couple.",
        price=11000,
        gst=18
    ))

    db.session.add(Service(
        service_name="Women's Kumkumarchana",
        description="Special Kumkumarchana for women every day from 10:00 AM.",
        price=516,
        gst=18
    ))

    db.session.add(Service(
        service_name="Pooja with Gothra Names",
        description="Pooja performed with devotee Gothram details from 15-07-2026 to 26-07-2026.",
        price=316,
        gst=18
    ))

    db.session.commit()

    print("Database seeded successfully.")