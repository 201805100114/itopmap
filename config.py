import os
from datetime import timedelta

class Config:
    SECRET_KEY = 'itopmap-secret'
    JWT_SECRET_KEY = 'itopmapkey'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=7)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///itopmap.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
