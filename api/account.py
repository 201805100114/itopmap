from casdoor import CasdoorSDK
from flask import current_app, jsonify, session
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
import sqlalchemy

class Account(Resource):

    #@jwt_required()  # 这个装饰器确保了只有提供了有效的JWT的请求才能访问
    def get(self):
        sdk: CasdoorSDK = current_app.config.get('CASDOOR_SDK')
        user = session.get('casdoorUser')
        print("account.py user",user)
        #user = get_jwt_identity()  # 获取当前用户的信息
        #print("account.py user",user)
        return jsonify({'status': 'ok', 'data': sdk.get_user(user['name'])})
