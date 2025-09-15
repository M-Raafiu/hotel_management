from flask import Blueprint, request, jsonify
from extensions import db
from models.room import Room
from flask_jwt_extended import jwt_required, get_jwt_identity

room_bp = Blueprint("rooms", __name__)

@room_bp.route("/", methods=["GET"])
@jwt_required()
def get_rooms():
    rooms = Room.query.all()
    return jsonify([{"id": r.id, "room_number": r.room_number, "type": r.room_type,
                     "price": r.price, "status": r.status} for r in rooms]), 200

@room_bp.route("/", methods=["POST"])
@jwt_required()
def add_room():
    user = get_jwt_identity()
    if user["role"] != "Admin":
        return jsonify({"message": "Only admins can add rooms"}), 403

    data = request.get_json()
    room = Room(room_number=data["room_number"], room_type=data["room_type"], price=data["price"])
    db.session.add(room)
    db.session.commit()
    return jsonify({"message": "Room added successfully"}), 201