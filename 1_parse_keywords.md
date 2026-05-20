# Workflow 1 · JD Parsing + Keyword Generation

> **Input**: `00_jd.md`
> **Output**: `01_parsed_keywords.md`
> **Next step**: `2_experience_match.md`

---

## Execution Instruction

Read the original JD and complete two tasks in one pass: parse the JD structure and generate ATS-screening keywords. Merge the results into one file.

---

## Output Template

```markdown
# JD Parsing + ATS Keywords

**Company**: {company}
**Position**: {position}
**Generated on**: {YYYY-MM-DD}

---

## Part A: JD Parsing

### Hard Requirements

| Dimension | Requirement | Met? |
|---|---|---|
| Education | | ✅/❌/⚠️ |
| Year | | ✅/❌/⚠️ |
| Major | | ✅/❌/⚠️ |
| Language | | ✅/❌/⚠️ |
| Location | | ✅/❌/⚠️ |
| Internship duration | | ✅/❌/⚠️ |

### Core Responsibilities, Broken Into Capability Tags

| Responsibility, summarized from JD | Capability tested | Matching experience? |
|---|---|---|
| {responsibility 1} | {capability} | ✅ {experience name} / ❌ |
| {responsibility 2} | {capability} | ✅ {experience name} / ❌ |
| ... | ... | ... |

### Implicit Signals

| JD wording | Practical meaning | Resume response |
|---|---|---|
| {original wording} | {meaning} | {how to write it} |

### Application Channel

- Method: {email / website / both}
- Email: {address, if any}
- Subject format: {if specified by JD}
- Attachment requirements: {format / naming}
- Deadline: {if any}
- Website link: {URL, if any}

---

## Part B: ATS Keywords

> Design these from an HR perspective, simulating the keyword-weighting logic of an enterprise ATS.

### Priority 1: Hard-Requirement Keywords, Missing = Eliminated

{keywords directly extracted from hard requirements in the JD}

- {keyword 1}
- {keyword 2}
- ...

### Priority 2: Major / Education Background Keywords, Weight 3 Points Each

Group by JD-preferred direction:

*{direction A}:* {keyword 1}, {keyword 2}, {keyword 3}

*{direction B}:* {keyword 1}, {keyword 2}

*School weighting:* 985, 211, 双一流, overseas study, QS100; generic where relevant

### Priority 3: Core Skill Keywords, Weight 2 Points Each

Group by capability direction mapped to JD responsibilities:

*{skill direction 1}, corresponding to JD responsibility X:*
{keyword 1}, {keyword 2}, {keyword 3}, {keyword 4}

*{skill direction 2}, corresponding to JD responsibility Y:*
{keyword 1}, {keyword 2}, {keyword 3}

*{skill direction 3}:*
{keyword 1}, {keyword 2}

*Tools:*
{keyword 1}, {keyword 2}, {keyword 3}

### Priority 4: Practical-Experience Keywords, Weight 2 Points Each

*Industry / companies of the same type as the JD:*
{keyword 1}, {keyword 2}, {keyword 3}

*Outcome terms:*
{keyword 1}, {keyword 2}, {keyword 3}

### Priority 5: Soft-Skill Bonus Keywords, Weight 1 Point Each

*Languages:* {keyword 1}, {keyword 2}

*Soft qualities:* {keyword 1}, {keyword 2}

*Competitions and others:* {keyword 1}, {keyword 2}

---

## Part C: Coverage Quick Check

| Priority | Total keywords | Already covered | Coverable through rewriting | Missing |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

### Key Gaps + Handling Suggestions

| Missing keyword | Priority | Handling |
|---|---|---|
| {keyword} | {level} | {add one sentence in XX experience / add to skills / cannot cover} |
```

---

## Keyword Generation Rules

### Generation Logic

Design ATS keywords for this role from the perspective of an HR team at a Fortune 500 company. Arrange keywords by a weighted scoring mechanism. Priority 1 is the filter layer: failing it means elimination. Priorities 2-5 are weighted by number of hits; top-ranked candidates move to manual review.

### Strategy By Priority

**Priority 1**: Directly extract hard-condition terms from the JD. Do not expand; only use what the JD explicitly states.

**Priority 2**: Expand from the JD's preferred academic/professional directions into related major names. If the JD mentions a preferred industry background, such as healthcare experience, list related majors separately.

**Priority 3**: This is the most important layer. Map each JD responsibility to the required skill terms. Keep groups clear and label which JD responsibility each group corresponds to. Include bilingual Chinese/English keywords where useful. List tools separately.

**Priority 4**: List same-industry / same-type company names, including competitors and upstream/downstream players, plus common quantified-outcome expressions.

**Priority 5**: Language certificates, soft qualities, competitions, and other general bonus terms.

### Reference Example

For an Ipsos strategy-consulting role, group Priority 3 like this:

```text
Desk research capability, corresponding to JD responsibility 1:
案头研究, Desk Research, 二手研究, Secondary Research, 行业研究, 市场调研...

Interview and qualitative research, corresponding to JD responsibility 2:
专家访谈, Expert Interview, 深度访谈, IDI, 访谈纪要...

Report writing and delivery, corresponding to JD responsibility 3:
研究报告, 咨询报告, PPT, PowerPoint, 数据可视化...
```

Every group must say "corresponding to JD responsibility X" so the experience-matching step has a clear basis.

### Coverage Judgement Criteria

- **Already covered**: The experience library's tags or descriptions contain the keyword exactly or semantically equivalently.
- **Coverable through rewriting**: The fact exists, but current wording does not touch the keyword; rewriting can cover it.
- **Missing**: No matching material exists in the experience library.
