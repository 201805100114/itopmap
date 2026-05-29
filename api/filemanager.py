import os
import uuid
from flask import jsonify, request, current_app
from flask_restful import Resource
from flask_jwt_extended import jwt_required

from api.admin import _get_admin
from api.models import Product, Articles, User, Order


def _check_file_in_use(rel_path):
    rel_path = rel_path.replace('\\', '/')
    if '/' not in rel_path:
        return False

    products = Product.query.with_entities(Product.image, Product.markdown_path).all()
    for image_str, md_path in products:
        if image_str:
            for url in image_str.split(','):
                if rel_path in url.strip():
                    return True
        if md_path and rel_path in md_path:
            return True

    articles = Articles.query.with_entities(Articles.image, Articles.markdown, Articles.author_img).all()
    for img, md, author_img in articles:
        if img and rel_path in img:
            return True
        if md and rel_path in md:
            return True
        if author_img and rel_path in author_img:
            return True

    users = User.query.with_entities(User.avatar).all()
    for (avatar,) in users:
        if avatar and rel_path in avatar:
            return True

    orders = Order.query.with_entities(Order.result_zip_path).all()
    for (zip_path,) in orders:
        if zip_path and rel_path in zip_path:
            return True

    return False


def _safe_join(base, relative):
    joined = os.path.normpath(os.path.join(base, relative.replace('\\', '/')))
    if not joined.startswith(base):
        return None
    return joined


def _upload_root():
    return current_app.config.get('UPLOAD_FOLDER')


def _resolve_target(rel):
    rel = (rel or '').strip().replace('\\', '/')
    if rel.startswith('/'):
        rel = rel[1:]
    base = _upload_root()
    return _safe_join(base, rel if rel else ''), rel


class AdminFileTree(Resource):
    @jwt_required()
    def get(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        upload_root = _upload_root()
        tree = []
        try:
            names = sorted(os.listdir(upload_root))
        except OSError:
            return jsonify({'status': 'error', 'message': 'Cannot list uploads'}), 500

        for name in names:
            full = os.path.join(upload_root, name)
            if not os.path.isdir(full):
                continue
            children = self._list_dir(full, name)
            tree.append({
                'name': name,
                'path': name,
                'children': children,
                'count': len(children)
            })
        return jsonify({'status': 'ok', 'data': tree})

    def _list_dir(self, absolute_dir, rel_prefix):
        results = []
        try:
            names = sorted(os.listdir(absolute_dir), key=lambda n: (not os.path.isdir(os.path.join(absolute_dir, n)), n.lower()))
        except OSError:
            return results
        for name in names:
            full = os.path.join(absolute_dir, name)
            rel = f"{rel_prefix}/{name}"
            is_dir = os.path.isdir(full)
            size = None if is_dir else os.path.getsize(full)
            ext = os.path.splitext(name)[1].lower()
            results.append({
                'name': name,
                'path': rel,
                'isDir': is_dir,
                'size': size,
                'ext': ext,
                'url': f"/uploads/{rel}",
                'inUse': _check_file_in_use(rel)
            })
        return results


class AdminFileList(Resource):
    @jwt_required()
    def get(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        target, rel = _resolve_target(request.args.get('path') or '')
        if target is None:
            return jsonify({'status': 'error', 'message': 'Invalid path'}), 400

        if not os.path.exists(target):
            return jsonify({'status': 'error', 'message': 'Directory not found'}), 404
        if not os.path.isdir(target):
            return jsonify({'status': 'error', 'message': 'Not a directory'}), 400

        items = []
        try:
            names = sorted(os.listdir(target), key=lambda n: (not os.path.isdir(os.path.join(target, n)), n.lower()))
        except OSError as e:
            return jsonify({'status': 'error', 'message': str(e)}), 500

        for name in names:
            full = os.path.join(target, name)
            is_dir = os.path.isdir(full)
            size = None if is_dir else os.path.getsize(full)
            ext = os.path.splitext(name)[1].lower()
            item_rel = f"{rel}/{name}" if rel else name
            url_path = f"/uploads/{item_rel}"
            items.append({
                'name': name,
                'isDir': is_dir,
                'size': size,
                'ext': ext,
                'path': item_rel,
                'url': url_path,
                'inUse': _check_file_in_use(item_rel)
            })
        return jsonify({'status': 'ok', 'data': {'path': rel, 'files': items}})

    @jwt_required()
    def post(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        data = request.form
        json_data = request.get_json(silent=True) or {}
        target_dir, rel = _resolve_target(data.get('path') or json_data.get('path') or '')
        if target_dir is None:
            return jsonify({'status': 'error', 'message': 'Invalid path'}), 400
        os.makedirs(target_dir, exist_ok=True)

        uploaded = []
        errors = []

        if 'files' in request.files:
            files_list = request.files.getlist('files')
            for file in files_list:
                if not file or not file.filename:
                    continue
                try:
                    result = self._save_file(file, target_dir, rel)
                    if result:
                        uploaded.append(result)
                except OSError as e:
                    errors.append({'name': file.filename, 'error': str(e)})
        elif 'file' in request.files:
            file = request.files['file']
            if file and file.filename:
                try:
                    result = self._save_file(file, target_dir, rel)
                    if result:
                        uploaded.append(result)
                except OSError as e:
                    errors.append({'name': file.filename, 'error': str(e)})

            if not uploaded and not (data.get('action') or json_data.get('action')):
                return jsonify({'status': 'error', 'message': 'No file selected'}), 400
        else:
            action = data.get('action') or json_data.get('action')
            if action == 'mkdir':
                dirname = (data.get('name') or json_data.get('name') or '').strip()
                if not dirname:
                    return jsonify({'status': 'error', 'message': 'Directory name required'}), 400
                new_dir = _safe_join(target_dir, dirname)
                if not new_dir:
                    return jsonify({'status': 'error', 'message': 'Invalid directory name'}), 400
                try:
                    os.makedirs(new_dir, exist_ok=True)
                except OSError as e:
                    return jsonify({'status': 'error', 'message': str(e)}), 500
                d_rel = f"{rel}/{dirname}" if rel else dirname
                return jsonify({'status': 'ok', 'data': {'path': d_rel, 'name': dirname}})
            if not uploaded:
                return jsonify({'status': 'error', 'message': 'No file uploaded'}), 400

        result_data = {'uploaded': uploaded}
        if errors:
            result_data['errors'] = errors
        return jsonify({'status': 'ok', 'data': result_data})

    def _save_file(self, file, target_dir, rel):
        orig_name = (file.filename or '').replace('\\', '/').split('/')[-1]
        name_part, ext = os.path.splitext(orig_name)
        ext = ext.lower()
        safe_name = f"{name_part}_{uuid.uuid4().hex[:8]}{ext}"
        file_path = os.path.join(target_dir, safe_name)
        file.save(file_path)
        file_rel = f"{rel}/{safe_name}" if rel else safe_name
        return {
            'name': safe_name,
            'originalName': orig_name,
            'path': file_rel,
            'url': f"/uploads/{file_rel}",
            'size': os.path.getsize(file_path),
            'ext': ext
        }

    @jwt_required()
    def delete(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        upload_root = _upload_root()
        rel = (request.args.get('path') or '').strip().replace('\\', '/')
        if not rel or rel == '/':
            return jsonify({'status': 'error', 'message': 'Path is required'}), 400
        if rel.startswith('/'):
            rel = rel[1:]

        target = _safe_join(upload_root, rel)
        if not target or target == upload_root:
            return jsonify({'status': 'error', 'message': 'Invalid path'}), 400

        if not os.path.exists(target):
            return jsonify({'status': 'error', 'message': 'File not found'}), 404

        try:
            if os.path.isdir(target):
                import shutil
                shutil.rmtree(target)
            else:
                os.remove(target)
        except OSError as e:
            return jsonify({'status': 'error', 'message': str(e)}), 500

        return jsonify({'status': 'ok', 'data': {'path': rel}})


class AdminFilePreview(Resource):
    @jwt_required()
    def get(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        rel = (request.args.get('path') or '').strip().replace('\\', '/')
        if not rel:
            return jsonify({'status': 'error', 'message': 'Path is required'}), 400
        if rel.startswith('/'):
            rel = rel[1:]

        target = _safe_join(_upload_root(), rel)
        if not target or not os.path.isfile(target):
            return jsonify({'status': 'error', 'message': 'File not found'}), 404

        ext = os.path.splitext(target)[1].lower()
        if ext in ('.md', '.txt', '.json', '.csv', '.yaml', '.yml', '.py', '.js', '.html', '.css', '.xml'):
            try:
                with open(target, 'r', encoding='utf-8') as f:
                    content = f.read()
            except UnicodeDecodeError:
                try:
                    with open(target, 'r', encoding='gbk') as f:
                        content = f.read()
                except Exception:
                    content = '[Binary content cannot be previewed]'
            except Exception:
                content = '[Cannot read file]'
            return jsonify({'status': 'ok', 'data': {'content': content, 'ext': ext, 'path': rel}})

        return jsonify({'status': 'error', 'message': 'Preview not supported for this file type'}), 400


class AdminFileSave(Resource):
    @jwt_required()
    def put(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        data = request.get_json(silent=True) or {}
        rel = (data.get('path') or '').strip().replace('\\', '/')
        content = data.get('content', '')
        if not rel:
            return jsonify({'status': 'error', 'message': 'Path is required'}), 400
        if rel.startswith('/'):
            rel = rel[1:]

        target = _safe_join(_upload_root(), rel)
        if not target or not os.path.isfile(target):
            return jsonify({'status': 'error', 'message': 'File not found'}), 404

        try:
            with open(target, 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception as e:
            return jsonify({'status': 'error', 'message': str(e)}), 500

        return jsonify({'status': 'ok', 'data': {'path': rel}})


class AdminFileRename(Resource):
    @jwt_required()
    def put(self):
        admin, error_resp, status = _get_admin()
        if not admin:
            return error_resp, status

        data = request.get_json(silent=True) or {}
        rel = (data.get('path') or '').strip().replace('\\', '/')
        new_name = (data.get('newName') or '').strip()
        if not rel or not new_name:
            return jsonify({'status': 'error', 'message': 'Path and newName are required'}), 400
        if rel.startswith('/'):
            rel = rel[1:]

        target = _safe_join(_upload_root(), rel)
        if not target or not os.path.exists(target):
            return jsonify({'status': 'error', 'message': 'File not found'}), 404

        if _check_file_in_use(rel):
            return jsonify({'status': 'error', 'message': 'This file is in use by the system and cannot be renamed'}), 403

        parent_dir = os.path.dirname(target)
        new_target = _safe_join(parent_dir, new_name)
        if not new_target:
            return jsonify({'status': 'error', 'message': 'Invalid new name'}), 400
        if os.path.exists(new_target):
            return jsonify({'status': 'error', 'message': 'A file with that name already exists'}), 409

        try:
            os.rename(target, new_target)
        except OSError as e:
            return jsonify({'status': 'error', 'message': str(e)}), 500

        new_rel = f"{os.path.dirname(rel)}/{new_name}" if os.path.dirname(rel) else new_name
        return jsonify({'status': 'ok', 'data': {'path': new_rel, 'name': new_name}})
