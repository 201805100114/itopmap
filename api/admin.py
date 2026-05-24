import os
import uuid
from flask import jsonify, request, current_app, send_file
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
import json
from app import db
from api.models import User, Order, Product, Articles


def _get_admin():
    identity = get_jwt_identity()
    try:
        user_id = int(identity)
    except (TypeError, ValueError):
        return None, jsonify({'status': 'error', 'message': 'Invalid token subject'}), 401
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return None, jsonify({'status': 'error', 'message': 'User not found'}), 404
    if (user.role or 'user') != 'admin':
        return None, jsonify({'status': 'error', 'message': 'Forbidden'}), 403
    return user, None, None


class AdminOrders(Resource):
    @jwt_required()
    def get(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        orders = Order.query.order_by(Order.created_at.desc()).all()
        data = []
        for order in orders:
            payload = order.to_dict()
            user = User.query.filter_by(id=order.user_id).first()
            payload['user'] = {
                'id': user.id,
                'username': user.username,
                'displayName': user.display_name or user.username
            } if user else None
            data.append(payload)
        return jsonify({'status': 'ok', 'data': data})

class AdminOrderDetail(Resource):
    @jwt_required()
    def get(self, order_id):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        order = Order.query.filter_by(id=order_id).first()
        if not order:
            return jsonify({'status': 'error', 'message': 'Order not found'}), 404
        payload = order.to_dict()
        user = User.query.filter_by(id=order.user_id).first()
        payload['user'] = {
            'id': user.id,
            'username': user.username,
            'displayName': user.display_name or user.username
        } if user else None
        return jsonify({'status': 'ok', 'data': payload})


class AdminOrderResultZip(Resource):
    @jwt_required()
    def post(self, order_id):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        order = Order.query.filter_by(id=order_id).first()
        if not order:
            return jsonify({'status': 'error', 'message': 'Order not found'}), 404

        if 'file' not in request.files:
            return jsonify({'status': 'error', 'message': 'No file uploaded'}), 400
        file = request.files['file']
        if not file or file.filename == '':
            return jsonify({'status': 'error', 'message': 'No file uploaded'}), 400

        ext = os.path.splitext(file.filename)[1].lower()
        if ext != '.zip':
            return jsonify({'status': 'error', 'message': 'Only zip files are allowed'}), 400

        max_size = int(current_app.config.get('RESULT_ZIP_MAX_SIZE') or 200 * 1024 * 1024)
        try:
            current_pos = file.stream.tell()
            file.stream.seek(0, os.SEEK_END)
            file_size = file.stream.tell()
            file.stream.seek(current_pos, os.SEEK_SET)
        except Exception:
            file_size = None
        if file_size is not None and file_size > max_size:
            return jsonify({
                'status': 'error',
                'message': f'Zip file too large (max {max_size // (1024 * 1024)}MB)'
            }), 413

        upload_root = current_app.config.get('UPLOAD_FOLDER')
        if not upload_root:
            return jsonify({'status': 'error', 'message': 'Upload folder not configured'}), 500

        result_dir = os.path.join(upload_root, 'order_results')
        os.makedirs(result_dir, exist_ok=True)

        if order.result_zip_path:
            old_path = os.path.join(upload_root, order.result_zip_path.replace('/', os.sep))
            if os.path.isfile(old_path):
                try:
                    os.remove(old_path)
                except OSError:
                    pass

        stored_name = f"order_{order.id}_{uuid.uuid4().hex}.zip"
        file_path = os.path.join(result_dir, stored_name)
        file.save(file_path)

        order.result_zip_path = f"order_results/{stored_name}"
        order.result_zip_name = file.filename
        if order.status != 'completed':
            order.status = 'completed'
        db.session.commit()

        payload = order.to_dict()
        user = User.query.filter_by(id=order.user_id).first()
        payload['user'] = {
            'id': user.id,
            'username': user.username,
            'displayName': user.display_name or user.username
        } if user else None
        return jsonify({'status': 'ok', 'data': payload})

    @jwt_required()
    def get(self, order_id):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        order = Order.query.filter_by(id=order_id).first()
        if not order:
            return jsonify({'status': 'error', 'message': 'Order not found'}), 404
        if not order.result_zip_path:
            return jsonify({'status': 'error', 'message': 'Result zip not found'}), 404

        upload_root = current_app.config.get('UPLOAD_FOLDER')
        file_path = os.path.join(upload_root, order.result_zip_path.replace('/', os.sep))
        if not os.path.isfile(file_path):
            return jsonify({'status': 'error', 'message': 'Result zip not found'}), 404

        return send_file(file_path, as_attachment=True, download_name=order.result_zip_name or f'order-{order.id}.zip')

    @jwt_required()
    def put(self, order_id):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        order = Order.query.filter_by(id=order_id).first()
        if not order:
            return jsonify({'status': 'error', 'message': 'Order not found'}), 404
        data = request.get_json(silent=True) or {}
        new_status = (data.get('status') or '').strip()
        allowed = {'submitted', 'processing', 'completed', 'cancelled'}
        if new_status not in allowed:
            return {'status': 'error', 'message': 'Invalid status'}, 400
        order.status = new_status
        db.session.commit()
        payload = order.to_dict()
        user = User.query.filter_by(id=order.user_id).first()
        payload['user'] = {
            'id': user.id,
            'username': user.username,
            'displayName': user.display_name or user.username
        } if user else None
        return jsonify({'status': 'ok', 'data': payload})


def _parse_float(value):
    if value is None or value == '':
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _parse_int(value):
    if value is None or value == '':
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _apply_product_payload(product: Product, payload: dict) -> None:
    if 'name' in payload:
        product.name = (payload.get('name') or '').strip()
    if 'image' in payload:
        product.image = payload.get('image') or ''
    if 'state' in payload:
        product.state = payload.get('state') or ''
    if 'description' in payload:
        product.description = payload.get('description') or ''
    if 'rating' in payload:
        product.rating = _parse_float(payload.get('rating'))
    if 'markdownPath' in payload or 'markdown_path' in payload:
        product.markdown_path = payload.get('markdownPath') or payload.get('markdown_path') or ''
    if 'discount' in payload:
        product.discount = _parse_int(payload.get('discount'))
    if 'salePrice' in payload or 'sale_price' in payload:
        product.sale_price = _parse_float(payload.get('salePrice') or payload.get('sale_price'))
    if 'offerPrice' in payload or 'offer_price' in payload:
        product.offer_price = _parse_float(payload.get('offerPrice') or payload.get('offer_price'))
    if 'gender' in payload:
        product.gender = payload.get('gender') or ''
    if 'categories' in payload:
        product.categories = payload.get('categories') or ''
    if 'colors' in payload or 'colors_json' in payload:
        colors = payload.get('colors')
        if colors is None:
            colors = payload.get('colors_json')
        if isinstance(colors, (list, dict)):
            product.colors_json = json.dumps(colors, ensure_ascii=False)
        elif colors is not None:
            product.colors_json = str(colors)
    if 'popularity' in payload:
        product.popularity = _parse_int(payload.get('popularity'))
    if 'date' in payload or 'date_value' in payload:
        product.date_value = _parse_int(payload.get('date') or payload.get('date_value'))
    if 'created' in payload:
        product.created = payload.get('created') or ''
    if 'isStock' in payload or 'is_stock' in payload:
        raw = payload.get('isStock')
        if raw is None:
            raw = payload.get('is_stock')
        if raw is None:
            product.is_stock = None
        else:
            product.is_stock = 1 if bool(raw) else 0
    if 'qty' in payload:
        product.qty = _parse_int(payload.get('qty'))
    if 'inventory' in payload:
        product.inventory = payload.get('inventory') or ''
    if 'type' in payload:
        raw_type = (payload.get('type') or '').strip()
        product.product_type = raw_type if raw_type in ('standard', 'professional') else 'standard'


def _apply_article_payload(article: Articles, payload: dict) -> None:
    if 'title' in payload or 'name' in payload:
        article.name = (payload.get('title') or payload.get('name') or '').strip()
    if 'subtitle' in payload:
        article.subtitle = payload.get('subtitle') or ''
    if 'author' in payload:
        article.author = payload.get('author') or ''
    if 'authorimg' in payload or 'author_img' in payload:
        article.author_img = payload.get('authorimg') or payload.get('author_img') or ''
    if 'description' in payload:
        article.description = payload.get('description') or ''
    if 'image' in payload:
        article.image = payload.get('image') or ''
    if 'categories' in payload:
        article.categories = payload.get('categories') or ''
    if 'keywords' in payload:
        article.keywords = payload.get('keywords') or ''
    if 'created' in payload:
        article.created = payload.get('created') or ''
    if 'markdownPath' in payload or 'markdown' in payload:
        article.markdown = payload.get('markdownPath') or payload.get('markdown') or ''
    if 'visitors' in payload:
        article.visitors = _parse_int(payload.get('visitors'))


class AdminProducts(Resource):
    @jwt_required()
    def get(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        products = Product.query.order_by(Product.id.asc()).all()
        return jsonify({'status': 'ok', 'data': [p.to_dict() for p in products]})

    @jwt_required()
    def post(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        payload = request.get_json(silent=True) or {}
        name = (payload.get('name') or '').strip()
        if not name:
            return jsonify({'status': 'error', 'message': 'Product name is required'}), 400
        product = Product(name=name)
        _apply_product_payload(product, payload)
        db.session.add(product)
        db.session.commit()
        return jsonify({'status': 'ok', 'data': product.to_dict()})


class AdminProductDetail(Resource):
    @jwt_required()
    def put(self, product_id):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        product = Product.query.filter_by(id=product_id).first()
        if not product:
            return jsonify({'status': 'error', 'message': 'Product not found'}), 404
        payload = request.get_json(silent=True) or {}
        _apply_product_payload(product, payload)
        db.session.commit()
        return jsonify({'status': 'ok', 'data': product.to_dict()})


class AdminArticles(Resource):
    @jwt_required()
    def get(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        articles = Articles.query.order_by(Articles.id.asc()).all()
        return jsonify({'status': 'ok', 'data': [a.to_dict() for a in articles]})

    @jwt_required()
    def post(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        payload = request.get_json(silent=True) or {}
        title = (payload.get('title') or payload.get('name') or '').strip()
        markdown = (payload.get('markdownPath') or payload.get('markdown') or '').strip()
        if not title:
            return jsonify({'status': 'error', 'message': 'Article title is required'}), 400
        if not markdown:
            markdown = ''
        article = Articles(name=title, markdown=markdown)
        _apply_article_payload(article, payload)
        db.session.add(article)
        db.session.commit()
        return jsonify({'status': 'ok', 'data': article.to_dict()})


class AdminArticleDetail(Resource):
    @jwt_required()
    def put(self, article_id):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status
        article = Articles.query.filter_by(id=article_id).first()
        if not article:
            return jsonify({'status': 'error', 'message': 'Article not found'}), 404
        payload = request.get_json(silent=True) or {}
        _apply_article_payload(article, payload)
        db.session.commit()
        return jsonify({'status': 'ok', 'data': article.to_dict()})

