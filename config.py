import os

class Config:
    SECRET_KEY = 'itopmap-secret'
    JWT_SECRET_KEY = 'itopmapkey'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///itopmap.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
