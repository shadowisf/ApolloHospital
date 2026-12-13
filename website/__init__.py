import os
import secrets
from flask import Flask
from flask_compress import Compress

compress = Compress()

def create_app():
    app = Flask(__name__)
    compress.init_app(app)
    # Set SECRET_KEY in the environment so sessions survive a restart.
    # Without it a random key is used and everyone is logged out on restart.
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
    from .views import views
    from .auth import auth
    app.register_blueprint(views, url_prefix="/")
    app.register_blueprint(auth, url_prefix="/")
    return app