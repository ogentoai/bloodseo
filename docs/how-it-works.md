# How Blood SEO works

One program answers the browser and the agent, asks treg, reads websites, and keeps everything in files.

```
browser, agent ──▶ bloodseo ──▶ treg.to ──▶ DataForSEO, Google
                      │ ├─────▶ DataForSEO, if you have an account there
                      │ └─────▶ the website that it audits
                      ▼
                  one folder
```

## Asking

Every question goes through one door, [`src/treg.blood`](../src/treg.blood):

1. Is there an answer that is still good? Then that one is used, for free.
2. What does it cost? That amount is set aside in `open.json`, with a label for the question. If it would pass the limit of today, nothing is asked.
3. treg gets the question, the label, and a ceiling: half more than that amount, and $0.002. For two kinds of questions [it is higher](costs.md#what-blood-seo-does-to-keep-it-low).
4. What it really cost goes into `spent/2027-01.log`, the answer into `answers/`, and only then the question leaves `open.json`.

If the program stops between 3 and 4, the question is still in `open.json`. The next time it goes out with the same label, and treg gives the answer that was paid for. treg forgets a label after a day. So what is open for 20 hours goes into `spent/` as maybe paid, and what goes on by itself doesn't ask it again.

DataForSEO has no labels: who asks twice, pays twice. So for [your own account there](costs.md#your-own-account-at-dataforseo), [`src/dataforseo.blood`](../src/dataforseo.blood) remembers in `asked/` what went out, and the answer as soon as it is here. If the program stops after that, the answer comes from there, for free. If the answer never came, the question goes into `spent/` as maybe paid right away, and what goes on by itself doesn't ask it again.

What can wait goes [through the queue](../src/queue.blood), a hundred questions at a time. The numbers of the tasks are written down before anything else happens, so a check goes on where it was after a restart. treg holds the highest price for them until the first answer is there. `held.json` remembers that, and once treg knows the real price, another line in `spent/` corrects the first one.

## Reading answers

An answer of an AI comes with pictures, links to Google for every product, marks for a browser, and the same page under three addresses. [`src/plain.blood`](../src/plain.blood) makes of it what people see, and one address of every page. In answers that come right away, Google hides the addresses of pages behind its own. DataForSEO opens them if somebody needs them.

## Keeping

There is no database. Settings, projects and lists are JSON that you can read, history is a line for every check, and answers are packed. A file is written next to the old one and then takes its place, so it is never half.

```
settings.json     your key, the token of treg, your account at DataForSEO, the limit
projects.json     websites, and what is known about them
p1/               keywords, rankings, audits, AI answers, maps and reports of project 1
answers/          what treg said, to not ask it again
spent/            every cent, by month
todo/             what is being done
```

## Reading websites

The audit has [its own crawler](../src/crawl.blood). It reads `robots.txt` and the sitemaps, follows links six pages at a time, slows down when a website asks for that, and looks twice at a page that is slow or doesn't answer. It reads the character sets of old websites too. A [small reader of HTML](../src/page.blood) takes each page apart, and [32 rules](../src/issues.blood) look at the result, one page at a time and all together. On [badseo.dev](https://badseo.dev), the website full of mistakes that OpenSEO made to test crawlers, it finds every mistake that the pages say they make.

For pages that are empty without scripts it can start the Chrome of your computer.

## Security

- The pages need your key, as a cookie that only proves that the browser had it. Agents send it as a bearer token.
- What goes out with the token of treg, or with your login at DataForSEO, goes through the `curl` of your computer, and isn't in the list of programs that others can see. Blood has its own TLS too, and nobody has checked that one yet. It reads websites for the audit, where nothing is secret. Only if there is no `curl`, they go through it, and Blood SEO says so when it starts.
- Reports of your agent are shown in a box where no script runs and nothing can be loaded.

Nobody from outside has checked the security of Blood SEO yet.

## The names in the code

| File | What it does |
| --- | --- |
| `front.blood` | What every address does, and who may come in |
| `treg.blood`, `dataforseo.blood`, `queue.blood` | Asking, paying and waiting |
| `words`, `sites`, `links`, `ranks`, `minds`, `places`, `google` | Questions for one subject, and how to read the answers |
| `area`, `names`, `plain` | Which part of a website a question is about, who is named in an answer, and how people read it |
| `crawl`, `page`, `robots`, `issues`, `signs`, `browser` | The audit |
| `pages*.blood`, `charts.blood` | The pages |
| `agents.blood`, `tools_*.blood`, `reports.blood` | The tools for agents |
| `demo*.blood`, `world.blood`, `shop.blood` | The made-up shop |
