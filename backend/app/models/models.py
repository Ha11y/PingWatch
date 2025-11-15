from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Service(db.Model):
    __tablename__ = 'services'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    url = db.Column(db.String(255), nullable=False)
    interval = db.Column(db.Integer, default=5)  # 分钟
    last_status = db.Column(db.String(20), default='Unknown')
    last_checked = db.Column(db.DateTime)

    def __repr__(self):
        return f"<Service {self.name}>"

class CheckLog(db.Model):
    __tablename__ = 'check_logs'
    id = db.Column(db.Integer, primary_key=True)
    service_id = db.Column(db.Integer, db.ForeignKey('services.id'))
    status_code = db.Column(db.Integer)
    is_up = db.Column(db.Boolean)
    checked_at = db.Column(db.DateTime, default=datetime.utcnow)
