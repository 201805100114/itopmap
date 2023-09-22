# models.py
from app import db

class Articles(db.Model):
    __tablename__ = 'articles'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    markdown = db.Column(db.Text, nullable=False)

    def __init__(self, name, markdown):
        self.name = name
        self.markdown = markdown
