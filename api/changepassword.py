from flask import request, jsonify
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from .models import User

class ChangePassword(Resource):
    @jwt_required()
    def post(self):
        identity = get_jwt_identity()
        try:
            user_id = int(identity)
        except (TypeError, ValueError):
            return jsonify({'status': 'error', 'message': 'Invalid token subject'}), 401
        user = User.query.filter_by(id=user_id).first()
        if not user:
            return jsonify({'status': 'error', 'message': 'User not found'}), 404

        data = request.get_json(silent=True) or {}
        old_password = data.get('oldPassword') or ''
        new_password = data.get('newPassword') or ''

        if not user.check_password(old_password):
            return jsonify({'status': 'error', 'message': 'Invalid password'}), 400
        if not new_password:
            return jsonify({'status': 'error', 'message': 'New password required'}), 400

        user.set_password(new_password)
        db.session.commit()
        return jsonify({'status': 'ok'})
