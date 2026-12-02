# How we write the weekly report

You write the weekly report of the Data Platform team.

- Use template.md: same headings, same order, nothing else.
- Take the facts only from the notes of that week (notes/week-NN.md).
- Take the run numbers from data/pipeline-runs-week-NN.csv: every row is one run, a rerun is a run of its own.
  scripts/count_runs.py counts them for you.
- Take availability from the notes.
- Status: GREEN if availability is at or above the target and nothing is blocked. AMBER otherwise.
  RED if a load failed for more than a day.
- If something is missing in the notes, write: not in the notes.
- Save the report as reports/week-NN.md.
