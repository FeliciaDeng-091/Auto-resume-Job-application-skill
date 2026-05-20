# Workflow 3 · Resume Customization

> **Input**: `experience_library.md` + `02_matched.md` + `01_parsed_keywords.md`
> **Output**: `03_resume_draft.md` → `03_content.json` → `03_resume.docx`
> **Next step**: `4_auto_send.md`

---

## Required Reading

All examples in this workflow use placeholders. Replace fields inside `{braces}` with real values read only from `experience_library.md`.

| Placeholder | Replace with |
|---|---|
| `{中文名}` | user's Chinese name |
| `{English name}` | user's English name |
| `{手机号}` | real phone number |
| `{email}` | real email |
| `{school}` | real school name |
| `{AI 创业公司}` / `{独立商业项目代号}` | real project or company name from the library |

These real values must exist only in `experience_library.md`. Claude Code reads them during execution and writes the real values into the generated Markdown draft, JSON, and DOCX. The workflow document itself keeps placeholders to avoid leaking private data.

Before first use, complete the top of `experience_library.md`:

```text
中文名:
English name:
email:
email_smtp:
school:
```

---

## Resume Language Rules

Decide the output language from the original JD and application requirements in `01_parsed_keywords.md`.

| JD / application requirement | Resume output |
|---|---|
| Explicitly requires "中英文简历", "双语简历", or bilingual resume | Output both `03_resume_zh.docx` and `03_resume_en.docx` |
| JD is Chinese and does not mention English resume | Output only `03_resume_zh.docx` |
| JD is English and does not mention Chinese resume | Output only `03_resume_en.docx` |
| JD mixes Chinese and English without explicit requirement | Output both by default |

For Chinese resumes, keep section titles, bullet labels, and Chinese placeholders in Chinese. Do not translate the final Chinese resume into English unless an English version is required.

---

## Overall Flow

```text
3.1 Background adaptation
3.1.5 Experience selection and resume skeleton arrangement, mandatory
3.2 Write bullet points
  ├─ 3.2.0 Experience positioning, mandatory before writing bullets
  ├─ 3.2.1 Write bullets using STAR and leverage-output logic
  └─ 3.2.2 Write skills section
3.3 Insert keywords
3.4 Mandatory quality self-check
3.5 Assemble Markdown draft
3.6 Optional checkpoint: user review, skippable
3.7 Generate DOCX
```

---

## 3.1 Background Adaptation

Before writing bullets, use web search to understand two things with 1-2 searches each.

**A. Role traits**: what does the business line do and who are the core customers?

```text
Search: "{company}" "{department/business line}" business introduction
```

**B. Company traits**: what are the cultural keywords and talent expectations?

```text
Search: "{company}" culture values talent requirements
```

Save the result to `data/jobs/{公司名}/company_notes.md`. Reuse the file for the same company; do not repeat searches.

---

## 3.1.5 Experience Selection And Skeleton Arrangement

This step is mandatory. Before writing any bullet, decide the resume skeleton: which experiences are included, how they are ranked, and which section order to use. The strongest content must not be buried in a low-priority section.

### Non-Negotiable Output Contract

This section must produce a complete **resume skeleton** comment block at the top of `03_resume_draft.md`.

The block must include:
- An experience scoring table with A/B/C dimensions marked as ✅ / ⚠️ / ❌
- Section-order reasoning
- Order of experiences inside each section
- Reasons for the decisions

If this section is skipped and bullets are written directly, the draft is invalid and must be rebuilt from this step. Do not keep this reasoning only in hidden thoughts; it must be written into the Markdown comment so the user and later steps can inspect it.

### Inputs

- `experience_library.md`, full text
- `data/jobs/{公司名}/company_notes.md`
- `data/jobs/{公司名}/01_parsed_keywords.md`
- `data/jobs/{公司名}/02_matched.md`, if available

### Step 1: List All Candidate Experiences

Create a flat list. Do not categorize yet.

```text
- 中国旅游集团研究院实习
- 点维文化财务实习
- {AI 工具项目代号} 项目
- {创业项目代号} 项目
- {独立商业项目代号}
- {AI 创业公司} 运营实习
- 论文（学术）
- {school} 辩论队
- ...
```

### Step 2: Score Each Experience On Three Dimensions

Use three levels, ✅ / ⚠️ / ❌.

```text
A. Business relevance
   ✅ High = directly fits target role, such as an AI product project for an AI product role
   ⚠️ Medium = partially transferable skills or methods
   ❌ Low = unrelated, such as finance voucher work for a consulting role

B. Leverage output
   ✅ Strong = produced a concrete method, template, workflow, reusable chain, or adopted judgement
   ⚠️ Weak = some output exists but leverage is weak or unclear
   ❌ None = pure execution with no high-value artifact

C. Company / project title strength
   ✅ Strong = title itself carries credibility
   ⚠️ Medium = formal but not especially recognized
   ❌ Weak = small company or no clear credibility signal
```

### Step 3: Decide The Fate Of Each Experience

| ABC combination | Handling |
|---|---|
| A✅ or B✅ | Main push, 4-5 bullets |
| A⚠️ and B⚠️ with C✅ | Secondary, 2-3 bullets, supported by title |
| A⚠️ or B⚠️ with ordinary C | Secondary 2-3 bullets or concise 1-2 bullets |
| A❌ and B❌ with C✅ | Stub, one header line only, used to avoid a timeline gap |
| A❌ and B❌ with C ordinary | Cut, not selected |

Title strength standard:

```text
Can stand on title alone, C✅:
- National SOE or central SOE, such as China Tourism Group, Minmetals, Sinopec
- Top internet companies, such as ByteDance, Tencent, Alibaba, Meituan
- Top consulting firms, such as MBB, Bain, Roland Berger, Oliver Wyman
- Big Four accounting firms
- International FMCG leaders, such as P&G, Unilever, L'Oreal
- Recognized academic conferences / journals, such as A-level conferences, SSCI / SCI journals

Cannot stand on title alone, C⚠️ or C❌:
- Obscure small companies, even if the name contains words like communication, technology, consulting
- Regional competition awards
- Campus activities unless at president-level or equivalent
```

### Step 4: Decide Section Order

Education is **always first**.

For the remaining sections, compare the overall strength of internships vs projects and place the stronger section earlier.

```text
Internship strength = sum of A + B + C scores for internship experiences
Project strength = sum of A + B + C scores for project experiences

If project experience is clearly stronger → put projects before internships.
If internship experience is clearly stronger → put internships before projects.
If they are close → put the section with stronger leverage-output bullets first.
```

Do not blindly use `教育 → 实习 → 项目`. Section order is a strong priority signal.

### Step 5: Order Experiences Inside Each Section

```text
Within each section: main push → secondary → concise → stub

If multiple experiences are main-push:
  Rank by leverage-output strength first.
  If still tied, rank by business relevance to the target role.
```

### Skeleton Output Template

Write this block at the top of `03_resume_draft.md`, before all experience-positioning comments.

```markdown
<!--
【简历骨架 · 目标岗位：{公司名} {岗位名}】

经历评分表：

| 经历 | A 业务关联 | B 杠杆产出 | C title | 处理 |
|---|---|---|---|---|
| 中国旅游集团研究院 | ⚠️ | ✅ | ✅ | 主推 |
| {AI 工具项目代号} | ✅ | ✅ | ⚠️ | 主推 |
| ICOHT 论文 | ✅ | ⚠️ | ✅ | 主推 |
| {创业项目代号} | ⚠️ | ⚠️ | ⚠️ | 次推 |
| {独立商业项目代号} | ⚠️ | ✅ | ❌ | 次推 |
| {AI 创业公司}实习 | ✅ | ❌ | ❌ | 精简 |
| {无关公司}财务实习 | ❌ | ❌ | ⚠️ | stub 占位 |
| {school}辩论队 | ❌ | ❌ | ❌ | 砍掉，进教育栏成就 |

Section 顺序决策：
  实习强度 = ...
  项目强度 = ...
  → 项目强度更高 + 项目里有强杠杆 → 项目经历整体前置

最终 section 顺序：
  教育经历 → 项目经历 → 实习经历 → 技能

每个 section 内部经历顺序：
  项目经历：{AI 工具}（主推）→ ICOHT 论文（主推）→ {创业}（次推）
  实习经历：中国旅游集团研究院（主推）→ {AI 创业}（精简）→ {无关}财务（stub）

理由：
  - {AI 工具}项目排第一是因为它 A✅ B✅ 都有
  - ICOHT 排第二是因为它有学术 title 加分（C✅）
  - stub 只保留 header，避免暑期 gap
-->
```

### Stub Experiences

If an experience is marked as stub, write only one header line and no bullets.

```markdown
**{公司全称}** | {部门} 实习 | {时间}
```

### Cut Experiences

If A and B are both ❌ and title is not strong, exclude the experience. Do not add irrelevant bullets just to make the resume look fuller.

---

## 3.2 Write Bullet Points

This section has three ordered substeps. Do not skip 3.2.0.

### 3.2.0 Experience Positioning

Only do this for experiences selected into the skeleton. Do not write positioning blocks for cut experiences or stub experiences.

### Output Contract

Every selected experience must have an **experience positioning** comment block at the top of `03_resume_draft.md`.

Each block must include:
- Theme sentence
- Leverage output, or `暂无`
- Role fit point

If bullets are written without these positioning blocks, the draft is invalid. Do not keep this information only in hidden reasoning.

```markdown
<!--
【经历定位 · {经历名}】

主题句（必填，1 句话）：
> What should HR remember about this experience?

杠杆产出（选填，没有就写"暂无"）：
> Did this experience produce a reusable method, template, SOP, prompt chain, judgement, or artifact?
> If not concrete, write 「暂无」. Do not fabricate.

岗位匹配点（必填，1-2 句话）：
> Which part of this experience best fits the target role?
-->
```

Leverage-output standard:

```text
□ Did I build something, such as a template, SOP, framework, or workflow?
□ Was it used after I created it, reused by others, or adopted in a decision?
□ Can I explain in one sentence what it is and what problem it solved?

All three yes → leverage output exists.
Any uncertainty → write 暂无 and do not force a highlight bullet.
```

The whole resume must contain at least one leverage-output bullet. If every selected experience is `暂无`, the experience library needs to be enriched before continuing.

### 3.2.1 Write Bullets

Every bullet must answer at least one, ideally all, of these questions:

```text
1. What business or industry knowledge did this experience give the user?
2. What transferable capability did the user practice or demonstrate?
3. What concrete output, result, or quantified contribution did the user produce?
```

If a bullet answers none of them, delete and rewrite it.

Formats:
- Chinese: `{动词}{做了什么}，{通过什么方式/工具}，{产出什么成果/数据}`
- English: `{Past tense verb} {what}, using/leveraging {method/tool}, resulting in {outcome}`

### Leverage-Output Bullet Logic

If the 3.2.0 positioning block contains a concrete leverage output, that experience should normally have four bullets:
- First three: regular STAR bullets
- Fourth: highlight bullet focused on the leverage output

The highlight bullet must grow naturally from actions and evidence. Do not write unsupported abstract insight.

Bad:

```text
行业洞察：在文旅消费降级背景下，下沉市场+本地生活将驱动下半年增量
```

Better:

```text
行业研判：追踪新华社、东方财富等 5+ 主流媒体的宏观政策与文旅产业动态，对标 3 家头部 OTA 季度财报，整合多维度数据形成行业研判简报；其中关于「下沉市场 + 本地生活将驱动下半年增量」的判断被采纳进研究院当月行业研判报告
```

Recognized leverage outputs include:
- Method or template
- Prompt chain or automation workflow
- Adopted judgement
- Reusable cross-project framework
- Business insight converted into a decision

Two required elements: the user created something beyond execution, and the thing was used, reused, or adopted.

### Content Density Rules

```text
Hard rule: the resume must fill one A4 page, leaving at most 2-3 blank lines at the bottom.

If bottom whitespace exceeds 3 lines:
  1. Add one bullet to a main-push experience.
  2. Add one bullet to a secondary experience.
  3. Add another experience.
  4. Expand skills to at most 4 bullets.

Do not enlarge fonts, line spacing, margins, or section spacing to fill the page.
```

Dynamic allocation:

```text
Main-push experiences:
  - Baseline 4 bullets
  - If leverage output exists, use the 4th as the highlight bullet
  - If highly relevant and material-rich, can use 5 bullets
  - Each Chinese bullet at least 50 characters; English at least 25 words

Secondary experiences:
  - 2-3 bullets
  - Each Chinese bullet at least 40 characters

Concise experiences:
  - 1-2 bullets
  - Each Chinese bullet at least 35 characters
  - Usually no leverage-output bullet due to space

Skills section:
  - 3-4 bullets
  - Used as a page-fill regulator
```

Global rules:

```text
□ At least one experience must have a leverage-output bullet.
□ Total resume bullets should usually be 15-18 including education and skills.
□ Do not give every experience exactly 3 bullets; that creates a flat, low-priority resume.
```

### STAR Fabrication Principles

1. Stay within intern scope. Use "assisted", "supported", "owned module X", or "independently completed X" only when true. Do not claim to lead company strategy or manage large teams.
2. Add plausible context as Markdown comments for interview preparation, such as `<!-- 前因：leader asked someone to track competitor updates -->`.
3. Break down process: information source → tool → recording method → delivery owner → output frequency.
4. Resume imperfection does not mean writing failures. Do not put setbacks or failures in resume bullets. If useful, keep interview-prep setbacks only in comments.
5. Follow data. Every action should have a number where possible, and the number must be self-consistent.

### 3.2.2 Write Skills Section

The skills section is the page-fill regulator. Write it after all experience bullets are done.

Rules:
- At least one bullet must emphasize deep AI usage, such as Claude Code terminal workflows, custom Skills / Agents, prompt engineering, or reusable AI chains.
- Do not repeat tools already mentioned in bullets, except core AI tools or hard JD keywords.
- Do not fabricate strong hard skills such as SQL, Python, Tableau, Power BI, R, Stata, SAS, ARGUS, REVIT, databases, or programming languages. If the user only knows basics, write `具备基础` or `AI 辅助使用`.
- Use 3-4 bullets total. Do not exceed 4.

Examples for Chinese resumes:

```markdown
- **AI 开发**：熟练在终端使用 Claude Code，已搭建多个自有工作流 Skill（小红书 AI 内容生产链路、简历投递自动化等）；具备 Prompt 工程经验，能将复杂业务流程拆解为可复用的 AI 链路
- **生成式 AI 工具熟练度**：熟练运用 ChatGPT、Claude、Gemini、DeepSeek 进行文案优化与数据分析；使用 NanoBanana、Midjourney、Lovart 生成营销素材与商业模型图，整体内容设计效率提升约 60%
- **数据与办公**：精通 PowerPoint、Canva；熟练使用 Excel（VLOOKUP、数据透视表）、SPSS、PLS-SEM 结构方程建模、Wind 数据库终端数据采集；具备 Python 数据清洗与可视化能力
- **语言**：普通话（母语）、英语（{TOEFL/IELTS/其他成绩}）、粤语（{水平}）
```

Chinese label rule: all bold labels in Chinese resumes must be natural Chinese. Avoid awkward direct translations like `AI 开发者级使用`, `用户中心设计师`, `数据驱动决策者`, or `全栈式分析`. Prefer `AI 开发`, `AI 工作流搭建`, `用户洞察`, `数据分析`, `全流程分析`.

---

## 3.3 Insert Keywords

After writing bullets, scan the resume against the keyword list from `01_parsed_keywords.md`.

| Priority | Coverage target |
|---|---|
| Priority 1 | Must be 100% present |
| Priority 2 | Aim for 80%+ |
| Priority 3 | 50%+ depending on space |
| Priority 4-5 | Add when space allows |

Insertion methods:
- Replace synonyms with original keywords, such as `竞争格局分析` → `竞品分析`.
- Put keywords in the skills section, such as `SPSS, PLS-SEM` rather than vague `数据分析`.
- Add relevant courses to education where truthful.

Do not keyword-stuff. A sentence containing five keywords is usually bad. Every keyword must make sense in context.

Red lines:
- If the JD requires a hard technical skill the user does not know, do not write it, even if keyword coverage drops.
- Hard skills can be tested in interviews or written tests. A false claim is worse than missing one keyword.
- Soft keywords such as `用户洞察`, `商业敏感度`, and `结构化思维` can be packaged moderately.

---

## 3.4 Mandatory Quality Self-Check

After writing bullets and inserting keywords, run all five rounds below. If any round fails, return to 3.2 and revise. This step is mandatory.

### Round 1: Proper Nouns And Library Fidelity

Compare against `experience_library.md` character by character for:
- Company and school full names
- Project names, including capitalization and spacing
- Academic names, conferences, journals, and competitions
- Tool names: `DeepSeek`, `PLS-SEM`, `Claude Code`, `ChatGPT`, `Midjourney`, `NanoBanana`, etc.
- All data: GPA, TOEFL / IELTS, followers, likes, conversion numbers, efficiency gains, approval rates

Bold bullet labels must be faithful to the experience library. Do not "improve" terms into different words. For example, if the library says `英语辩论`, do not change the label to `英语论证` just because it sounds more consulting-like.

Every capability claim must have a basis in the library. If the library only says `{English test score}`, do not invent `full English research delivery capability`.

Ask: can every noun, capability, and number in this bullet be pointed to in the experience library? If not, revise or delete it.

### Round 2: Content Depth

For every bullet, answer:
- What business or industry knowledge does this show?
- What transferable capability does this show?
- What concrete output / result / data does this show?

If none can be answered, delete and rewrite. If only one can be answered, enrich the bullet.

Do not force JD-industry keywords into bullets without experience-library basis. If the JD is healthcare but the user never worked in healthcare, do not write that the experience transfers to healthcare. Use a truthful broader phrase instead.

### Round 3: Cross-Check Against Experience Library

Check:
- Whether all useful data from the library is used where appropriate
- Whether key actions from "real facts" were omitted
- Whether tags in the library match JD keywords but were not reflected
- Whether "to be supplemented" fields contain details that can be reasonably completed

### Round 4: Overall Impression

Assume the target-role HR scans the resume for 10 seconds. Check:
- Is role fit visible immediately?
- Is the strongest experience in the most visible location?
- Does the skills section strengthen the candidate positioning?
- Is there at least one memorable bullet?
- Does the resume use the locked template style?
- Are bullet counts differentiated rather than flat 3-3-3 allocation?

### Round 5: Skeleton And Positioning Fulfillment

Return to the skeleton table from 3.1.5 and positioning blocks from 3.2.0. Check:
- Section order matches the skeleton.
- Experiences inside sections follow main push → secondary → concise → stub.
- Main-push experiences have 4-5 bullets; concise experiences have 1-2.
- Stub experiences have only one header line.
- Cut experiences are absent.
- Each experience's bullets fulfill its theme sentence.
- Concrete leverage outputs have corresponding highlight bullets.
- `暂无` leverage outputs do not get fake highlight bullets.
- At least one experience has a real leverage-output bullet.

### Self-Check Record

Write the result into the comment block at the top of `03_resume_draft.md`:

```markdown
<!--
质量自查结果：
Round 1 专有名词：✅ / ❌ {what was corrected}
Round 2 内容深度：✅ / ❌ {which bullets were rewritten}
Round 3 经历库核对：✅ / ❌ {what facts or data were added}
Round 4 整体观感：✅ / ❌ {what was adjusted}
Round 5 经历定位 + 骨架兑现：✅ / ❌ {skeleton or positioning fixes}
-->
```

---

## 3.5 Assemble Markdown Draft

For Chinese resumes, keep the following Chinese section titles and labels unless the target role clearly requires English output.

```markdown
<!--
质量自查结果：{Round 1-5 results}
背景适配：见 ../company_notes.md

【简历骨架 · 目标岗位：{公司名} {岗位名}】
| 经历 | A 业务关联 | B 杠杆产出 | C title | 处理 |
|---|---|---|---|---|
| {...} | ... | ... | ... | 主推/次推/精简/stub |
Section 顺序：{教育 → ? → ? → 技能}

【经历定位 · {主推经历 1}】
主题句：...
杠杆产出：... 或「暂无」
岗位匹配点：...

（Every selected non-stub experience must have a positioning block.）
-->

# {中文名}

{手机号} | {email} | {毕业届}届在读

---

## 教育经历

**{school}** | {专业} · 本科 | {开始日期} - {结束日期}
- **学业表现：** GPA {分数}（{排名}）...
- **学术竞赛：** ...
- **英语辩论：** ...

## {第二个 section, either 项目经历 or 实习经历 depending on skeleton}

**{主推经历}** | {部门 · 角色} | {时间}
<!-- 前因：{} -->
<!-- 瑕疵：{} -->
- **{加粗标签}：** {bullet 1}
- **{加粗标签}：** {bullet 2}
- **{加粗标签}：** {bullet 3}
- **{加粗标签}：** {bullet 4, highlight bullet if leverage output exists}

**{次推经历}** | {...} | {...}
- **{标签}：** {bullet 1}
- **{标签}：** {bullet 2}

## {第三个 section}

**{主推经历}** | {...} | {...}
- **{标签}：** {bullet 1}
- ...

**{stub 占位经历}** | {部门 · 角色} | {时间}

## 技能

- **AI 开发**：{终端 Claude Code / Prompt 工程 / 自动化工作流 ...}
- **生成式 AI 工具熟练度**：{ChatGPT/Claude/Gemini + image-generation tools ...}
- **数据与办公**：{professional tools sorted by JD priority}
- **语言**：{母语}（母语）、{外语}（{level/score}）、{方言}（流利）
```

Section order must follow 3.1.5. Education is always first. Bullet count must follow dynamic allocation: main-push 4-5, secondary 2-3, concise 1-2.

Bold label examples for Chinese resumes:
- Consulting: `行业研究`, `案头研究`, `竞品对标`, `报告交付`, `数据建模`, `框架搭建`, `行业研判`
- AI product: `产品定义`, `技术实现`, `商业估算`, `用户调研`, `MVP验证`, `AI落地`, `Prompt链路`
- Marketing: `内容运营`, `增长策略`, `私域转化`, `用户洞察`, `数据分析`, `增长运营`
- General: `流程优化`, `数字化提效`, `商业分析`, `路演交付`, `商业模式设计`, `AI赋能`

For leverage-output bullets, avoid purely abstract labels such as `行业洞察` or `方法论`. Prefer concrete labels such as `行业研判`, `Prompt 链路`, `框架搭建`, or `业务方法`.

---

## 3.6 Optional Checkpoint

Before showing the draft to the user, run an automatic completeness validation. This validation cannot be skipped, even if the user requested full automation.

```text
□ Does the draft header contain 【简历骨架】?
  - Includes the scoring table
  - Includes section-order reasoning
  - Missing → return to 3.1.5

□ Does the draft header contain 【经历定位】 blocks for every selected non-stub experience?
  - Each has 主题句 / 杠杆产出 / 岗位匹配点
  - Missing → return to 3.2.0

□ Is at least one experience's 杠杆产出 not "暂无"?
  - If all are 暂无, enrich the experience library or revisit 3.2.0

□ Does page-fill allocation follow main-push 4-5 / secondary 2-3 / concise 1-2?
  - If every experience has 3 bullets, return to 3.2.1
```

Only after validation passes, show:

```text
Resume draft generated → 03_resume_draft.md

You can review the 【简历骨架】 and 【经历定位】 comment blocks to judge whether Claude Code understood the role correctly.

Type "通过" or "跳过" → generate DOCX
Type "骨架重排：XXX" → return to 3.1.5
Type "定位重写：{经历名}" → return to 3.2.0 for that experience
Type other edit instructions → revise and show again
```

If the user previously requested full automation, skip the user review checkpoint and proceed to 3.7, but do not skip completeness validation.

---

## 3.7 Generate DOCX

### Stop Before Doing Anything Else

If you are considering any of the following, stop immediately:
- Using `python-docx` to generate DOCX
- Copying an old resume sample and editing text while preserving formatting
- Writing a new generator with `docx-js`
- Using a Word / LibreOffice template with placeholder replacement
- Modifying any `SIZE`, `SPACING`, `PAGE_MARGIN`, or `FONT` value in `gen_resume_zh.js`
- Inspecting old DOCX styles with `python-docx`
- Any method other than running `node gen_resume_zh.js`

The only allowed method:

```bash
# Step 1: enter the current job folder
cd data/jobs/{类别}/{公司名}_{岗位名}/

# Step 2: copy the generator from the skill root if not already copied
cp ../../../../gen_resume_zh.js .

# Step 3: write 03_content.json using the schema in 3.7.1

# Step 4: run the mandatory generation command
node gen_resume_zh.js 03_content.json {中文名}_简历_{公司名}_{岗位名}.docx

# Step 5: validate page count
```

Why:
- `gen_resume_zh.js` is a hard template stabilized after many iterations.
- Fonts, sizes, colors, spacing, and margins are locked and tested in Word, WPS, and LibreOffice.
- Chinese font slots are set correctly for Word rendering.
- Any bypass risks corrupted fonts, layout drift, broken page count, and inconsistent spacing.

If the content does not fit, revise content volume. Do not change the template.

### 3.7.1 Prepare `03_content.json`

JSON is an intermediate artifact. Generate it yourself; do not ask the user to upload or confirm it.

Schema:

```json
{
  "name": "{中文名}",
  "contact": "{手机号} | {email} | {毕业届}届在读",
  "sections": [
    {
      "title": "教育经历",
      "entries": [
        {
          "left": "{school}",
          "leftSub": "{专业} · 本科",
          "right": "{开始日期} - {结束日期}",
          "rightSub": "{地点}",
          "bullets": [
            { "label": "学业表现", "text": "GPA {分数}（{排名}）……" },
            { "text": "Bullet without label is allowed; label is optional." }
          ]
        }
      ]
    }
  ]
}
```

Field meanings:

| Field | Required | Meaning |
|---|---|---|
| `name` | yes | Top name |
| `contact` | yes | Contact line |
| `sections[].title` | yes | Section title, such as `教育经历` |
| `sections[].entries[].left` | yes, except skills | Left subject, company / school / project name, bolded |
| `sections[].entries[].leftSub` | no | Left subtitle, department / role |
| `sections[].entries[].right` | no | Time |
| `sections[].entries[].rightSub` | no | Location or other right-side info |
| `sections[].entries[].bullets[].label` | no | Bold prefix label; script adds colon |
| `sections[].entries[].bullets[].text` | yes | Bullet text |

For the `技能` section, `left` can be omitted and all content can be placed in bullets. See `demo_content.json`.

### 3.7.2 Run The Generator

```bash
cp ../../../../gen_resume_zh.js .
node gen_resume_zh.js 03_content.json {中文名}_简历_{公司名}_{岗位名}.docx
```

Do not modify any style constant in the script. If spacing or color feels wrong, adjust content, not the script.

### 3.7.3 Validate Page Count

```bash
# Convert to PDF and check page count
libreoffice --headless --convert-to pdf 03_resume.docx

# Or open DOCX locally in Word/WPS and confirm the end is still on page 1
```

Expected result: one page under LibreOffice, with 2-3 blank lines at the bottom.

Word and LibreOffice render differently. The template has a safety buffer. If LibreOffice already shows 0 blank lines, Word may overflow; treat that as too much content.

Decision table:

| Result under LibreOffice | Action |
|---|---|
| 1 page, 2-3 blank lines | Pass; proceed to 3.7.4 |
| 1 page, 4+ blank lines | Content too thin; add bullets in the order main-push → secondary → skills → another experience |
| 1 page, 0-1 blank lines | Risk of Word overflow; treat as slightly too much content |
| 2 pages, overflow ≤ 5 lines | Slightly too much; cut one concise or secondary bullet, or merge AI skills bullets |
| 2 pages, overflow > 5 lines | Too much; cut 1-2 secondary bullets or remove a concise experience |

Never adjust `SIZE`, `SPACING`, `PAGE_MARGIN`, font, color, or write a new generator to solve page count.

### 3.7.4 File Naming

- Chinese version: `{中文名}_简历_{公司名}_{岗位名}.docx`
- English version: `{Pinyin_Name}_CV_{Company}_{Position}.docx`

Override these defaults only if the JD specifies a naming rule.

### 3.7.5 Bilingual Resumes

If the language rules require an English version:
- Use the user's existing English CV template for the English version; this is not scripted yet.
- Generate the Chinese version through this section's locked process.

---

## Template Style Reference

For reference only. Do not modify the template based on this list.

- Font: Microsoft YaHei for all characters
- Main color: `#4183FE`
- Secondary color: `#F5F8FD`
- Name: 16 pt, bold, black, centered
- Contact: 9 pt, `#888888`, centered
- Section title: 11 pt, bold, `#4183FE`, with left vertical bar and background
- Company name: 10.5 pt, bold, `#333333`, left aligned
- Subtitle: 9 pt, italic, `#555555`
- Time: 9 pt, `#555555`, right aligned
- Bullet: 9.5 pt, black, optional bold label prefix
- Paper: A4, margins top/bottom 8.5 mm and left/right 10 mm

After output is complete, continue directly to Step 4.
