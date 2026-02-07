from flask import jsonify
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from api.models import Address


class AddressList(Resource):
    @jwt_required(optional=True)
    def get(self):
        identity = get_jwt_identity()
        query = Address.query
        if identity is not None:
            try:
                user_id = int(identity)
                query = query.filter_by(user_id=user_id)
            except (TypeError, ValueError):
                pass
        addresses = query.order_by(Address.id.asc()).all()
        return jsonify([addr.to_dict() for addr in addresses])
