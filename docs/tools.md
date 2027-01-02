# All 106 tools

They have the names and inputs of [OpenSEO's tools](https://github.com/every-app/open-seo). Free means that nothing is asked of treg, or that treg gives it for nothing. [Connect your agent](ai-agents.md)

## The project

| Tool | What it does |
| --- | --- |
| `whoami` | What this server is, whether it has a token of treg.to, and what was spent today of how much is allowed. Free. |
| `list_projects` | The projects with their IDs, websites and markets. Other tools want a projectId from here. Pass domain to find the one of a website. Free. |
| `create_project` | Make a project for a website. Free. |
| `archive_project` | Put a project away. Its scheduled checks stop, and its data is kept. A person can bring it back. Free. |
| `research_project_website` | Read the first page of a website, and see who is found for the same keywords, so that you can write what the business does. Saves nothing. Free, or about $0.015 if no competitors are saved yet. |
| `save_project_website_setup` | Save the overview, the competitors and the first questions of a project, once the person says that they are right. What is there already stays. Free. |
| `get_project_context` | Everything that is known about a project: what the business does, its goal, competitors, key pages, what was found out before, recent reports, and whether Search Console and Analytics are connected. Read this first. Free. |
| `update_project_context` | Add, change or remove what is known about a project. People see it too. Free. |

## Keywords

| Tool | What it does |
| --- | --- |
| `research_keywords` | What else people search for around 1 to 5 words: longer searches with those words in them, and related ones, each with searches a month, difficulty, price of a click and intent. About $0.05 for each seed with 150 results. In small countries such as Iceland $0.09, without difficulty and intent. |
| `get_keyword_metrics` | Searches a month, difficulty, price of a click, intent and trend for up to 700 keywords. $0.012 and $0.00012 for each. In one city $0.09 more. In small countries such as Iceland $0.09, without difficulty and intent. |
| `get_suggested_keywords` | Up to ten words to start research with: searches where the website nearly is in the first three or on the first page, and saved topics. Free. |
| `list_saved_keywords` | The keywords that were saved, with their numbers and tags. Free. |
| `save_keywords` | Save keywords to the list of the project, with tags and numbers if you have them. Ask the person first. Free. |
| `remove_saved_keywords` | Remove keywords from the saved list, by their savedKeywordId. Rankings are kept. Free. |
| `get_serp_results` | What Google shows right now for 1 to 10 keywords: the links in their order, the AI answer with its sources, questions that people ask, and what else is on the page. $0.002 to $0.006 for each keyword with 10 results. |
| `search_serp_locations` | Find the exact name of a city or region, for searches from there. Free. |

## Rankings

| Tool | What it does |
| --- | --- |
| `create_rank_tracker` | Follow the places of a website in Google. Starts without keywords and without a check. Free. |
| `get_rank_tracker` | The rank trackers of a project, or with a trackerId the latest place of every keyword. Free. |
| `get_rank_history` | The places of keywords in the last checks. Free. |
| `add_rank_tracking_keywords` | Follow more keywords. How often they are searched is asked right away if nobody knows it yet: $0.012 and $0.00012 for each, and $0.09 more for a tracker in one city. For a tracker that checks by itself, the person has to agree with the new price first. |
| `remove_rank_tracking_keywords` | Stop following keywords. Their history is kept. Free. |
| `pin_rank_tracking_keywords` | Put keywords on top of the list, or take them off. Free. |
| `estimate_rank_tracker_cost` | What a check of a rank tracker costs, also with more keywords. Free. |
| `run_rank_tracker` | Look up the places now. Mostly takes a few minutes, and now and then half an hour. $0.0018 to $0.0024 for each keyword and device with 30 results. A keyword that is gone all of a sudden is looked up twice. |
| `set_rank_tracker_schedule` | Check every day, week or month, or only when asked. The person has to agree with the price first. |
| `archive_rank_tracker` | Stop a rank tracker. Its history is kept. Free. |

## Competitors and links

| Tool | What it does |
| --- | --- |
| `get_domain_overview` | About how many visits a month a website gets from Google, for how many keywords it is found, and the 25 best ones. About $0.036. |
| `get_ranked_keywords` | The keywords that a website or page is found for, with place, searches, difficulty and visits. About $0.018 for 50. |
| `get_domain_keyword_suggestions` | The 200 most searched keywords that a website is found for. About $0.036. |
| `find_serp_competitors` | Which websites are found most for a list of keywords. About $0.018 for 50. |
| `get_backlinks_overview` | How many websites link to a website or page, their weight, the past year, and the 50 heaviest ones. Of a folder there are only counts. About $0.075. |
| `get_backlinks_profile` | The links to a website, a folder of it or a page, one by one: from where, to where, with which words, and how heavy. About $0.026 for 50. |

## Site audit

| Tool | What it does |
| --- | --- |
| `run_site_audit` | Read a website as a search engine does, and look for 32 things that can be wrong. Takes seconds to minutes. Free. With runLighthouse, up to $0.10 for the speed of 10 pages. |
| `get_audit_status` | How far an audit is, and its result in numbers. Free. |
| `get_audit_issues` | What is wrong, why it matters and how to repair it, with the pages. Free. |
| `get_audit_pages` | The pages that an audit read, with what it saw on each. Free. |
| `get_audit_lighthouse` | How fast the pages are, and what would help most. Free to read. |
| `list_site_audits` | The audits of a project. Free. |
| `delete_site_audit` | Delete one audit for good. Free. |

## AI answers

| Tool | What it does |
| --- | --- |
| `explore_prompt` | Ask one question to ChatGPT, Claude, Gemini or Perplexity, and see the answer, its sources, and whether the brand is named. $0.004 for ChatGPT and Gemini, about $0.006 for Perplexity, and about $0.05 for Claude, which now and then costs up to $0.30. |
| `research_ai_visibility_prompts` | Think of ten questions about a topic, and ask each to ChatGPT, to see who is named and which websites are read. About $0.045. |
| `generate_ai_visibility_prompts` | Let ChatGPT think of questions that customers ask. Saves nothing. $0.004. |
| `complete_ai_research_setup` | The topics to research prompts for, from what is saved in the project. Free. |
| `update_ai_research_keywords` | Add or remove topics for prompt research, or read the list if you pass neither. Free. |
| `get_ai_visibility_tracker` | Which questions are asked to AI for this project, to which engines, how often, and the last runs. Free. |
| `save_ai_visibility_tracker` | Save the questions, engines, country and language that are followed. Free. A new tracker asks nothing by itself: set_ai_visibility_schedule starts that, once the person agrees with the price of a month, which is in the answer. |
| `estimate_ai_visibility_cost` | What a check costs, now and in a month, also with changes that you propose. Free. |
| `set_ai_visibility_schedule` | Ask the questions every day, week or month, or stop that. Every check costs money: tell the person the price first. |
| `run_ai_visibility_check` | Ask the questions now. Costs what estimate_ai_visibility_cost says as runNowCostUsd. |
| `get_ai_visibility_run` | How far a check is. Free. |
| `get_ai_visibility_results` | Who is named in the answers of a check, how often, and by which engine, with every answer. Free. |
| `get_ai_visibility_answer` | One answer in full, with the pages that it read. Free. |
| `get_ai_visibility_sources` | The pages or websites that the answers of a check named as their sources. Free. |
| `get_ai_visibility_trend` | Whether you are named more or less than in the days before. Free. |
| `export_ai_visibility_data` | The answers of a check as a file, for a day. With includeHistory those of every check. Free. |

## Google Maps

| Tool | What it does |
| --- | --- |
| `search_local_businesses` | Businesses of a kind around a point, with their rating. About $0.019 for 20. |
| `get_local_serp_results` | What Google Maps or the local finder shows for a search from a point. $0.002. |
| `get_business_profile` | One business on Google Maps: categories, rating, hours, photos, and whether it is claimed. $0.0054. |
| `get_business_reviews` | The reviews of a business on Google Maps, with what the owner wrote back. Takes up to a minute. $0.0015 for every 10. |
| `get_business_updates` | The posts on the profile of a business. Takes up to a minute. $0.0045 for up to ten. |
| `get_google_business_questions` | Questions and answers on the profile of a business on Google Maps. $0.0054 for every 20. |
| `list_business_categories` | The kinds of businesses that search_local_businesses knows. Free. |
| `get_local_rank_grid` | Your place on Google Maps from 9 or 25 points around you. $0.018 for 9 points, and $0.05 for 25. |
| `get_local_rank_tracker` | The places on Google Maps that this project follows. Free. |

## Search Console and IndexNow

| Tool | What it does |
| --- | --- |
| `list_search_console_sites` | The properties in Search Console that the connected Google account can read. Free. |
| `set_search_console_site` | Choose the property that this project reads. Free. |
| `get_search_console_performance` | Clicks, impressions, click rate and place from Google itself, by query, page, country, device or date. With minPosition 5, maxPosition 20 and minImpressions 50 you get what is nearly there. Free. |
| `get_search_opportunities` | Pages that are 4th to 20th in Google, the ones with the most to win first. Free. |
| `inspect_urls` | Whether pages are in Google, and why not. Free. |
| `submit_indexnow_urls` | Tell Bing, Yandex and others that pages changed. The website needs a small file with a key first, and the answer says which. Free. |

## Google Analytics

| Tool | What it does |
| --- | --- |
| `list_google_analytics_properties` | The Analytics properties that the connected Google account can read. Free. |
| `set_google_analytics_property` | Choose the Analytics property that this project reads. Free. |
| `get_analytics_organic_overview` | Visits from search engines next to the period before, and day by day. Free. |
| `get_analytics_organic_landing_pages` | Where visitors from search engines come in, and what they do. Free. |
| `get_analytics_traffic_acquisition` | Where visits come from: channel, source or campaign. Free. |
| `get_analytics_conversions` | What visitors did that counts, by event or by the page where they came in. Free. |
| `get_google_analytics_organic_overview` | The same as get_analytics_organic_overview. Free. |
| `get_google_analytics_organic_landing_pages` | The same as get_analytics_organic_landing_pages. Free. |
| `get_google_analytics_traffic_acquisition` | The same as get_analytics_traffic_acquisition. Free. |
| `get_google_analytics_key_events` | The same as get_analytics_conversions. Free. |
| `get_google_analytics_page_performance` | Views, users and time for each page. Free. |
| `get_google_analytics_ecommerce_performance` | What was looked at and bought, by item or by the page where people came in. Free. |
| `get_google_analytics_site_search` | What people search for on the website itself. Free. |
| `get_google_analytics_audience_breakdown` | Visitors by device, by country, or new and returning. Free. |
| `get_google_analytics_measurement_health` | How Analytics is set up: data streams, key events and custom definitions. Free. |

## The web

| Tool | What it does |
| --- | --- |
| `scrape_page` | Read one page as a search engine does: its text, title, description, headings, links and data for machines. Free. With a parser, jsonSchema or jsonInstructions, treg takes data out of the page for about $0.01, and at most $0.055. |
| `map_website` | The addresses of a website, from its sitemaps and its first page. Free. |
| `crawl_website` | Read up to 25 pages of a website, following its links, with the start of the text of each. Free. |
| `search_web` | Search the web for pages, with a piece of their text. About $0.001. With freshness or country Google itself is asked: up to $0.005, or $0.013 together with includeDomains or excludeDomains. That can take a minute. |
| `research_web` | Ask something that needs a search on the web, and get an answer with its sources. About $0.007, and up to $0.09 with mode ultra. |
| `search_news` | News from Google News about a subject or a company. $0.002 for every ten, and $0.001 for the addresses of the articles, which Google hides. Opening those can take a minute. |
| `search_google_jobs` | The jobs that Google Jobs shows for a search. This takes up to a minute. About $0.0012 for every 10. |
| `get_brand_profile` | What is known about a company: description, logos, colors, address, industry and social profiles. $0.02. |
| `get_website_styleguide` | The colors, letters, spacing and buttons of a website. $0.02. |
| `search_companies` | Find companies by a description, country or size. Mostly free, and up to $0.05. |
| `search_people` | Find people by what they do, where they work, and where they are. About $0.01, and up to $0.08. |
| `enrich_person` | The work of one person, from a profile, a work email, or a name with a company. About $0.01, and up to $0.02. |

## Reports

| Tool | What it does |
| --- | --- |
| `get_report_format` | How a report has to look, with a page to start from. Read it once before you write one. Free. |
| `save_report` | Save a finished report for the person to read. Free. |
| `list_reports` | The reports of a project, the latest first. Free. |
| `get_report` | One report: its summary, and the whole page if you ask for it. Free. |
| `set_report_sharing` | Let everybody with a link read a report, or stop that. Only when the person asks. Free. |
| `delete_report` | Delete a report for good. Free. |
| `list_report_templates` | The templates of a project: how the person wants a kind of report. Free. |
| `save_report_template` | Save how the person wants a kind of report. Only when they ask. Free. |
| `delete_report_template` | Delete a template. Reports that were made with it stay. Free. |
