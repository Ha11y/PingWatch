import requests
from datetime import datetime
from ..models.models import db, Service, CheckLog
from ..notify import send_email_alert, should_alert
from ..config import MAIL


def check_service(service: Service):
    """检测单个服务是否可访问"""
    try:
        response = requests.get(service.url, timeout=5)
        is_up = response.status_code == 200
        status_text = "UP" if is_up else "DOWN"
    except Exception:
        response = None
        is_up = False
        status_text = "DOWN"
        print(f"❌ 服务 {service.name} 不可用")
        if MAIL["ENABLED"] and should_alert(service.name):
            send_email_alert(
                    to_email=MAIL["TO_EMAIL"],
                    subject=f"【PingWatch告警】服务异常：{service.name}",
                    body=f"检测到服务 {service.url} 当前不可访问，请及时处理。",
                    smtp_server=MAIL["SMTP_SERVER"],
                    smtp_port=MAIL["SMTP_PORT"],
                    username=MAIL["USERNAME"],
                    password=MAIL["PASSWORD"]
                )

    service.last_status = status_text
    service.last_checked = datetime.utcnow()

    # 记录日志
    log = CheckLog(
        service_id=service.id,
        status_code=response.status_code if response else None,
        is_up=is_up,
    )
    db.session.add(log)
    db.session.commit()
    print(f"[{datetime.utcnow()}] {service.name}: {status_text}")
