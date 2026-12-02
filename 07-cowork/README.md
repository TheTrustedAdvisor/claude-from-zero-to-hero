# Exercise 07-cowork

Companion exercise to part 7 of "Claude from Zero to Hero": "Claude Cowork". Cowork needs a paid plan (Pro or higher). It works in the browser on claude.ai, in the desktop app and on mobile.

## Task

`invoices/` holds 20 supplier invoices (PDF) to Fernhill Logistics Ltd, an invented company. They arrived by mail, so the file names say nothing (`invoice (1).pdf`, `download.pdf`, `IMG_4471.pdf`, ...). One of them is a poor scan with no text in it. All companies and numbers are invented.

1. In a new conversation, upload all 20 PDFs (up to 20 files per chat) and ask:
   `Here are 20 supplier invoices. Rename each file to date_supplier_invoice-number, put them all in one Excel sheet with supplier, invoice number, date, net, VAT and total, and give me a short summary by supplier. Tell me your plan first and wait for my OK.`
2. Read the plan. If Claude asks questions, answer them or say `OK, go ahead.`
3. Let it run. You get a spreadsheet, the renamed files as a ZIP, and a summary.
4. Check it before you use it:
   - **Read what Claude flags**, usually at the end of its answer.
   - **The arithmetic, with a formula.** Open the spreadsheet in Excel (or any spreadsheet app). If Claude did not add a check column, add one: `=ROUND(net+VAT-total,2)` (with your column letters). It must be 0 on every row. `=SUM()` over the totals must match the grand total below.
   - **Every flagged row against the original.** Open the scanned PDF and compare its amounts with its row. A check column shows that the numbers fit together, not that they are the numbers on the paper.

## What a good result looks like

- A spreadsheet with 20 rows and the grand total from `solution/SOLUTION.md`, to the centime.
- File names like `2026-10-01_Cedar-Print-Works_CP-4627.pdf`.
- The scanned invoice marked as one to check.

## Check yourself

`solution/SOLUTION.md`.
