# Copyright 2022 The Casdoor Authors. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
from flask import current_app, jsonify, request, session
from flask_restful import Resource
import requests
CASDOOR_ENDPOINT = "http://casdoorweb.itopmap.com/api/set-password"

class ChangePassword(Resource):

    #@authz_required
    def post(self):
        user = get_jwt_identity()

        # 假设前端发送了 oldPassword 和 newPassword
        old_password = request.form.get('oldPassword')
        new_password = request.form.get('newPassword')

        # 使用 requests 库调用 Casdoor 的 API 来修改密码
        response = requests.post(
            CASDOOR_ENDPOINT,
            data={
                'userOwner': user['owner'],  # 假设 JWT 包含了 owner 信息
                'userName': user['name'],
                'oldPassword': old_password,
                'newPassword': new_password
            }
        )

        # 根据 response 的内容判断是否成功
        if response.status_code == 200 and response.json().get('status') == 'ok':
            return jsonify({'status': 'ok', 'message': 'Password changed successfully.'})
        else:
            return jsonify({'status': 'error', 'message': 'Failed to change password.'}), 400

