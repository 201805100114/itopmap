from flask import jsonify
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity

class Index(Resource):
    @jwt_required()
    def get(self):
        return jsonify({'status': 'ok', 'userId': get_jwt_identity()})
