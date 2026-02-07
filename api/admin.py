from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from api.models import User, Order


def _get_admin():
    identity = get_jwt_identity()
    try:
        user_id = int(identity)
    except (TypeError, ValueError):
        return None, jsonify({'status': 'error', 'message': 'Invalid token subject'}), 401
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return None, jsonify({'status': 'error', 'message': 'User not found'}), 404
    if (user.role or 'user') != 'admin':
        return None, jsonify({'status': 'error', 'message': 'Forbidden'}), 403
    return user, None, None


class AdminOrders(Resource):
    @jwt_required()
    def get(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        orders = Order.query.order_by(Order.created_at.desc()).all()
        data = []
        for order in orders:
            payload = order.to_dict()
            user = User.query.filter_by(id=order.user_id).first()
            payload['user'] = {
                'id': user.id,
                'username': user.username,
                'displayName': user.display_name or user.username
            } if user else None
            data.append(payload)
        return jsonify({'status': 'ok', 'data': data})

class AdminOrderDetail(Resource):
    @jwt_required()
    def get(self, order_id):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        order = Order.query.filter_by(id=order_id).first()
        if not order:
            return jsonify({'status': 'error', 'message': 'Order not found'}), 404
        payload = order.to_dict()
        user = User.query.filter_by(id=order.user_id).first()
        payload['user'] = {
            'id': user.id,
            'username': user.username,
            'displayName': user.display_name or user.username
        } if user else None
        return jsonify({'status': 'ok', 'data': payload})

    @jwt_required()
    def put(self, order_id):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        order = Order.query.filter_by(id=order_id).first()
        if not order:
            return jsonify({'status': 'error', 'message': 'Order not found'}), 404
        data = request.get_json(silent=True) or {}
        new_status = (data.get('status') or '').strip()
        allowed = {'submitted', 'processing', 'completed', 'cancelled'}
        if new_status not in allowed:
            return jsonify({'status': 'error', 'message': 'Invalid status'}), 400
        order.status = new_status
        db.session.commit()
        payload = order.to_dict()
        user = User.query.filter_by(id=order.user_id).first()
        payload['user'] = {
            'id': user.id,
            'username': user.username,
            'displayName': user.display_name or user.username
        } if user else None
        return jsonify({'status': 'ok', 'data': payload})

