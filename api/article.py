from flask import jsonify
from flask_restful import Resource
from flask_jwt_extended import jwt_required
from api.models import Articles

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