# Exercise 08-first-code-task

Companion exercise to part 8 of "Claude from Zero to Hero": "From chat to Claude Code". Claude Code needs a paid plan (Pro or higher). Not installed yet? Part 0 of "Claude Code for Fabric Engineers" shows the setup step by step.

## Task

`weekly-report/` is the weekly report from part 4, grown into a folder: the rules (`instructions.md`), the template, the notes of week 48, a run log with one row per pipeline run (`data/`), a small script that counts the runs (`scripts/count_runs.py`) and last week's report. The team, the pipelines and all numbers are invented.

1. Open a terminal in `weekly-report/` and start Claude Code: `claude`.
2. A new install starts in auto mode (the status line says `auto mode on`). Press `Shift+Tab` once until it says `manual mode on`. Now Claude asks before it runs a command or changes a file.
3. Ask:
   `Write this week's report, week 48, as reports/week-48.md. Follow instructions.md and use the run log in data/ for the numbers.`
4. Read every question before you answer. Which command? Which file? What is in it? Then choose `1. Yes`, or `No` if something looks wrong.
5. Check it before you use it:
   - **The file, not the summary.** Leave Claude Code with `/exit` and open `reports/week-48.md`.
   - **The numbers against the source.** Run `python3 scripts/count_runs.py data/pipeline-runs-week-48.csv` yourself.
   - **The status against the rules** in `instructions.md`.

## What a good result looks like

- `reports/week-48.md` with the headings of `template.md`, in the same order.
- Status **AMBER**: availability is above the target, but something is blocked.
- 188 pipeline runs, 1 failed, 99.6 % availability.

## Check yourself

`solution/SOLUTION.md`.
