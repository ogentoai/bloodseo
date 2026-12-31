---
name: keyword-research
description: Find what people search for around a subject, see which of it a website can win, and write down which pages to make or improve. Use it for keyword research, content ideas, or the question what to be found for.
---

# Keyword research

From a few subjects to a short plan: which pages to make or improve, and which searches belong on each.

## First

1. Read `get_project_context` (free). `list_projects` with the website's `domain` finds the `projectId`. The context also says whether Search Console is connected, and which reports exist.
2. This needs `business_overview` and `current_goal`. If one is empty, work it out from the website, check it with the person in one question, and save it with `update_project_context`.
3. Is the same research in the research log, from the past 30 days? Use that and say so.
4. Every answer says what it cost. Research like this costs $0.15 to $0.50. Say so before you start.
5. If it isn't clear for which country and language it is, ask. The numbers are different everywhere.

## Steps

1. **What is nearly there.** If Search Console is connected, start with `get_search_console_performance` and `minPosition: 5, maxPosition: 20, minImpressions: 50`. Those searches show the website already, and moving up is less work than starting. Give them their numbers with `get_keyword_metrics`. No Search Console? `get_ranked_keywords` shows about the same, as an estimate.
2. **What else there is.** `research_keywords` with one to five subjects, 150 results each. `get_suggested_keywords` proposes subjects for free. For one city, find its name with `search_serp_locations` and pass it as `locationName`: then the searches are local, while the ideas and the difficulty stay those of the country.
3. **Throw away** what doesn't fit the business, what is said twice, names of others, and people who want something else.
4. **Choose by what can be won**, not by the highest number. It fits what the business sells. It is clear what the person wants. The difficulty fits a website of this weight. The first page of Google has pages in it that this website can beat.
5. **Look at the first page of Google** with `get_serp_results` for the few that decide the plan. If Google shows shops and you planned a guide, change the plan.
6. **For a business with a door**, also look at `get_local_serp_results` around it. The map can matter more than the links.
7. **Put searches together that belong on one page.** For a long list use `keyword-clustering`.

## The report

Write it with the skill `seo-report`, and save it with `skill: "keyword-research"`. The title is "Keyword research" and the subject, such as "Keyword research: wooden stakes".

1. **Verdict**: the best subject, and why this website can win it now.
2. **What to do**: at most three pages to make or improve, the best chance first. A part is about a page with all its searches, never about one search.
   - facts: searches a month for the page with close variants counted once, the difficulty of the main one, the place now
   - Do this: the page or its new address, a draft of the title, and the other searches as parts of the page
   - Why: who is on the first page of Google now, with what kind of page, and why there is room
3. **The list**: every search worth keeping, by the page that it belongs to: Keyword, Searches a month, Difficulty, Page. Mark the main ones. One line above it says how to use it.
4. **Left out**: only what the reader would miss, with the reason.
5. **How this was made**: which tools said what, for which country, and what nobody could find out.

In the chat, after the link, ask whether to save the keywords with `save_keywords`, or to follow them with a rank tracker.

## At the end

Save with `update_project_context` what stays true: competitors that you kept seeing with `addCompetitors`, the pages of the plan with `addKeyPages`, and one line: `{ "appendResearchLog": { "summary": "Keyword research: <subject, country>. Verdict: <conclusion>" } }`.

## Never

- Make up a number. If a tool doesn't know it, write "unknown".
- Save keywords without asking.
