# Upload Checklist

Use this checklist before publishing this skill folder.

## Include

- `SKILL.md`
- `README.md`
- `0_intake_screen.md` through `4_auto_send.md`
- `gen_resume_zh.js`
- `send_163_mail.py`
- `auto_send_step4.py`
- `package.json` and `package-lock.json`
- `experience_library.md` placeholder template
- `application_log.md` empty ledger template
- `user_config.md` placeholder example
- `demo_content.json` with placeholders only
- `demo_preview.png` if it is already desensitized
- `assets/.gitkeep` or desensitized screenshots
- `简历模板/中文简历模板（上传版）.docx`
- `简历模板/英语简历模板（上传版）.docx`

## Exclude

- `简历模板/中文简历模板.docx`
- `简历模板/英文简历模板.docx`
- `node_modules/`
- `__pycache__/`
- Real `data/jobs/` outputs
- Real resumes, transcripts, certificates, screenshots, and application emails
- Real phone numbers, private emails, SMTP authorization codes, message IDs, or local absolute paths

## Final Search

Before upload, search the skill folder for real identifiers:

```bash
rg "手机号|授权码|SMTP Pass|个人邮箱域名|本机用户路径|真实姓名|message-id" "job-application"
```
