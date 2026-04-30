from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import jwt_required
from app import db
from api.models import ApiKeyConfig
from api.admin import _get_admin


class ApiKeyConfigAPI(Resource):
    def get(self):
        config = ApiKeyConfig.query.order_by(ApiKeyConfig.id.asc()).first()
        if not config:
            return jsonify({'status': 'ok', 'data': {'maptilerKey': '', 'bingKey': ''}})
        return jsonify({'status': 'ok', 'data': config.to_dict()})

    @jwt_required()
    def put(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        payload = request.get_json(silent=True) or {}
        config = ApiKeyConfig.query.order_by(ApiKeyConfig.id.asc()).first()
        if not config:
            config = ApiKeyConfig(maptiler_key='', bing_key='')
            db.session.add(config)

        config.maptiler_key = (payload.get('maptilerKey') or '').strip()
        config.bing_key = (payload.get('bingKey') or '').strip()

        db.session.commit()
        return jsonify({'status': 'ok', 'data': config.to_dict()})
