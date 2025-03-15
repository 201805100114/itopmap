from casdoor import CasdoorSDK
from flask import jsonify, current_app, request, make_response, render_template, session
from flask_restful import Resource, reqparse
from werkzeug.local import LocalProxy
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity,
)

def parse_error(json_string):
    if 'error_description' not in json_string:
        return None, None

    try:
        data = json.loads(json_string)
        error = data.get('error', None)
        error_description = data.get('error_description', None)
        return error, error_description
    except json.JSONDecodeError:
        return "JSONDecodeError", f"the input is not valid JSON:{json_string}"
        
        
class SignIn(Resource):
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('code', required=True, location='args')
        parser.add_argument('state', required=True, location='args')
        args = parser.parse_args()
        code = args['code']
        state = args['state']
        
        sdk = current_app.config.get('CASDOOR_SDK')
        token = sdk.get_oauth_token(code)
        print("token",token)
        
        err, error_description = parse_error(str(token));
        if err is not None:
            return jsonify({'status': 'error', 'msg': f"{err}: {error_description}"})
        user = sdk.parse_jwt_token(token)
        print('user',user)
        session['casdoorUser'] = user
        
        return jsonify({'status': 'ok'})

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
