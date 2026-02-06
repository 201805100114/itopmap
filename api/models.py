# models.py
from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class Articles(db.Model):
    __tablename__ = 'articles'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    markdown = db.Column(db.Text, nullable=False)

    def __init__(self, name, markdown):
        self.name = name
        self.markdown = markdown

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
            'phone': self.phone or ''
        }
