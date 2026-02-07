from flask import jsonify
from flask_restful import Resource
from api.models import GeoserverConfig


class GeoserverConfigAPI(Resource):
    def get(self):
        config = GeoserverConfig.query.order_by(GeoserverConfig.id.asc()).first()
        if not config:
            return jsonify({'status': 'error', 'message': 'Geoserver config not found'}), 404
        return jsonify({'status': 'ok', 'data': config.to_dict()})
