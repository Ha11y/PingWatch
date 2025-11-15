from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import requests

from .models.models import db, Service, CheckLog

def create_app():
    app = Flask(__name__)
    CORS(app)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pingwatch.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    # 注册蓝图
    from .routes.service_routes import service_bp
    app.register_blueprint(service_bp, url_prefix='/api/services')

    # 启动定时检测器
    from .scheduler import start_scheduler
    start_scheduler(app)

    return app
