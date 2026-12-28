"""通过 Gmail SMTP 发送简报邮件。"""
from __future__ import annotations

import logging
import os
import smtplib
from email.header import Header
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

log = logging.getLogger("brief")


def send_email(subject: str, html_body: str, text_body: str) -> bool:
    user = os.getenv("GMAIL_USER")
    password = (os.getenv("GMAIL_APP_PASSWORD") or "").replace(" ", "")
    if not user or not password:
        log.info("未配置 GMAIL_USER / GMAIL_APP_PASSWORD，跳过发邮件")
        return False
    to = [x.strip() for x in (os.getenv("MAIL_TO") or user).split(",") if x.strip()]

    msg = MIMEMultipart("alternative")
    msg["Subject"] = str(Header(subject, "utf-8"))
    msg["From"] = user
    msg["To"] = ", ".join(to)
    msg.attach(MIMEText(text_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    with smtplib.SMTP_SSL(os.getenv("SMTP_HOST", "smtp.gmail.com"), int(os.getenv("SMTP_PORT", "465")), timeout=60) as s:
        s.login(user, password)
        s.sendmail(user, to, msg.as_string())
    log.info("邮件已发送给 %s", ", ".join(to))
    return True
