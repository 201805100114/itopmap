from flask import current_app, jsonify
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity

class Account(Resource):
    @jwt_required()
    def get(self):
        sdk = current_app.config.get('CASDOOR_SDK')
        current_user = get_jwt_identity()
        
        return jsonify({
            'status': 'ok', 
            'data': sdk.get_user(current_user['name'])
        })