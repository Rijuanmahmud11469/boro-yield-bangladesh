# Early-season Boro rice yield forecasting in Bangladesh with Sentinel-1/2 and ERA5-Land

CSE 498R Directed Research · North South University · Fall 2026
Team: Rijuan Mahmud, Md Redwan Islam, Md. Ashikur Rahman · Supervisor: Dr. Md. Mansur ul Mulk

> **Status: work in progress. All results are exploratory and not peer reviewed.**
> Do not cite numbers from this repository until the tagged paper release.

## Research question

Does early-season Sentinel-1 SAR, Sentinel-2 optical and ERA5-Land weather
information add skill for **district-level Boro rice yield** beyond simple
trend baselines? We test this with nested leave-one-season-out
cross-validation, a lead-time curve (15 Feb – 30 Apr cutoffs) and a
per-season, leak-free radar rice mask validated against photo-interpreted
labels.

The repository holds three parts of the same project:

| Part | Scope | Status |
|---|---|---|
| **A. National yield benchmark** | 63 districts × 9 Boro seasons (2016–2024), 563 district-seasons | **Current** – IGARSS 2027 paper + journal manuscript |
| **B. Northern yield study** | 16 districts (Rangpur + Rajshahi divisions) × 9 seasons, 144 district-seasons | Complete – report draft |
| **C. Rice blast forecasting** | Rangpur + Dinajpur, season-level risk | **On hold** – waiting for BRRI disease records (see `archive/README.md`) |

## Current findings (exploratory)

From `docs/notes/NATIONAL_RESULTS_2026-12-09.md`, 15 March cutoff, Sentinel-2 L1C:

- Common-trend baseline: MAE 0.160 t/ha.
- District-specific trends: MAE 0.144 t/ha (ΔMAE −0.016 [−0.028, −0.005], p = 0.03).
- No learner or feature set (ridge, elastic net, PLS, random forest, gradient
  boosting; weather, optical, radar) improved on the common trend
  (all 95% CIs include 0, |ΔMAE| ≤ 0.004 t/ha).
- No cutoff from 15 Feb to 30 Apr where a satellite model beats the trend.
- The same conclusion holds with Sentinel-2 L2A (2018–2024) and with a stricter,
  hindsight rice mask.

**Main caveats:** the rice mask was validated by one labeller (150 points,
2023 season). It separates paddy fields reasonably well (precision 0.85,
recall 0.58), but it barely separates Boro from other paddy (κ ≈ 0.05).
Yield units (clean rice vs paddy) are not yet confirmed in the source.

## Data

| Data | Source | Notes |
|---|---|---|
| District Boro yield | BRRI/BBS via Mendeley Data, doi:10.17632/h94z4ftts2.1 | Check the dataset licence before public release |
| Sentinel-1 GRD (VH, VV) | Google Earth Engine | Per-season radar rice mask, VH < −20 dB |
| Sentinel-2 L1C and L2A (`COPERNICUS/S2_SR_HARMONIZED`) | Google Earth Engine | L2A used 2018+ |
| ERA5-Land | Google Earth Engine | District aggregates |
| Rice blast incidence (Part C) | BRRI Annual Reports, Plant Pathology | Chart-read values; approximate |

Details: `data/README.md`.

## Repository layout

```
├── README.md, PROJECT_STATE.md, CHANGELOG.md, CITATION.cff
├── data/                labels (CSV) + raw extractions; see data/README.md
├── results_yield/       Part A + B outputs (NATIONAL/, NATIONAL_STRICT/, per-model tags)
├── figs/                figures for reports and papers
├── gee/                 Earth Engine scripts (JavaScript)
├── blast_pipeline/      shared extraction + evaluation code
├── paper/               LaTeX sources: igarss2027/ (4-page) and journal/
├── docs/
│   ├── notes/           dated result notes and plans
│   ├── weekly/          weekly logs
│   ├── reports/         progress reports, slides (.docx/.pptx)
│   ├── correspondence/  BRRI / CIMMYT letters and replies
│   └── decisions*.md    pre-registration + decision logs
├── archive/             Part C (blast) material and withdrawn results
└── scripts/weekly_update.py
```

Code and data folders keep their original paths so the pipeline reruns
unchanged; a full `src/` restructure is planned for the Zenodo release.

## Method safeguards

- Whole seasons are held out (leave-one-season-out); hyperparameters are tuned
  in an inner loop only.
- The rice mask for each season uses only imagery up to that season's cutoff.
- Uncertainty: season bootstrap (2000 resamples) + exact sign-flip test.
- New analyses are written into `docs/decisions*.md` and committed **before**
  they are run.

## Weekly update

```bash
python scripts/weekly_update.py   # 1st run creates docs/weekly/<today>.md
python scripts/weekly_update.py   # 2nd run: checks → commit → tag → push
```

## History

Earlier history (rice blast phase, Nov 2026) is in the archived repository https://github.com/Rijuanmahmud11469/boro-blast-forecast.

## Citation

See `CITATION.cff`. A DOI will be added at the Zenodo release.
