import json
from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from api.models import MapSource, User


def _require_admin():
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


class MapSources(Resource):
    def get(self):
        sources = MapSource.query.order_by(MapSource.id.asc()).all()
        data = {source.source_key: source.to_dict() for source in sources}
        return {'status': 'ok', 'data': data}

    @jwt_required()
    def post(self):
        admin, error_resp, status = _require_admin()
        if not admin:
            return error_resp, status
        payload = request.get_json(silent=True) or {}
        source_key = (payload.get('sourceKey') or payload.get('source_key') or '').strip()
        left_layer = (payload.get('leftLayerSourceName') or payload.get('left_layer') or '').strip()
        right_layer = (payload.get('rightLayerSourceName') or payload.get('right_layer') or '').strip()
        extent = payload.get('displayExtent') or payload.get('extent')
        if not source_key:
            return jsonify({'status': 'error', 'message': 'sourceKey is required'}), 400
        if not left_layer or not right_layer:
            return jsonify({'status': 'error', 'message': 'left/right layer is required'}), 400
        if not isinstance(extent, (list, tuple)) or len(extent) != 4:
            return jsonify({'status': 'error', 'message': 'displayExtent must be [minLon,minLat,maxLon,maxLat]'}), 400
        if MapSource.query.filter_by(source_key=source_key).first():
            return jsonify({'status': 'error', 'message': 'sourceKey already exists'}), 400
        source = MapSource(
            source_key=source_key,
            left_layer=left_layer,
            right_layer=right_layer,
            extent_json=json.dumps([float(v) for v in extent])
        )
        db.session.add(source)
        db.session.commit()
        return jsonify({'status': 'ok', 'data': {source.source_key: source.to_dict()}})
