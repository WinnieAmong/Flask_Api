from flask import Flask
from app.extensions import db,migrate

def create_app():

    # application factory function

    app = Flask(__name__)  # creating the app instance
    app.config.from_object('config.Config')
    # app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///authors.db"
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///authors.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app,db)

    @app.route("/")
    def home():
        return "Authors API project setup"

    # db.init_app(app)
    # jwt.init_app(app)

    return app
