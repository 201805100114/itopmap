from casdoor import CasdoorSDK
from flask import current_app, jsonify
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity

# 引入 Articles 类
from api.models import Articles

class ArticleAPI(Resource):
    #@jwt_required()  # 这个装饰器确保了只有提供了有效的JWT的请求才能访问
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
        articles = None
        return jsonify(article_list)
