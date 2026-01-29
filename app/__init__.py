from flask import Flask
from flask_cors import CORS
from app.core.config import Config
from app.core.logging import setup_logging
from app.extensions.scheduler import init_scheduler

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Extensions
    CORS(app)
    Config.init_app(app)
    setup_logging(app)

    # 🔹 Register PDF routes
    from app.api.pdf import register_pdf_routes
    register_pdf_routes(app)

    # 🔹 Register CONVERT routes
    from app.api.convert import register_convert_routes
    register_convert_routes(app)

    # Scheduler
    import os
    if not app.debug or os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        try:
            init_scheduler(app)
        except Exception as e:
            app.logger.warning(f"Scheduler failed to start: {e}")

    return app
