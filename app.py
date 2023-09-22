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

from flask import Flask, send_from_directory, make_response, session
from flask.sessions import SecureCookieSessionInterface
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
from config import Config
import os

# 移动 SQLAlchemy 和 JWTManager 到全局范围，并移除初始化
db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # 初始化 SQLAlchemy 和 JWTManager
    db.init_app(app)
    jwt.init_app(app)

    # 移动导入语句到这里，防止循环导入
    from api import api_blueprint
    app.register_blueprint(api_blueprint)

    CORS(app, supports_credentials=True)

    @app.route('/')
    def index():
        return send_from_directory('../web/dist', 'index.html')

    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve_static(path):
        if not path.startswith('api'):
            dist_dir = os.path.abspath(os.path.join(os.getcwd(), '../web/dist'))
            if os.path.exists(os.path.join(dist_dir, path)):
                return send_from_directory(dist_dir, path)
            else:
                return send_from_directory(dist_dir, 'index.html')
        else:
            return api_blueprint

    return app

if __name__ == '__main__':
    app = create_app()
    app.run('0.0.0.0',debug=True,port=5000,ssl_context=('itopmap.com_bundle.pem','itopmap.com.key'))
    #app.run('0.0.0.0',debug=True,port=5000,ssl_context='adhoc')

