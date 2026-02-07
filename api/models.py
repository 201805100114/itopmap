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
            'taxId': self.tax_id or '',
            'companyAddress': self.company_address or '',
            'invoicePhone': self.invoice_phone or '',
            'bankName': self.bank_name or '',
            'bankAccount': self.bank_account or ''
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
            'createdAt': self.created_at.isoformat() if self.created_at else None
        }
