"""通过 SMTP 发送简报邮件（默认 QQ 邮箱 smtp.qq.com:465）。"""
from __future__ import annotations

import logging
import os
import smtplib
from email.header import Header
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr

log = logging.getLogger("brief")

_DEFAULT_SMTP_HOSTS = {
    "qq.com": "smtp.qq.com",
    "foxmail.com": "smtp.qq.com",
    "163.com": "smtp.163.com",
    "126.com": "smtp.126.com",
    "gmail.com": "smtp.gmail.com",
}


def _normalize_addr(addr: str) -> str:
    addr = addr.strip()
    return f"{addr}@qq.com" if addr.isdigit() else addr


def _resolve_smtp_host(sender: str) -> str:
    explicit = os.getenv("SMTP_HOST", "").strip()
    if explicit:
        return explicit
    domain = sender.rsplit("@", 1)[-1].lower() if "@" in sender else ""
    return _DEFAULT_SMTP_HOSTS.get(domain, "smtp.qq.com")


def send_email(subject: str, html_body: str, text_body: str) -> bool:
    user = (os.getenv("QQ_EMAIL") or os.getenv("MAIL_USER") or os.getenv("GMAIL_USER") or "").strip()
    if user.isdigit():
        user = f"{user}@qq.com"
    password = (
        os.getenv("QQ_SMTP_PASSWORD")
        or os.getenv("MAIL_PASSWORD")
        or os.getenv("GMAIL_APP_PASSWORD")
        or ""
    ).replace(" ", "").strip()
    if not user or not password:
        log.info("未配置 QQ_EMAIL / QQ_SMTP_PASSWORD，跳过发邮件")
        return False
    to = [_normalize_addr(x) for x in (os.getenv("MAIL_TO") or user).split(",") if x.strip()]

    msg = MIMEMultipart("alternative")
    msg["Subject"] = str(Header(subject, "utf-8"))
    msg["From"] = formataddr((str(Header("每日简报", "utf-8")), user))
    msg["To"] = ", ".join(to)
    msg.attach(MIMEText(text_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    host = _resolve_smtp_host(user)
    port = int(os.getenv("SMTP_PORT", "465"))
    s = smtplib.SMTP_SSL(host, port, timeout=60)
    try:
        s.login(user, password)
        s.sendmail(user, to, msg.as_string())
    finally:
        try:
            s.quit()
        except Exception:
            # QQ 邮箱 SMTP 在 QUIT 阶段偶尔返回 (-1, b'\x00\x00\x00')，忽略即可
            pass
    log.info("邮件已发送给 %s（经由 %s:%d）", ", ".join(to), host, port)
    return True
