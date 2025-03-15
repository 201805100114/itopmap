from flask import current_app, request, jsonify
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity

class User:
    def __init__(self):
        self.address = ["string"]
        self.affiliation = "string"
        self.avatar = "string"
        self.createdTime = "string"
        self.dingtalk = "string"
        self.displayName = "string"
        self.email = "string"
        self.facebook = "string"
        self.gitee = "string"
        self.github = "string"
        self.google = "string"
        self.hash = "string"
        self.id = "string"
        self.isAdmin = True
        self.isForbidden = True
        self.isGlobalAdmin = True
        self.language = "string"
        self.name = "string"
        self.owner = "string"
        self.password = "string"
        self.phone = "string"
        self.preHash = "string"
        self.qq = "string"
        self.score = 0
        self.signupApplication = "string"
        self.tag = "string"
        self.type = "string"
        self.updatedTime = "string"
        self.wechat = "string"
        self.weibo = "string"

    def __str__(self):
        return str(self.__dict__)

    def to_dict(self) -> dict:
        return self.__dict__
        
class UpdateAccount(Resource):
    @jwt_required()
    def post(self):
        current_user = get_jwt_identity()
        user_data = request.json
        print('updateaccount.py',user_data)

        # 根据接收到的信息实例化User对象
        user = User()
        for key, value in user_data.items():
            if hasattr(user, key):
                setattr(user, key, value)

        # 使用sdk来更新用户信息
        sdk: CasdoorSDK = current_app.config.get('CASDOOR_SDK')
        response = sdk.modify_user('update-user', to_dict(user))
        print("updateaccount.py response", response)
        # 返回响应
        if response.status_code == 200:
            return jsonify({'status': 'ok', 'message': '用户信息已更新'})
        else:
            return jsonify({'status': 'error', 'message': '更新失败'})
