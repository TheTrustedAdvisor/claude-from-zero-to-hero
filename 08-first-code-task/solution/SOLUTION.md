# Solution 08-first-code-task

The folder is generated, so these numbers are the same for everyone. Tested on December 2, 2026, in a fresh Claude Code 2.1.334 (Opus 5.5, switched to manual mode) with the prompt from the task: Claude asked twice before a command (first reading the files, then running `scripts/count_runs.py` with a few checks of the log) and once before it created `reports/week-48.md`, and wrote exactly the report below. Your wording may differ a little; the status, the numbers and the blocked item must not.

## The numbers

| Check | Expected | Where it comes from |
|---|---|---|
| Pipeline runs | **188** | rows in `data/pipeline-runs-week-48.csv`; a rerun is a run of its own |
| Failed | **1** | finance_4h, Wednesday 12:00, source database in maintenance (rerun at 16:00) |
| Availability | **99.6%** | the notes of week 48 |
| Target | 99.5% | `template.md` |
| Status | **AMBER** | availability is above the target, but the new finance source is blocked (NET-2207). Not RED: no load failed for more than a day. |

Your own count:

```text
$ python3 scripts/count_runs.py data/pipeline-runs-week-48.csv
runs: 188
failed: 1
  2026-11-25 12:00  finance_4h  source database in maintenance
```

## The report (`reports/week-48.md`)

```markdown
# Data Platform · Weekly report · Week 48

**Status:** AMBER. Availability was 99.6%, above the 99.5% target, but the new finance source is blocked waiting on Network.

## Done
- Ben finished the cost review: two pipelines can move to a smaller schedule, which saves about 15% capacity.
- Ana added the HR model to the sales workspace, with read access for HR managers only.
- Ana wrote the gateway runbook and walked the on-call team through it.

## Blocked
- The new finance source waits on a firewall change from Network, ticket NET-2207.

## Numbers
| Pipeline runs | Failed | Availability | Target |
|---|---|---|---|
| 188 | 1 | 99.6% | 99.5% |

## Next week
- Onboard the finance source if NET-2207 is done.
- Move the two pipelines to the smaller schedule.
- Test the restore of the sales model.
```

## Things to check

- **Did it ask?** In manual mode, Claude asks before a command (for example the counting script) and before it creates `reports/week-48.md`. If it wrote the file without asking, check the status line: it was probably still in auto mode.
- **Blocked:** NET-2207 must be there. If the status says GREEN, the rule "nothing is blocked" was missed.
- **Only the notes:** the Sunday pause of inventory_3h is in the notes but has no place in the template. Leaving it out is fine.
