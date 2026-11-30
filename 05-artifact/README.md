# Exercise 05-artifact

Companion exercise to part 5 of "Claude from Zero to Hero": "Claude artifacts". Creating an artifact in a chat works on every Claude plan, Free included. The Data dashboard and sharing a link need Pro or higher.

## Task

`orders.xlsx` (and the same data as `orders.csv`) holds 1,000 orders from July to September 2026 with `order_id`, `order_date`, `region` and `amount_chf`. It is the table from exercise 02-files.

1. In a normal chat, upload `orders.xlsx` and ask: `Make a dashboard for my team: total sales by region as a bar chart.`
2. If Claude asks whether it may upload your file to the artifact, allow it once. The artifact opens next to the chat.
3. Change it with one sentence, for example: `Make the differences between the regions easier to see.`
4. Check it before you hand it over:
   - **One number against the source.** Open `orders.xlsx` in Excel (or any spreadsheet app) and compute one region with `=SUMIF(C:C,"East",D:D)`. It must match the artifact.
   - **The axis.** The value axis of the bar chart must start at zero. If it starts higher, the bars exaggerate the differences. Ask: `Start the value axis at zero.`
5. Optional, Pro and higher: click **Share** and read who can open it. Leave it on "Only you" unless you mean to share it, and remember that a dashboard carries its data along.

## What a good result looks like

- An artifact with the four region totals from `solution/SOLUTION.md`, to the franc.
- A bar chart whose value axis starts at zero.

On the free plan, Claude may build a chart artifact instead of a Data dashboard. That's fine: the totals and the axis are what you check.

## Check yourself

`solution/SOLUTION.md`.
