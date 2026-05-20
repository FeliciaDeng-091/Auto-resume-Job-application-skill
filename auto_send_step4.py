#!/usr/bin/env python3
"""Step 4 automation for job-application workflow.

Reads job folder artifacts and sends email via 163 SMTP.
"""

from __future__ import annotations

import argparse
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional

from send_163_mail import (
    build_message,
    load_config,
    send_message,
    validate_attachments,
    validate_email,
)


def parse_key_value_line(line: str) -> Optional[tuple[str, str]]:
    text = line.strip().lstrip("- ").strip()
    if "：" in text:
        key, value = text.split("：", 1)
        return key.strip(), value.strip()
    if ":" in text:
        key, value = text.split(":", 1)
        return key.strip(), value.strip()
    return None


def parse_parsed_keywords(path: Path) -> Dict[str, str]:
    content = path.read_text(encoding="utf-8")
    data: Dict[str, str] = {}

    company_match = re.search(r"\*\*(?:公司|Company)\*\*[:：]\s*(.+)", content, re.IGNORECASE)
    position_match = re.search(r"\*\*(?:岗位|Position)\*\*[:：]\s*(.+)", content, re.IGNORECASE)
    if company_match:
        data["company"] = company_match.group(1).strip()
    if position_match:
        data["position"] = position_match.group(1).strip()

    lines = content.splitlines()
    in_channel_section = False
    for raw in lines:
        line = raw.strip()
        if line.startswith("### 投递渠道") or line.lower().startswith("### application channel"):
            in_channel_section = True
            continue
        if in_channel_section and line.startswith("### "):
            break
        if in_channel_section and line.startswith("-"):
            parsed = parse_key_value_line(line)
            if parsed:
                key, value = parsed
                data[key] = value

    aliases = {
        "Method": "方式",
        "Email": "邮箱",
        "Subject format": "标题格式",
        "Attachment requirements": "附件要求",
        "Deadline": "截止日期",
        "Website link": "官网链接",
    }
    for english_key, chinese_key in aliases.items():
        if english_key in data and chinese_key not in data:
            data[chinese_key] = data[english_key]

    return data


def pick_resume(job_dir: Path, attachment_rule: str) -> Path:
    candidates = [
        job_dir / "03_resume_zh.docx",
        job_dir / "03_resume_en.docx",
        job_dir / "03_resume.docx",
        job_dir / "03_resume_zh.pdf",
        job_dir / "03_resume_en.pdf",
        job_dir / "03_resume.pdf",
    ]
    existing = [p for p in candidates if p.exists() and p.stat().st_size > 0]
    if not existing:
        raise FileNotFoundError("No resume file found in job folder")

    wants_pdf = "pdf" in attachment_rule.lower()
    if wants_pdf:
        for p in existing:
            if p.suffix.lower() == ".pdf":
                return p
        raise ValueError("JD asks for PDF, but no PDF resume found in job folder")

    return existing[0]


def build_default_subject(position: str, config: Dict[str, str]) -> str:
    name = config.get("chinese_name", "{中文名}")
    school = config.get("school_zh", "{学校中文名}")
    return f"{position}实习申请 - {name} - {school}"


def build_default_body(position: str, config: Dict[str, str]) -> str:
    name = config.get("chinese_name", "{中文名}")
    school = config.get("school_zh", "{学校中文名}")
    major = config.get("major_zh", "{专业中文名}")
    graduation_year = config.get("graduation_year", "{毕业年份}")
    phone = config.get("phone", "{手机号}")
    email = config.get("email", config.get("smtp_user", "{邮箱}"))
    return (
        f"您好，\n\n"
        f"我是{school}{major}专业{graduation_year}届学生{name}，现申请贵司{position}实习岗位。\n"
        "简历已随邮件附上，期待有机会进一步交流。\n\n"
        f"{name}\n"
        f"{phone}\n"
        f"{email}\n"
    )


def has_duplicate(log_text: str, company: str, position: str) -> bool:
    company_hit = f'company: "{company}"' in log_text
    position_hit = f'position: "{position}"' in log_text
    return company_hit and position_hit


def append_application_log(
    log_path: Path,
    company: str,
    position: str,
    channel: str,
    status: str,
    resume_path: Path,
    folder: Path,
    deadline: str,
) -> None:
    today = datetime.now().strftime("%Y-%m-%d")
    entry = (
        "\n---\n"
        f'company: "{company}"\n'
        f'position: "{position}"\n'
        f"date: {today}\n"
        f'channel: "{channel}"\n'
        f'status: "{status}"\n'
        f'resume_version: "{resume_path}"\n'
        f'folder: "{folder}"\n'
        f'deadline: "{deadline}"\n'
        'follow_up: ""\n'
        'notes: ""\n'
        "---\n"
    )
    with log_path.open("a", encoding="utf-8") as f:
        f.write(entry)


def write_status(job_dir: Path, company: str, position: str, channel: str, status: str) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    text = (
        "---\n"
        f'company: "{company}"\n'
        f'position: "{position}"\n'
        f'date: "{datetime.now().strftime("%Y-%m-%d")}"\n'
        f'channel: "{channel}"\n'
        f'status: "{status}"\n'
        f'updated_at: "{now}"\n'
        "---\n"
    )
    (job_dir / "status.md").write_text(text, encoding="utf-8")


def write_email_record(
    job_dir: Path,
    to_addr: str,
    subject: str,
    attachment: Path,
    send_method: str,
    status: str,
) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    text = (
        "## Email Send Record\n\n"
        f"- Sent at: {now}\n"
        f"- Recipient: {to_addr}\n"
        f"- Subject: {subject}\n"
        f"- Attachment: {attachment.name}\n"
        f"- Sending method: {send_method}\n"
        f"- Status: {status}\n"
    )
    (job_dir / "04_email.md").write_text(text, encoding="utf-8")


def parse_email_draft(path: Path) -> tuple[Optional[str], Optional[str]]:
    if not path.exists():
        return None, None
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    subject: Optional[str] = None
    for raw in lines:
        parsed = parse_key_value_line(raw)
        if parsed and parsed[0] in {"邮件标题", "Subject"}:
            subject = parsed[1]
            break

    body: Optional[str] = None
    for index, line in enumerate(lines):
        if line.strip() in {"## 正文", "## Body"}:
            body = "\n".join(lines[index + 1 :]).strip()
            break
    return subject, body


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Automate Step 4 email sending")
    parser.add_argument("--job-dir", required=True, help="Job folder path")
    parser.add_argument("--config", default="user_config.md", help="SMTP config markdown")
    parser.add_argument("--log-file", default="application_log.md", help="Application log file")
    parser.add_argument("--force", action="store_true", help="Ignore duplicate guard")
    parser.add_argument("--dry-run", action="store_true", help="Validate and write records only")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    job_dir = Path(args.job_dir)
    parsed_path = job_dir / "01_parsed_keywords.md"
    if not parsed_path.exists():
        raise FileNotFoundError(f"Missing file: {parsed_path}")

    parsed = parse_parsed_keywords(parsed_path)
    company = parsed.get("company", job_dir.parent.name)
    position = parsed.get("position", job_dir.name)
    channel = parsed.get("方式", "邮箱")
    to_addr = parsed.get("邮箱", "")
    title_rule = parsed.get("标题格式", "")
    attachment_rule = parsed.get("附件要求", "")
    deadline = parsed.get("截止日期", "")

    if "官网" in channel and "邮箱" not in channel and "两者" not in channel:
        write_status(job_dir, company, position, "官网", "待官网投递")
        print("Channel is website only. Marked as 待官网投递.")
        return

    if not to_addr:
        raise ValueError("No recipient email found in 01_parsed_keywords.md")
    validate_email(to_addr, "recipient email")

    resume_path = pick_resume(job_dir, attachment_rule)
    validate_attachments([resume_path])

    config = load_config(Path(args.config))
    sender = config.get("smtp_user", "")
    password = config.get("smtp_pass", "")
    host = config.get("smtp_host", "smtp.163.com")
    port = int(config.get("smtp_port", "465"))

    draft_subject, draft_body = parse_email_draft(job_dir / "04_email.md")
    subject = draft_subject or (title_rule if title_rule and title_rule not in {"无", "未规定", "-"} else build_default_subject(position, config))
    body = draft_body or build_default_body(position, config)
    if "?" in subject and any(ord(ch) > 127 for ch in body + company + position):
        raise ValueError("Subject contains '?'. Refusing to send because non-ASCII text may have been mojibaked.")
    if not sender or not password:
        raise ValueError("Missing smtp_user or smtp_pass in config")
    validate_email(sender, "sender email")

    log_path = Path(args.log_file)
    if log_path.exists() and not args.force:
        log_text = log_path.read_text(encoding="utf-8")
        if has_duplicate(log_text, company, position):
            raise ValueError("Duplicate application detected, use --force to continue")

    message = build_message(sender, to_addr, subject, body, [resume_path])

    send_method = "163 SMTP"
    result_status = "草稿待发" if args.dry_run else "已发送"
    if not args.dry_run:
        send_message(
            host=host,
            port=port,
            sender=sender,
            password=password,
            message=message,
            use_ssl=(port == 465),
        )

    write_email_record(job_dir, to_addr, subject, resume_path, send_method, result_status)
    write_status(job_dir, company, position, "邮箱", result_status)
    append_application_log(
        log_path=log_path,
        company=company,
        position=position,
        channel="邮箱",
        status=result_status,
        resume_path=resume_path,
        folder=job_dir,
        deadline=deadline,
    )

    print(f"Step 4 completed: {result_status}")
    print(f"Email record: {job_dir / '04_email.md'}")


if __name__ == "__main__":
    main()
