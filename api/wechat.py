import json
import random
import string
import requests
from flask import request, jsonify
from flask_restful import Resource
from flask_jwt_extended import create_access_token, jwt_required
from app import db
from api.models import User, WeChatConfig
from api.admin import _get_admin


def _generate_password(length=16):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


class WeChatAuthUrl(Resource):
    def get(self):
        config = WeChatConfig.query.order_by(WeChatConfig.id.asc()).first()
        if not config or not config.app_id or not config.app_secret:
            return jsonify({'status': 'error', 'message': 'WeChat login is not configured'}), 400
        if not config.enabled:
            return jsonify({'status': 'error', 'message': 'WeChat login is disabled'}), 400

        redirect_uri = config.redirect_uri
        if not redirect_uri:
            return jsonify({'status': 'error', 'message': 'Redirect URI is not configured'}), 400

        state = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(32))
        auth_url = (
            'https://open.weixin.qq.com/connect/qrconnect'
            f'?appid={config.app_id}'
            f'&redirect_uri={redirect_uri}'
            f'&response_type=code'
            f'&scope=snsapi_login'
            f'&state={state}'
            '#wechat_redirect'
        )
        return jsonify({'status': 'ok', 'authUrl': auth_url, 'state': state})


class WeChatCallback(Resource):
    def post(self):
        data = request.get_json(silent=True) or {}
        code = (data.get('code') or '').strip()
        if not code:
            return jsonify({'status': 'error', 'message': 'Missing authorization code'}), 400

        config = WeChatConfig.query.order_by(WeChatConfig.id.asc()).first()
        if not config or not config.app_id or not config.app_secret:
            return jsonify({'status': 'error', 'message': 'WeChat login is not configured'}), 400

        token_url = (
            'https://api.weixin.qq.com/sns/oauth2/access_token'
            f'?appid={config.app_id}'
            f'&secret={config.app_secret}'
            f'&code={code}'
            f'&grant_type=authorization_code'
        )
        try:
            token_resp = requests.get(token_url, timeout=10)
            token_data = token_resp.json()
        except Exception:
            return jsonify({'status': 'error', 'message': 'Failed to contact WeChat server'}), 502

        if token_data.get('errcode') or not token_data.get('access_token'):
            return jsonify({
                'status': 'error',
                'message': token_data.get('errmsg', 'Failed to get access token')
            }), 400

        access_token = token_data['access_token']
        openid = token_data['openid']

        user_info_url = (
            'https://api.weixin.qq.com/sns/userinfo'
            f'?access_token={access_token}'
            f'&openid={openid}'
            f'&lang=zh_CN'
        )
        try:
            user_info_resp = requests.get(user_info_url, timeout=10)
            user_info = user_info_resp.json()
        except Exception:
            user_info = {}

        nickname = user_info.get('nickname', f'wx_user_{openid[:8]}')
        avatar = user_info.get('headimgurl', '')

        user = User.query.filter_by(wechat_openid=openid).first()
        if not user:
            username = f'wechat_{openid}'
            user = User(
                username=username,
                display_name=nickname,
                wechat_openid=openid,
                avatar=avatar,
                role='user'
            )
            user.set_password(_generate_password())
            db.session.add(user)
            db.session.commit()
        else:
            if nickname:
                user.display_name = nickname
            if avatar:
                user.avatar = avatar
            db.session.commit()

        token = create_access_token(
            identity=str(user.id),
            additional_claims={'username': user.username, 'role': user.role or 'user'}
        )
        return jsonify({'token': token, 'user': user.to_dict()})


class WeChatConfigAPI(Resource):
    def get(self):
        config = WeChatConfig.query.order_by(WeChatConfig.id.asc()).first()
        if not config:
            return jsonify({'status': 'ok', 'data': {'appId': '', 'appSecret': '', 'redirectUri': '', 'enabled': False}})
        return jsonify({'status': 'ok', 'data': config.to_dict()})

    @jwt_required()
    def put(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        payload = request.get_json(silent=True) or {}
        config = WeChatConfig.query.order_by(WeChatConfig.id.asc()).first()
        if not config:
            config = WeChatConfig(app_id='', app_secret='', redirect_uri='', enabled=False)
            db.session.add(config)

        config.app_id = (payload.get('appId') or '').strip()
        config.app_secret = (payload.get('appSecret') or '').strip()
        config.redirect_uri = (payload.get('redirectUri') or '').strip()
        config.enabled = bool(payload.get('enabled', False))

        db.session.commit()
        return jsonify({'status': 'ok', 'data': config.to_dict()})
