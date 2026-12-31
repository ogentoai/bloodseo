---
name: local-seo
description: Find out why a business is found on Google Maps or not, next to the businesses around it, and what to repair first in its profile. Use it for a shop, a practice, a restaurant, or anybody who works in an area.
---

# Local SEO

Is this business found on the map by people around it, and if not, what comes first? For searches in a whole country use `keyword-research` or `competitor-analysis`.

## First

1. Read `get_project_context` (free). `list_projects` with the website's `domain` finds the `projectId`.
2. This needs `business_overview`. If it is empty, work out from the website what the business does and where, check it with the person in one question, and save it with `update_project_context`.
3. Is the same research in the research log, from the past 30 days? Use that and say so.
4. Ask for one to three things that customers really search for, such as "emergency plumber". Not the name of the business.
5. Every answer says what it cost. With one grid of 25 points this costs about $0.15. Say so before you start.

## Tools

- `search_local_businesses`: businesses around a point, with category, rating, number of reviews, website, whether the profile is claimed, and the `cid`. With the name as `query` and a wide circle it finds all places of a chain at once.
- `get_local_serp_results`: what the map shows for a search from a point.
- `get_business_profile`: everything about one business, with its hours. Use the `cid`. Names get mixed up.
- `get_business_reviews`: the latest reviews, and what the owner wrote back. If it says pending, ask the same again in a minute. You don't pay twice.
- `get_local_rank_grid`: the place on the map from 9 or 25 points around the business, and who is first at each.
- `get_google_business_questions` and `get_business_updates`: questions and posts on the profile.
- `get_local_rank_tracker`: what this project follows already. Free.

## Steps

1. **Find the business** and note its `cid` and where it is. More than one place? Then it is a chain: make a table of all of them, and look closely at five at most. Ask which ones.
2. **Look at the map** with `get_local_serp_results` for the main search. Note the first three to five.
3. **Put it next to the two best**: main category, other categories, number of reviews, rating, hours, photos, claimed or not, and where its website link goes. That link belongs to the page of this place, not to the first page.
4. **Read the reviews** of this business and of the best one: how many, how recent, what people complain about, how many got an answer.
5. **Draw the grid** with `get_local_rank_grid`, for every search that matters. It shows whether the business is only found at its own door, and who wins where it isn't.
6. **Questions and posts** only matter once the profile is as good as the others.
7. **Put it in order.** A wrong category or a profile that nobody claimed comes before everything else. How often you post comes last.

## The report

Write it with the skill `seo-report`, and save it with `skill: "local-seo"`. The title is "Local SEO", with the place behind it if the business has several.

1. **Verdict**: how it stands next to the best one, and the one thing to repair.
2. **What to do**: that one first, then two others at most.
   - facts: the number of this business next to the best one ("38 reviews, they have 212"), and the grid ("in the first three at 4 of 9 points")
   - Do this: the exact setting in the Google Business Profile, and what to put there
   - Why: what the comparison and the grid show
3. **Next to the best one**: What, This business, The best one, The difference. Mark what the plan repairs.
4. **On the map**: the grid as a drawing, and what it shows: where it stops, in which direction, who wins there.
5. **How this was made**: which tools said what, when, and from which point.

### The drawing

One circle for every point, north on top, as an SVG with `role="img"` and an `aria-label` that says all places. The number in the circle is the place. 1 to 3 are filled with `#c8102e` and a white number, 4 to 10 with `#e58a97`, 11 to 20 with `#f1cdd3` and a dark number, and not found is only a line of `#b9a9c6` with a dash. Put a second ring around the business itself. Under it goes one line with the distance between two points. For more than one search, draw one grid for each.

## At the end

Save competitors that have a website with `addCompetitors`, and one line: `{ "appendResearchLog": { "summary": "Local SEO: <business, place>. Verdict: <conclusion>" } }`. If the person wants to follow it, they choose that on the page Google Maps.

## Never

- Ask for a grid around a point that you didn't check. It costs money and says nothing.
- Say that a business can't be found because it isn't among the first twenty at one point.
- Advise reviews that nobody wrote, asking only happy people, or searches stuffed into the name of the business.
