---
name: keyword-clustering
description: Put keywords together by what people want, and decide for each group which page has to answer it, one that is there or a new one. Use it for a keyword map, or when several pages compete for the same search.
---

# Keyword clustering

A map from searches to pages. Words that look alike don't always belong together: people who want the same thing do.

## First

1. Read `get_project_context` (free). `list_projects` with the website's `domain` finds the `projectId`. The context also says whether Search Console is connected, and which reports exist.
2. This needs the pages that matter. If none are saved, propose a short list from the website (`map_website` is free) or from Search Console, check it with the person, and save it with `addKeyPages`.
3. Is the same research in the research log, from the past 30 days? Use that and say so.
4. Every answer says what it cost. This mostly costs less than $0.20.

## Steps

1. **Collect the searches.** From `list_saved_keywords`, with a tag if you have one. From `get_search_console_performance` with `dimensions: ["query","page"]` if it is connected: that shows which page Google has for which search already. From `get_ranked_keywords` for a website, or `research_keywords` for a subject.
2. **Throw away** doubles, and what needs another product or another reader.
3. **Make groups** by what somebody wants and by the kind of page that answers it. Split a group if one half wants to buy and the other half wants to know. Fewer than ten searches need no groups, only a list.
4. **Check the doubtful ones** with `get_serp_results`. If two searches show mostly the same pages, they belong on one page.
5. **Give every group a page**: one that is there, a new one, or none for now.
6. **Look for pages in each other's way.** The same search that sends people to two pages is proof, and it shows in Search Console with `["query","page"]`. Two pages that only look alike are no proof.
7. For a business with places, look at `get_local_serp_results` before you decide which searches need a page for each place.

## The report

Write it with the skill `seo-report`, and save it with `skill: "keyword-clustering"`. The title is "Keyword clustering" and the set, such as "Keyword clustering: holy water".

1. **Verdict**: the page to start with, and any pages that are in each other's way.
2. **What to do**: the three most important pages, each as a short brief.
   - facts: searches a month for the group, how many searches are in it, "New page" or its address
   - Do this: the draft of the title, the parts that go on the page, the pages that link to it
   - Why: what people want here, and why these searches belong on one page
3. **The map**: a table of all groups: Group, Main keyword, What people want, Page, Order. Mark the ones from the plan.
4. **The other pages**: for each group a few lines with the page, its parts and its other searches.
5. **In each other's way**: search, pages, and which one stays. Only with proof.
6. **How this was made**: where the searches came from. If you never saw the website's own pages, say that the pages are proposals.

In the chat, after the link, ask whether to tag the groups with `save_keywords`.

## At the end

Save new pages and their topics with `addKeyPages`, and one line: `{ "appendResearchLog": { "summary": "Keyword clustering: <set>. Verdict: <conclusion>" } }`.

## Never

- Go by the words alone. What Google shows decides.
- Change tags without asking.
