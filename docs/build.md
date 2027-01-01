# Build Blood SEO yourself

You need [Blood](https://blood-lang.org) 0.0.28 and Clang 18 or newer. On a Mac, use the one from Homebrew: `export BLOOD_CC=$(brew --prefix llvm)/bin/clang`.

```bash
blood test
blood build -o bloodseo --opt z --lto full
```

## Check it

```bash
python3 bench/parity.py ./bloodseo   # all tools next to OpenSEO's, each of them called, and every page
python3 bench/live.py ./bloodseo     # with a treg that loses answers, while the program is killed
```

Both take less than a minute, need nothing but Python, and nothing leaves your computer. They run after every change, on Linux and on a Mac.

To compare with a newer OpenSEO, take its tools from a copy of its code:

```bash
git clone --depth 1 https://github.com/every-app/open-seo
cd tools && npm install && node openseo.mjs ../open-seo
```

## Try the real mode without paying

The demo answers questions in the way of treg too, so you can try it without an account: start it, and let another Blood SEO ask it. For real data, put the token of treg or your DataForSEO login and password on the page **Set up**, or pass them as environment variables.

```bash
./bloodseo demo --port 7779 &
TREG_URL=http://localhost:7779 TREG_API_TOKEN=x ./bloodseo
```

`TREG_URL` is also for a treg of your own.

## Change the pages and the skills

The style, the scripts, the tools and the skills are in [`web`](../web) and [`skills`](../skills). After a change, put them in the program:

```bash
cd tools && npm install && node assets.mjs
```

`node docs.mjs` writes the list of tools in these docs, and `node pictures.mjs ../bloodseo` takes the pictures.

## The film

[`film`](../film) makes it: the drawings, the blood and the sound. It needs Node, ffmpeg, and Python with numpy, scipy and Pillow. First take the pictures from a running demo, with the key that it shows:

```bash
cd film && npm install
node shoot.mjs http://localhost:7778 key_… && node name.mjs && python3 blood.py all
node timing.mjs > timing.json && python3 sound.py
node render.mjs film.mp4 5 9
```

`python3 sound.py x` and `FILM=x node render.mjs post.mp4 5 9` make the one for a post, which begins with the comparison.

## Next to OpenSEO

The table in the README is from 31 December 2026, on a Mac with an M1 Max. OpenSEO 0.1.38 ran as [its Docker guide](https://github.com/every-app/open-seo/blob/main/docs/SELF_HOSTING_DOCKER.md) says, with `deploy/standalone/compose.yaml` and its telemetry off.

- **Download**: the packed layers of its three images for ARM, 121 + 109 + 29 MB. For Blood SEO it is the packed program.
- **Runs as**: what still runs a minute after the start.
- **Memory**: `docker stats` after a minute without visitors, 834 to 897 MB in a few looks. For Blood SEO it is what `ps` says after 20 seconds.
- **Ready**: from `docker compose up`, with the images there already, until the first page answers. For Blood SEO the median of five starts.
