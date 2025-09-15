from flask import Flask
from config import Config
from extensions import db, migrate, bcrypt, jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    jwt.init_app(app)
    from models import user, room, booking, bill  
    from routes.auth import auth_bp
    from routes.room import room_bp
    from routes.booking import booking_bp
    from routes.billing import billing_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(room_bp, url_prefix="/rooms")
    app.register_blueprint(booking_bp, url_prefix="/bookings")
    app.register_blueprint(billing_bp, url_prefix="/bills")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)