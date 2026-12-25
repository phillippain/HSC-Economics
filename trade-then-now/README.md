# Australia's Trade: Then and Now

For trade flows (2A; workbook 2.1). Built 25 December 2026.

- **Views:** Guess the year, compare two years, match the cause, figures to use.
- **Content:** in `data/`; `review.html` lists all of it for checking.
- Source: DFAT Trade Through Time (goods, 1901 to 2014–15) and DFAT goods 2025–26. Add a year by adding a snapshot to `data/trade.json`.
- `?embed=1`, `?theme=light|dark` and the view names in the address (`#…`) work as in the other tools.

```
python3 trade-then-now/build.py
python3 trade-then-now/build.py --check
```
