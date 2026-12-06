# 6 December 2026 in One Image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![make.fun · rank](https://make.fun/badge/news-image-20261206/asdjiajuu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![make.fun · reward](https://make.fun/badge/news-image-20261206/asdjiajuu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

A single 1024x1024 image that puts five real-world news stories from
6 December 2026 on one page: a dark navy header with the date, and five
cards, each with a tag, a headline, a one-sentence summary and its sources.

## The five stories

1. **PAKISTAN** — EIGHT HOSTAGES KILLED AT REKO DIQ MINE
   Militants attack the Reko Diq copper-gold mine in Balochistan; operator
   Barrick suspends operations. (AP / AFP / Reuters — 6 December 2026)
2. **GAZA** — ISRAEL KILLS HAMAS MILITARY CHIEF
   Nafez Sbeih killed in an overnight strike on Gaza City; six dead in
   total, including two children. (Reuters / Xinhua — 6 December 2026)
3. **LEBANON** — AOUN URGES CALM AFTER HEZBOLLAH PROTESTS
   President calls for de-escalation after protests injure more than 80
   soldiers and security personnel. (Reuters / TRT World — 6 December 2026)
4. **CHINA** — COAST GUARD DRIVES OFF JAPANESE BOAT
   China says its coast guard expelled a Japanese fishing boat near
   disputed East China Sea islands. (Reuters / Xinhua — 6 December 2026)
5. **USA** — FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD
   Nidal Hasan executed, the first U.S. military execution since 1961; he
   killed 13 in the 2009 attack. (Reuters / Al Jazeera — 6 December 2026)

## Files

- `compose.py` — build-time renderer (Pillow). Draws the header and the
  five cards into `entry.png`. Only run during the build; it is not part
  of the scored entry.
- `entry.png` — the finished image, 1024x1024, under 1 MB.
- `main.py` — the scored entry. Pure Python standard library: it
  validates the five stories, verifies `entry.png` (size, PNG signature,
  IHDR 1024x1024, IEND trailer, SHA-256), and copies it to the output
  directory.

## Run

```sh
python3 main.py
```

This writes `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. If
`MAKEFUN_OUTPUT_DIR` is not set, the file is written next to `main.py`.
No third-party packages are needed.
