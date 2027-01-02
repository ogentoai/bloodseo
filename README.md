# <img align="absmiddle" width="40" alt="" src="web/icon.svg"> Blood SEO

> The open source alternative to Semrush and Ahrefs that is one program and a 3 MB download. Written in [Blood](https://blood-lang.org).

Blood SEO is [OpenSEO](https://github.com/every-app/open-seo), rebuilt. It has the same workflows, and the same 106 tools and 12 skills for AI agents. Its data comes from [treg.to](https://treg.to), where you pay cents for what you ask, and nothing by the month. [Your own account at DataForSEO](docs/costs.md#your-own-account-at-dataforseo) works too.

- Find out what people search for, and which of it you can win.
- Follow your places in Google, and see who stands above you.
- See what your competitors are found for, and who links to them.
- Look for 32 kinds of mistakes in any website, for free.
- Read what ChatGPT, Gemini, Claude, Perplexity and Google's AI say about you.
- See how you do on Google Maps, from every corner of your town.

[![Watch the film: Blood SEO, in blood](docs/play.jpg)](https://ogentoai.github.io/bloodseo/)

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/overview-dark.png"><img src="docs/overview.png" alt="The overview of a made-up shop. Its places in Google are drips of blood: the shorter a drip, the higher the shop"></picture>

> All-in-one SEO tool for you and your AI agent. [Connect your agent](docs/ai-agents.md) and ask:

- "Audit my website, and tell me what to repair first."
- "Which keywords can we win? Follow them every week."
- "Why does ChatGPT recommend our competitor, and what can we do about it?"

> It's 100% yours.

- One program and one folder, on your own machine.
- Only a red button costs money, and its price is on it. You say how much it may spend in a day.
- With treg, an answer that gets lost on the way isn't paid twice, also if the program stops halfway.

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/ai-dark.png"><img src="docs/ai.png" alt="Six tubes of blood, one for each AI, that show how often it names the shop"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/map-dark.png"><img src="docs/map.png" alt="A map as 49 drops of blood around the shop, each with its place on Google Maps from there"></picture>

## What it takes

| | Blood SEO | OpenSEO on your own server |
| --- | --- | --- |
| Download | **3 MB** | 259 MB |
| Runs as | **1 process** | 4 containers |
| Memory when nothing happens | **6 MB** | 830 MB |
| Ready after | **0.03 s** | 14 s |

OpenSEO as its Docker guide installs it, version 0.1.38, on the same Mac. It also does things that Blood SEO doesn't, such as accounts for a team. [How we measured](docs/build.md#next-to-openseo)

## Install

```bash
curl -fsSL https://raw.githubusercontent.com/ogentoai/bloodseo/main/install.sh | sh
./bloodseo demo
```

This opens a made-up shop for vampire hunters, where you can press every button without paying. For your own website:

1. Run `./bloodseo` and open the address that it shows.
2. Make an account at [treg.to](https://treg.to), and paste its API key on the page **Set up**. A new account starts with $1. If you have an account at DataForSEO, [use that](docs/costs.md#your-own-account-at-dataforseo).
3. Type your website, and press the first red button.

It runs on Macs with Apple silicon and macOS 15, and on Linux with glibc 2.34, such as Ubuntu 22.04 and Debian 12, or newer. For a team or for checks at night, put it [on a server](docs/server.md). There is a [Dockerfile](Dockerfile) too.

> **Blood SEO is new.** Version 0.1.2 came out on 2 January 2027, and Blood itself is still in early development. We tested it with a real account at treg: 61 questions of nearly every kind, for $0.90 together. [What each of them cost](docs/costs.md#what-we-really-paid). Search Console, Google Analytics and an account of your own at DataForSEO still have to be tried with a real account, and nobody from outside has checked its security yet.

## What it costs

Blood SEO is free. You pay treg for what you ask, or DataForSEO, for the same prices:

| You ask | You pay |
| --- | --- |
| 150 ideas around a keyword, with searches a month, difficulty and price | $0.05 |
| Your place for 100 keywords, among the first 30 results on phones | $0.18 to $0.24 |
| What a competitor is found for, with its visits | $0.04 |
| Who links to a website, now and in the past year | $0.08 |
| What ChatGPT answers to 100 questions of your customers, on a schedule | $0.12 |
| Your place on Google Maps from 25 points around you | $0.015 |
| An audit of a whole website | nothing |
| What Search Console and Google Analytics know about you | nothing |

[All prices, and how Blood SEO keeps them low](docs/costs.md)

## Compatible with OpenSEO

After every change, [a script](bench/parity.py) compares all 106 tools and their inputs with OpenSEO 0.1.38, calls each of them, and opens every page. A few inputs have no effect here, such as a choice of provider, and their text says so. [Another one](bench/live.py) works with a treg and a DataForSEO that lose answers, and kills the program in the middle of its work, to see that it pays nothing twice by itself.

| OpenSEO feature | Blood SEO |
| --- | --- |
| Keyword research (ideas, searches a month, difficulty, intent, price, trend) | 🩸&nbsp;Supported |
| Keywords and results in one city | 🩸&nbsp;Supported |
| Saved keywords and tags | 🩸&nbsp;Supported |
| Live Google results | 🩸&nbsp;Supported |
| Rank tracking (phone and computer, cities, schedules, competitors, history) | 🩸&nbsp;Supported |
| Competitor insights (visits, keywords, pages, gaps) | 🩸&nbsp;Supported |
| Backlinks (websites, pages, words, new and lost, broken) | 🩸&nbsp;Supported |
| Site audits (the same 32 checks, robots.txt, sitemaps, pages that need scripts, every week or month) | 🩸&nbsp;Supported |
| Lighthouse | 🩸&nbsp;Supported |
| AI visibility (ChatGPT, Gemini, AI Overviews, AI Mode, Perplexity, Claude) | 🩸&nbsp;Supported |
| Prompt research, and asking something once | 🩸&nbsp;Supported |
| Local SEO (profile, reviews, questions, posts, categories, rank grid) | 🩸&nbsp;Supported |
| [Search Console](docs/google.md) | 🩸&nbsp;Supported |
| [Google Analytics](docs/google.md) | 🩸&nbsp;Supported |
| IndexNow | 🩸&nbsp;Supported |
| Web research (search, read and crawl pages, news, jobs, companies, people) | 🩸&nbsp;Supported |
| Reports, templates, and sharing with a link | 🩸&nbsp;Supported |
| Project context for agents | 🩸&nbsp;Supported |
| [Agent tools (MCP)](docs/tools.md), all 106 | 🩸&nbsp;Supported |
| [Agent skills](skills), all 12 | 🩸&nbsp;Supported |
| treg.to | 🩸&nbsp;Supported |
| [Your own account at DataForSEO](docs/costs.md#your-own-account-at-dataforseo) | 🩸&nbsp;Supported |

OpenSEO also has a hosted version, accounts for a team, notices, a chat with an agent inside the app, and data from other places, such as Moz. [All differences](docs/differences.md)

## Docs

- [Look around](docs/tour.md)
- [Connect an AI agent](docs/ai-agents.md)
- [All 106 tools](docs/tools.md)
- [What it costs](docs/costs.md)
- [Connect Search Console and Google Analytics](docs/google.md)
- [Run Blood SEO on a server](docs/server.md)
- [What is different from OpenSEO](docs/differences.md)
- [See how Blood SEO works](docs/how-it-works.md)
- [Build Blood SEO yourself](docs/build.md)

## Thanks to OpenSEO

[OpenSEO](https://github.com/every-app/open-seo) by Ben Senescu found out what an SEO tool for people and agents needs, and leaves out the rest. The names and inputs of the tools come from it, and the skills are adapted from its skills, under the MIT license. Blood SEO isn't made by OpenSEO, by treg, or by DataForSEO, whose data treg passes on. See [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md).

Its sister is [Bloodstat](https://github.com/ogentoai/bloodstat), the PostHog alternative in one program.

## License

[MIT](LICENSE), by [Ogento](https://ogento.ai)
