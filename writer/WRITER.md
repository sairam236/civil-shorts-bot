# Weekly script writing – instructions

Goal: keep at least 7 days of Shorts in `queue/` (10 Shorts per day). Each day folder is named by the
date it goes live (IST), e.g. `queue/2026-12-16/`. The daily GitHub Action always takes the oldest folder.

## Steps
1. Count the day folders in `queue/`. Write new days after the latest date until there are 7 pending days.
2. Language mix per day (10 videos) comes from `stats.json` → `by_language.avg_views`:
   - No stats yet, or fewer than 10 videos per language: 4 Telugu, 3 Hindi, 3 English.
   - Otherwise: best language 5, second 3, third 2. Never fewer than 2 for any language.
   Interleave languages within the day (te, hi, en, te, …).
3. Pick unused topics from `writer/topics.md`, mixing categories (site, materials, estimation, QS,
   structure, safety). Mark them `[x]`. Add fresh topics to the bank when it runs low. Never repeat a
   topic in the same language; the same topic may appear later in a different language.
4. Write `writer/day_YYYY_MM_DD.py` like the existing ones (`from build import Day, R, mist`), one
   `d.add(...)` per Short:
   - q0 (Priya's question), a0 (Babu's answer), 5 topics: concept, rule/formula, precautions,
     `Example` with real numbers, and `mist(lang, ...)` with 3 common junior mistakes; jr_end; 5 recap lines; ref.
   - Each topic text is 2–3 short sentences. Rows: (label, value, kind) with kind in ok/no/unit/info/warn/eq/res.
     For eq/res rows with the whole equation in the label, leave value ''.
   - Use only facts you are sure of. Cite IS clauses only when certain. Label thumb rules as
     site practice / company standard. Work out every number in the example with Python first.
   - Spoken text (q0, a0, topic text, jr_end) must be speakable: numbers are fine, but no √ φ σ ≤ ≥
     symbols. Telugu spoken text must have no Latin letters (write ఎం ఇరవై, not M20). English:
     write "F e five hundred", "R A bill". Screen rows can use symbols.
5. Run `python writer/day_YYYY_MM_DD.py` for each new day, then `python writer/check_speech.py`
   (needs the engine at /home/claude – see below). Fix everything it reports.
6. Commit `queue/`, `writer/` and push to `main`.

## Engine for check_speech
The check needs the voice configs at `/home/claude/vo/` and the normalisers. If they're missing:
`mkdir -p /home/claude && cp -r engine/. /home/claude/` (no models needed for the check).
`esay` needs `pip install num2words`.
