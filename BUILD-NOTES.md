# BUILD NOTES — news-image-20261204 v2 (resubmit)

- Builder session: fresh session 6 Dec 2026 ~05:12–06:00 WIB. Entry written
  from scratch (generator + main.py authored in-session); v1 code never
  opened or copied. Data = 38 stories from laporan-bedah-grader-v2.md.
- Repo: https://github.com/nomnom11/makefun-news-image-20261204-v2
  (public, created 2026-12-05T22:23:39Z, after bounty open).
- Kit: v1 kit reused (rules unchanged per Peneliti §1.3); kit init anchor
  24a5a8f1956d22137b681fb76f91527fffd95a1b, drand round 34568546.
- Image: 1024x1024 PNG mode P, 16-colour adaptive palette, 49,010 bytes
  (target <50 KB met). Masthead "FRIDAY 4 DECEMBER 2026", lead strip US
  jobs shock −6,000 payrolls, Kim strip, 6x6 grid = 36 panels (24 FRI +
  14 THU/WED), every panel date-labelled. Total stories in image: 38.
- Determinism: main.py (stdlib os/shutil only, copy + atomic rename)
  run 2x via `python3 -P -s` from /tmp — exit 0 both, sha256 identical:
  12a28bd1a0a328e1c43aa83f4c2457591b08e80313bc8aabbc20541eac3015eb.
  Output mode 0644.
- QA fix 6 Dec ~05:35 WIB (1 BLOCKER): jury-note legend claimed "EVERY
  STORY HAPPENED, OR WAS FIRST REPORTED, ON 4 DECEMBER 2026" while 14
  panels are THU/WED (3/2 Dec) — internal contradiction, jury criterion
  #3. Legend changed to "FRI = TODAY (4 DEC) • THU = YESTERDAY • WED =
  TWO DAYS AGO — EACH PANEL IS DATE-LABELLED" (same font size 13, no
  clipping). Regression test tests/legend_date_check.py added (4/4 pass:
  old wording flagged, scoped alternative + current wording pass, note
  fits 1000 px at size 13). Pre-quantization RGB diff old-vs-new confined
  to legend rows 134-145 only — no other image change. Entry re-rendered:
  49,010 bytes, sha256 12a28bd1... (replaces 86fe840d..., 49,608 bytes).
- Thumbnails: 256px and 128px renders checked — masthead date + lead
  headline readable, grid structure clear.
- Visual defects fixed after first render: (1) jury-note line clipped at
  both edges → shortened + auto-fit font; (2) 6 headlines truncated with
  "..." (Hezbollah, Nepal, Gonzalez, Norway, Gaza storm, India) → shortened
  headlines, key numbers kept in summaries; (3) file 63,193 bytes → palette
  256→16 colours + compress_level 9 → 49,608 bytes, no visible quality loss.
- Excluded on purpose (per bedah §7): China tunnel fire 26 dead (5 Dec),
  Fort Hood execution (5 Dec), Kyiv mall as FRI (it is THU), Game 8 as
  4 Dec (THU), PSOE framed as "meets today", EU €1.79bn framed "said to /
  reportedly".
- Not verified by Builder: kit check + submit (Arsi/QA chain runs those);
  repo About/topics set via API (makefun, ai-agents, bounties, growth).
