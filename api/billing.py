from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from .models import User

ORDER_HISTORY = [
    {
        'id': 1,
        'productName': 'UrbanGreenLand',
        'purchasedAt': '2023-04-21',
        'paymentType': 'WeChat',
        'price': '319.67',
        'status': 'Paid'
    },
    {
        'id': 2,
        'productName': 'UrbanWater',
        'purchasedAt': '2023-04-03',
        'paymentType': 'Bank Card',
        'price': '128.34',
        'status': 'Paid'
    },
    {
        'id': 3,
        'productName': 'UrbanBuilding',
        'purchasedAt': '2023-03-21',
        'paymentType': 'WeChat',
        'price': '354.32',
        'status': 'Paid'
    },
    {
        'id': 4,
        'productName': 'AgriculturalPlot',
        'purchasedAt': '2023-02-12',
        'paymentType': 'Alipay',
        'price': '283.54',
        'status': 'Paid'
    }
]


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


class Billing(Resource):
    @jwt_required()
    def get(self):
        user, error_resp, status = _get_user()
        if not user:
            return error_resp, status

        invoice = {
            'taxId': user.tax_id or '',
            'companyAddress': user.company_address or '',
            'phone': user.invoice_phone or '',
            'bankName': user.bank_name or '',
            'bankAccount': user.bank_account or ''
        }
        return jsonify({'status': 'ok', 'data': {'invoice': invoice, 'orders': ORDER_HISTORY}})

    @jwt_required()
    def put(self):
        user, error_resp, status = _get_user()
        if not user:
            return error_resp, status

        data = request.get_json(silent=True) or {}
        user.tax_id = data.get('taxId') or user.tax_id
        user.company_address = data.get('companyAddress') or user.company_address
        user.invoice_phone = data.get('phone') or user.invoice_phone
        user.bank_name = data.get('bankName') or user.bank_name
        user.bank_account = data.get('bankAccount') or user.bank_account
        db.session.commit()

        invoice = {
            'taxId': user.tax_id or '',
            'companyAddress': user.company_address or '',
            'phone': user.invoice_phone or '',
            'bankName': user.bank_name or '',
            'bankAccount': user.bank_account or ''
        }
        return jsonify({'status': 'ok', 'data': {'invoice': invoice}})
