# Solution 07-cowork

The invoices were generated with a fixed seed, so these numbers are the same for everyone. Tested on December 1, 2026, with the prompt from the task (Opus 5.5, claude.ai in the browser): Claude showed a plan, then returned a spreadsheet with exactly these 20 rows, the renamed files as a ZIP, and flagged the scan.

## All 20 invoices, by date

| Date | Supplier | Invoice no. | Net CHF | VAT CHF | Total CHF | Original file |
|---|---|---|---:|---:|---:|---|
| 2026-10-01 | Cedar Print Works | CP-4627 | 2,329.00 | 188.65 | 2,517.65 | `download (3).pdf` |
| 2026-10-02 | Elmstone IT Services | EI-2854 | 2,972.97 | 240.81 | 3,213.78 | `invoice_FINAL.pdf` |
| 2026-10-04 | Hollowbrook Freight | HF-1971 | 1,603.18 | 129.86 | 1,733.04 | `attachment.pdf` |
| 2026-10-05 | Dunmore Fuel Cards | DF-6302 | 2,854.65 | 231.23 | 3,085.88 | `invoice (1).pdf` |
| 2026-10-11 | Granite Facility Care | GF-7580 | 2,085.09 | 168.89 | 2,253.98 | `statement-copy.pdf` **(scan)** |
| 2026-10-11 | Kestrel Workwear | KW-4956 | 1,172.55 | 94.98 | 1,267.53 | `IMG_4502.pdf` |
| 2026-10-13 | Dunmore Fuel Cards | DF-6337 | 3,190.98 | 258.47 | 3,449.45 | `untitled.pdf` |
| 2026-10-14 | Alder Office Supply | AO-7023 | 262.72 | 21.28 | 284.00 | `pdf.pdf` |
| 2026-10-14 | Dunmore Fuel Cards | DF-6281 | 3,327.08 | 269.49 | 3,596.57 | `fwd invoice.pdf` |
| 2026-10-23 | Brightline Cleaning | BC-5287 | 3,185.51 | 258.03 | 3,443.54 | `print.pdf` |
| 2026-10-27 | Elmstone IT Services | EI-2866 | 2,118.00 | 171.56 | 2,289.56 | `document.pdf` |
| 2026-10-27 | Ironleaf Telecom | IT-7985 | 970.95 | 78.65 | 1,049.60 | `download.pdf` |
| 2026-10-29 | Foxglove Catering | FC-2841 | 2,502.92 | 202.74 | 2,705.66 | `invoice_final_v2.pdf` |
| 2026-10-30 | Brightline Cleaning | BC-5271 | 3,987.84 | 323.02 | 4,310.86 | `IMG_4471.pdf` |
| 2026-11-04 | Alder Office Supply | AO-7036 | 777.20 | 62.95 | 840.15 | `mail-attachment.pdf` |
| 2026-11-06 | Hollowbrook Freight | HF-1985 | 2,768.02 | 224.21 | 2,992.23 | `INV_2026.pdf` |
| 2026-11-07 | Ironleaf Telecom | IT-7947 | 2,669.98 | 216.27 | 2,886.25 | `invoice.pdf` |
| 2026-11-12 | Alder Office Supply | AO-7002 | 425.95 | 34.50 | 460.45 | `invoice (2).pdf` |
| 2026-11-12 | Hollowbrook Freight | HF-2031 | 2,051.73 | 166.19 | 2,217.92 | `bill_oct.pdf` |
| 2026-11-13 | Cedar Print Works | CP-4635 | 1,432.21 | 116.01 | 1,548.22 | `doc20261104.pdf` |
| **All 20** | | | **42,688.53** | **3,457.79** | **46,146.32** | |

VAT is 8.1 % of net on every invoice, and net + VAT = total on every row.

## By supplier

| Supplier | Invoices | Total CHF |
|---|---:|---:|
| Dunmore Fuel Cards | 3 | 10,131.90 |
| Brightline Cleaning | 2 | 7,754.40 |
| Hollowbrook Freight | 3 | 6,943.19 |
| Elmstone IT Services | 2 | 5,503.34 |
| Cedar Print Works | 2 | 4,065.87 |
| Ironleaf Telecom | 2 | 3,935.85 |
| Foxglove Catering | 1 | 2,705.66 |
| Granite Facility Care | 1 | 2,253.98 |
| Alder Office Supply | 3 | 1,584.60 |
| Kestrel Workwear | 1 | 1,267.53 |

## The scan

`statement-copy.pdf` is a printed invoice, scanned at low quality (72 dpi, grayscale, slightly skewed, no text layer): Granite Facility Care, invoice **GF-7580**, 11 October 2026, net **2,085.09**, VAT **168.89**, total **2,253.98**.

A good answer marks this row as one to check against the original. In our test, Claude read the amounts correctly, said that the figures add up, and said it could not tell whether the invoice number was GF-7580 or GF-7588. It chose GF-7580 (correct) and highlighted the row.

Other models, and later versions, may read the scan differently, or leave its amounts blank and ask you to fill them in. Both are fine, as long as the row is marked. A row from the scan that is wrong **and not marked** is the one mistake to look for.

## Check values

- Grand total: 46,146.32 (`=SUM()` over the 20 totals).
- Check column: `=ROUND(net+VAT-total,2)` gives 0 on all 20 rows.
- File names: 20 different names, none left as `invoice`, `download` or `IMG_…`.
