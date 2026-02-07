from flask import jsonify, request
from flask_restful import Resource
from flask_jwt_extended import jwt_required
from app import db
from api.models import Articles


class ArticlesList(Resource):
    def get(self):
        articles = Articles.query.order_by(Articles.id.asc()).all()
        return jsonify([article.to_dict() for article in articles])


class ArticleView(Resource):
    def post(self, article_id):
        article = Articles.query.filter_by(id=article_id).first()
        if not article:
            return jsonify({'status': 'error', 'message': 'Article not found'}), 404
        article.visitors = (article.visitors or 0) + 1
        db.session.commit()
        return jsonify({'status': 'ok', 'data': article.to_dict()})


class ArticleRate(Resource):
    def post(self, article_id):
        article = Articles.query.filter_by(id=article_id).first()
        if not article:
            return jsonify({'status': 'error', 'message': 'Article not found'}), 404
        payload = request.get_json(silent=True) or {}
        rating = payload.get('rating')
        try:
            rating = float(rating)
        except (TypeError, ValueError):
            return jsonify({'status': 'error', 'message': 'Invalid rating'}), 400
        if rating < 1 or rating > 5:
            return jsonify({'status': 'error', 'message': 'Rating must be between 1 and 5'}), 400
        article.rating_sum = (article.rating_sum or 0) + rating
        article.rating_count = (article.rating_count or 0) + 1
        db.session.commit()
        return jsonify({'status': 'ok', 'data': article.to_dict()})


class ArticleAPI(Resource):
    @jwt_required()
    def get(self):
        articles = Articles.query.all()
        article_list = []
        for article in articles:
            article_data = {
                'id': article.id,
                'name': article.name,
                'markdown': article.markdown
            }
            article_list.append(article_data)
        return jsonify(article_list)
