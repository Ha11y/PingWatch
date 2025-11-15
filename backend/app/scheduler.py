from apscheduler.schedulers.background import BackgroundScheduler
from .models.models import db, Service
from .services.monitor import check_service

def start_scheduler(app):
    scheduler = BackgroundScheduler()

    @scheduler.scheduled_job('interval', minutes=1)
    def run_checks():
        with app.app_context():
            services = Service.query.all()
            for svc in services:
                check_service(svc)

    scheduler.start()
    print("✅ Scheduler started (runs every 1 minute)")
