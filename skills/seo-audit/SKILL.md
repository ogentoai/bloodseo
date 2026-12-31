---
name: seo-audit
description: Audit a website, look for the few changes that would bring the most visitors who matter, and write a short report about them. Use it for an SEO audit, a review of a website, or the question what to do first.
---

# SEO audit

Look at a lot, recommend a little. The report leads with one to three changes that bring clearly more of the right visitors, or that stop a real loss, and somebody who never did SEO can carry them out.

For one competitor use `competitor-analysis`, and for a whole market `competitive-landscape`.

## First

1. Read `get_project_context` (free). `list_projects` with the website's `domain` finds the `projectId`, and `create_project` makes one. The context also says whether Search Console and Analytics are connected, and which reports exist.
2. This needs `business_overview`. If it is empty, work it out from the website, check it with the person in one question, and save it with `update_project_context`.
3. Is the same research in the research log, from the past 30 days? Use that and say so. A place in Google that decides a recommendation is always looked up again.
4. Every answer says what it cost. An audit like this costs $0.20 to $0.60. Say so before you start.

## Tools

- `run_site_audit`, then `get_audit_status`, `get_audit_issues` and `get_audit_pages`: free, and mostly done within a minute. Only ask for `runLighthouse` if speed is the question. `get_audit_lighthouse` reads that.
- `get_domain_overview` and `get_backlinks_overview`: to get your bearings. These visits are estimates, nobody measured them.
- `get_ranked_keywords`: which searches bring which pages visitors. Ask it once for the website, and with `scope: "exact_url"` for the pages that you compare. A page that isn't in a short list can still be found for something.
- `get_search_console_performance`: Google's own clicks and impressions, if it is connected. It shows whether nobody sees a page, or nobody clicks. `get_search_opportunities` gives the pages that are nearly there. Free.
- `get_serp_results`: the live look behind every place that you name. Take `depth: 20`. A page that isn't there is "not in the first 20 results". A lookup that failed says nothing.
- `get_keyword_metrics` and `research_keywords`: how much a page can win.
- `scrape_page`: read the page itself, and the ones above it in Google. Free.

## Steps

### 1. Get your bearings

Start the audit. While it runs, look at the overview, the links and the keywords, and write down which kinds of pages there are: products, prices, comparisons, tools, guides, places, whatever this website has.

If the audit reads one page or none, find out why before anything else: a certificate, an error, a wall against robots, or a domain that moved. A dead domain with a living successor changes the whole advice.

### 2. Look into every kind of page that could bring customers

Read two pages of each kind: the one that does best and one that does badly or average. Ask of each: what does somebody who searches for this want to know, and does the page say it, with facts of its own? Or does it put another name in the same text? Compare it with what the first results in Google offer.

If two pages of the same kind do very differently, find out why. The one that does well is something to protect, not to rewrite.

For every page that you may name, check the status, the canonical, whether it is kept out of Google, and how visitors get there.

Look up the searches live before you choose, not after you wrote: the main one and the variants that buyers use. If two lookups differ, name both. That is a difference within a day and no trend.

### 3. Make a list before you decide

Write five to ten candidates in your notes, of at least three different kinds:

- a page that is there and brings less than it could
- something that people search for and no page answers
- a page that does well and needs protection
- something that keeps pages from being found, and costs visits
- a next step that visitors miss

Give each: the pages, what you saw, the proof (searches a month, place, date), the change, who searches for it and why they matter, what it can bring, how much work it is, and what you don't know. If one more lookup could change the order, do that lookup.

### 4. Choose

Take the change that repairs a proven problem for people who may become customers. More searches with a weaker explanation don't win by themselves. Something that really keeps the website out of Google, or a loss that you can measure, goes first.

None of these is a reason by itself: one search with a high number, an easy repair, a warning of the audit, or the visits that a first place would bring.

Every candidate ends in the plan or in the table of what else you looked at, with a real reason. "Later" is no reason. "A quarter of the searches, and the page is seventh already" is one.

### 5. Say honestly what it brings

- Name how: a new place in Google, a higher one, or more clicks at the same one.
- Count close variants of a search once. They are the same people.
- Searches are not visits. If you calculate visits, show the share that you assumed, and call it a scenario.
- Never make up how many visitors buy something.
- No number? Then say which way it goes and why: "third already, so there is little to win".

### 6. Let somebody argue with it

Before you write the page, give the draft to a second agent if you can start one, or read it again as a stranger. The question: why isn't the best candidate that you dropped the first one? Does the report answer that? Is the proof for the first recommendation in there? Are dates, countries and places right?

## The report

Write it with the skill `seo-report`, and save it with `skill: "seo-audit"`. The title is "SEO audit".

1. **Verdict**: the first change, and what it brings.
2. **What to do**: one to three changes, the most important one first.
3. **The parts**, one for each change:
   - facts: searches a month (est.), the place now ("#10", "not in the first 20"), and the size of the work ("one page")
   - Do this: the page, the new title, the parts that go on it, the pages that have to link to it
   - Why: what is missing, who searches for it, what it can bring, what you don't know
4. **What else we looked at**: a table with Opportunity, What we found, Decision. Start with the best one that you dropped.
5. **What the audit found**: the serious problems with their pages, in one table. Leave out what hurts nobody.
6. **How this was made**: which tools said what, what you checked yourself, and what nobody could find out. The searches that you looked up go in a closed `<details>`, each with country, date and place.

If nothing is worth doing, say what works, and when to look again.

## At the end

Save with `update_project_context` what stays true: a better `business_overview`, the pages of the report with `addKeyPages`, and one line: `{ "appendResearchLog": { "summary": "SEO audit: <website>. Verdict: <conclusion>" } }`.

## Never

- Say that something you saw is the cause. The same text, a warning and a low place next to each other prove nothing.
- Treat a missing number as a problem. "No data" is what it is.
- Use words like "critical" where it isn't.
