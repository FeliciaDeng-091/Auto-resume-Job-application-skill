# Workflow 4 · Automatic Application Delivery

> **Input**: `01_parsed_keywords.md`, application-channel information, and `03_resume_*.docx`, resume generated according to language rules
> **Output**: `04_email.md`, updated `status.md`, and appended `application_log.md`
> **Tool dependency**: SMTP script or draft fallback

---

## Execution Flow

```text
4.1 Read application-channel information
4.2 Decide delivery method
4.3 Email application → recheck → automatic send
    Website application → output form-filling guide
4.4 Record in application ledger
```

---

## 4.1 Read Application-Channel Information

Read the "Application Channel" section of `01_parsed_keywords.md`:

- Application method: email / website / both
- Email address
- Email subject format
- Attachment requirements, including format and naming
- Deadline
- Website link

---

## 4.2 Decide Delivery Method

### A. Email Application

Continue to 4.3.

### B. Website Application

Output a form-filling guide:

```markdown
## Website Application Guide

Application link: {URL}

Fields to fill, read from Section 0 of experience_library.md:
1. Personal information: {中文名} / {邮箱} / {电话}
2. Education: {学校中文名} / {专业中文} / {时间} / GPA {GPA}
3. Resume upload: use 03_resume_zh.docx
4. Others: {special JD requirements}

Manual action required. Resume file path: {path}
```

Record it in the ledger with status `待官网投递`.

### C. Both Email And Website Are Accepted

Prefer email because it is automatable. Also output the website guide as backup.

---

## 4.3 Email Application

### 4.3.1 Draft Email

**Subject**:
- If the JD specifies a format, follow it exactly.
- If not, use `{岗位名称}实习申请 - {中文名} - {学校中文名}`.
- Read all fields from Section 0 of `experience_library.md`.

**Chinese body template**:

```text
{称呼}：

您好，我是{学校中文名}{专业中文}专业{届别}学生{中文名}，现申请贵司{岗位名称}实习岗位。

{1-2 句核心匹配点，从 02_matched.md 的排名第一经历中提取。}

简历已随附件发送，期待有机会进一步交流。

{中文名}
{电话}
{邮箱}
```

**English body template, if needed**:

```text
Dear Hiring Manager,

I am writing to apply for the {Position} internship at {Company}. I am a student at {学校英文名}, majoring in {专业英文}, with a GPA of {GPA}.

{1-2 sentences on key qualification match.}

Please find my resume attached. I look forward to the opportunity to discuss how my background aligns with your team's needs.

Best regards,
{English Name}
+86 {电话}
{邮箱}
```

**Attachments**:
- Resume file: name it according to the naming template in Section 0.5 of `experience_library.md`.
- Convert to PDF if the JD requires PDF.
- If the JD requires additional files such as transcript or certificates, ask the user to provide them.

### 4.3.2 Recheck

Run this automatically without user confirmation. Send only if all blocking checks pass.

| Check | Content | If failed |
|---|---|---|
| Recipient email format | Whether the address is a valid email | Stop and ask user to confirm email |
| Subject | Whether it follows the JD format if specified | Auto-correct |
| Attachment exists | Resume file exists and is non-empty | Stop and notify user |
| Attachment format | Matches JD requirement, such as DOCX or PDF | Auto-convert if possible |
| Attachment naming | Matches JD naming requirement | Auto-rename |
| Deadline | Whether before deadline | Warn but still send |
| Email body | Correct company and position filled in | Auto-correct |
| Duplicate application | `application_log.md` already has same company + position | Stop and say it has already been applied |

**Recheck result**:

```text
✅ All passed → send directly
⚠️ Warnings only, such as near deadline → send and record warning
❌ Blocking issue → stop and tell user the specific issue
```

### 4.3.3 Send

Use `auto_send_step4.py` with the SMTP configuration in `experience_library.md`, or generate a draft if SMTP is unavailable.

**Sending account selection**:
- Default to the configured SMTP account. If the environment has SMTP configured, use it.
- If no sending tool is available, fall back to **draft mode**: generate the full email text and attachment path, then tell the user to send manually.

**Post-send record**:

```markdown
## Email Send Record

- Sent at: {YYYY-MM-DD HH:MM}
- Recipient: {address}
- Subject: {subject}
- Attachment: {file name}
- Sending method: {SMTP / manual}
- Status: {sent / draft pending}
```

Save this to `04_email.md`.

---

## 4.4 Update Application Ledger

After each application attempt, append one record to `data/application_log.md`:

```markdown
---
company: "{公司名}"
position: "{岗位名}"
date: {YYYY-MM-DD}
channel: "{邮箱/官网}"
status: "{已发送/待官网投递/草稿待发}"
resume_version: "{file path}"
folder: "{job folder path}"
deadline: "{deadline, if any}"
follow_up: ""
notes: ""
---
```

This is Obsidian Dataview-compatible YAML frontmatter. Append one section per application, separated by `---`. Dataview query examples are in `README.md`.

---

## Sending Tool Configuration

### Option 1: SMTP

Read SMTP configuration from Section 0.2 of `experience_library.md`:

```python
# Read these fields from Section 0.2 of the experience library:
# SMTP Host
# SMTP Port
# SMTP User
# SMTP Pass
```

If `SMTP Pass` is empty or still a placeholder, fall back to draft mode.

### Option 2: Draft Mode Fallback

If SMTP is not available:
- Generate the complete email text and attachment path.
- Output manual-send instructions.
- Still record the entry in the ledger with status `草稿待发`.

---

## Batch Applications

If Step 0 used batch import and multiple roles are selected, loop through Steps 1-4 for each role.

```text
for role in selected_roles:
    Step 1 → Step 2 → Step 3 → Step 4

After completion, output a summary:
- Total processed: {N}
- Sent: {N}
- Pending website application: {N}
- Failed / blocked: {N}, with reasons
```
