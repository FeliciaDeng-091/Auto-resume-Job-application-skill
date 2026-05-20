# Workflow 0 · Role Intake + Screening

> **Input**: JD text, pasted manually or imported in batch
> **Output**: `00_jd.md`, a job folder, and a decision on whether to continue
> **Next step**: `1_parse_keywords.md`

---

## Three Input Modes

### A. User Manually Pastes A JD

The user directly pastes a JD. In this case, **skip screening** because a manually pasted JD is already user-selected.

Execute:
1. Extract company name and position title from the JD.
2. Automatically determine the industry category using the dictionary in `SKILL.md`.
3. Create the folder `data/jobs/{行业类别}/{公司名}_{岗位名}/`.
4. Save the original JD as `00_jd.md`.
5. Continue directly to Step 1.

### B. Batch Import From Table

The user provides a file containing multiple JDs, such as CSV, XLSX, or a Markdown table. Each row contains company name, position title, and either a JD link or JD text.

Execute:
1. Parse the table and extract all roles.
2. Run **quick screening** for each role using the screening logic below.
3. Output a screening-summary table marking each role as recommended or not recommended.
4. After user confirmation, create folders for selected roles and continue to Step 1 for each.

### C. Public Account / Web Page Scraping

The user provides a link, such as a WeChat public-account article or recruiting website page.

Execute:
1. Use `web_fetch` to fetch page content.
2. Extract all role information from the page.
3. Run **quick screening**.
4. Continue as in Mode B.

---

## Quick Screening Logic

Run this only for batch import or scraping. Skip it for manually pasted JDs.

For each role, check the following hard requirements using Section 0 of `experience_library.md`.

```text
User baseline conditions, read from Sections 0.1, 0.3, and 0.4:
- Education: {from degree in 0.3}
- Major: {from Chinese major in 0.3}
- Language: {from Section 6.3}
- Available cities: {from 0.4 可实习城市}
- Minimum internship duration: {from 0.4 最短可实习时长}
- Weekly availability: {from 0.4 每周可到岗天数}
```

### Screening Rules

| Check | Elimination condition | Mark |
|---|---|---|
| Education | Requires master/PhD and does not accept undergraduate candidates | ❌ Eliminate |
| Year | Explicitly says only fresh graduates / senior-year students, with no flexibility | ⚠️ Pending |
| Major | Strictly limits to STEM, medicine, etc., and does not accept business majors | ❌ Eliminate |
| Location | Not in the user's available-city list | ❌ Eliminate |
| Duration | Requires at least 6 months while the user can only do 3 months | ⚠️ Pending |
| Language | Requires Japanese, French, or another language the user does not know | ❌ Eliminate |
| Experience | Explicitly requires X years of work experience | ❌ Eliminate |

### Screening Output

```markdown
## Role Screening Results

| # | Company | Position | Result | Reason |
|---|---|---|---|---|
| 1 | {company} | {position} | ✅ Recommended | All hard requirements are met |
| 2 | {company} | {position} | ⚠️ Pending | {specific reason} |
| 3 | {company} | {position} | ❌ Eliminated | {specific reason} |

Recommended applications: {N}
Pending, needs user judgment: {N}
Eliminated: {N}

Type "全部投" → recommended + pending roles enter the workflow
Type "只投推荐" → only recommended roles enter
Type role numbers, such as "1 3 5" → only specified roles enter
```

---

## User Configuration

All user configuration is stored in Section 0.4, job-search preferences, of `experience_library.md`. Do not use a standalone `user_config.md` for candidate facts.

On first use, if fields in Section 0.4 are empty, ask the user to fill them in.
