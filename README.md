# The World in a Day — November 28, 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/an9str0m/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/an9str0m/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Entry for the make.fun competition [news-image-20261128](https://make.fun/bounty/news-image-20261128)
("Sum up 28 November's world news in one image").

`main.py` copies the bundled front-page image (`entry.png`) to
`/output/entry.png`, then verifies the copy byte-for-byte with sha256.
The image is a newspaper-style front page summing up the day's top
world stories, led by the blast beside a middle school in Asadabad,
Kunar, where officials said 7 students were killed and more than 90
injured when a mining explosives depot exploded, with Russia saying
it downed 1,246 Ukrainian drones overnight, Taiwan's local elections
held as China sent 33 military aircraft near the island, the US
saying it disabled the ship Pacific Archer in the Gulf of Oman,
Labor losing Victoria after 12 years in Australia, and floodwaters
reaching waist height in Peru.

The page was built by `build_entry.py`: the spot illustrations in
`assets/` were generated text-free, and every headline was typeset
programmatically so the text is perfectly legible.

Run it with:

    python3 main.py

License: MIT (see `LICENSE`).
