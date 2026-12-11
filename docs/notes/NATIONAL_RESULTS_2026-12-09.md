# National (64-district) results — 9-10 Dec 2026 (exploratory, from our runs)

Data: 563 district-seasons (63 districts x 9 seasons, 2016-2024; Bandarban dropped, <30 rice points). Labels: Mendeley DOI 10.17632/h94z4ftts2.1. Per-season leak-free radar rice mask (VH < -20 dB, Jan to min(cutoff, 16 Mar)). Nested leave-one-season-out CV; season bootstrap (2000) + exact sign-flip test.

## 15 March, Level-1C
| Model | MAE t/ha | dMAE vs common trend [95% CI] | p |
|---|---|---|---|
| Common trend (B0) | 0.160 | - | - |
| District-specific trends | 0.144 | -0.016 [-0.028, -0.005] | 0.03 |
| Tuned ridge, all features | 0.160 | 0.000 [-0.000, +0.000] | 0.93 |
| Elastic net, weather | 0.160 | -0.000 [-0.001, +0.000] | 0.50 |
| PLS, weather | 0.159 | -0.001 [-0.004, +0.001] | 0.52 |
| Random forest, weather | 0.159 | -0.001 [-0.002, +0.001] | 0.27 |
| Random forest, all + percentiles | 0.160 | -0.000 [-0.002, +0.002] | 0.95 |
| Gradient boosting, all | 0.162-0.164 | +0.002 to +0.004 | >0.08 |
No learner/feature set adds value. EO on top of district-specific trends: no gain (RidgeCV +0.000, RF +0.003).

## Lead time 15 Feb - 30 Apr
No cutoff where any satellite model beats the common trend (all CIs include 0; |dMAE| <= 0.002 t/ha). District-specific trends beat the common trend at every cutoff (dMAE about -0.016, p = 0.03).

## Regions (15 Mar, MAE t/ha: common trend / district trends / RF all)
- north (16 districts): 0.130 / 0.110 / 0.128
- haor (7): 0.231 / 0.208 / 0.235
- coastal (14): 0.183 / 0.154 / 0.183
- central/other (26): 0.148 / 0.142 / 0.147
Region grouping is our assumption, not an official zoning.

## L1C vs L2A (2018-2024, 15 Mar)
Same conclusion with both; L2A did not help (RF +0.0025 vs +0.0009 with L1C).

## Rice-mask validation (150 points, season 2023, one labeller: Rijuan)
- vs paddy field: precision 0.85 [0.77, 0.93], recall 0.58.
- vs Boro 2023 (field + green in April): accuracy 0.52, precision 0.52, recall 0.54, kappa ~0.05; AUC of VH among fields 0.48.
- vs official Boro area: between districts Spearman 0.76; within-district yearly 0.14. Rice share drifts 0.31 (2016) -> 0.50 (2021).

## Strict-mask sensitivity (10 Dec; HINDSIGHT: radar flood AND NDVI rise >= 0.20 to peak >= 0.45, Jan-mid Feb -> Mar-Apr)
- 531 district-seasons (63 x 9). Rice share 2018-24 stable at 0.34-0.38 (drift removed); 2016-17 low (0.12, 0.22) because cloudy early Sentinel-2 NDVI. Official-area agreement: between 0.78, within 0.16.
- 15 Mar: common trend 0.160; district trends 0.147 (-0.011 [-0.026, +0.005], p 0.21). Tuned ridge/ENet/PLS: no gain. RF with radar: 0.1575, dMAE -0.0024 [-0.0033, -0.0012], p 0.008 (about 1.5% of error; one of 24 tests, not significant after Bonferroni). GBM weather-only worse (+0.007).
- Lead time: RF gain appears only at 15 Mar; at 31 Mar RF is worse (+0.0016 [+0.0004, +0.0028]); other cutoffs no difference. Inconsistent sign across dates -> treat as noise.
- Conclusion: a cleaner Boro mask does not change the main result.

## Caveats
Mask validation by one labeller; strict mask uses post-cutoff NDVI (upper bound, not operational). Weather block differs from 16-district study (no CHIRPS / soil moisture).
Files: results_yield/NATIONAL/*.csv, results_yield/NATIONAL_STRICT/*.csv, figs/fig_nat_leadtime.png
