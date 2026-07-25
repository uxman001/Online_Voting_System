from app import app
from extensions import db
from models import User

with app.app_context():

    existing_admin = User.query.filter_by(email="admin@gmail.com").first()

    if existing_admin:
        print("Admin already exists.")
    else:
        admin = User(
            username="admin",
            email="admin@gmail.com",
            role="admin"
        )

        admin.set_password("admin123")

        db.session.add(admin)
        db.session.commit()

        print("Admin Created Successfully!")