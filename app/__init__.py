from flask import Flask
from .extensions import db, ma, cors
from .routes import comments_bp

def create_app(config_object=None):
    app = Flask(__name__, static_folder=None)
    app.config.setdefault("SQLALCHEMY_DATABASE_URI", "sqlite:///dev.db")
    app.config.setdefault("SQLALCHEMY_TRACK_MODIFICATIONS", False)
    app.config.setdefault("JSON_SORT_KEYS", False)

    if config_object:
        app.config.update(config_object)
    # extensions
    db.init_app(app)
    ma.init_app(app)
    cors.init_app(app)
    
    app.register_blueprint(comments_bp)

    @app.route("/health")
    def health():
        return {"status": "ok"}, 200

    return app
