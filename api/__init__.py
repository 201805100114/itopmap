from flask import Blueprint
from flask_restful import Api

from .account import Account
from .address import AddressList
from .article import ArticleAPI, ArticlesList, ArticleView, ArticleRate
from .login import Login, Logout, Me
from .mapsources import MapSources
from .geoserver import GeoserverConfigAPI
from .apikeys import ApiKeyConfigAPI
from .admin import AdminOrders, AdminOrderDetail, AdminOrderResultZip, AdminProducts, AdminProductDetail, AdminArticles, AdminArticleDetail
from .filemanager import AdminFileList, AdminFileTree, AdminFilePreview, AdminFileSave, AdminFileRename
from .orders import Orders, OrderResultZip, OrderProgress
from .billing import Billing
from .notifications import Notifications
from .products import ProductsList, ProductView
from .upload import UploadAvatar
from .changepassword import ChangePassword
from .updateaccount import UpdateAccount
from .wechat import WeChatAuthUrl, WeChatCallback, WeChatConfigAPI

api_blueprint = Blueprint('api', __name__)
api = Api(api_blueprint)

api.add_resource(Login, '/api/login')
api.add_resource(Logout, '/api/logout')
api.add_resource(Me, '/api/me')
api.add_resource(MapSources, '/api/map-sources')
api.add_resource(GeoserverConfigAPI, '/api/geoserver-config')
api.add_resource(ApiKeyConfigAPI, '/api/api-key-config')
api.add_resource(Orders, '/api/orders')
api.add_resource(OrderResultZip, '/api/orders/<int:order_id>/result-zip')
api.add_resource(OrderProgress, '/api/orders/<int:order_id>/progress')
api.add_resource(AdminOrders, '/api/admin/orders')
api.add_resource(AdminOrderDetail, '/api/admin/orders/<int:order_id>')
api.add_resource(AdminOrderResultZip, '/api/admin/orders/<int:order_id>/result-zip')
api.add_resource(AdminProducts, '/api/admin/products')
api.add_resource(AdminProductDetail, '/api/admin/products/<int:product_id>')
api.add_resource(AdminArticles, '/api/admin/articles')
api.add_resource(AdminArticleDetail, '/api/admin/articles/<int:article_id>')
api.add_resource(AdminFileTree, '/api/admin/files/tree')
api.add_resource(AdminFileList, '/api/admin/files')
api.add_resource(AdminFilePreview, '/api/admin/files/preview')
api.add_resource(AdminFileSave, '/api/admin/files/save')
api.add_resource(AdminFileRename, '/api/admin/files/rename')
api.add_resource(Billing, '/api/billing')
api.add_resource(Notifications, '/api/notifications')
api.add_resource(ProductsList, '/api/products/list')
api.add_resource(ProductView, '/api/products/<int:product_id>/view')
api.add_resource(AddressList, '/api/address/list')
api.add_resource(ArticlesList, '/api/articles/list')
api.add_resource(UploadAvatar, '/api/upload-avatar')
api.add_resource(Account, '/api/get-account')
api.add_resource(ArticleAPI, '/api/get-article')
api.add_resource(ChangePassword, '/api/change-password')
api.add_resource(UpdateAccount, '/api/update-account')

api.add_resource(WeChatAuthUrl, '/api/wechat/auth-url')
api.add_resource(WeChatCallback, '/api/wechat/callback')
api.add_resource(WeChatConfigAPI, '/api/wechat-config')




api.add_resource(ArticleView, '/api/articles/<int:article_id>/view')
api.add_resource(ArticleRate, '/api/articles/<int:article_id>/rate')
