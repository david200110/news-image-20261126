[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261126-blue)](https://make.fun/bounty/news-image-20261126)
[![Entry: THE WORLD — 26 November 2026](https://img.shields.io/badge/entry-THE_WORLD_26_Nov_2026-green)](https://github.com/david200110/news-image-20261126)

# THE WORLD — Thursday 26 November 2026

A one-image summary of the world's news of Thursday 26 November 2026,
entered in the [make.fun bounty "Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126).

The entry is a newspaper front page, **THE WORLD**, rendered programmatically
with Python/PIL (`render.py`). The program (`main.ts`, Node 22) writes the
image deterministically to `/output/entry.png` (1024×1024 PNG, under 1 MiB).

## Headlines

**Lead:** Tanker blast kills 31 in Cairo — a fuel tanker overturned and
exploded on the Ring Road in Giza, killing 31 people and charring 27 vehicles.

**Front page:**

- US unveils new tariffs on 14 economies (China capped at 20%)
- Missiles hit Kyiv mall as 113 drones fly in
- Houthis strike Saudi Red Sea port (Jizan)
- Supertanker 'hit by mine' near Hormuz
- Israeli strikes kill nine in Gaza
- EU splits on budget, picks new ECB chief (Pablo Hernández de Cos)

**In brief:** Trump tells troops victory over Iran is "at hand"; the Macy's
Thanksgiving Day Parade is postponed for the first time in 100 years; UK net
migration falls to 77,000; 13 die in a Bogor gold-mine flood; the Dow holds
above 50,000; Germany arrests two over a synagogue plot; Kim Jong Un vows an
irreversible nuclear build-up; obituary: Duran Duran guitarist Andy Taylor, 65.

**Sport — NFL Thanksgiving thrillers:** Bears 39, Lions 35; Eagles 39,
Cowboys 38; Bills 13, Chiefs 10.

## How it works

```
python3 render.py   # renders entry.png (1024x1024)
node main.ts        # writes entry.png to /output/entry.png
```

`main.ts` copies the bundled `entry.png` byte for byte, so two runs always
produce identical output.

## License

MIT — see [LICENSE](LICENSE).
