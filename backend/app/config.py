# backend/config.py

# 邮件通知配置
MAIL = {
    "ENABLED": True,
    "SMTP_SERVER": "smtp.qq.com",  # 举例：QQ邮箱SMTP
    "SMTP_PORT": 465,
    "USERNAME": "491303100@qq.com",
    "PASSWORD": "poborcrfjrlsbhdb",  # 不是登录密码，而是“授权码”
    "TO_EMAIL": "notify_target@example.com"
}
