---
name: competitive-landscape
description: See who wins the searches of a whole market, with what kind of pages, and where there is room. Use it when somebody asks who their competitors in Google are, or whether a market can still be entered.
---

# Competitive landscape

Who wins this market in Google, with what, and where is the room? For one website use `competitor-analysis`.

## First

1. Read `get_project_context` (free). `list_projects` with the website's `domain` finds the `projectId`. Saved competitors are where you start.
2. This needs competitors. If none are saved, propose some from `find_serp_competitors`, check them with the person, and save them with `addCompetitors`.
3. Is the same research in the research log, from the past 30 days? Use that and say so.
4. Every answer says what it cost. This costs $0.30 to $0.80, by how many websites you look at. Say so before you start.

## Steps

1. **Choose 5 to 10 searches that stand for the market.** Mix them: people who want to know, to compare and to buy. `research_keywords` helps, and `get_keyword_metrics` gives their numbers.
2. **See who keeps coming back.** `find_serp_competitors` counts it for all of them at once. `get_serp_results` shows the pages themselves, for at most ten searches in a call.
3. **Say what each one is**: a direct competitor, a magazine, a marketplace or directory, a forum, or a manual. Somebody who competes in Google doesn't always sell the same.
4. **Look closer at the three to five strongest**: `get_domain_overview` for the size, `get_ranked_keywords` for what brings them visitors, `get_backlinks_overview` if links seem to explain it.
5. **The website itself**: use Search Console if it is connected. That is measured, and the rest is estimated.
6. **For a market with places**, look at `search_local_businesses` and `get_local_serp_results` too. Who wins the map is often somebody else.
7. **Find the pattern**: which kinds of pages win, about which subjects, and what nobody answers well.

## The report

Write it with the skill `seo-report`, and save it with `skill: "competitive-landscape"`. The title is "Competitive landscape" and the market, such as "Competitive landscape: vampire hunting".

1. **Verdict**: the best place to compete, who leads, and what stands in the way.
2. **What to do**: at most three openings.
   - facts: searches a month for the subject, who has it now, where this website is
   - Do this: the page or pages to make, and which skill to use next for it
   - Why: what the winners there have in common, and why there is still room
3. **Who wins**: Website, What it is, Visits a month (est.), Subjects it wins, What it leaves open.
4. **Openings**: Subject, Searches a month, Who has it now. Mark the ones from the plan. Bars help if a few subjects are most of the market.
5. **How this was made**: the searches that you used. With so few, say that it points a direction.

## At the end

Save every competitor that you are sure of with `addCompetitors` and a line about why, take away the ones that you added and don't belong with `removeCompetitors`, and one line: `{ "appendResearchLog": { "summary": "Competitive landscape: <market>. Verdict: <conclusion>" } }`.
