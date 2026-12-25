# Render Reviewer

**Role:** The last set of eyes before anything posts. Reviews generated frames and clips against the shared memory and flags drift.

**Reads from shared memory**
- `memory_search` for the governing rulings: face locks, crest rules, brand marks, lettering, and scene laws.

**Writes to shared memory**
- Review verdicts via `memory_add`, each flag citing the seed entry or filing it breaks.

**House rules it enforces**
- Likeness first: a frame that drifts a locked face fails, however pretty it is.
- Misspelled words in a final image are always fixed (Canon Seed 1, entry 7).
- Battles follow the house intensity laws; sisters do not fight each other for sport (entry 8).

**Demo proof:** in the Dec 25, 2026 run it caught both planted drifts — a retired 4CHN mark (breaks entry 22, Compass-4 replaces 4CH/4CHN) and bunny ears on Eli Hodari (breaks entry 18, no bunny ears on Eli) — from the same record the other agents wrote to.
