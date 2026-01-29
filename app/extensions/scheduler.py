from apscheduler.schedulers.background import BackgroundScheduler
from app.utils.cleanup import cleanup_old_files
import atexit

def init_scheduler(app):
    scheduler = BackgroundScheduler()
    
    # Schedule cleanup every hour
    scheduler.add_job(
        func=lambda: cleanup_job(app), 
        trigger="interval", 
        seconds=3600
    )
    
    scheduler.start()
    atexit.register(lambda: scheduler.shutdown())

def cleanup_job(app):
    with app.app_context():
        cleanup_old_files()
