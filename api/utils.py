from functools import wraps
from flask_jwt_extended import verify_jwt_in_request

def authz_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        return f(*args, **kwargs)
    return wrapper
