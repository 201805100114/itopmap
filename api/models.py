import json
from datetime import datetime
from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class Articles(db.Model):
    __tablename__ = 'articles'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    markdown = db.Column(db.Text, nullable=False)
    subtitle = db.Column(db.String(255), nullable=True)
    author = db.Column(db.String(128), nullable=True)
    author_img = db.Column(db.String(255), nullable=True)
    description = db.Column(db.Text, nullable=True)
    image = db.Column(db.String(255), nullable=True)
    categories = db.Column(db.String(255), nullable=True)
    keywords = db.Column(db.String(255), nullable=True)
    created = db.Column(db.String(32), nullable=True)
    visitors = db.Column(db.Integer, default=0)
    rating_sum = db.Column(db.Float, default=0.0)
    rating_count = db.Column(db.Integer, default=0)

    def __init__(self, name, markdown, subtitle=None, author=None, author_img=None, description=None,
                 image=None, categories=None, keywords=None, created=None, visitors=0, rating_sum=0.0, rating_count=0):
        self.name = name
        self.markdown = markdown
        self.subtitle = subtitle
        self.author = author
        self.author_img = author_img
        self.description = description
        self.image = image
        self.categories = categories
        self.keywords = keywords
        self.created = created
        self.visitors = visitors
        self.rating_sum = rating_sum
        self.rating_count = rating_count

    def get_rating(self):
        if not self.rating_count:
            return 0
        return round(self.rating_sum / self.rating_count, 1)

    def to_dict(self):
        return {
            'id': self.id,
            'image': self.image or '',
            'title': self.name,
            'subtitle': self.subtitle or '',
            'authorimg': self.author_img or '',
            'author': self.author or '',
            'description': self.description or '',
            'rating': self.get_rating(),
            'categories': self.categories or '',
            'keywords': self.keywords or '',
            'created': self.created or '',
            'visitors': self.visitors or 0,
            'markdownPath': self.markdown
        }

class Product(db.Model):
    __tablename__ = 'products'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    image = db.Column(db.Text, nullable=True)
    state = db.Column(db.String(64), nullable=True)
    description = db.Column(db.Text, nullable=True)
    rating = db.Column(db.Float, nullable=True)
    markdown_path = db.Column(db.String(255), nullable=True)
    discount = db.Column(db.Integer, nullable=True)
    sale_price = db.Column(db.Float, nullable=True)
    offer_price = db.Column(db.Float, nullable=True)
    gender = db.Column(db.String(32), nullable=True)
    categories = db.Column(db.String(255), nullable=True)
    colors_json = db.Column(db.Text, nullable=True)
    popularity = db.Column(db.Integer, nullable=True)
    date_value = db.Column(db.Integer, nullable=True)
    created = db.Column(db.String(32), nullable=True)
    is_stock = db.Column(db.Integer, nullable=True)
    qty = db.Column(db.Integer, nullable=True)
    inventory = db.Column(db.String(64), nullable=True)
    product_type = db.Column(db.String(32), default='standard')

    def _image_list(self):
        raw = self.image or ''
        return [url.strip() for url in raw.split(',') if url.strip()]

    def to_dict(self):
        colors = []
        if self.colors_json:
            try:
                colors = json.loads(self.colors_json)
            except Exception:
                colors = self.colors_json
        images_list = self._image_list()
        return {
            'id': self.id,
            'image': images_list[0] if images_list else '',
            'images': images_list,
            'name': self.name,
            'state': self.state or '',
            'description': self.description or '',
            'rating': self.rating,
            'markdownPath': self.markdown_path or '',
            'discount': self.discount,
            'salePrice': self.sale_price,
            'offerPrice': self.offer_price,
            'gender': self.gender or '',
            'categories': self.categories or '',
            'colors': colors,
            'popularity': self.popularity,
            'date': self.date_value,
            'created': self.created or '',
            'isStock': bool(self.is_stock) if self.is_stock is not None else None,
            'qty': self.qty,
            'inventory': self.inventory or '',
            'type': self.product_type or 'standard'
        }

class MapSource(db.Model):
    __tablename__ = 'map_sources'
    id = db.Column(db.Integer, primary_key=True)
    source_key = db.Column(db.String(128), unique=True, nullable=False)
    left_layer = db.Column(db.String(255), nullable=True)
    right_layer = db.Column(db.String(255), nullable=True)
    extent_json = db.Column(db.Text, nullable=True)

    def to_dict(self):
        extent = []
        if self.extent_json:
            try:
                extent = json.loads(self.extent_json)
            except Exception:
                extent = self.extent_json
        return {
            'leftLayerSourceName': self.left_layer or '',
            'rightLayerSourceName': self.right_layer or '',
            'displayExtent': extent,
        }


class GeoserverConfig(db.Model):
    __tablename__ = 'geoserver_configs'
    id = db.Column(db.Integer, primary_key=True)
    base_url = db.Column(db.String(255), nullable=False)
    workspace = db.Column(db.String(128), nullable=True)
    admin_url = db.Column(db.String(255), nullable=True)

    def to_dict(self):
        base_url = self.base_url or ''
        resolved_admin_url = (self.admin_url or '').strip()
        if not resolved_admin_url and base_url:
            resolved_admin_url = f"{base_url.rstrip('/')}/web/"
        return {
            'baseUrl': base_url,
            'workspace': self.workspace or '',
            'adminUrl': resolved_admin_url
        }


class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(128), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    display_name = db.Column(db.String(128), nullable=True)
    email = db.Column(db.String(128), nullable=True)
    avatar = db.Column(db.String(255), nullable=True)
    affiliation = db.Column(db.String(255), nullable=True)
    location = db.Column(db.String(128), nullable=True)
    phone = db.Column(db.String(64), nullable=True)
    role = db.Column(db.String(32), nullable=True)
    wechat_openid = db.Column(db.String(128), nullable=True, unique=True)
    tax_id = db.Column(db.String(128), nullable=True)
    company_address = db.Column(db.String(255), nullable=True)
    invoice_phone = db.Column(db.String(64), nullable=True)
    bank_name = db.Column(db.String(255), nullable=True)
    bank_account = db.Column(db.String(128), nullable=True)
    notify_email = db.Column(db.Boolean, default=False)
    notify_product_update = db.Column(db.Boolean, default=False)
    notify_user_survey = db.Column(db.Boolean, default=False)

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'username': self.username,
            'displayName': self.display_name or self.username,
            'email': self.email or '',
            'avatar': self.avatar or '',
            'affiliation': self.affiliation or '',
            'location': self.location or '',
            'phone': self.phone or '',
            'role': self.role or 'user',
            'taxId': self.tax_id or '',
            'companyAddress': self.company_address or '',
            'invoicePhone': self.invoice_phone or '',
            'bankName': self.bank_name or '',
            'bankAccount': self.bank_account or ''
        }
class ApiKeyConfig(db.Model):
    __tablename__ = 'api_key_configs'
    id = db.Column(db.Integer, primary_key=True)
    maptiler_key = db.Column(db.String(255), nullable=True)
    bing_key = db.Column(db.String(255), nullable=True)

    def to_dict(self):
        return {
            'maptilerKey': self.maptiler_key or '',
            'bingKey': self.bing_key or ''
        }


class WeChatConfig(db.Model):
    __tablename__ = 'wechat_configs'
    id = db.Column(db.Integer, primary_key=True)
    app_id = db.Column(db.String(255), nullable=True)
    app_secret = db.Column(db.String(255), nullable=True)
    redirect_uri = db.Column(db.String(512), nullable=True)
    enabled = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            'appId': self.app_id or '',
            'appSecret': self.app_secret or '',
            'redirectUri': self.redirect_uri or '',
            'enabled': bool(self.enabled)
        }


class Address(db.Model):
    __tablename__ = 'addresses'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=True)
    name = db.Column(db.String(128), nullable=True)
    destination = db.Column(db.String(64), nullable=True)
    is_default = db.Column(db.Integer, default=0)
    building = db.Column(db.String(128), nullable=True)
    street = db.Column(db.String(128), nullable=True)
    city = db.Column(db.String(128), nullable=True)
    state = db.Column(db.String(128), nullable=True)
    country = db.Column(db.String(128), nullable=True)
    post = db.Column(db.String(32), nullable=True)
    phone = db.Column(db.String(64), nullable=True)
    role = db.Column(db.String(32), nullable=True)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name or '',
            'destination': self.destination or '',
            'isDefault': bool(self.is_default),
            'building': self.building or '',
            'street': self.street or '',
            'city': self.city or '',
            'state': self.state or '',
            'country': self.country or '',
            'post': self.post or '',
            'phone': self.phone or '',
            'role': self.role or 'user',
        }


class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(64), default='submitted')
    items_json = db.Column(db.Text, nullable=False)
    roi_geojson = db.Column(db.Text, nullable=True)
    roi_area = db.Column(db.String(64), nullable=True)
    date_start = db.Column(db.String(32), nullable=True)
    date_end = db.Column(db.String(32), nullable=True)
    model_selection_json = db.Column(db.Text, nullable=True)
    additional_requirement = db.Column(db.Text, nullable=True)
    payment_method = db.Column(db.String(64), nullable=True)
    source = db.Column(db.String(32), nullable=True)
    total_price = db.Column(db.Float, nullable=True)
    shipping_json = db.Column(db.Text, nullable=True)
    invoice_json = db.Column(db.Text, nullable=True)
    result_zip_path = db.Column(db.String(255), nullable=True)
    result_zip_name = db.Column(db.String(255), nullable=True)
    processing_steps = db.Column(db.Text, nullable=True)
    processing_progress = db.Column(db.Integer, default=0)
    processing_stage = db.Column(db.String(128), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self) -> dict:
        def safe_load(val):
            if not val:
                return None
            try:
                return json.loads(val)
            except Exception:
                return val

        return {
            'id': self.id,
            'userId': self.user_id,
            'status': self.status,
            'items': safe_load(self.items_json) or [],
            'roiGeojson': self.roi_geojson or '',
            'roiArea': self.roi_area or '',
            'dateRange': {
                'start': self.date_start,
                'end': self.date_end,
            } if self.date_start or self.date_end else None,
            'modelSelection': safe_load(self.model_selection_json),
            'additionalRequirement': self.additional_requirement or '',
            'paymentMethod': self.payment_method or '',
            'source': self.source or '',
            'total': self.total_price,
            'shipping': safe_load(self.shipping_json) or {},
            'invoice': safe_load(self.invoice_json) or {},
            'resultZipName': self.result_zip_name or '',
            'hasResultZip': bool(self.result_zip_path),
            'processingSteps': safe_load(self.processing_steps) if self.processing_steps else [],
            'processingProgress': self.processing_progress or 0,
            'processingStage': self.processing_stage or '',
            'createdAt': self.created_at.isoformat() if self.created_at else None
        }
