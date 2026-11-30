# Solution 05-artifact

The table was generated with a fixed seed (the same file as exercise 02-files), so these numbers are the same for everyone. Tested on November 29, 2026, with `orders.xlsx` and the prompt from the task (Opus 5.5): Claude built a dashboard with exactly these four totals.

| Region | Orders | Total CHF |
|---|---:|---:|
| South | 258 | 67,229.35 |
| North | 248 | 64,727.32 |
| West | 254 | 64,124.38 |
| East | 240 | 63,381.95 |
| **All** | **1,000** | **259,463.00** |

A dashboard usually rounds: South 67,229 or "CHF 67.2K" is right.

## Check values

- East with `=SUMIF(C:C,"East",D:D)`: 63,381.95. If the artifact shows 63,192.42, the last row (`A-1000`, East, 189.53) is missing.
- All four totals together: 259,463.00 (`=SUM(D:D)`).

## The axis

The four totals lie within about 6 % of each other (63,382 to 67,229). With the value axis starting at zero, the four bars look almost the same height. That is the honest picture. If the axis starts at, say, 62,000, South looks several times taller than East, although it is only about 3,850 francs more.

A correct artifact:

- shows the four totals above,
- has a value axis that starts at 0,
- says which column it summed (`amount_chf`).

Other models, and later versions, build different layouts. The totals must still match, and the axis must start at zero.
