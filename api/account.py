from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from .models import User

class Account(Resource):
    @jwt_required()
    def get(self):
        identity = get_jwt_identity()
        try:
            user_id = int(identity)
        except (TypeError, ValueError):
            return jsonify({'status': 'error', 'message': 'Invalid token subject'}), 401
        user = User.query.filter_by(id=user_id).first()
        if not user:
            return jsonify({'status': 'error', 'message': 'User not found'}), 404
        return jsonify({'status': 'ok', 'data': user.to_dict()})

    @jwt_required()
    def put(self):
        identity = get_jwt_identity()
        try:
            user_id = int(identity)
        except (TypeError, ValueError):
            return jsonify({'status': 'error', 'message': 'Invalid token subject'}), 401
        user = User.query.filter_by(id=user_id).first()
        if not user:
            return jsonify({'status': 'error', 'message': 'User not found'}), 404

        data = request.get_json(silent=True) or {}
        if 'displayName' in data:
            user.display_name = data.get('displayName') or user.display_name
        if 'email' in data:
            user.email = data.get('email') or user.email
        if 'avatar' in data:
            user.avatar = data.get('avatar') or user.avatar
        if 'affiliation' in data:
            user.affiliation = data.get('affiliation') or user.affiliation
        if 'location' in data:
            user.location = data.get('location') or user.location
        if 'phone' in data:
            user.phone = data.get('phone') or user.phone
        db.session.commit()
        return jsonify({'status': 'ok', 'data': user.to_dict()})
