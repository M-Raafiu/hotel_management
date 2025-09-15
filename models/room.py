from extensions import db

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room_number = db.Column(db.String(10), unique=True, nullable=False)
    room_type = db.Column(db.String(50), nullable=False)   # Single, Double, Suite
    price = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default="Available")  # Available, Booked