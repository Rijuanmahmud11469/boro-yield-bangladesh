# Decision and pre-registration log

**Rule:** write down any new model variant, feature, threshold or cutoff
here and **commit it before running it**. The commit timestamp is your proof
that the analysis was planned, not chosen after seeing results. Anything
added after results were seen is labelled POST-HOC / EXPLORATORY.

| Date | Decision | Planned before seeing results? | Commit / tag |
|---|---|---|---|
| 2026-11-15 | Rice mask threshold −20 dB chosen from area-ratio check | Yes (before any model run) | |
| 2026-11-15 | Main design: B0_clim, B0_trend, M1–M4; LOYO + time-ordered; Ridge α=1; cutoff 15 Mar | Yes | |
| 2026-11-15 | `--with-trend` analysis (add season_year to all models) | **No — POST-HOC**, added after first run | |

## Pre-registered, not yet run
<!-- Add the next variant here, commit, THEN run it. Example:
| 2026-11-xx | One EO feature at a time + trend (exploratory) | Yes | |
-->
