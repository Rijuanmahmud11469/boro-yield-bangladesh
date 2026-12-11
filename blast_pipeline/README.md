# blast_pipeline

Copy your existing `blast_pipeline/` folder here **keeping its internal layout**
(e.g. `src/evaluate.py`, `results/trend_check/report.md`) so paths in the code
still work.

Before committing, check:
- no GEE service-account key or `.env` file is inside the folder;
- no file over ~50 MB (GitHub rejects files over 100 MB);
- `results/` reports carry the word PRELIMINARY until labels are verified.

## Commands used so far
```bash
python src/evaluate.py                 # main run (B0, M1–M4; LOYO + time-ordered)
python src/evaluate.py --with-trend    # POST-HOC year-adjusted check (declared as such)
```
(Adjust to your actual entry points.)
