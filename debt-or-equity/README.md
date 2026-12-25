# Debt or Equity?

For financial flows and net foreign liabilities (2A.2, 3D.1; workbook 2.1.3 and 2.4.3). Built 25 December 2026.

- **Views:** Sort 16 deals, predict what moves the total, real position since 1989.
- **Content:** in `data/`; `review.html` lists all of it for checking.
- The chart is built from the Topic 2 series file. To add a quarter, change `LAST` in `build.py` and the wording in `template.html`.
- `?embed=1`, `?theme=light|dark` and the view names in the address (`#…`) work as in the other tools.

```
python3 debt-or-equity/build.py
python3 debt-or-equity/build.py --check
```
