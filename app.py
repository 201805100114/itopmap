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

from flask import Flask, send_from_directory, make_response, session, jsonify
from flask.sessions import SecureCookieSessionInterface
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from config import Config
import os

# 绉诲姩 SQLAlchemy 鍜?JWTManager 鍒板叏灞€鑼冨洿锛屽苟绉婚櫎鍒濆鍖?
db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    upload_root = os.path.abspath(os.path.join(os.path.dirname(__file__), 'uploads'))
    app.config['UPLOAD_FOLDER'] = upload_root
    os.makedirs(os.path.join(upload_root, 'avatars'), exist_ok=True)

    # 鍒濆鍖?SQLAlchemy 鍜?JWTManager
    db.init_app(app)
    jwt.init_app(app)

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({'status': 'error', 'message': 'Token has expired'}), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({'status': 'error', 'message': 'Invalid token'}), 401

    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({'status': 'error', 'message': 'Missing token'}), 401

    from api.models import User, Order
    with app.app_context():
        db.create_all()
        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS users ("
            "id INTEGER PRIMARY KEY, "
            "username TEXT, "
            "password_hash TEXT, "
            "display_name TEXT, "
            "email TEXT, "
            "avatar TEXT, "
            "affiliation TEXT, "
            "location TEXT, "
            "phone TEXT, "
            "notify_email INTEGER, "
            "notify_product_update INTEGER, "
            "notify_user_survey INTEGER, "
            "tax_id TEXT, "
            "company_address TEXT, "
            "invoice_phone TEXT, "
            "bank_name TEXT, "
            "bank_account TEXT"
            ")"
        ))
        cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(users)"))}
        alter_map = {
            'avatar': 'TEXT',
            'affiliation': 'TEXT',
            'location': 'TEXT',
            'phone': 'TEXT',
            'display_name': 'TEXT',
            'email': 'TEXT',
            'notify_email': 'INTEGER',
            'notify_product_update': 'INTEGER',
            'notify_user_survey': 'INTEGER',
            'tax_id': 'TEXT',
            'company_address': 'TEXT',
            'invoice_phone': 'TEXT',
            'bank_name': 'TEXT',
            'bank_account': 'TEXT',
        }
        for name, col_type in alter_map.items():
            if name not in cols:
                db.session.execute(text(f"ALTER TABLE users ADD COLUMN {name} {col_type}"))
        db.session.execute(text("UPDATE users SET notify_email = 0 WHERE notify_email IS NULL"))
        db.session.execute(text("UPDATE users SET notify_product_update = 0 WHERE notify_product_update IS NULL"))
        db.session.execute(text("UPDATE users SET notify_user_survey = 0 WHERE notify_user_survey IS NULL"))

        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS orders ("
            "id INTEGER PRIMARY KEY, "
            "user_id INTEGER, "
            "status TEXT, "
            "items_json TEXT, "
            "roi_geojson TEXT, "
            "roi_area TEXT, "
            "date_start TEXT, "
            "date_end TEXT, "
            "model_selection_json TEXT, "
            "additional_requirement TEXT, "
            "payment_method TEXT, "
            "source TEXT, "
            "total_price REAL, "
            "shipping_json TEXT, "
            "invoice_json TEXT, "
            "created_at TEXT"
            ")"
        ))
        order_cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(orders)"))}
        order_alter_map = {
            'status': 'TEXT',
            'items_json': 'TEXT',
            'roi_geojson': 'TEXT',
            'roi_area': 'TEXT',
            'date_start': 'TEXT',
            'date_end': 'TEXT',
            'model_selection_json': 'TEXT',
            'additional_requirement': 'TEXT',
            'payment_method': 'TEXT',
            'source': 'TEXT',
            'total_price': 'REAL',
            'shipping_json': 'TEXT',
            'invoice_json': 'TEXT',
            'created_at': 'TEXT',
        }
        for name, col_type in order_alter_map.items():
            if name not in order_cols:
                db.session.execute(text(f"ALTER TABLE orders ADD COLUMN {name} {col_type}"))
        db.session.commit()

        if not User.query.filter_by(username='info@codedthemes.com').first():
            user = User(username='info@codedthemes.com', display_name='Demo User')
            user.set_password('admin123')
            db.session.add(user)
            db.session.commit()

        if not User.query.filter_by(username='info@codedthemes.com').first():
            user = User(username='info@codedthemes.com', display_name='Demo User')
            user.set_password('admin123')
            db.session.add(user)
            db.session.commit()

    # 绉诲姩瀵煎叆璇彞鍒拌繖閲岋紝闃叉寰幆瀵煎叆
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

    @app.route('/uploads/<path:filename>')
    def uploaded_file(filename):
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run('0.0.0.0',debug=True,port=5000)
