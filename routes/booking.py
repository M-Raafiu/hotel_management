from flask import Blueprint, request, jsonify
from extensions import db
from models.booking import Booking
from models.room import Room
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

booking_bp = Blueprint("bookings", __name__)

@booking_bp.route("/", methods=["POST"])
@jwt_required()
def create_booking():
    user = get_jwt_identity()
    data = request.get_json()

    room = Room.query.get(data["room_id"])
    if not room or room.status == "Booked":
        return jsonify({"message": "Room not available"}), 400

    booking = Booking(
        user_id=user["id"],
        room_id=data["room_id"],
        check_in=datetime.strptime(data["check_in"], "%Y-%m-%d"),
        check_out=datetime.strptime(data["check_out"], "%Y-%m-%d")
    )
    room.status = "Booked"
    db.session.add(booking)
    db.session.commit()

    return jsonify({"message": "Booking successful", "booking_id": booking.id}), 201

@booking_bp.route("/", methods=["GET"])
@jwt_required()
def get_bookings():
    user = get_jwt_identity()
    if user["role"] == "Admin":
        bookings = Booking.query.all()
    else:
        bookings = Booking.query.filter_by(user_id=user["id"]).all()

    return jsonify([
        {"id": b.id, "room_id": b.room_id, "check_in": str(b.check_in),
         "check_out": str(b.check_out), "status": b.status}
        for b in bookings
    ]), 200
