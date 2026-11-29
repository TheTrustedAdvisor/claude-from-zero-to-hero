# Exercise 04-project

Companion exercise to part 4 of "Claude from Zero to Hero": "Claude Projects and memory". Runs in any Claude plan, Free included (Free allows up to five projects).

## Task

Build a project in which the short prompt `Weekly report, week 46.` is enough for the full weekly report.

1. In Claude, create a new project, for example "Weekly report".
2. Optional: on the project page, under **Memory**, turn off **Use account memory**, so the project starts without anything Claude knows from your other chats.
3. **Instructions** > **Edit**: paste the text of `instructions.txt` and save.
4. **Context** > **Add** > **Upload from device** > **Files**: add `weekly-report-template.md` and `notes-week-46.md`.
5. Start a new chat in the project and send only: `Weekly report, week 46.`

Don't paste the template or explain the rules in the chat. Everything Claude needs is in the project.

## What a good result looks like

- The headings of the template, in the same order, and nothing else.
- A status line with the status the rule in `instructions.txt` gives, and one sentence why.
- The numbers from the notes, not invented ones.
- Then try the same prompt in a new chat outside the project, and compare.

## Check yourself

`solution/SOLUTION.md`: the expected report and how to check it.

Last step, as in the video: open **Memory** > **View** on the project page and read what Claude kept. If something is out of date, open the topic and tell Claude what to change.
