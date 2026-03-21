from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import jwt_required
from app import db
from api.models import GeoserverConfig
from api.admin import _get_admin


class GeoserverConfigAPI(Resource):
    def get(self):
        config = GeoserverConfig.query.order_by(GeoserverConfig.id.asc()).first()
        if not config:
            return jsonify({'status': 'error', 'message': 'Geoserver config not found'}), 404
        return jsonify({'status': 'ok', 'data': config.to_dict()})

    @jwt_required()
    def put(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        payload = request.get_json(silent=True) or {}
        config = GeoserverConfig.query.order_by(GeoserverConfig.id.asc()).first()
        if not config:
            config = GeoserverConfig(base_url='', workspace='', admin_url='')
            db.session.add(config)

        base_url = (payload.get('baseUrl') or '').strip()
        if not base_url:
            return jsonify({'status': 'error', 'message': 'GeoServer base URL is required'}), 400

        config.base_url = base_url
        config.workspace = (payload.get('workspace') or '').strip()
        config.admin_url = (payload.get('adminUrl') or '').strip()

        db.session.commit()
        return jsonify({'status': 'ok', 'data': config.to_dict()})
