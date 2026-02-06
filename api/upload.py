import os
import uuid
from flask import request, current_app
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from .models import User

ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png'}
MAX_SIZE = 2 * 1024 * 1024

class UploadAvatar(Resource):
    @jwt_required()
    def post(self):
        if 'file' not in request.files:
            return {'message': 'No file uploaded'}, 400
        file = request.files['file']
        if not file or file.filename == '':
            return {'message': 'No file uploaded'}, 400

        ext = os.path.splitext(file.filename)[1].lower()
        if ext not in ALLOWED_EXTENSIONS:
            return {'message': 'Only JPG/PNG allowed'}, 400

        data = file.read()
        if len(data) > MAX_SIZE:
            return {'message': 'File too large'}, 413

        upload_root = current_app.config.get('UPLOAD_FOLDER')
        if not upload_root:
            return {'message': 'Upload folder not configured'}, 500

        avatar_dir = os.path.join(upload_root, 'avatars')
        os.makedirs(avatar_dir, exist_ok=True)
        filename = f"{uuid.uuid4().hex}{ext}"
        file_path = os.path.join(avatar_dir, filename)
        with open(file_path, 'wb') as f:
            f.write(data)

        avatar_url = f"/uploads/avatars/{filename}"

        identity = get_jwt_identity()
        try:
            user_id = int(identity)
        except (TypeError, ValueError):
            return {'message': 'Invalid token subject'}, 401

        user = User.query.filter_by(id=user_id).first()
        if not user:
            return {'message': 'User not found'}, 404

        user.avatar = avatar_url
        db.session.commit()

        return {'status': 'ok', 'data': user.to_dict()}
