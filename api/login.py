from casdoor import CasdoorSDK
from flask import jsonify, current_app, request, make_response, render_template, session
from flask_restful import Resource, reqparse
from werkzeug.local import LocalProxy
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity,
)

# 获取当前用户的代理对象
current_user = LocalProxy(lambda: get_jwt_identity())

class SignIn(Resource):
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('code', required=True, location='args')
        parser.add_argument('state', required=True, location='args')
        args = parser.parse_args()
        
        sdk = current_app.config.get('CASDOOR_SDK')
        token = sdk.get_oauth_token(args['code'])
        user = sdk.parse_jwt_token(token)
        # 创建JWT token
        access_token = create_access_token(identity=user)
        
        return jsonify({
            'status': 'ok',
            'access_token': access_token
        })

class SignOut(Resource):
    @jwt_required()
    def post(self):
        # JWT实现中,登出主要是前端删除token
        return jsonify({'status': 'ok'})


class ToLogin(Resource):
    def get(self):
        sdk: CasdoorSDK = current_app.config.get('CASDOOR_SDK')
        redirect_url = sdk.get_auth_link(redirect_uri=current_app.config.get('REDIRECT_URI'), state='app-built-in')
        return make_response(render_template('tologin.html', redirect_url=redirect_url))


#class ProtectedResource(Resource):
#    @jwt_required()
#    def get(self):
#        # 在需要获取当前用户信息的地方，可以使用current_user
#        return jsonify({
#            'status': 'ok',
#            'user': current_user,
#        })
