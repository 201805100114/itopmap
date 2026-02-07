from flask import jsonify, request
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
            return jsonify({'status': 'error', 'message': 'Invalid status'}), 400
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

