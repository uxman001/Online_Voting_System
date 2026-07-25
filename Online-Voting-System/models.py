from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import login_manager


# ---------------- USER MODEL ----------------

class User(UserMixin, db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(50), unique=True, nullable=False)

    email = db.Column(db.String(100), unique=True, nullable=False)

    password = db.Column(db.String(255), nullable=False)

    role = db.Column(db.String(20), default="user")

    votes = db.relationship("Vote", backref="user", lazy=True)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ---------------- POLL MODEL ----------------

class Poll(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    description = db.Column(db.Text)

    is_active = db.Column(db.Boolean, default=True)

    show_results = db.Column(db.Boolean, default=False)

    start_time = db.Column(db.DateTime)
    end_time = db.Column(db.DateTime)

    options = db.relationship(
        "Option",
        backref="poll",
        cascade="all, delete",
        lazy=True
    )

    votes = db.relationship(
        "Vote",
        backref="poll",
        cascade="all, delete",
        lazy=True
    )

# ---------------- OPTION MODEL ----------------

class Option(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    option_text = db.Column(db.String(100), nullable=False)

    poll_id = db.Column(
        db.Integer,
        db.ForeignKey("poll.id"),
        nullable=False
    )

    votes = db.relationship(
        "Vote",
        backref="option",
        cascade="all, delete",
        lazy=True
    )
# Vote model

class Vote(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    poll_id = db.Column(db.Integer, db.ForeignKey("poll.id"))

    option_id = db.Column(db.Integer, db.ForeignKey("option.id"))