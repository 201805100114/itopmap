from flask import jsonify
from flask_restful import Resource
from app import db
from api.models import Product


class ProductsList(Resource):
    def get(self):
        products = Product.query.order_by(Product.id.asc()).all()
        return jsonify({"status": "ok", "data": [p.to_dict() for p in products]})


class ProductView(Resource):
    def post(self, product_id):
        product = Product.query.filter_by(id=product_id).first()
        if not product:
            return jsonify({'status': 'error', 'message': 'Product not found'}), 404
        product.popularity = (product.popularity or 0) + 1
        db.session.commit()
        return jsonify({'status': 'ok', 'data': product.to_dict()})
