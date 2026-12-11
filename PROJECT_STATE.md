# PROJECT_STATE – CSE 498R Directed Research

Last updated: 11 Dec 2026 (session: repository reorganised around Parts A/B/C)

- **Student:** Rijuan Mahmud (ID 2311783642 — CHECK: the BRRI letter draft says 2311483642)
- **Team:** Md Redwan Islam (2312487642), Md. Ashikur Rahman (2311555642)
- **Supervisor:** Dr. Md. Mansur ul Mulk (Associate Professor, ECE, NSU)
- **Term:** Fall 2026
- **Final submission / presentation dates:** [FILL IN]
- **Repo:** https://github.com/Rijuanmahmud11469/boro-yield-bangladesh (private). Old repo (archived): https://github.com/Rijuanmahmud11469/boro-blast-forecast

---

## 0. Current direction (since 2 Dec)

The project has three parts (repo layout follows this):

| Part | Scope | Status |
|---|---|---|
| **A. National yield benchmark** | 63 districts × 9 Boro seasons (2016–2024), 563 district-seasons | **Current**: IGARSS 2027 4-page paper + journal manuscript |
| **B. Northern yield study** | 16 districts × 9 seasons, 144 district-seasons | Complete: report draft https://claude.ai/artifact/EfdLycCDfs4Jp9BCbXfHUR |
| **C. Rice blast forecasting** | Rangpur + Dinajpur | On hold: no usable labels (BRRI gives only Rangpur 2017, 2024) |

- **Framing (A):** methodological benchmark. Does early-season S1/S2 + ERA5-Land add skill beyond trend baselines for district Boro yield, with nested leave-one-season-out CV, a lead-time curve and a per-season leak-free rice mask?
- **Plan:** `docs/notes/PLAN_B_C_2026-12-09.md` (IGARSS deadline 11 Jan 2027, UNVERIFIED — confirm on igarss2027.org).

## 1. Key results (exploratory, from our runs)

**Part A** (`docs/notes/NATIONAL_RESULTS_2026-12-09.md`), 15 Mar, L1C:
- Common trend MAE 0.160 t/ha; district-specific trends 0.144 (ΔMAE −0.016 [−0.028, −0.005], p = 0.03).
- No learner/feature set beats the common trend; no cutoff 15 Feb–30 Apr where a satellite model wins.
- L2A (2018–24) and a strict hindsight mask: same conclusion. A strict-mask RF gain at 15 Mar (−0.0024, p = 0.008) is 1 of 24 tests, not Bonferroni-significant, and flips sign at 31 Mar → noise.
- Mask check (150 pts, 2023, one labeller): precision 0.85 vs paddy, recall 0.58; vs Boro κ ≈ 0.05.

**Part B** (`docs/notes/YIELD_PIVOT_2026-12-02.md`): trend MAE 0.132 t/ha; M1–M4 do not beat it; M3 and M4 significantly worse.

**Part C**: SAR not needed as an optical gap-filler (LOYO MAE 0.035 vs 0.035). Earlier blast model results WITHDRAWN.

## 2. Weaknesses a reviewer will raise

1. **Mask does not isolate Boro** (κ ≈ 0.05, VH AUC 0.48 among fields): satellite features may describe "paddy", not Boro. Blind 3 × 100 labelling needed.
2. **Single labeller**, photo-interpretation only, no field data.
3. **Yield units** (clean rice vs paddy) unconfirmed; official yields may be smoothed, which favours trend baselines.
4. Rice-share drift 0.31 → 0.50 (2016–21) in the radar mask; within-district agreement with official area only 0.14.

## 3. Data

- Yield: BRRI/BBS via Mendeley doi:10.17632/h94z4ftts2.1 — check licence before public release.
- Blast: `data/labels_brri.csv`; `labels_TEAM_EXCLUDED.csv` dropped 18 Nov, git-ignored.
- EO: S1 GRD; S2 L1C + L2A (`COPERNICUS/S2_SR_HARMONIZED`, 2018+); ERA5-Land. Raw in `data/raw/` (B/C) and `data/raw_nat/` (A).
- Cold/heat-day thresholds are assumptions until sourced.

## 4. Literature

- Verified (web, 9 Dec): Tiwari 2024 PLOS ONE; Mosleh 2016 SJAR; Meroni 2021 AFM; Sweet 2023 AIES. Islam 2021 RSASE — volume/DOI UNVERIFIED.
- `literature_matrix_merged.xlsx`: 13 verifiable + 2 UNVERIFIED. Do not cite the old tracker.

## 5. Next steps

1. **IGARSS 4-page draft** (15–17 Dec), supervisor review Fri 18 Dec.
2. **Blind mask labelling** 3 × 100 points (all three team members) → κ and per-class accuracy.
3. Confirm: IGARSS deadline, yield units, Mendeley licence, student ID, author order (`CITATION.cff`).
4. Journal manuscript (19–22 Dec); Zenodo release with `src/` restructure after the IGARSS deadline.

## 6. Open questions for supervisor

- Target journal (RSASE vs Remote Sensing Letters)? IGARSS travel/registration funding?
- Author order?
- Is a negative benchmark result acceptable as the CSE 498R deliverable?
- Make the repo public at submission?

## 7. Repository

- Layout: Parts A/B/C; code and data paths unchanged (`blast_pipeline/`, `results_yield/`, `data/`, `figs/`) so reruns work.
- Docs: `docs/notes/` (dated notes), `docs/reports/`, `docs/correspondence/`, `docs/weekly/`, `docs/decisions*.md`.
- Weekly: `python scripts/weekly_update.py`. Pre-register new analyses in `docs/decisions*.md` and commit before running.

## 8. Artifacts

- Part B report draft: https://claude.ai/artifact/EfdLycCDfs4Jp9BCbXfHUR
- Option C (blast) report draft, 24 Nov: https://claude.ai/artifact/Vd2KzECTWN6qQynyMRgDk8
- Progress Report – Weeks 1 and 2: https://claude.ai/artifact/TpdRk3Kd2mXEyczWz2ifuy
- Data request letters + emails: https://claude.ai/artifact/4Je85KFwPcetqpx6FH3L5E

## 9. Rules for Claude

- Never invent citations, DOIs, numbers or results; mark unverified items "UNVERIFIED".
- Label claims: from my files / from search / inference.
- Runnable code with comments and what to check.
- End each task with: done, verify, next step, updated copy of this file.

## 10. Session log

| Date | What was done | Next step |
|---|---|---|
| 15–17 Nov | Pipeline, mask, extraction, preliminary blast evaluation (withdrawn), repo created | — |
| 18–24 Nov | BRRI audit; team table dropped; letters; CIMMYT; Steps 1–4 (blast, label-free) | BRRI visit |
| 2–4 Dec | Pivot to yield; Part B (16 districts) run + report draft | National scale |
| 9–10 Dec | Part A national benchmark, lead time, L2A, strict mask, mask check; paper plan | IGARSS draft |
| 11 Dec | Repo reorganised (Parts A/B/C), README/data card/CITATION, notes copied to `docs/notes/` | Push; IGARSS draft 15 Dec |
