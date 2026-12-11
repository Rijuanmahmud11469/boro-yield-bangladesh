# Topic pivot – Boro yield forecasting (updated 4 Dec 2026)

## Status

All models have been run, following the plan fixed in advance. Full report draft (Claude artifact, private): https://claude.ai/artifact/EfdLycCDfs4Jp9BCbXfHUR

**Title:** Early-season forecasting of Boro rice yield in northern Bangladesh using Sentinel-1/2, weather data and machine learning.

## Data

- **Labels:** `data/labels_yield.csv`, 144 district-seasons = 16 districts (Rangpur and Rajshahi divisions) × 9 seasons (2016–2024).
  - Source: BRRI/BBS, via Mendeley DOI 10.17632/h94z4ftts2.1.
  - UNVERIFIED: whether the yields are clean rice or paddy.
- **Satellite data:** Sentinel-2 and Sentinel-1 15-day composites from GEE.
  - Extracted at a fixed sample of 500 rice pixels per district (decision D-Y1a, asset `yield_pts500`, mask `boro_mask_sar_20_nw16`).
  - Done as batch exports (`yield_s2p_*`, `yield_s1p_*`), because the full-district export ran out of memory.
- **Weather:** ERA5-Land and CHIRPS district-month files, February only (decision D-Y2a).

## Results (from our runs)

Primary analysis: data up to the 15 March cutoff, leave-one-season-out validation. Mean absolute error in t/ha:

| Model | MAE | 95% CI |
|---|---|---|
| B0 district average | 0.157 | — |
| **B0 trend** | **0.132** | 0.118–0.143 |
| M1 weather | 0.136 | — |
| M2 optical snapshot | 0.139 | — |
| M3 optical time series | 0.141 | — |
| M4 radar | 0.151 | — |

- **The trend beats the district average.** The CI of the difference lies below zero.
- **Nothing beats the trend.** M4 (radar added) and M3 compared with the trend are significantly worse.
- **Why (descriptive):** optical features correlate with yield at ρ ≈ 0.4. After the district and year trend are removed, they correlate at ρ ≈ 0, so the satellite signal repeats the trend.
- **Exploratory 15 April cutoff:** same conclusion. The best model, M2, only ties the trend.

Files: `results_yield/RESULTS_yield.md`, `results_yield/model_ladder.png`, and `results_yield/<tag>/` (metrics, paired_deltas, oof_predictions, year_confound).

## Open items before submission

1. Check the yield units (clean rice or paddy) in the BRRI source.
2. Confirm Rijuan's student ID for the cover.
3. Add 2–4 verified international yield-forecasting references to Section 2.
4. Check every reference against its DOI.
5. Supervisor review; confirm the format, page limit and deadline.
6. Disclosed deviation: the radar minimum uses Jan–Feb (as coded), not "to the cutoff" (as written in the pre-registration).
