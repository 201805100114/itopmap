from flask import current_app, jsonify, session
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from .utils import authz_required

class Account(Resource):
    @authz_required
    def get(self):
        sdk = current_app.config.get('CASDOOR_SDK')
        user = session.get('casdoorUser')
        print(user)
        # user2 = sdk.get_user(user['name'])
        return jsonify({'status': 'ok', 'data': user})
