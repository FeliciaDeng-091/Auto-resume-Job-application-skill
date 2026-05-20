#!/usr/bin/env python3
"""Send email through 163 SMTP with attachment support.

Usage examples:
python send_163_mail.py --to hr@example.com --subject "Application" --body "Hello" --attachments "C:/path/resume.pdf"
python send_163_mail.py --to hr@example.com --subject "Application" --body-file "C:/path/body.txt" --dry-run
"""

from __future__ import annotations

import argparse
import re
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path
from typing import Dict, Iterable, List


EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def load_config(path: Path) -> Dict[str, str]:
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    config: Dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        config[key.strip()] = value.strip()
    return config


def validate_email(addr: str, field_name: str) -> None:
    if not EMAIL_RE.match(addr):
        raise ValueError(f"Invalid {field_name}: {addr}")


def validate_attachments(attachments: Iterable[Path]) -> List[Path]:
    valid: List[Path] = []
    for path in attachments:
        if not path.exists():
            raise FileNotFoundError(f"Attachment not found: {path}")
        if path.stat().st_size == 0:
            raise ValueError(f"Attachment is empty: {path}")
        valid.append(path)
    return valid


def build_message(
    sender: str,
    recipient: str,
    subject: str,
    body: str,
    attachments: Iterable[Path],
) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    if "?" in subject and any(ord(ch) > 127 for ch in body):
        raise ValueError("Subject contains '?'. Refusing to send because non-ASCII text may have been mojibaked.")
    msg["Subject"] = subject
    msg.set_content(body)

    for file_path in attachments:
        data = file_path.read_bytes()
        msg.add_attachment(
            data,
            maintype="application",
            subtype="octet-stream",
            filename=file_path.name,
        )

    return msg


def send_message(
    host: str,
    port: int,
    sender: str,
    password: str,
    message: EmailMessage,
    use_ssl: bool,
) -> None:
    if use_ssl:
        with smtplib.SMTP_SSL(host, port, context=ssl.create_default_context(), timeout=30) as server:
            server.login(sender, password)
            server.send_message(message)
    else:
        with smtplib.SMTP(host, port, timeout=30) as server:
            server.starttls()
            server.login(sender, password)
            server.send_message(message)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Send email through 163 SMTP")
    parser.add_argument("--config", default="user_config.md", help="Path to config markdown")
    parser.add_argument("--to", required=True, help="Recipient email")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--subject-file", help="Path to UTF-8 text file containing email subject")
    parser.add_argument("--body", help="Email body text")
    parser.add_argument("--body-file", help="Path to text file containing email body")
    parser.add_argument("--attachments", nargs="*", default=[], help="Attachment paths")
    parser.add_argument("--dry-run", action="store_true", help="Validate only, do not send")
    parser.add_argument(
        "--starttls",
        action="store_true",
        help="Use SMTP + STARTTLS (default is SMTP_SSL)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not args.body and not args.body_file:
        raise ValueError("You must provide --body or --body-file")

    config = load_config(Path(args.config))
    sender = config.get("smtp_user", "")
    password = config.get("smtp_pass", "")
    host = config.get("smtp_host", "smtp.163.com")
    port = int(config.get("smtp_port", "465"))

    if not sender or not password:
        raise ValueError("Missing smtp_user or smtp_pass in config")

    validate_email(sender, "sender email")
    validate_email(args.to, "recipient email")

    body = args.body
    if args.body_file:
        body = Path(args.body_file).read_text(encoding="utf-8")
    assert body is not None

    attachment_paths = validate_attachments(Path(p) for p in args.attachments)
    subject = args.subject
    if args.subject_file:
        subject = Path(args.subject_file).read_text(encoding="utf-8-sig").strip()

    message = build_message(sender, args.to, subject, body, attachment_paths)

    if args.dry_run:
        print("[DRY RUN] Validation passed. Email not sent.")
        print(f"From: {sender}")
        print(f"To: {args.to}")
        print(f"Subject: {subject}")
        print(f"Attachments: {[p.name for p in attachment_paths]}")
        return

    send_message(
        host=host,
        port=port,
        sender=sender,
        password=password,
        message=message,
        use_ssl=not args.starttls,
    )
    print("Email sent successfully.")


if __name__ == "__main__":
    main()
