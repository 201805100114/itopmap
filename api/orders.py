import json
import os
import threading
from flask import jsonify, request, current_app, send_file
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from .models import User, Order


def _get_user():
    identity = get_jwt_identity()
    try:
        user_id = int(identity)
    except (TypeError, ValueError):
        return None, jsonify({'status': 'error', 'message': 'Invalid token subject'}), 401
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return None, jsonify({'status': 'error', 'message': 'User not found'}), 404
    return user, None, None


class Orders(Resource):
    @jwt_required()
    def get(self):
        user, error_resp, status = _get_user()
        if not user:
            return error_resp, status
        orders = Order.query.filter_by(user_id=user.id).order_by(Order.created_at.desc()).all()
        return jsonify({'status': 'ok', 'data': [order.to_dict() for order in orders]})

    @jwt_required()
    def post(self):
        user, error_resp, status = _get_user()
        if not user:
            return error_resp, status

        data = request.get_json(silent=True) or {}
        items = data.get('items') or []
        if not isinstance(items, list) or len(items) == 0:
            return jsonify({'status': 'error', 'message': 'Items required'}), 400

        date_range = data.get('dateRange') or {}
        date_start = date_range.get('start') if isinstance(date_range, dict) else None
        date_end = date_range.get('end') if isinstance(date_range, dict) else None

        order = Order(
            user_id=user.id,
            status='submitted',
            items_json=json.dumps(items, ensure_ascii=False),
            roi_geojson=data.get('roiGeojson') or '',
            roi_area=data.get('roiArea') or '',
            date_start=date_start,
            date_end=date_end,
            model_selection_json=json.dumps(data.get('modelSelection'), ensure_ascii=False) if data.get('modelSelection') is not None else None,
            additional_requirement=data.get('additionalRequirement') or '',
            payment_method=data.get('paymentMethod') or '',
            source=data.get('source') or '',
            total_price=data.get('total'),
            shipping_json=json.dumps(data.get('shipping') or {}, ensure_ascii=False),
            invoice_json=json.dumps(data.get('invoice') or {}, ensure_ascii=False),
        )
        db.session.add(order)
        db.session.commit()

        from .processing import run_processing
        app_obj = current_app._get_current_object()
        threading.Thread(target=run_processing, args=(app_obj, order.id), daemon=True).start()

        return jsonify({'status': 'ok', 'data': order.to_dict()})


class OrderResultZip(Resource):
    @jwt_required()
    def get(self, order_id):
        user, error_resp, status = _get_user()
        if not user:
            return error_resp, status

        order = Order.query.filter_by(id=order_id, user_id=user.id).first()
        if not order:
            return jsonify({'status': 'error', 'message': 'Order not found'}), 404
        if order.status != 'completed':
            return jsonify({'status': 'error', 'message': 'Order is not completed'}), 400
        if not order.result_zip_path:
            return jsonify({'status': 'error', 'message': 'Result zip not found'}), 404

        upload_root = current_app.config.get('UPLOAD_FOLDER')
        file_path = os.path.join(upload_root, order.result_zip_path.replace('/', os.sep))
        if not os.path.isfile(file_path):
            return jsonify({'status': 'error', 'message': 'Result zip not found'}), 404

        return send_file(file_path, as_attachment=True, download_name=order.result_zip_name or f'order-{order.id}.zip')


class OrderProgress(Resource):
    @jwt_required()
    def get(self, order_id):
        user, error_resp, status = _get_user()
        if not user:
            return error_resp, status

        order = Order.query.filter_by(id=order_id, user_id=user.id).first()
        if not order:
            return jsonify({'status': 'error', 'message': 'Order not found'}), 404

        import json as _json
        return jsonify({
            'status': 'ok',
            'data': {
                'orderStatus': order.status,
                'processingStage': order.processing_stage or '',
                'processingProgress': order.processing_progress or 0,
                'processingSteps': _json.loads(order.processing_steps) if order.processing_steps else [],
                'hasResultZip': bool(order.result_zip_path),
                'resultZipName': order.result_zip_name or ''
            }
        })
