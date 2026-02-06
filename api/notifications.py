from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from .models import User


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


class Notifications(Resource):
    @jwt_required()
    def get(self):
        user, error_resp, status = _get_user()
        if not user:
            return error_resp, status
        return jsonify({
            'status': 'ok',
            'data': {
                'emailNotification': bool(user.notify_email),
                'productAndSystemUpdate': bool(user.notify_product_update),
                'userSurvey': bool(user.notify_user_survey)
            }
        })

    @jwt_required()
    def put(self):
        user, error_resp, status = _get_user()
        if not user:
            return error_resp, status

        data = request.get_json(silent=True) or {}
        if 'emailNotification' in data:
            user.notify_email = bool(data.get('emailNotification'))
        if 'productAndSystemUpdate' in data:
            user.notify_product_update = bool(data.get('productAndSystemUpdate'))
        if 'userSurvey' in data:
            user.notify_user_survey = bool(data.get('userSurvey'))

        db.session.commit()

        if user.notify_email or user.notify_product_update or user.notify_user_survey:
            print(f"[mail] Sending email placeholder for user {user.username}")

        return jsonify({
            'status': 'ok',
            'data': {
                'emailNotification': bool(user.notify_email),
                'productAndSystemUpdate': bool(user.notify_product_update),
                'userSurvey': bool(user.notify_user_survey)
            }
        })
