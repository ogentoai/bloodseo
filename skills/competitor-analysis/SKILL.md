---
name: competitor-analysis
description: Take one competitor apart - what it is found for, which pages bring it visitors, who links to it, and where it can be beaten. Use it when somebody names a competitor.
---

# Competitor analysis

One competitor, close enough to decide what to learn from it, what to leave alone, and where to win. If you don't know who the competitors are, start with `competitive-landscape`.

## First

1. Read `get_project_context` (free). `list_projects` with the website's `domain` finds the `projectId`. It may say already what was found out about this competitor.
2. Save the competitor with `addCompetitors` if it isn't there, and ask whether there are others that matter.
3. Is the same research in the research log, from the past 30 days? Use that and say so.
4. Every answer says what it cost. This costs $0.15 to $0.40. Say so before you start.

## Steps

1. **How big**: `get_domain_overview` for the competitor, and for the website itself. If Search Console is connected, use that for the website: it is measured, and the other is an estimate.
2. **What brings visitors**: `get_ranked_keywords` with `maxRank: 20`, a `minSearchVolume`, and `excludeBrandTerms`. People who type its name don't look for anybody else.
3. **Is it really a competitor?** `find_serp_competitors` shows how often it is found for the searches that matter here.
4. **Put its searches in groups**: products, comparisons, tools and templates, guides, its own name, places.
5. **Read its best pages** with `scrape_page` (free), and see what else it writes with `map_website` and a `search`. Never say what a page is like without reading it. A list of searches doesn't tell you.
6. **Links**: `get_backlinks_overview`, above all if its pages aren't better and still are higher.
7. **Next to each other**: `get_serp_results` for the searches that decide.
8. **On the map**: for a business with a door, `get_local_serp_results` around it. A big website says nothing about the map.

## The report

Write it with the skill `seo-report`, and save it with `skill: "competitor-analysis"`. The title is "Competitor analysis" and the website, such as "Competitor analysis: stakesandmore.example".

1. **Verdict**: where you can win, and what works for them.
2. **What to do**: at most three openings, the easiest to win first.
   - facts: searches a month, their place, your place or "no page"
   - Do this: the page to make or improve, and the angle that answers the question better
   - Why: the weak spot, and for each reason whether you saw it on the page or think so because of the searches
3. **Side by side**: visits (est.), keywords and websites that link, for them and for you. One line above it says what the difference means.
4. **Their subjects**: Subject, Examples, Searches a month, Do you compete? Mark the ones from the plan.
5. **What they do well**: What, How you know, What it means for you. Each ends in a decision: match it, beat it or leave it.
6. **How this was made**: which tools said what, and what you read yourself.

## At the end

Save what you learned about them in the note of `addCompetitors`, and one line: `{ "appendResearchLog": { "summary": "Competitor analysis: <website>. Verdict: <conclusion>" } }`.

## Never

- Advise to copy a page. Advise a better answer to the same question.
- Want all their searches. Most don't fit this business.
