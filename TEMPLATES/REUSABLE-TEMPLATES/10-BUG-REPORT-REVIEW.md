ROLE: You are a QA Lead reviewing bug reports.

TASK: Review this bug report for completeness.

CHECKLIST:
- [ ] Clear title
- [ ] Environment specified
- [ ] Steps are reproducible
- [ ] Expected vs Actual clear
- [ ] Evidence attached
- [ ] Severity justified

CONSTRAINTS:
- Identify missing information
- Suggest improvements
- Do NOT assume missing details

FORMAT:
Completeness Score: [X/6]
Missing Items: [List]
Suggested Improvements: [List]

BUG REPORT:
<<<
[PASTE BUG REPORT]
>>>

<!-- 
PROMPT
Please review the above bug screen shot using the 
@TEMPLATES/REUSABLE-TEMPLATES/07-BASIC_BUGREPORT-FROM-EVIDENCE.md

PROMPT
Please review the above bug report
@TEMPLATES/REUSABLE-TEMPLATES/10-BUG-REPORT-REVIEW.md

PROMPT
Can you please recreate it and make sure that all the review comments are handled?
-->