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
from werkzeug.exceptions import RequestEntityTooLarge
from config import Config
import os
import json

# 绉诲姩 SQLAlchemy 鍜?JWTManager 鍒板叏灞€鑼冨洿锛屽苟绉婚櫎鍒濆鍖?
db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    @app.errorhandler(RequestEntityTooLarge)
    def handle_request_too_large(_error):
        return jsonify({
            'status': 'error',
            'message': 'Uploaded file is too large',
            'limit': app.config.get('RESULT_ZIP_MAX_SIZE')
        }), 413

    upload_root = os.path.abspath(os.path.join(os.path.dirname(__file__), 'uploads'))
    app.config['UPLOAD_FOLDER'] = upload_root
    os.makedirs(os.path.join(upload_root, 'avatars'), exist_ok=True)
    os.makedirs(os.path.join(upload_root, 'images'), exist_ok=True)
    os.makedirs(os.path.join(upload_root, 'markdown'), exist_ok=True)
    os.makedirs(os.path.join(upload_root, 'geodata'), exist_ok=True)
    os.makedirs(os.path.join(upload_root, 'order_results'), exist_ok=True)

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

    from api.models import User, Order, Articles, Product, Address, MapSource, GeoserverConfig, ApiKeyConfig, WeChatConfig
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
            "role TEXT, "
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
            'role': 'TEXT',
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
        db.session.execute(text("UPDATE users SET role = 'user' WHERE role IS NULL OR role = ''"))

        if 'wechat_openid' not in cols:
            db.session.execute(text("ALTER TABLE users ADD COLUMN wechat_openid TEXT"))
        db.session.commit()


        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS articles ("
            "id INTEGER PRIMARY KEY, "
            "name TEXT, "
            "markdown TEXT, "
            "subtitle TEXT, "
            "author TEXT, "
            "author_img TEXT, "
            "description TEXT, "
            "image TEXT, "
            "categories TEXT, "
            "keywords TEXT, "
            "created TEXT, "
            "visitors INTEGER, "
            "rating_sum REAL, "
            "rating_count INTEGER"
            ")"
        ))
        article_cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(articles)"))}
        article_alter_map = {
            'subtitle': 'TEXT',
            'author': 'TEXT',
            'author_img': 'TEXT',
            'description': 'TEXT',
            'image': 'TEXT',
            'categories': 'TEXT',
            'keywords': 'TEXT',
            'created': 'TEXT',
            'visitors': 'INTEGER',
            'rating_sum': 'REAL',
            'rating_count': 'INTEGER',
        }
        for name, col_type in article_alter_map.items():
            if name not in article_cols:
                db.session.execute(text(f"ALTER TABLE articles ADD COLUMN {name} {col_type}"))
        db.session.execute(text("UPDATE articles SET visitors = 0 WHERE visitors IS NULL"))
        db.session.execute(text("UPDATE articles SET rating_sum = 0 WHERE rating_sum IS NULL"))
        db.session.execute(text("UPDATE articles SET rating_count = 0 WHERE rating_count IS NULL"))

        if Articles.query.count() == 0:
            defaults = [
                {
                    'title': "城市空地提取",
                    'subtitle': "高精度城市空地提取与变化监测",
                    'author': 'iTopMap',
                    'author_img': '/assets/images/e-commerce/prod-7.jpg',
                    'description': "为城市规划与管控提供准确的空地分布信息与统计分析。",
                    'image': '/assets/images/e-commerce/building.jpg',
                    'categories': "遥感信息产品",
                    'keywords': "遥感,城市,空地,提取",
                    'created': '2024/03/14',
                    'visitors': 120,
                    'rating': 4.6,
                    'markdown': '/assets/productspecification/产品介绍-城市空地提取.zh.md',
                },
                {
                    'title': "城市绿地提取",
                    'subtitle': "全面识别城市绿地与公共生态空间",
                    'author': 'iTopMap',
                    'author_img': '/assets/images/e-commerce/prod-7.jpg',
                    'description': "准确识别公园、绿化带等绿地分布，为生态评估提供支撑。",
                    'image': '/assets/images/e-commerce/urbangreenspace.png',
                    'categories': "遥感信息产品",
                    'keywords': "遥感,绿地,提取",
                    'created': '2024/05/12',
                    'visitors': 240,
                    'rating': 4.7,
                    'markdown': '/assets/productspecification/产品介绍-城市绿地提取.zh.md',
                },
            ]
            for item in defaults:
                article = Articles(
                    name=item['title'],
                    markdown=item['markdown'],
                    subtitle=item['subtitle'],
                    author=item['author'],
                    author_img=item['author_img'],
                    description=item['description'],
                    image=item['image'],
                    categories=item['categories'],
                    keywords=item['keywords'],
                    created=item['created'],
                    visitors=item['visitors'],
                    rating_sum=item['rating'],
                    rating_count=1,
                )
                db.session.add(article)
            db.session.commit()

        
        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS products ("
            "id INTEGER PRIMARY KEY, "
            "name TEXT, "
            "image TEXT, "
            "state TEXT, "
            "description TEXT, "
            "rating REAL, "
            "markdown_path TEXT, "
            "discount INTEGER, "
            "sale_price REAL, "
            "offer_price REAL, "
            "gender TEXT, "
            "categories TEXT, "
            "colors_json TEXT, "
            "popularity INTEGER, "
            "date_value INTEGER, "
            "created TEXT, "
            "is_stock INTEGER, "
            "qty INTEGER, "
            "inventory TEXT, "
            "product_type TEXT DEFAULT 'standard'"
            " )"
        ))
        product_cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(products)"))}
        product_alter_map = {
            'image': 'TEXT',
            'state': 'TEXT',
            'description': 'TEXT',
            'rating': 'REAL',
            'markdown_path': 'TEXT',
            'discount': 'INTEGER',
            'sale_price': 'REAL',
            'offer_price': 'REAL',
            'gender': 'TEXT',
            'categories': 'TEXT',
            'colors_json': 'TEXT',
            'popularity': 'INTEGER',
            'date_value': 'INTEGER',
            'created': 'TEXT',
            'is_stock': 'INTEGER',
            'qty': 'INTEGER',
            'inventory': 'TEXT',
            'product_type': 'TEXT',
        }
        for name, col_type in product_alter_map.items():
            if name not in product_cols:
                db.session.execute(text(f"ALTER TABLE products ADD COLUMN {name} {col_type}"))

        db.session.execute(text(
            "UPDATE products SET product_type = CASE WHEN id = 1 THEN 'professional' ELSE 'standard' END "
            "WHERE product_type IS NULL OR product_type = ''"
        ))

        if Product.query.count() == 0:
            defaults = json.loads('''[{"id": 1, "image": "/assets/images/e-commerce/customproduct.png", "name": "RemoteSensingInformationProduct Customization", "state": "New", "description": "StoreDetails-Customized", "rating": 4.8, "markdownPath": "/assets/productspecification/\u4ea7\u54c1\u4ecb\u7ecd-\u9065\u611f\u4fe1\u606f\u4ea7\u54c1-\u5b9a\u5236", "discount": 40, "salePrice": 350, "offerPrice": 310, "gender": "male", "categories": "Remote Sensing Information Products", "colors": ["error", "warning", "primary", "secondary"], "popularity": 992, "date": 1706500000, "created": "2026-01-30T08:00:00Z", "isStock": true, "qty": 1, "inventory": "957+", "type": "professional"}, {"id": 2, "image": "/assets/images/e-commerce/urbanwater.png", "name": "UrbanWater extraction", "state": "New", "description": "StoreDetails-UrbanWater", "rating": 4.4, "markdownPath": "/assets/productspecification/\u4ea7\u54c1\u4ecb\u7ecd-\u57ce\u5e02\u6c34\u4f53\u63d0\u53d6", "discount": 10, "salePrice": 89, "offerPrice": 81, "gender": "kids", "categories": "Water", "colors": ["primary200", "success", "secondary200", "warning"], "popularity": 821, "date": 1706400000, "created": "2026-01-28T06:30:00Z", "isStock": false, "qty": 1, "inventory": "957+", "type": "standard"}, {"id": 3, "image": "/assets/images/e-commerce/urbangreenspace.png", "name": "UrbanGreenLand extraction", "state": "Available for Purchase", "description": "StoreDetails-UrbanGreenLand", "rating": 4.6, "markdownPath": "/assets/productspecification/\u4ea7\u54c1\u4ecb\u7ecd-\u57ce\u5e02\u7eff\u5730\u63d0\u53d6", "discount": 40, "salePrice": 90, "offerPrice": 50, "gender": "male", "categories": "GreenLand", "colors": ["primary200", "primary"], "popularity": 910, "date": 1706200000, "created": "2026-01-26T09:20:00Z", "isStock": true, "qty": 1, "inventory": "957+", "type": "standard"}, {"id": 4, "image": "/assets/images/e-commerce/building.jpg", "name": "UrbanBuilding extraction", "state": "Available for Purchase", "description": "StoreDetails-UrbanBuilding", "rating": 4.2, "markdownPath": "/assets/productspecification/\u4ea7\u54c1\u4ecb\u7ecd-\u57ce\u5e02\u5efa\u7b51\u63d0\u53d6", "discount": 7, "salePrice": 36, "offerPrice": 29, "gender": "kids", "categories": "Building", "colors": ["error", "warning", "warning"], "popularity": 768, "date": 1706100000, "created": "2026-01-25T11:10:00Z", "isStock": false, "qty": 1, "inventory": "957+", "type": "standard"}, {"id": 5, "image": "/assets/images/e-commerce/road.png", "name": "UrbanRoad extraction", "state": "Available for Purchase", "description": "StoreDetails-UrbanRoad", "rating": 4.9, "markdownPath": "/assets/productspecification/\u4ea7\u54c1\u4ecb\u7ecd-\u57ce\u5e02\u9053\u8def\u63d0\u53d6", "discount": 55, "salePrice": 350, "offerPrice": 295, "gender": "male", "categories": "Road", "colors": ["error", "warning", "primary", "secondary"], "popularity": 1023, "date": 1706000000, "created": "2026-01-24T08:40:00Z", "isStock": true, "qty": 1, "inventory": "957+", "type": "standard"}, {"id": 6, "image": "/assets/images/e-commerce/urbanvacantland.png", "name": "UrbanSpace extraction", "state": "Available for Purchase", "description": "StoreDetails-UrbanSpace", "rating": 4.1, "markdownPath": "/assets/productspecification/\u4ea7\u54c1\u4ecb\u7ecd-\u57ce\u5e02\u7a7a\u5730\u63d0\u53d6", "discount": 13, "salePrice": 99, "offerPrice": 86, "gender": "female", "categories": "Space", "colors": ["primary", "warning"], "popularity": 733, "date": 1705900000, "created": "2026-01-23T10:25:00Z", "isStock": true, "qty": 1, "inventory": "957+", "type": "standard"}, {"id": 7, "image": "/assets/images/e-commerce/agriculturalplots.png", "name": "AgriculturalPlot extraction", "state": "Available for Purchase", "description": "StoreDetails-AgriculturalPlot", "rating": 4.0, "markdownPath": "/assets/productspecification/\u4ea7\u54c1\u4ecb\u7ecd-\u519c\u4e1a\u5730\u5757\u63d0\u53d6", "discount": 13, "salePrice": 85, "offerPrice": 72, "gender": "male", "categories": "AgriculturalPlot", "colors": ["error", "secondary", "primary", "warning"], "popularity": 650, "date": 1705800000, "created": "2026-01-22T12:15:00Z", "isStock": false, "qty": 1, "inventory": "957+", "type": "standard"}, {"id": 8, "image": "/assets/images/e-commerce/tobaccoplants.png", "name": "TobaccoPlant extraction", "state": "Available for Purchase", "description": "StoreDetails-TobaccoPlant", "rating": 4.3, "markdownPath": "/assets/productspecification/\u4ea7\u54c1\u4ecb\u7ecd-\u70df\u82d7\u690d\u682a\u63d0\u53d6", "discount": 9, "salePrice": 100, "offerPrice": 91, "gender": "female", "categories": "Tobacco", "colors": ["darkMain", "primary", "successDark"], "popularity": 701, "date": 1705700000, "created": "2026-01-21T09:00:00Z", "isStock": true, "qty": 1, "inventory": "999+", "type": "standard"}]''')
            for item in defaults:
                product = Product(
                    id=item.get('id'),
                    name=item.get('name'),
                    image=item.get('image'),
                    state=item.get('state'),
                    description=item.get('description'),
                    rating=item.get('rating'),
                    markdown_path=item.get('markdownPath'),
                    discount=item.get('discount'),
                    sale_price=item.get('salePrice'),
                    offer_price=item.get('offerPrice'),
                    gender=item.get('gender'),
                    categories=item.get('categories'),
                    colors_json=json.dumps(item.get('colors') or [], ensure_ascii=False),
                    popularity=item.get('popularity'),
                    date_value=item.get('date'),
                    created=item.get('created'),
                    is_stock=1 if item.get('isStock') else 0,
                    qty=item.get('qty'),
                    inventory=item.get('inventory'),
                    product_type=item.get('type', 'standard'),
                )
                db.session.add(product)
            db.session.commit()

        
        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS addresses ("
            "id INTEGER PRIMARY KEY, "
            "user_id INTEGER, "
            "name TEXT, "
            "destination TEXT, "
            "is_default INTEGER, "
            "building TEXT, "
            "street TEXT, "
            "city TEXT, "
            "state TEXT, "
            "country TEXT, "
            "post TEXT, "
            "phone TEXT"
            ")"
        ))
        address_cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(addresses)"))}
        address_alter_map = {
            'user_id': 'INTEGER',
            'name': 'TEXT',
            'destination': 'TEXT',
            'is_default': 'INTEGER',
            'building': 'TEXT',
            'street': 'TEXT',
            'city': 'TEXT',
            'state': 'TEXT',
            'country': 'TEXT',
            'post': 'TEXT',
            'phone': 'TEXT',
            'role': 'TEXT',
        }
        for name, col_type in address_alter_map.items():
            if name not in address_cols:
                db.session.execute(text(f"ALTER TABLE addresses ADD COLUMN {name} {col_type}"))

        if Address.query.count() == 0:
            demo = Address(
                user_id=1,
                name='Demo User',
                destination='Home',
                is_default=1,
                building='No. 1',
                street='Demo Street',
                city='Chengdu',
                state='Sichuan',
                country='China',
                post='610000',
                phone='13800000000',
            )
            db.session.add(demo)
            db.session.commit()

        
        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS map_sources ("
            "id INTEGER PRIMARY KEY, "
            "source_key TEXT, "
            "left_layer TEXT, "
            "right_layer TEXT, "
            "extent_json TEXT"
            ")"
        ))
        map_cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(map_sources)"))}
        map_alter_map = {
            'source_key': 'TEXT',
            'left_layer': 'TEXT',
            'right_layer': 'TEXT',
            'extent_json': 'TEXT',
        }
        for name, col_type in map_alter_map.items():
            if name not in map_cols:
                db.session.execute(text(f"ALTER TABLE map_sources ADD COLUMN {name} {col_type}"))

        if MapSource.query.count() == 0:
            defaults = {
                'landcover1': {
                    'leftLayerSourceName': 'Order:01_origin',
                    'rightLayerSourceName': 'Order:01_result',
                    'displayExtent': [103.99997502565384, 30.63120648264885, 104.03923586010933, 30.666814148426056],
                },
                'landcover2': {
                    'leftLayerSourceName': 'Order:02_origin',
                    'rightLayerSourceName': 'Order:02_result',
                    'displayExtent': [104.0, 30.416, 104.125, 30.5],
                },
                'landcover3': {
                    'leftLayerSourceName': 'Order:03_origin',
                    'rightLayerSourceName': 'Order:03_result',
                    'displayExtent': [116.4512586593628, 39.8638379573822, 116.47271633148193, 39.88529562950134],
                },
                'landcover4': {
                    'leftLayerSourceName': 'Order:04_origin',
                    'rightLayerSourceName': 'Order:04_result',
                    'displayExtent': [104.44290161132812, 31.537628173828125, 104.56649780273438, 31.680450439453125],
                },
                'landcover5': {
                    'leftLayerSourceName': 'Order:05_origin',
                    'rightLayerSourceName': 'Order:05_result',
                    'displayExtent': [105.828031125696, 29.87627039999999, 105.93544072569601, 29.9706984],
                },
                'landcover9': {
                    'leftLayerSourceName': 'Order:09_origin',
                    'rightLayerSourceName': 'Order:09_result',
                    'displayExtent': [120.472014, 30.594255, 120.493325, 30.612688],
                },
                'landcover10': {
                    'leftLayerSourceName': 'Order:10_origin',
                    'rightLayerSourceName': 'Order:10_result',
                    'displayExtent': [101.519029, 25.346247, 101.525773, 25.338679],
                },
                'landcover11': {
                    'leftLayerSourceName': 'Order:11_origin',
                    'rightLayerSourceName': 'Order:11_result',
                    'displayExtent': [104.04708894019791, 30.67212841269444, 104.13360753793664, 30.72788053395538],
                },
            }
            for key, payload in defaults.items():
                source = MapSource(
                    source_key=key,
                    left_layer=payload.get('leftLayerSourceName'),
                    right_layer=payload.get('rightLayerSourceName'),
                    extent_json=json.dumps(payload.get('displayExtent') or []),
                )
                db.session.add(source)
            db.session.commit()


        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS geoserver_configs ("
            "id INTEGER PRIMARY KEY, "
            "base_url TEXT, "
            "workspace TEXT, "
            "admin_url TEXT"
            ")"
        ))
        geoserver_cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(geoserver_configs)"))}
        geoserver_alter_map = {
            'base_url': 'TEXT',
            'workspace': 'TEXT',
            'admin_url': 'TEXT',
        }
        for name, col_type in geoserver_alter_map.items():
            if name not in geoserver_cols:
                db.session.execute(text(f"ALTER TABLE geoserver_configs ADD COLUMN {name} {col_type}"))

        if GeoserverConfig.query.count() == 0:
            demo = GeoserverConfig(base_url='http://localhost/geoserver', workspace='', admin_url='http://localhost/geoserver/web/')
            db.session.add(demo)
            db.session.commit()

        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS api_key_configs ("
            "id INTEGER PRIMARY KEY, "
            "maptiler_key TEXT, "
            "bing_key TEXT"
            ")"
        ))
        apikey_cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(api_key_configs)"))}
        apikey_alter_map = {
            'maptiler_key': 'TEXT',
            'bing_key': 'TEXT',
        }
        for name, col_type in apikey_alter_map.items():
            if name not in apikey_cols:
                db.session.execute(text(f"ALTER TABLE api_key_configs ADD COLUMN {name} {col_type}"))

        if ApiKeyConfig.query.count() == 0:
            demo = ApiKeyConfig(
                maptiler_key='Cu3bL37pjXVABGgRSQIg',
                bing_key='Ap6C9v07RcZwF0c2xvFpgd6XPXzy6Azh_xLIGzzC-u7thP3C7vuRKB0-rNNXN_4M'
            )
            db.session.add(demo)
            db.session.commit()

        db.session.execute(text(
            "CREATE TABLE IF NOT EXISTS wechat_configs ("
            "id INTEGER PRIMARY KEY, "
            "app_id TEXT, "
            "app_secret TEXT, "
            "redirect_uri TEXT, "
            "enabled INTEGER"
            ")"
        ))
        wechat_cols = {row[1] for row in db.session.execute(text("PRAGMA table_info(wechat_configs)"))}
        wechat_alter_map = {
            'app_id': 'TEXT',
            'app_secret': 'TEXT',
            'redirect_uri': 'TEXT',
            'enabled': 'INTEGER',
        }
        for name, col_type in wechat_alter_map.items():
            if name not in wechat_cols:
                db.session.execute(text(f"ALTER TABLE wechat_configs ADD COLUMN {name} {col_type}"))

        if WeChatConfig.query.count() == 0:
            demo = WeChatConfig(
                app_id='',
                app_secret='',
                redirect_uri='http://localhost:5000/auth/callback',
                enabled=False
            )
            db.session.add(demo)
            db.session.commit()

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
            "result_zip_path TEXT, "
            "result_zip_name TEXT, "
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
            'result_zip_path': 'TEXT',
            'result_zip_name': 'TEXT',
            'created_at': 'TEXT',
            'processing_steps': 'TEXT',
            'processing_progress': 'INTEGER',
            'processing_stage': 'TEXT',
        }
        for name, col_type in order_alter_map.items():
            if name not in order_cols:
                db.session.execute(text(f"ALTER TABLE orders ADD COLUMN {name} {col_type}"))
        db.session.commit()

        if not User.query.filter_by(username='info@codedthemes.com').first():
            user = User(username='info@codedthemes.com', display_name='Demo User')
            user.set_password('admin123')
            user.role = 'user'
            db.session.add(user)
            db.session.commit()

        if not User.query.filter_by(username='admin@itopmap.com').first():
            admin = User(username='admin@itopmap.com', display_name='Admin')
            admin.set_password('admin123')
            admin.role = 'admin'
            db.session.add(admin)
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
            return jsonify({'status': 'error', 'message': 'Not Found'}), 404

    @app.route('/uploads/<path:filename>')
    def uploaded_file(filename):
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run('0.0.0.0',debug=True,port=5000)
