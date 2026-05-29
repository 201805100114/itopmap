import os
from datetime import timedelta

class Config:
    SECRET_KEY = 'itopmap-secret'
    JWT_SECRET_KEY = 'itopmapkey'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=7)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///itopmap.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Global request body limit. Keep it large enough for admin result zip uploads.
    MAX_CONTENT_LENGTH = 256 * 1024 * 1024
    # Business limit for admin uploaded result zip.
    RESULT_ZIP_MAX_SIZE = 200 * 1024 * 1024
