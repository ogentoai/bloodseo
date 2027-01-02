# What it costs

Blood SEO is free. The data isn't: it comes from [DataForSEO](https://dataforseo.com), and [treg.to](https://treg.to) sells it by the question, for DataForSEO's own prices. A new account at treg starts with $1, and there is nothing to pay by the month.

## Prices

| Question | Price |
| --- | --- |
| Ideas around a keyword, 150 of them | $0.051 |
| The same in a small country, such as Iceland | $0.09 |
| Searches a month, difficulty and intent of 700 keywords | $0.096 |
| The same for one city, up to 700 keywords | $0.09 more |
| What Google shows for a keyword right now, 10 results | $0.002 to $0.006 |
| Your place for a keyword, 10 results | $0.0006 to $0.0012 |
| Your place for a keyword, 30 results | $0.0018 to $0.0024 |
| Your place for a keyword, 100 results | $0.0060 to $0.0066 |
| What a website is found for, with its visits | $0.036 |
| Its best pages | $0.024 |
| Who links to a website, now and in the past year | $0.075 |
| ChatGPT, Gemini or Google's AI Mode, right now | $0.004 |
| The same through the queue, for checks at night | $0.0012 |
| Google's AI Overviews, right now and through the queue | up to $0.006 and $0.0018 |
| Perplexity | about $0.006 |
| Claude | about $0.05 |
| Google Maps from one point | $0.0006 |
| Your business on Google Maps, by its name | $0.002 |
| The latest 50 reviews of a business | $0.0075 |
| Speed of a page with Lighthouse, on a phone and a computer | $0.01 |
| Audits, Search Console, Analytics, reading pages | nothing |

These are the prices of 2 January 2027. treg decides about them, and says what was really paid. That amount is what you see on the page **Costs**.

## What we really paid

On 2 January 2027 we tried nearly everything with a new account at treg: 61 questions, most of them about one coffee roaster. Blood SEO said that they would cost $0.98 together, and treg took $0.90. Of those questions, 45 cost what it said, to within one percent, 15 cost less, and one cost more. Some of them:

| We asked | Blood SEO said | treg took |
| --- | --- | --- |
| A first look at a website: its visits, keywords, competitors and links | $0.076 | $0.076 |
| Its past year in Google | $0.136 | $0.134 |
| What a competitor is found for and it isn't | $0.024 | $0.024 |
| Ideas around a keyword | $0.032 | $0.032 |
| Its places for 3 keywords, on a phone and on a computer | $0.0144 | $0.0108 |
| Its place on Google Maps from 9 points | $0.0054 | $0.0054 |
| One question to ChatGPT, Gemini, AI Overviews and AI Mode, through the queue | $0.0054 | $0.0048 |
| One question to Claude | $0.030 | $0.049 |
| Finding people by what they do | $0.050 | $0.007 |
| Data out of a page | $0.020 | $0.0097 |

Claude was the one that cost more, so version 0.1.2 says $0.05. We also sent two questions again with the label of the first time, as Blood SEO does when an answer gets lost. treg gave the same answers and took nothing.

## What Blood SEO does to keep it low

- **Nothing costs money by surprise.** Only a red button does, and its price is on it. While you fill in a form, that price follows. If it costs more after all when you press, nothing is asked, and you see the new price first. Opening a page never asks anything.
- **There is a limit for every day**, $5 until you change it on the page **Costs**. It is for you, your agents and everything on a schedule. Questions that are still open count too.
- **An answer is kept**, so the same question again is free: a day for results in Google, a week for websites and links, and a month for keywords.
- **The queue does what can wait.** Rankings, maps and AI questions on a schedule cost less than a third there, and take a few minutes.
- **treg gets a ceiling with every question**: half more than we expect, and $0.002. If treg thinks that it will cost more than that, it doesn't ask. Two questions have a higher one, because their price depends on the answer: $0.10 for Claude, and $0.055 for data out of a page.
- **What is left over comes back.** For a question in the queue, treg holds the highest price, and takes less if it cost less. Blood SEO looks a few minutes later, and corrects the page **Costs**.
- **With treg, an answer that gets lost isn't paid twice.** Every question has a label. If the line breaks or the program stops halfway, it asks again with the same label, and treg gives the answer that you paid for. What was going on by itself does that by itself. Something that you asked yourself, you ask again within 20 hours: after that treg forgets the label. Until then it is on the page **Costs** as maybe paid. If treg is gone for longer than that, nothing asks it again without you. [A script](../bench/live.py) loses one answer in twenty and kills the program seven times, and in the end every question was paid once.
- **The audit is its own.** It reads websites from your computer, so nobody charges for it.

## Your own account at DataForSEO

treg gets most of its data from DataForSEO. If you have an account there, Blood SEO can ask DataForSEO itself, for the same prices. You don't need one: DataForSEO wants at least $50 when you add money, and treg starts with $1.

On the page **Set up**, open **I have an account at DataForSEO**, and paste the login and the API password from [API Access](https://app.dataforseo.com/api-access). You can also start Blood SEO with `DATAFORSEO_LOGIN` and `DATAFORSEO_PASSWORD`, or with the `DATAFORSEO_API_KEY` that you have for OpenSEO.

- **treg does the rest**: Search Console, Analytics, searching the web, companies, people, brands, and data out of a page. Without a token of treg, only those don't work.
- **An answer that gets lost may be paid for nothing.** treg gives it again, and DataForSEO doesn't. So Blood SEO never asks it again by itself, and puts it on the page **Costs** as maybe paid. If you press the button again, you pay again.
- **There is no ceiling for one question**, because DataForSEO doesn't have that. The price on the button and the limit of a day work the same.
- **What DataForSEO gives back**, such as for an AI answer that Google didn't show, isn't in the list of costs. It is in the amount that is left, and that is on the page too.

Nobody has tried this with a real account yet. We do know that DataForSEO has every address that we ask, and that it gets the same questions as through treg. If something is wrong, [tell us](https://github.com/ogentoai/bloodseo/issues).

## Good to know

- **Claude has no fixed price.** treg says that half of its answers cost less than $0.025, one in ten more than $0.056, and that the dearest was $0.29. Blood SEO puts $0.10 aside for it, so with Claude a day can end a little over your limit. In small that goes for every question whose price depends on the answer: treg checks the ceiling against what it expects, and not against the bill.
- A keyword that was found the last time and is gone all of a sudden is looked up a second time, to be sure. That costs the same again, so the button has two prices: the usual one, and the most that it can be.
- Google hides the addresses of pages in answers that come right away, and shows only where they begin. In your browser the links work. For your agent they can be opened first, for $0.001 for every 100 addresses. Answers from the queue have them already.
- A keyword with something like `site:` in it costs five times as much. DataForSEO asks that, and the price on the button knows it.
- Tools for agents that say "credits" mean thousandths of a dollar, because OpenSEO's tools have inputs with that name.
