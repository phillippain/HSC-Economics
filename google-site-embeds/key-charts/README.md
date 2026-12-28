# Key charts

The charts on the Google Site page Tools > Reference > Key Charts. They replaced seven fixed Datawrapper charts on 28 December 2026.

- `index.html`: the whole page. Add `?show=` and one of `internal`, `growth`, `labour`, `current-account`, `trade`, `foreign-liabilities`, `dollar` to show a single card, which is how each one is embedded on the Site.
- `data/series.json`: growth, contributions to growth, inflation and labour market, from RBA tables H1, H2, H5, G1 and I1. Trade, foreign liabilities and exchange rates come from `../topic2/data/series.json`.
- `scripts/update_key_charts.py`: rewrites the data. It runs every day in the "Update Economy at a Glance data" GitHub Action. The first file holds data from 2016; the first run extends it to 2000.
- Contributions to growth are calculated (change over four quarters divided by real GDP four quarters earlier), so they can differ slightly from the ABS's own.
