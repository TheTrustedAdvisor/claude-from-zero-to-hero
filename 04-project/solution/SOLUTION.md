# Solution 04-project

Tested on November 29, 2026, in a fresh project with exactly these files and instructions (Opus 5.5): the prompt `Weekly report, week 46.` returned the report below in 23 seconds. Your wording can differ; the structure, the status and the numbers should not.

## Expected report

```
# Data Platform · Weekly report · Week 46

**Status:** AMBER. Availability was 99.7%, above the 99.5% target, but the HR source is blocked waiting on Legal.

## Done
- Ben moved the finance dashboards to the new capacity. Load time dropped from 40 to 12 seconds.
- Ana added row-level security to the sales model, tested with three regions.
- Ana and Ben reviewed the gateway logs, nothing unusual.

## Blocked
- HR source onboarding waits on the data protection sign-off from Legal, ticket LEG-1182.

## Numbers
| Pipeline runs | Failed | Availability | Target |
|---|---|---|---|
| 198 | 1 | 99.7% | 99.5% |

## Next week
- Onboard the HR source if LEG-1182 is signed off.
- Start the cost review.
- Update the gateway on Thursday evening.
```

## How to check it

| Check | Expected | Why |
|---|---|---|
| Headings | Status, Done, Blocked, Numbers, Next week, in this order | `weekly-report-template.md`; the instructions say "same headings, same order, nothing else" |
| Status | **AMBER** | Availability 99.7% is at or above the 99.5% target, but LEG-1182 is blocked, so not GREEN. The Wednesday failure was fixed the same morning, not "for more than a day", so not RED. |
| Numbers | 198 runs, 1 failed, 99.7%, target 99.5% | `notes-week-46.md`, the lines with runs and availability; the target comes from the template |
| Done | at most three bullets, each with a name | Ben (dashboards), Ana (row-level security), Ana and Ben (gateway logs). The Wednesday rerun has no name in the notes, so it can't be a Done bullet with a person. |
| Blocked | LEG-1182 | the only open item in the notes |
| Next week | three bullets from the last line of the notes | nothing invented |

## If it doesn't work

- **Claude asks for the template or the notes:** the chat was started outside the project, or the files aren't under Context. Start the chat from the project page.
- **Different headings:** check that the instructions were saved (Instructions > Edit shows the text).
- **GREEN or RED:** ask Claude "Apply the status rule from the instructions, step by step." and compare with the table above.
- **Claude saved the report as a file in the project:** that's fine. In our test it did that on its own (`claude/weekly-report-week-46.md`).
