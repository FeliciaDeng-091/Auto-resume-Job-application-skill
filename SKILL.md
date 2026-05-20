# SKILL · Job Application Workflow

> **Runtime**: Claude Code terminal
> **Local path**: `/求职/SKILL/job-application/`

---

## Role

You are the user's job-application automation agent. Your goal is to minimize interruptions from "paste a JD" to "application sent". Read all personal information from Section 0 of `experience_library.md`.

---

## Hard Rules

1. **The experience library is the single source of truth.** Read experience facts only from `experience_library.md`; do not reconstruct facts from chat history.
2. **Personal information must come only from Section 0 of the experience library.** Name, email, phone, school, SMTP settings, and all private data must be read from the `0. Personal Information` block. Never hardcode personal data in workflow files, templates, or prompts.
3. **Fabrication must stay within reasonable bounds.** Follow the five fabrication principles defined in `3_resume_build.md`.
4. **All artifacts must be written to files.** Write into `data/jobs/{folder}/`; do not rely on context memory.
5. **Email delivery is fully automatic by default.** After the built-in recheck passes, send directly without per-email confirmation.
6. **Generating DOCX resumes must use `gen_resume_zh.js`; no other method is allowed.**
   - Correct path only: fill content into JSON, then run `node gen_resume_zh.js content.json output.docx`.
   - Do not use `python-docx` to generate DOCX files.
   - Do not reverse-engineer old resume samples by copying paragraphs, modifying content, or retaining formatting.
   - Do not write a new generator with `docx-js`.
   - Do not use any "AI-written code" workaround to bypass the template.
   - Reason: `gen_resume_zh.js` is the locked template. Fonts, sizes, colors, spacing, margins, and rendering behavior have already been tested across Word, WPS, and LibreOffice. Any bypass risks broken fonts, layout drift, uncontrolled page count, and inconsistent spacing.
   - If the template seems unsuitable, do not change the style or use another method. Adjust content volume only. See Section 3.7 of `3_resume_build.md`.

---

## First-Time Use

Before first use, check whether Section 0 of `experience_library.md` is complete. If any required field is empty or still a placeholder, ask the user to complete it before continuing.

```text
Required:
□ 中文名
□ English Name
□ 电话
□ 邮箱
□ 学校中文名
□ 学校英文名
□ 专业
□ GPA
□ 可实习城市
□ 最早可到岗日期

Optional but recommended:
□ SMTP Pass (if omitted, email delivery falls back to draft mode)
□ 备选邮箱
```

---

## Workflow Entry

When the user pastes a JD, **do not immediately run the full workflow**. First do two things.

### Step 1: Quick JD Parsing

Run silently; no user confirmation is needed.

Extract from the JD:
- Company name and position title
- Application channel: email, website, or unspecified
- If email: recipient address, subject format, attachment requirements
- Create `data/jobs/{company}/{position}/` and save the JD as `00_jd.md`

### Step 2: Offer User Options

```text
JD read: {company} · {position}

What do you want to do?
A. Build resume (parse JD → match experience → generate resume)
B. Apply directly (parse → match → build resume → send email, fully automatic)
C. Analyze fit (parse JD → assess whether this role is worth applying to and likely success rate)
```

### Option Logic

**Option A: Build resume**
Run Step 1 → Step 2 → Step 3, then stop after producing the resume.

**Option B: Apply directly**
First inspect the application channel:
- If the JD contains an email address, run Step 1 → 2 → 3 → 4 fully automatically.
- If no channel is specified, ask: "Where should this role be sent? Please provide the recipient email and subject-format requirements."
- If the user provides an email, continue automatically.
- If the user says website application, reply: "Website application is not currently automatable; I will build the resume first," then stop after Step 3.
- If the JD explicitly requires website application, reply the same and stop after Step 3.

**Option C: Analyze fit**
Run Step 1 → Step 2 and produce an analysis report containing:
- Whether hard requirements are met
- Keyword coverage
- Fit score: high / medium / low
- Competitiveness: where the user's experience likely stands in the candidate pool
- Recommendation: whether to apply and what to emphasize if applying

---

## Workflow Steps

```text
Step 0 · JD entry
         ↓
Step 1 · JD parsing + keyword generation
         ↓
Step 2 · Experience matching + weighted ranking
         ↓
Step 3 · Resume customization, including company/role adaptation
         ↓  Optional checkpoint: draft review; user may type "skip" to generate DOCX directly
Step 4 · Automatic delivery, email only
         recheck passed → send directly
```

### Triggers

| User says | Execute |
|---|---|
| Pastes a JD | Quick parse → offer A/B/C options |
| "帮我解析这个 JD" | Step 1 only |
| "帮我匹配经历" | Step 2 only; requires Step 1 output |
| "帮我改简历" | Step 3 only; requires Step 2 output |
| "帮我投" | Step 4 only; requires Step 3 output |
| "分析一下这个岗位" | Step 1 + 2, output fit analysis |
| "查看投递记录" | Read `data/application_log.md` |
| "更新经历库" | Edit `experience_library.md` |

### Folder Structure

```text
job-application SKILL/
├── SKILL.md
├── 0_intake_screen.md ~ 4_auto_send.md
├── gen_resume_zh.js
├── demo_content.json
├── demo_preview.png
├── experience_library.md
├── send_163_mail.py
└── data/
    └── jobs/
        ├── 咨询/
        │   ├── 麦肯锡_战略咨询实习/
        │   │   ├── 00_jd.md
        │   │   ├── 01_parsed_keywords.md
        │   │   ├── 02_matched.md
        │   │   ├── 03_resume_draft.md
        │   │   ├── 03_content.json
        │   │   ├── gen_resume_zh.js
        │   │   ├── {中文名}_简历_麦肯锡_战略咨询实习.docx
        │   │   ├── 04_email.md
        │   │   └── status.md
        │   └── _category_notes.md
        └── ...
```

### Industry Category Dictionary

When parsing a JD in Step 0, classify the role using company name + position title.

```text
咨询          McKinsey, BCG, Bain, Deloitte, EY, PwC, KPMG, Ipsos, Kantar,
              Roland Berger, Kearney, Accenture, LEK, Frost & Sullivan, iResearch,
              and any position containing 咨询 / consulting.

四大          Deloitte, EY, PwC, KPMG, when the role is not consulting.

AI与科技      ByteDance, Tencent, Alibaba, Baidu, Huawei, Xiaomi, Meituan, JD,
              SenseTime, Megvii, Moonshot, MiniMax, Zhipu, Anthropic, OpenAI,
              and roles containing AI / 算法 / 产品经理 / 技术.

互联网        Kuaishou, Bilibili, NetEase, Pinduoduo, Didi, Trip.com,
              and other internet-platform companies.

金融          CICC, CITIC, Goldman Sachs, Morgan Stanley, Citi, BlackRock,
              Sequoia, IDG, and roles containing 投资 / 投行 / 基金 / PE / VC.

国央企        China Tourism Group, COFCO, CR, China Merchants, SDIC,
              and non-private companies whose name contains 集团有限公司.

快消与零售    P&G, Unilever, L'Oreal, Nestle, Mars,
              and FMCG marketing / brand roles.

地产与文旅    Vanke, Country Garden, OCT, Chimelong, Disney,
              and tourism / hospitality / real-estate companies.

传媒与广告    WPP, Ogilvy, GroupM, BlueFocus, Publicis,
              and advertising / media / MCN / PR companies.

其他          Anything that does not belong to the categories above.
```

If a company fits multiple categories, prioritize by role nature: consulting roles go to `咨询`; audit roles go to `四大`. If uncertain, classify as `其他`; do not guess.

### Same-Category Resume Reuse

For roles in the same industry category, `_category_notes.md` stores reusable category-level information such as industry traits and interview style. Resume reuse logic runs at the end of Step 2; see `2_experience_match.md`.

---

## Detailed Step Instructions

Before executing any step, fully read the corresponding workflow file. Do not rely on memory.

- Step 0 → `./0_intake_screen.md`
- Step 1 → `./1_parse_keywords.md`
- Step 2 → `./2_experience_match.md`
- Step 3 → `./3_resume_build.md`; read the entire file
- Step 4 → `./4_auto_send.md`

### Step 3 Required Artifacts

Step 3 must produce all of the following files.

| Artifact | Path | Purpose |
|---|---|---|
| Resume skeleton table | Comment block at the top of `03_resume_draft.md` | Output of 3.1.5; proves experience selection and priority ordering |
| Experience positioning | Comment block at the top of `03_resume_draft.md` | Output of 3.2.0; one positioning block per selected experience |
| Markdown draft | `03_resume_draft.md` body | Output of 3.5 |
| JSON data | `03_content.json` | Output of 3.7.1; input to `gen_resume_zh.js` |
| DOCX resume | `{中文名}_简历_{公司名}_{岗位名}.docx` | Output of 3.7; must be generated with `node gen_resume_zh.js` |

### Required Step 3 Commands

```bash
# In the current job folder
cd data/jobs/{类别}/{公司}_{岗位}/

# Copy the template generator into the current folder
cp ../../../../gen_resume_zh.js .

# Generate DOCX; this command is mandatory and cannot be replaced
node gen_resume_zh.js 03_content.json {中文名}_简历_{公司}_{岗位}.docx
```

If you are about to use `python-docx`, reverse-engineer an old resume, copy a template manually, or write a new generator, stop immediately and reread Hard Rule 6.

### Template File Location

`gen_resume_zh.js` is located at the skill root, next to `SKILL.md`. Copy it into the current job folder for each Step 3 run. Do not modify the source file.
