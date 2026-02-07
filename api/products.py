from flask import jsonify
from flask_restful import Resource
from api.models import Product


class ProductsList(Resource):
    def get(self):
        products = Product.query.order_by(Product.id.asc()).all()
        return jsonify({"status": "ok", "data": [p.to_dict() for p in products]})
