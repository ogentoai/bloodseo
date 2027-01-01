# What it costs

Blood SEO is free. The data isn't: it comes from [DataForSEO](https://dataforseo.com), and [treg.to](https://treg.to) sells it by the question, without adding anything to the price, it says. A new account at treg starts with $1, and there is nothing to pay by the month.

## Prices

| Question | Price |
| --- | --- |
| Ideas around a keyword, 150 of them | $0.051 |
| The same in a small country, such as Iceland | $0.09 |
| Searches a month, difficulty and intent of 700 keywords | $0.096 |
| The same for one city, up to 700 keywords | $0.09 more |
| What Google shows for a keyword right now, 10 results | $0.006 |
| Your place for a keyword, 10 results | $0.0012 |
| Your place for a keyword, 30 results | $0.0024 |
| Your place for a keyword, 100 results | $0.0066 |
| What a website is found for, with its visits | $0.036 |
| Its best pages | $0.024 |
| Who links to a website, now and in the past year | $0.075 |
| ChatGPT, Gemini or Google's AI Mode, right now | $0.004 |
| The same through the queue, for checks at night | $0.0012 |
| Google's AI Overviews, right now and through the queue | $0.006 and $0.0018 |
| Perplexity | about $0.006 |
| Claude | about $0.025 |
| Google Maps from one point | $0.0006 |
| The latest 50 reviews of a business | $0.0075 |
| Speed of a page with Lighthouse, on a phone and a computer | $0.01 |
| Audits, Search Console, Analytics, reading pages | nothing |

These are the prices of 31 December 2026. treg decides about them, and its answer says what was really paid. That amount is what you see on the page **Costs**.

## What Blood SEO does to keep it low

- **Nothing costs money by surprise.** Only a red button does, and its price is on it. While you fill in a form, that price follows. If it costs more after all when you press, nothing is asked, and you see the new price first. Opening a page never asks anything.
- **There is a limit for every day**, $5 until you change it on the page **Costs**. It is for you, your agents and everything on a schedule. Questions that are still open count too.
- **An answer is kept**, so the same question again is free: a day for results in Google, a week for websites and links, and a month for keywords.
- **The queue does what can wait.** Rankings, maps and AI questions on a schedule cost less than a third there, and take a few minutes.
- **treg gets a ceiling with every question**: half more than we expect, and $0.002. If treg thinks that it will cost more than that, it doesn't ask.
- **An answer that gets lost isn't paid twice.** Every question has a label. If the line breaks or the program stops halfway, it asks again with the same label, and treg gives the answer that you paid for. What was going on by itself does that by itself. Something that you asked yourself, you ask again within 20 hours: after that treg forgets the label. Until then it is on the page **Costs** as maybe paid. If treg is gone for longer than that, nothing asks it again without you. [A script](../bench/live.py) loses one answer in twenty and kills the program seven times, and in the end every question was paid once.
- **The audit is its own.** It reads websites from your computer, so nobody charges for it.

## Direct DataForSEO

You can also use your own account at [DataForSEO](https://dataforseo.com) instead of treg. On the page **Set up**, paste your API login and password, or start with `BLOODSEO_PROVIDER=dataforseo DATAFORSEO_LOGIN=... DATAFORSEO_PASSWORD=...`. The prices above are the same, and there is no markup and no balance API, so the page **Costs** shows no balance number. There is no idempotent replay either: if the line breaks in the middle of a question, Blood SEO's ledger still keeps local answers and marks open questions as maybe paid, but DataForSEO cannot give back an answer that it already billed. Google Search Console, Google Analytics and the research routes still need treg.

## Good to know

- **Claude has no fixed price.** It is mostly about $0.025, and now and then up to $0.30. Blood SEO puts $0.06 aside for it, so with Claude a day can end a little over your limit. In small that goes for every question whose price depends on the answer: treg checks the ceiling against what it expects, and not against the bill.
- A keyword that was found the last time and is gone all of a sudden is looked up a second time, to be sure. That costs the same again, so the button has two prices: the usual one, and the most that it can be.
- A keyword with something like `site:` in it costs five times as much. DataForSEO asks that, and the price on the button knows it.
- Tools for agents that say "credits" mean thousandths of a dollar, because OpenSEO's tools have inputs with that name.
