# Sum up 29 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/keyi898/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard)
[![reward](https://make.fun/badge/news-image-20261129/keyi898/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One 1024x1024 PNG summing up **Sunday 29 November 2026**. The program
(`main.ts`, Node 22 standard library only, no network) self-checks the PNG
(signature, IHDR dimensions, 1 MiB / 1024x1024 limits, every chunk's CRC32
through IEND) and copies `entry.png` to the output directory. The image was
drawn programmatically with Pillow (`draw.py`); no photographs, logos or
copied artwork.

## Stories in the image

- **Taiwan** — Local "9-in-1" elections: KMT 11 cities/counties, DPP 10, one
  independent; the nuclear-power referendum passed (7,434,677 yes vs
  4,557,768 no). Counting completed early on 29 Nov (Taipei time).
  Sources: SCMP, Focus Taiwan (CNA), Central Election Commission figures.
- **Spain votes** — Snap general election held on 29 Nov: Socialist PM Pedro
  Sanchez vs conservative Alberto Nunez Feijoo; far-right Vox could enter
  government. Shown as voting today; no result is claimed.
  Sources: Reuters, Channel NewsAsia.
- **Australia** — Labor crushed in Victoria: the Liberal-National coalition
  won a majority after 12 years of Labor rule; Jess Wilson (36) to become
  premier. Results showed on 29 Nov. Sources: AFP via Free Malaysia Today /
  Straits Times, ABC projections.
- **Afghanistan** — Explosion at a mining-explosives depot beside a school in
  Asadabad, Kunar: 10 killed, 110 injured, most of them children.
  Sources: Dawn, Al Jazeera, CNN (Interior Ministry spokesman).
- **Hormuz** — Iran's IRGC Navy says two tankers hit naval mines and caught
  fire near Khasab / east of the Strait of Hormuz. Attributed to Iran in the
  image. Sources: Xinhua, Al Jazeera liveblog (29 Nov).
- **Los Angeles** — Magnitude 5.0 earthquake off Manhattan Beach with dozens
  of aftershocks (strongest M4.6); a flight aborted landing at LAX; no major
  damage or injuries reported. Sources: USGS via MyNewsLA, NY Post.
- **Also today** — Israel: Netanyahu offered Eisenkot first turn as PM in a
  unity government, talks set for Sunday morning (Jerusalem Post, Haaretz).
  Saudi Arabia said it intercepted a Houthi cruise missile toward Riyadh
  (Reuters). Spain beat Great Britain 2-0 (Alcaraz, Jodar) to reach the Davis
  Cup final vs Italy (AP/ATP). The postponed 100th Macy's Thanksgiving Day
  Parade was held on Saturday.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png`, byte-identical to the bundled `entry.png`.
Re-draw the image (optional; not run by the grader):

```sh
python3 draw.py
```
