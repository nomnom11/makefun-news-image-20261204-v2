# BUILD NOTES — news-image-20261204 v2 (resubmit)

- Builder session: fresh session 6 Dec 2026 ~05:12–06:00 WIB. Entry written
  from scratch (generator + main.py authored in-session); v1 code never
  opened or copied. Data = 38 stories from laporan-bedah-grader-v2.md.
- Repo: https://github.com/nomnom11/makefun-news-image-20261204-v2
  (public, created 2026-12-05T22:23:39Z, after bounty open).
- Kit: v1 kit reused (rules unchanged per Peneliti §1.3); kit init anchor
  24a5a8f1956d22137b681fb76f91527fffd95a1b, drand round 34568546.
- Image: 1024x1024 PNG mode P, 16-colour adaptive palette, 49,608 bytes
  (target <50 KB met). Masthead "FRIDAY 4 DECEMBER 2026", lead strip US
  jobs shock −6,000 payrolls, Kim strip, 6x6 grid = 36 panels (24 FRI +
  14 THU/WED), every panel date-labelled. Total stories in image: 38.
- Determinism: main.py (stdlib os/shutil only, copy + atomic rename)
  run 2x via `python3 -P -s` from /tmp — exit 0 both, sha256 identical:
  86fe840d4f54697a088d4f1f49ad9b14e89fd0c9c0459936d404da9025e7dd91.
  Output mode 0644.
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
