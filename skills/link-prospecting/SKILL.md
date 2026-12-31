---
name: link-prospecting
description: Find websites that have a good reason to link to a page, find out how to reach them, and draft the message. Use it for link building, digital PR, or getting back links that go to pages that are gone.
---

# Link prospecting

Find people who already link to things like this, give them a reason, and write the message. A person sends it.

## First

1. Read `get_project_context` (free). `list_projects` with the website's `domain` finds the `projectId`.
2. This needs `positioning` and competitors. If one is empty, ask why somebody would point to this business and who else is out there, check it with the person, and save it with `update_project_context`.
3. Is the same research in the research log, from the past 30 days? Use that and say so.
4. Every answer says what it cost. This costs $0.10 to $0.50. Say so before you start.

## Steps

1. **What is worth a link?** A study, a tool, a template, a guide, numbers of your own, a product that is first at something. If there is nothing, say so, and propose what to make.
2. **Start with links that are lost.** `get_backlinks_overview` counts the links to pages that are gone, and in `get_backlinks_profile` those say `broken: true`. A redirect gets those back without writing to anybody.
3. **Look at who links to competitors.** `get_backlinks_profile` for the pages that are most like yours. Whoever links to three of them may well link to a fourth.
4. **Search for pages that make lists.** Up to ten searches with `get_serp_results`, such as `<subject> resources`, `best <product>`, `<competitor> alternatives`, `<subject> statistics`, `<subject> guide`.
5. **For a business with a door**: `search_local_businesses` finds neighbours, and then look for the town, clubs, schools and the paper with `search_web`.
6. **Keep the good ones.** The page is about the subject, somebody writes it, and it links to others. Leave out first pages, shops that only live from commissions, spam and competitors.
7. **Give each a reason**: a link on their page is dead, you have newer numbers, you have a tool that their readers need, or you belong in their list.
8. **Find the person.** `map_website` with `search: "contact, about, team, write for us"` finds the pages, and `scrape_page` reads them. Both are free. `search_web` finds a profile. Write down where you found every address.
9. **Write the message**: short, the first sentence about their page, one question.

## The report

Write it with the skill `seo-report`, and save it with `skill: "link-prospecting"`. The title is "Link prospecting" and the page, such as "Link prospecting: the moon calendar".

1. **Verdict**: whom to write first, and what to offer.
2. **What to do**: at most three kinds of messages, in the order to send them.
   - facts: how many websites fit, and for how many you found a person
   - Do this: whom to write first, with the page and the address, and what to ask
   - Why: how you know that these pages link to things like this
3. **The messages**: one for each kind, ready to send. Above it: change the first sentence for everybody.
4. **The list**: Page, Website, Reason, How to reach them, Order. Say so if one is a competitor or probably wants money.
5. **How this was made**: which tools found what, and on which page every address was. The ones that you didn't find belong here too.

## At the end

Save the page with `addKeyPages`, and one line: `{ "appendResearchLog": { "summary": "Link prospecting: <page>. Verdict: <conclusion>" } }`.

## Never

- Make up a name or an address, or where you found it.
- Send anything, or advise to send the same message to hundreds of people.
- Buy links, or advise it.
