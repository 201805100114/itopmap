from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from .models import User

class Login(Resource):
    def post(self):
        data = request.get_json(silent=True) or {}
        username = (data.get('username') or '').strip()
        password = data.get('password') or ''

        if not username or not password:
            return jsonify({'message': 'Missing username or password'}), 400

        user = User.query.filter_by(username=username).first()
        if not user or not user.check_password(password):
            return jsonify({'message': 'Invalid username or password'}), 401

        token = create_access_token(identity=str(user.id), additional_claims={'username': user.username})
        return jsonify({'token': token, 'user': user.to_dict()})

class Logout(Resource):
    @jwt_required()
    def post(self):
        return jsonify({'status': 'ok'})

class Me(Resource):
    @jwt_required()
    def get(self):
        identity = get_jwt_identity()
        try:
            user_id = int(identity)
        except (TypeError, ValueError):
            return jsonify({'message': 'Invalid token subject'}), 401
        user = User.query.filter_by(id=user_id).first()
        if not user:
            return jsonify({'message': 'User not found'}), 404
        return jsonify({'status': 'ok', 'data': user.to_dict()})
