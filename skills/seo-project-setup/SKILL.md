---
name: seo-project-setup
description: Set up a website in Blood SEO once, so that every later question starts from what the business does, what it wants, who its competitors are and which pages matter. Use it for a new project, or when get_project_context says that sections are missing.
---

# Set up a project

One short conversation. The answers go into the project with `update_project_context`, where every other skill and the person reads them (on the page of the project, behind its name in the menu). This is not an audit.

## Steps

1. **The project.** `whoami` says whether there is a token of treg.to or an account at DataForSEO, and what was spent today. `list_projects` with the website's `domain` finds the project, and `create_project` makes one with its country and language. If the tools aren't there, help the person to connect Blood SEO first: the command is on its page Set up.
2. **What is known.** Read `get_project_context`. Say in a few lines what is there and what is missing. Check what is there instead of asking it again.
3. **What the business does.** `research_project_website` reads the first page and finds competitors. Write from that what the business does, for whom, and in which countries, and ask whether it is right. Save it as `business_overview`.
4. **The goal.** Ask what search has to bring: customers, bookings, sales, sign-ups, readers, or getting back what was lost. Ask for a number and a moment. "More traffic" becomes "ten more bookings a month by June". Save it as `current_goal`.
5. **What makes it different.** Who chooses this business above another, and why? Which customers don't fit? Which claims are true and can be shown? Save it as `positioning`. Ask how texts have to sound, which words they never use, and which subjects they don't want. Save that as `writing_preferences`.
6. **Competitors.** Two to eight websites, each with a line about why it matters. Not sure who competes in Google? `find_serp_competitors` with five keywords shows it for about a cent and a half. Save them with `addCompetitors` once the person agrees.
7. **Pages that matter.** The pages that bring money, and the ones that should be found. Save them with `addKeyPages`: `role` is `money`, `hub`, `spoke` or `other`, and `topic` is what the page has to be found for.
8. **Google's own numbers.** `list_search_console_sites` and `list_google_analytics_properties` show what the connected Google account can read, for free. Choose with `set_search_console_site` and `set_google_analytics_property`. Nothing there? The person connects Google once, at treg.to/app#connections.

## How

- Ask two or three things at a time, and save after each answer.
- A person who doesn't know something yet can skip it. Write down what you do know.
- Write sections as short prose of at most 4,000 characters. No copy of the conversation.
- Don't spend money to see whether the connection works. `whoami` is enough.

## At the end

Say in a few lines what was saved. Then propose one next step that fits the goal, and say what it costs: mostly `seo-audit` for a website that is there already, and `keyword-research` for a new one.
