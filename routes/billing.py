from flask import Blueprint, jsonify
from extensions import db
from models.bill import Bill
from models.booking import Booking
from flask_jwt_extended import jwt_required, get_jwt_identity

billing_bp = Blueprint("billing", __name__)

@billing_bp.route("/<int:booking_id>", methods=["POST"])
@jwt_required()
def generate_bill(booking_id):
    booking = Booking.query.get(booking_id)
    if not booking:
        return jsonify({"message": "Booking not found"}), 404
    
    days = (booking.check_out - booking.check_in).days
    total_amount = booking.room.price * days

    bill = Bill(booking_id=booking_id, total_amount=total_amount)
    db.session.add(bill)
    db.session.commit()
    return jsonify({"message": "Bill generated", "amount": total_amount}), 201

@billing_bp.route("/", methods=["GET"])
@jwt_required()
def get_bills():
    bills = Bill.query.all()
    return jsonify([{"id": b.id, "booking_id": b.booking_id,
                     "amount": b.total_amount, "status": b.payment_status}
                    for b in bills]), 200