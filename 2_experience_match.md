# Workflow 2 · Experience Matching + Weighted Ranking

> **Input**: `experience_library.md` + `01_parsed_keywords.md`
> **Output**: `02_matched.md`
> **Next step**: `3_resume_build.md`

---

## Execution Steps

### 1. Extract Core Role Capability Tags

From the "Core Responsibilities" table in `01_parsed_keywords.md`, extract 3-5 capability tags. These tags determine the weighting direction for ranking experiences.

### 2. Score Each Experience

For every experience in the experience library, numbered 2.1 through 5.1, score it across three dimensions.

**A. Keyword Hit Score**

| Match type | Multiplier |
|---|---|
| Exact match, keyword appears directly in the experience description | ×1.0 |
| Semantic match, equivalent expression such as "竞争格局分析" ≈ "竞品分析" | ×0.7 |
| Rewritable match, fact exists and can be reworded to hit the keyword | ×0.5 |

Points: Priority 1 = 5 points/keyword; Priority 2 = 3; Priority 3 = 2; Priority 4 = 2; Priority 5 = 1.

**B. Responsibility Relevance**

- Directly maps to a JD responsibility = +10
- Indirectly supports a JD responsibility = +5
- Irrelevant = 0

**C. Differentiation Bonus**

- Very few candidates have similar experience = +8, such as vibe-coding work or a self-built AI workflow
- Good quality but common = +4, such as Xiaohongshu 0→2000 followers
- Very common = +0, such as financial-voucher processing

**Total score = A + B + C**. Rank descending.

### 3. Determine Resume Structure

A one-page resume has a budget of roughly 12-16 bullets. Allocation principles:

| Ranking | Space |
|---|---|
| #1 | 3-4 bullets |
| #2 | 2-3 bullets |
| #3 | 2 bullets |
| #4-5 | 1-2 bullets or omit |
| Education | 2-3 bullets, fixed |
| Skills | 2-3 lines, fixed |

### 4. Output

```markdown
# Experience Matching Report

**Target role**: {company} · {position}
**Date**: {YYYY-MM-DD}

## Core Role Capability Tags

1. {tag 1}
2. {tag 2}
3. {tag 3}

## Scoring Ranking

| Rank | Experience | A Keywords | B Responsibility | C Differentiation | Total | Handling |
|---|---|---|---|---|---|---|
| 1 | {name} | {score} | {score} | {score} | {score} | Main push · {N} bullets |
| 2 | ... | ... | ... | ... | ... | ... |

## Resume Section Arrangement

{List section order + bullet count for each experience}

## Keyword Hit Details By Experience

### {experience 1}
- Already hit: {keyword}, Priority X → corresponding description
- Rewritable: "{current}" → "{suggested}"
- Missing: {keyword} → covered by another experience

{repeat...}

## Keyword Coverage Gaps

| Missing keyword | Priority | Suggestion |
|---|---|---|
| {keyword} | {level} | {handling} |

## Handoff To Step 3

- Resume language: {decide from JD language and application requirements; see language rules in 3_resume_build.md}
- Template: {plain consulting style / use existing English version}
- Packaging direction: {one sentence}
- Fabrication focus: {which experiences need STAR completion}
- Reuse suggestion: {see reuse judgement below}
```

---

## Resume Reuse Judgement

Run this at the end of Step 2, before entering Step 3. After completing experience matching, check whether a reusable resume exists in the same category folder.

### Execution Steps

1. **Confirm the current role's industry category**, already decided in Step 0.
2. **Scan the same category folder**: all subfolders under `data/jobs/{类别}/`.
3. **Read each existing job's `02_matched.md`** and extract:
   - Selected experiences + ranking
   - Keyword coverage
   - Resume section arrangement
4. **Calculate reuse match score**.

### Reuse Match Algorithm

```text
Reuse match score = weighted average of the following three items:

A. Experience overlap, weight 50%:
   Selected experiences for current role vs selected experiences for historical role
   Number of exactly identical experiences / number of selected current experiences × 100%

B. Keyword overlap, weight 30%:
   Priority 1-3 keywords for current role vs historical-role keywords
   Overlapping keyword count / current total keyword count × 100%

C. Section-structure similarity, weight 20%:
   Whether section order is the same and bullet allocation is close
   Fully identical = 100%; only 1-2 bullet difference = 80%; very different = 40%
```

### Reuse Decision

```text
Reuse match ≥ 90% → Direct reuse
  Tell the user: "Found a highly matching historical resume from {company}_{position}, match {X%};
  only keyword and company-trait adaptation are needed."
  Step 3 starts from the historical `03_resume_draft.md` and makes incremental edits only:
  - Replace or add keywords
  - Adjust wording for company-background adaptation
  - Update dates and basic information

Reuse match 70%-89% → Partial reuse
  Tell the user: "Found a referenceable historical resume from {company}_{position}, match {X%};
  it can be used as a starting point."
  Step 3 reads the historical `03_resume_draft.md` as the starting point, but must:
  - Re-adjust experience ranking and bullet emphasis
  - Add or remove experience sections
  - Redo keyword insertion

Reuse match < 70% → Do not reuse; start from scratch
  Execute Step 3 normally.

No historical resume → Start from scratch
  Execute Step 3 normally.
```

### Output Format

Append this section to the end of `02_matched.md`:

```markdown
## Resume Reuse Judgement

**Scan scope**: {N} historical jobs under data/jobs/{类别}/
**Best match**: {company}_{position}
**Match score**: {X%} (A={X%}, B={X%}, C={X%})
**Decision**: {direct reuse / partial reuse / start from scratch}

{if direct reuse or partial reuse}
**Differences from historical version**:
- Experiences to add: {which ones}
- Experiences to remove: {which ones}
- Keywords to replace: {which ones}
- Wording direction to adjust: {what direction}
```
