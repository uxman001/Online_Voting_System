# from flask import Flask
# from config import Config
# from extensions import db, login_manager

# app = Flask(__name__)
# app.config.from_object(Config)

# db.init_app(app)
# login_manager.init_app(app)

# # Import models BEFORE routes and create_all
# import models
# from routes import *

# if __name__ == "__main__":
#     with app.app_context():
#         db.create_all()

#     app.run(debug=True)

from flask import Flask
from config import Config
from extensions import db, login_manager

app = Flask(__name__)
app.config.from_object(Config)

print(app.config["SQLALCHEMY_DATABASE_URI"])

db.init_app(app)
login_manager.init_app(app)

import models
from routes import *

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)