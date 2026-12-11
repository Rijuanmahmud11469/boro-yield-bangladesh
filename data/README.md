# Data card

## 1. Yield labels – Parts A and B
- File: `labels_yield.csv` (Part B, 16 districts) and the national label table
  used for Part A (63 districts × 9 seasons, 2016–2024).
- Source: BRRI/BBS district Boro yield, via Mendeley Data,
  doi:10.17632/h94z4ftts2.1.
- Bandarban dropped in Part A (< 30 rice sample points).
- **UNVERIFIED:** whether yields are clean rice or paddy.
- **Before public release:** check the Mendeley dataset licence permits
  redistribution; otherwise publish a download script instead of the CSV.

## 2. Rice blast labels – Part C (on hold)
- File: `labels_brri.csv` (22 rows), from BRRI Annual Reports (Plant
  Pathology). Usable: Rangpur 2017 = 8.9 %, 2024 = 6.67 %. Values read from
  charts are approximate.
- `labels_TEAM_EXCLUDED.csv` — the old team-compiled table, **dropped on
  18 Nov 2026** because it conflicts with BRRI. Not committed (see `.gitignore`).

## 3. Satellite and weather extractions
| Folder | Content | Notes |
|---|---|---|
| `raw/` | Part B/C: ERA5 daily, S1, S2, 2016–2025 | 500 rice points per district (Part B) |
| `raw_nat/` | Part A: national point tables, 6 cutoffs, L1C (+ L2A 2018+) | Large — keep out of git if > ~200 MB total and archive on Zenodo |

- Sentinel-1 GRD: VH, VV; per-season radar rice mask VH < −20 dB, Jan to
  min(cutoff, 16 Mar).
- Sentinel-2: L1C; L2A = `COPERNICUS/S2_SR_HARMONIZED` (2018+).
- ERA5-Land: district aggregates. Cold/heat-day thresholds (< 10 °C min,
  > 35 °C max) are **assumptions until sourced**.

## 4. Rice-mask validation
- 150 photo-interpreted points, season 2023, one labeller (Rijuan).
- Planned: 3 × 100 blind points by three labellers, with inter-labeller κ.
