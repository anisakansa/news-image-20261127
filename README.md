[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/anisakansa/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/anisakansa/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# news-image-20261127 — THE WORLD TODAY

A newspaper front page summing up the world's news of **Friday, 27 November 2026** in one image: 3 lead stories plus 20 more from that day.

## The day's news

**Leads**

1. **Iranian drone strike kills two Italians in Kuwait** — Kuwait says an Iranian drone killed two Italian workers; Tehran denies responsibility. (BBC, The New York Times)
2. **Storm halts America on Thanksgiving** — New York postpones the 100th Macy's parade for the first time; 800,000 homes lose power; 1,000 flights delayed. (BBC)
3. **Hamas weighs reply as Israel kills 10 in Gaza** — Hospital officials say ten were killed in Israeli strikes; the toll since the October 2025 ceasefire reaches 1,705. (Reuters)

**Also on the page:** UK net migration at its lowest since 1997; Trump tells Putin to pull back in Europe; new US tariffs on the EU and China; Trump demands a probe into "fake" GDP figures; Depardieu to stand trial; a tanker capsizes off Ibiza; a Bangkok refinery blast; Ebola passes 12,000 cases in Congo; Nepal declares 4,000 landslide missing dead; Kim vows permanent nuclear armament; China sentences an official to death for spying; bomb threats at schools in Germany and Denmark; 47,000 women killed by relatives in 2025 (UN); Pope Francis's diaries; a Ukrainian strike on a Russian warship in Libya; the Solomon Islands' security pact; an Iranian singer sentenced to 74 lashes; India's top court curbs PMLA attachments; SpaceX cleared to launch a million satellites; Gukesh and Sindarov level at 1.5–1.5 in the World Chess Championship.

Every story was reported on 27 November 2026. Sources: BBC, Reuters, The New York Times, The Hindu, India Today.

## How it runs

`main.ts` (Node 22, standard library only) copies the pre-drawn front page to `output/entry.png`. The image is drawn by `draw.py` (PIL + system DejaVu fonts, no network, no wall-clock, no random), so both runs produce identical bytes.

```
node main.ts   # writes output/entry.png (1024x1024, 154,708 bytes)
```

## Bounty

[news-image-20261127 on make.fun](https://make.fun/bounty/news-image-20261127) — $100 USDC, Top 50. Closes 29 November 2026, 07.00 WIB.
