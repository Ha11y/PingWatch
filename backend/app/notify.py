# backend/notify.py
import smtplib
from email.mime.text import MIMEText
from email.header import Header
import time

# 告警冷却机制（防止短时间重复通知）
last_alert_time = {}

def should_alert(service_name, cooldown=300):
    """
    判断是否应该发送告警（默认冷却时间5分钟）
    """
    now = time.time()
    if service_name not in last_alert_time or (now - last_alert_time[service_name]) > cooldown:
        last_alert_time[service_name] = now
        return True
    return False


def send_email_alert(to_email, subject, body, smtp_server, smtp_port, username, password):
    """
    发送邮件告警
    """
    msg = MIMEText(body, 'plain', 'utf-8')
    msg['From'] = Header(username)
    msg['To'] = Header(to_email)
    msg['Subject'] = Header(subject)

    try:
        server = smtplib.SMTP_SSL(smtp_server, smtp_port)
        server.login(username, password)
        server.sendmail(username, [to_email], msg.as_string())
        server.quit()
        print(f"✅ 告警邮件已发送给 {to_email}")
    except Exception as e:
        print(f"❌ 邮件发送失败: {e}")
