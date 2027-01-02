#!/usr/bin/env python3
"""Does everything in the table of the README, through the tools for agents and the pages.

    python3 bench/parity.py ./bloodseo [path to a copy of OpenSEO's tools.json]

It starts the demo in new folders, looks whether every tool of OpenSEO is there with the same inputs, and calls each of
them. Then it goes through the pages. Nothing leaves this computer. The parts run next to each other."""
import datetime, json, os, re, subprocess, sys, tempfile, time, urllib.parse, urllib.request, http.cookiejar

program, here = os.path.abspath(sys.argv[1]), os.path.dirname(os.path.abspath(__file__))
PARTS = ('words', 'watch', 'ai', 'rest', 'pages')
if not os.environ.get('PART'):
    names = json.load(open(sys.argv[2] if len(sys.argv) > 2 else here + '/openseo-tools.json'))
    parts = [subprocess.Popen([sys.executable, '-I', __file__, *sys.argv[1:]], env={**os.environ, 'PART': x}, stdout=subprocess.PIPE, text=True) for x in PARTS]
    said = [json.loads(p.communicate()[0].strip().split('\n')[-1] or '{}') for p in parts]
    bad, done = [b for s in said for b in s['bad']], sum(s['done'] for s in said) + 1
    if missed := set(names) - {u for s in said for u in s['used']}: bad.append(f'never called: {sorted(missed)}')
    print(f'{done - len(bad)} of {done} as they should be' + (':\n  ' + '\n  '.join(bad) if bad else ''))
    sys.exit(1 if bad else 0)
part = os.environ['PART']
folder, port = tempfile.mkdtemp(prefix=f'bloodseo-{part}-'), 7981 + PARTS.index(part)
server = subprocess.Popen([program, 'demo', '--data', folder, '--port', str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
home, bad, done = f'http://localhost:{port}', [], 0
for _ in range(150):
    try: urllib.request.urlopen(home + '/health', timeout=1); break
    except OSError: time.sleep(.1)
key = json.load(open(folder + '/settings.json'))['key']

def rpc(method, params=None):
    r = urllib.request.Request(home + '/mcp', json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params or {}}).encode(), {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=90))['result']

def call(tool, **args):
    r = rpc('tools/call', {'name': tool, 'arguments': args})
    return r['content'][0]['text'], r['isError']

def want(what, ok, saw=''):
    global done
    done += 1
    if not ok: bad.append(f'{what}: {str(saw)[:300]}')

try:
    P = json.load(open(folder + '/projects.json'))[0]['id']; p = {'projectId': str(P)}
    near = {'latitude': 54.4863, 'longitude': -0.6133, 'radiusKm': 10}
    def ok(tool, *words, **args):
        text, wrong = call(tool, **({**p, **args} if tool not in ('whoami', 'list_projects', 'create_project', 'get_report_format', 'search_serp_locations') else args))
        want(tool, not wrong and all(w in text for w in words), text)
        used.add(tool)
        return text
    def no(tool, *words, **args):
        text, wrong = call(tool, **{**p, **args})
        want(f'{tool} says no', wrong and all(w in text for w in words), text)
    used = set()
    jar = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())); jar.open(f'{home}/login?key={key}')

    if part == 'words':
        # The same tools, with the same inputs
        ours = {t['name']: t['inputSchema'] for t in rpc('tools/list')['tools']}
        theirs = json.load(open(sys.argv[2] if len(sys.argv) > 2 else here + '/openseo-tools.json'))
        for name, inputs in theirs.items():
            want(f'{name} is there', name in ours)
            mine = ours.get(name, {}).get('properties', {})
            want(f'{name} has the inputs {inputs}', sorted(mine) == sorted(inputs), sorted(mine))

        # The same skills, for an agent that asks for one
        names = [x['name'] for x in rpc('prompts/list')['prompts']]
        want('the twelve skills', names == sorted('ai-prompt-research ai-visibility-audit competitive-landscape competitor-analysis keyword-clustering keyword-research link-prospecting local-seo seo-audit seo-coach seo-project-setup seo-report'.split()), names)
        for n in names: want(f'the skill {n}', len(rpc('prompts/get', {'name': n, 'arguments': {'about': 'x'}})['messages'][0]['content']['text']) > 2000)


        ok('whoami', 'Blood SEO'); ok('list_projects', 'vanhelsing.example', domain='https://www.vanhelsing.example/')
        n = re.search(r'\d+', ok('create_project', 'Made project', name='Second', domain='second.example', locationCode=2528))[0]
        want('the market of a new project', '2528 | nl' in call('list_projects')[0]); ok('archive_project', 'Archived', projectId=n)
        want('an archived project is gone', 'second.example' not in call('list_projects')[0])
        ok('research_project_website', 'Van Helsing', website=home + '/shop')
        ok('save_project_website_setup', 'Saved', name='Van Helsing Supplies', domain='vanhelsing.example', overview='x', competitors=[{'domain': 'garlicworld.example', 'name': 'Garlic World'}], suggestedTopics=[{'name': 'Gifts', 'prompts': ['What do I give a vampire hunter for a birthday?']}], suggestedKeywords=['garlic'])
        ok('get_project_context', 'business_overview', 'garlicworld.example', 'Research log')
        ok('update_project_context', 'Saved 5 updates', updates=[{'section': 'positioning', 'content': 'The oldest one.'}, {'customSection': 'launch-plan', 'title': 'Launch', 'content': 'At midnight.'}, {'addKeyPages': [{'url': '/stakes', 'role': 'money'}]}, {'appendResearchLog': {'summary': 'Looked at stakes.'}}, {'removeCompetitors': ['garlicworld.example']}])
        c = ok('get_project_context', 'The oldest one.', 'Launch', 'At midnight.', '/stakes | money', 'Looked at stakes.'); want('a competitor is gone', 'garlicworld' not in c)
        no('update_project_context', 'Every update', updates=[{'sectoin': 'positioning'}])

        # Keywords
        ok('research_keywords', 'wooden stake', 'searchVolume', seeds=[{'seed': 'wooden stake'}]); ok('research_keywords', 'near me', seeds=[{'seed': 'garlic * near me'}, 'holy water'][:1])
        ok('get_keyword_metrics', 'holy water', keywords=['holy water', 'garlic necklace'], includeMonthlyTrends=True); ok('get_keyword_metrics', 'holy water', keywords=['holy water'], locationName='Whitby,England,United Kingdom')
        ok('save_keywords', '1 keyword is new', keywords=['Stake  Sharpener'], tags=['tools'], metrics=[{'keyword': 'stake sharpener', 'searchVolume': 90}])
        s = ok('list_saved_keywords', 'stake sharpener | 90', tags=['tools']); ok('remove_saved_keywords', 'Removed 1', savedKeywordIds=[re.search(r'(\d+) \| stake sharpener', s)[1]])
        ok('get_suggested_keywords', 'close to')
        # Google, websites and links
        ok('get_serp_results', '1 | ', 'AI overview', queries=['holy water', {'keyword': 'how to kill a vampire', 'device': 'mobile'}], depth=20); ok('search_serp_locations', 'Whitby', query='whitby', countryCode='gb')
        ok('get_domain_overview', 'organicTraffic', domain='vanhelsing.example'); ok('get_domain_keyword_suggestions', 'keyword', domain='stakesandmore.example')
        r = ok('get_ranked_keywords', 'position', target='vanhelsing.example', maxRank=3, sortBy='search_volume', limit=20); want('only the first three', all(int(l.split(' | ')[0]) <= 3 for l in r.split('\n')[2:] if ' | ' in l), r)
        # A folder is a part of a website, and its page is a part of that
        count = lambda text: int(re.search(r'is found for ([\d,]+) keywords', text)[1].replace(',', ''))
        whole, folder_, page_ = (count(ok('get_ranked_keywords', 'scope: ' + s, target='https://www.vanhelsing.example' + u, **x)) for u, s, x in (('/', 'subdomains', {}), ('/stakes/', 'subfolder', {}), ('/stakes', 'exact_url', {'scope': 'exact_url'})))
        want('a folder is less than all of it', 0 < page_ <= folder_ < whole, (whole, folder_, page_)); no('get_ranked_keywords', 'needs a path', target='vanhelsing.example', scope='subfolder')
        r = ok('get_ranked_keywords', 'organic', target='vanhelsing.example', limit=30); by = [int(l.split(' | ')[3]) for l in r.split('\n')[2:] if l.count(' | ') > 7]; want('the most searched first', by == sorted(by, reverse=True) and len(by) == 30, by)
        ok('get_domain_overview', 'of all of vanhelsing.example', 'scope: subfolder', domain='vanhelsing.example/stakes'); ok('get_domain_keyword_suggestions', 'scope: subfolder', domain='vanhelsing.example/stakes')
        ok('get_backlinks_overview', 'counts only', target='vanhelsing.example/stakes'); r = ok('get_backlinks_profile', 'scope: subfolder', target='vanhelsing.example/stakes', mode='as_is', pageSize=200, filters={'hideLost': True}); want('links to that folder only', all('/stakes' in l.split(' | ')[4] for l in r.split('\n')[2:] if l.count(' | ') > 9), r)
        no('get_backlinks_profile', 'eight filters', target='vanhelsing.example/stakes', filters={'include': 'a, b, c'}); no('get_backlinks_profile', 'hideLost', target='vanhelsing.example', status='lost', filters={'hideLost': True})
        few, more = (int(re.search(r'([\d,]+) backlinks fit', ok('get_backlinks_profile', 'fit', target='vanhelsing.example', mode='as_is', hideSpam=x))[1].replace(',', '')) for x in (True, False)); want('spam is left out', 0 < few < more, (few, more))
        # What Google Ads knows about a small country, and what a list says that was longer than allowed
        ok('get_keyword_metrics', 'from Google Ads', 'holy water', keywords=['holy water', 'is holy water safe?'], locationCode=2352); ok('research_keywords', 'Iceland', 'holy water', seeds=[{'seed': 'holy water', 'locationCode': 2352}]); no('get_domain_overview', "doesn't follow Iceland", domain='garlicworld.example', locationCode=2352)
        r = ok('save_keywords', '1 keyword is new', '1 were saved already', '2 were left out', keywords=['Moon  dust', 'holy water', 'moon dust', 'x' * 201], metrics=[{'keyword': 'moon dust', 'searchVolume': 30, 'monthlySearches': [{'year': 2026, 'month': m, 'searchVolume': m} for m in range(12, 0, -1)]}])
        w = [x['w'] for x in json.load(open(f'{folder}/p{P}/words.json')) if x['w']['word'] == 'moon dust'][0]; want('its months are in order', w['months'] == list(range(1, 13)), w)
        ok('find_serp_competitors', 'visibility', keywords=['holy water', 'wooden stake']); ok('get_backlinks_overview', 'referringDomains', target='vanhelsing.example'); ok('get_backlinks_profile', 'urlFrom', target='vanhelsing.example', filters={'linkType': 'dofollow'})

    if part == 'watch':
        # Rankings
        t = re.search(r'tracker (\d+)', ok('create_rank_tracker', 'Made rank tracker', devices='both'))[1]
        ok('add_rank_tracking_keywords', 'Added 2', trackerId=t, keywords=['holy water', 'wooden stake']); no('run_rank_tracker', 'maxCostCredits', trackerId=t, maxCostCredits=1)
        m = int(float(re.search(r'estimatedCredits: ([\d.]+)', ok('estimate_rank_tracker_cost', 'estimatedCredits', trackerId=t))[1]) + 1); ok('run_rank_tracker', 'started', trackerId=t, maxCostCredits=m)
        for _ in range(60):
            r = call('get_rank_tracker', trackerId=t, **p)[0]
            if 'lastCheckedAt: never' not in r and 'going on' not in r: break
            time.sleep(.5)
        r = ok('get_rank_tracker', 'holy water', trackerId=t); want('places were found', re.search(r'holy water \| false \| \d+', r), r); ok('get_rank_tracker', 'vanhelsing.example')
        k = re.search(r'(\d+) \| holy water', r)[1]; ok('pin_rank_tracking_keywords', 'Pinned 1', trackerId=t, keywordIds=[k], pinned=True); ok('get_rank_history', 'holy water', trackerId=t, device='mobile')
        no('set_rank_tracker_schedule', 'a month', trackerId=t, scheduleInterval='weekly'); ok('set_rank_tracker_schedule', 'Every Monday', trackerId=t, scheduleInterval='weekly', scheduleTime={'weekday': 1, 'hour': 7, 'minute': 0}, maxEstimatedScheduledCheckCredits=m)
        ok('remove_rank_tracking_keywords', 'Stopped following 1', trackerId=t, keywordIds=[k]); ok('archive_rank_tracker', 'Archived', trackerId=t)
        # Schedules on the clock of the person, and a price for every change
        t = re.search(r'tracker (\d+)', ok('create_rank_tracker', 'Whitby', locationName='whitby', locationCode=2826, scheduleInterval='monthly', scheduleTime={'hour': 9, 'minute': 30, 'timeZone': 'Asia/Kolkata'}))[1]; mine = lambda: [x for x in json.load(open(f'{folder}/p{P}/trackers.json')) if str(x['id']) == t][0]
        want('monthly is the last day, in UTC', (lambda x: (x['hour'], x['minute'], x['utc'], x['monthday']))(mine()['rhythm']) == (4, 0, True, 31) and mine()['market']['place'] == 'Whitby,England,United Kingdom', mine()); no('create_rank_tracker', 'know a place', locationName='Zzyzx'); no('create_rank_tracker', 'time zone', scheduleInterval='daily', scheduleTime={'hour': 9, 'minute': 0, 'timeZone': 'Mars/Phobos'}); no('create_rank_tracker', 'has a time', scheduleTime={'hour': 9, 'minute': 0})
        no('add_rank_tracking_keywords', 'a month', trackerId=t, keywords=['silver']); r = ok('add_rank_tracking_keywords', 'Added 1 keyword', 'This cost $0.10', '1 were left out', trackerId=t, keywords=['silver', 'Silver '], maxEstimatedScheduledCheckCredits=100); r = ok('add_rank_tracking_keywords', 'Added 0', '1 were there already', trackerId=t, keywords=['silver'], maxEstimatedScheduledCheckCredits=100)
        cost = lambda **x: float(re.search(r'estimatedCostUsd: ([\d.]+)', ok('estimate_rank_tracker_cost', 'schedule: monthly', trackerId=t, **x))[1]); want('an operator costs more', cost(additionalKeywords=['site:a.example silver']) > cost(additionalKeywords=['silver spoon']) == cost(additionalKeywordCount=1))
        ok('set_rank_tracker_schedule', 'on the day before the last day at 23:30 UTC', trackerId=t, scheduleInterval='monthly', scheduleTime={'hour': 5, 'minute': 0, 'timeZone': 'Asia/Kolkata'}, maxEstimatedScheduledCheckCredits=100); at = datetime.datetime.fromtimestamp(mine()['rhythm']['next'] / 1000, datetime.timezone.utc) + datetime.timedelta(hours=5.5); want('the last day of the month there', (at + datetime.timedelta(days=1)).day == 1 and (at.hour, at.minute) == (5, 0), at)
        was = mine()['rhythm']; ok('set_rank_tracker_schedule', 'Every month', trackerId=t, scheduleInterval='monthly', maxEstimatedScheduledCheckCredits=100); want('the same schedule keeps its time', mine()['rhythm'] == was); ok('archive_rank_tracker', trackerId=t)
        # The audit of a real little website, with mistakes on purpose
        a = re.search(r'Audit (\d+)', ok('run_site_audit', 'started', url=home + '/shop', scope='domain', maxPages=100))[1]
        for _ in range(80):
            r = call('get_audit_status', auditId=a, **p)[0]
            if 'status: running' not in r: break
            time.sleep(.5)
        ok('get_audit_status', 'status: completed', auditId=a); issues = ok('get_audit_issues', 'how_to_fix', auditId=a)
        for kind in ('server-error', 'broken-internal-link', 'missing-title', 'broken-page', 'duplicate-title', 'duplicate-content', 'missing-meta-description', 'multiple-h1', 'redirect-chain', 'thin-content', 'images-missing-alt', 'orphan-page', 'title-too-long', 'title-too-short', 'meta-description-too-short', 'heading-order-skip', 'slow-response', 'noindex-page', 'deep-page'): want(f'the audit finds {kind}', f'({kind},' in issues)
        ok('get_audit_pages', 'statusCode', auditId=a, sort='wordCount', order='desc'); ok('list_site_audits', a); no('get_audit_lighthouse', auditId=a) if False else ok('get_audit_lighthouse', 'no Lighthouse', auditId=a); r = [l.split(' | ')[0] for l in ok('get_audit_pages', 'url', auditId=a).split('\n')[2:]]; want('pages in the order of their address', r == sorted(r), r); no('run_site_audit', 'start address', url=home + '/shop', excludePaths=['/shop']); ok('delete_site_audit', 'Deleted', auditId=a)

    if part == 'ai':
        # AI
        ok('explore_prompt', 'ChatGPT', 'Claude', 'brandMentioned', prompt='Where can I buy a good wooden stake?', models=['chat_gpt', 'claude']); ok('generate_ai_visibility_prompts', '- ', locationCode=2826, languageCode='en'); ok('research_ai_visibility_prompts', 'brandMentioned', keyword='holy water')
        ok('update_ai_research_keywords', 'silver', add=['silver']); ok('complete_ai_research_setup', 'silver'); ok('get_ai_visibility_tracker', 'configured: true')
        ok('save_ai_visibility_tracker', 'Is garlic enough?', engines=['chatgpt', 'gemini', 'perplexity'], prompts=[{'text': 'Is garlic enough?', 'topic': 'Garlic'}])
        price = float(re.search(r'runNowCostUsd: ([\d.]+)', ok('estimate_ai_visibility_cost', 'monthlyCostUsd'))[1]); no('run_ai_visibility_check', 'maxCostUsd', maxCostUsd=0.0001)
        run = re.search(r'Run (\d+)', ok('run_ai_visibility_check', 'started', maxCostUsd=price))[1]
        for _ in range(100):
            r = call('get_ai_visibility_run', runId=run, **p)[0]
            if 'status: running' not in r: break
            time.sleep(.5)
        ok('get_ai_visibility_run', 'status: completed', runId=run); r = ok('get_ai_visibility_results', 'mentionRate', runId=run, includeHistory=True); o = re.search(rf'{run}-\d+', r)[0]
        ok('get_ai_visibility_answer', 'engine:', observationId=o); ok('get_ai_visibility_sources', 'ownership', runId=run, groupBy='domain'); ok('get_ai_visibility_trend', 'mentionRate', days=28)
        link = re.search(r'http\S+', ok('export_ai_visibility_data', 'ready', format='csv'))[0]; ok('set_ai_visibility_schedule', 'Every day', enabled=True, scheduleInterval='daily'); ok('set_ai_visibility_schedule', 'Paused', enabled=False)
        want('the file of an export', b'observationId' in jar.open(link).read())
        n = re.search(r'\d+', call('create_project', name='Fresh', domain='fresh.example')[0])[0]; r = ok('save_ai_visibility_tracker', 'Nothing is asked by itself yet', 'a month', projectId=n, engines=['google_ai_overview'], prompts=[{'text': f'site:clean.example garlic {i}'} for i in range(5)])
        want('no schedule by itself', json.load(open(f'{folder}/p{n}/ai.json'))['rhythm']['every'] == 'manual'); no('run_ai_visibility_check', 'maxCostUsd: 0.07', projectId=n, maxCostUsd=.03); r = ok('run_ai_visibility_check', 'started', projectId=n, maxCostUsd=.07)
        for _ in range(60):
            r = json.load(open(f'{folder}/p{n}/airuns.json'))[0]
            if r['state'] != 'running': break
            time.sleep(.3)
        want('it costs what it said', abs(r['cost'] - .07) < 1e-6 and r['state'] == 'done', r); call('archive_project', projectId=n)
        cost = lambda **x: float(re.search(r'costUsd: ([\d.]+)', ok('estimate_ai_visibility_cost', 'costUsd', **x))[1]); q = json.load(open(f'{folder}/p{P}/ai.json'))['prompts']
        want('a paused question costs nothing', cost(patch={'prompts': [{'id': str(q[0]['id']), 'paused': True}]}) < cost() < cost(patch={'prompts': [{'text': 'One more?'}]}) and cost(patch={'prompts': [{'text': 'One more?', 'paused': True}]}) == cost()); no('save_ai_visibility_tracker', '500 characters', prompts=[{'text': 'x' * 501}])
        one, all_ = (int(re.search(r'cited in (\d+) answers', ok('get_ai_visibility_sources', 'cited in', runId=run, includeHistory=x))[1]) for x in (False, True)); want('sources of every check', 0 < one < all_, (one, all_))
        r = ok('export_ai_visibility_data', '7 answers', 'nextCursor: 12', format='json', includeHistory=True, cursor='5', limit=7); want('a part of the file', len(json.load(jar.open(re.search(r'http\S+', r)[0]))) == 7)
        # Google Maps
        ok('get_business_profile', 'rating: 4.8', businessName='Van Helsing Supplies', near=near); ok('get_business_reviews', 'Mina H.', businessName='Van Helsing Supplies'); ok('get_business_updates', 'hawthorn', businessName='Van Helsing Supplies'); ok('get_google_business_questions', 'castles', businessName='Van Helsing Supplies', near=near)
        ok('save_ai_visibility_tracker', 'Is oak enough?', prompts=['Is oak enough?']); no('save_ai_visibility_tracker', 'as text', prompts=[{'topic': 'Oak'}])
        want('a question again is free', call('explore_prompt', prompt='Where can I buy a good wooden stake?', models=['claude'], **p)[0].endswith('This was asked before, so it was free.'))
        ok('search_local_businesses', 'Hardware', near=near, categories=['hardware_store']); ok('get_local_serp_results', 'Van Helsing', keyword='vampire hunting shop', near={**near, 'zoom': 14}); ok('list_business_categories', 'hardware_store', query='hardware')
        ok('get_local_rank_grid', 'inTop3', keyword='holy water', target={'name': 'Van Helsing Supplies'}, center=near, gridSize=3, spacingKm=1); ok('get_local_rank_tracker', 'vampire hunting shop'); ok('get_local_rank_tracker', 'use offset 1', trackerId=str(P), limit=1); no('get_local_rank_tracker', 'no local tracker', trackerId='99')

    if part == 'rest':
        # Google's own numbers
        ok('list_search_console_sites', 'sc-domain:vanhelsing.example'); ok('set_search_console_site', 'reads', siteUrl='sc-domain:vanhelsing.example', gscAccountId='treg')
        r = ok('get_search_console_performance', 'impressions', minPosition=5, maxPosition=20, minImpressions=50); want('only from 5 to 20', all(5 <= float(l.split(' | ')[4]) <= 20 for l in r.split('\n')[2:] if l.count(' | ') == 4), r)
        ok('get_search_console_performance', '2026-', dimensions=['date'], startDate='2026-11-01', endDate='2026-11-07'); ok('inspect_urls', 'indexed', urls=['https://vanhelsing.example/stakes']); ok('submit_indexnow_urls', 'key', urls=['https://vanhelsing.example/stakes'])
        ok('list_google_analytics_properties', '18970526'); ok('set_google_analytics_property', 'reads', propertyId='18970526', ga4AccountId='1897')
        for tool in ('get_analytics_organic_overview', 'get_google_analytics_organic_overview', 'get_analytics_organic_landing_pages', 'get_google_analytics_organic_landing_pages', 'get_analytics_traffic_acquisition', 'get_google_analytics_traffic_acquisition', 'get_analytics_conversions', 'get_google_analytics_key_events', 'get_google_analytics_page_performance', 'get_google_analytics_ecommerce_performance', 'get_google_analytics_site_search', 'get_google_analytics_audience_breakdown', 'get_google_analytics_measurement_health', 'get_search_opportunities'): ok(tool, ' | ')
        ok('get_analytics_traffic_acquisition', 'sessions before', comparePreviousPeriod=True)
        # The web
        no('map_website', "doesn't answer", domain='http://localhost:9'); r = ok('map_website', '/shop/', domain=home + '/shop', search='holy water, about, for'); want('only addresses about it', '/shop/garlic' not in r and re.search(r'/shop/(holy-water|about)', r), r)
        ok('search_web', 'url', query='vampire hunters', freshness='last_week', country='gb'); no('search_web', 'no country', query='x', country='zz'); r = ok('search_news', 'nextCursor: 3', query='vampires', limit=3); r2 = ok('search_news', 'title', query='vampires', limit=3, cursor='3'); want('the next articles', not set(r.split('\n')[1:4]) & set(r2.split('\n')[1:4]), r2)
        r = ok('search_people', 'Mina', 'companyDomain', query='vampire hunters'); w = re.search(r'\| ([\w.-]+\.example) \|', r); want('one company less', w and w[1] not in ok('search_people', query='vampire hunters', excludedCompanyDomains=[w[1]]) if w else False, r)
        ok('scrape_page', 'Wooden stakes', 'wordCount', url=home + '/shop/stakes', query='hawthorn'); ok('map_website', '/shop/', domain=home + '/shop'); ok('crawl_website', 'pages read', url=home + '/shop', maxPages=5)
        ok('search_web', 'url', query='vampire hunters'); ok('research_web', 'sources', task='Who sells the best stakes?'); ok('search_news', 'title', query='vampires'); ok('search_google_jobs', 'employer', keyword='night watch')
        ok('get_brand_profile', 'vanhelsing', domain='vanhelsing.example'); ok('get_website_styleguide', 'color', domain='vanhelsing.example'); ok('search_companies', 'Whitby', query='shops in Whitby'); ok('search_people', 'Mina', query='vampire hunters'); ok('enrich_person', 'Mina', firstName='Mina', lastName='H.', companyDomain='vanhelsing.example')
        # Reports
        page = re.search(r'<!doctype html>.*</html>', ok('get_report_format', 'p.verdict'), re.S)[0]
        r = ok('save_report', 'reportId', title='SEO audit', summary='**All fine.**', html=page, skill='seo-audit'); i = re.search(r'reportId: (\d+)', r)[1]; no('save_report', 'title', title='SEO audit', summary='x', html=page); no('save_report', 'stopped early', title='Half', summary='x', html=page[:-20])
        ok('list_reports', 'SEO audit'); ok('get_report', '</html>', reportId=i, includeHtml=True); share = re.search(r'http\S+/r/\S+', ok('set_report_sharing', 'shareUrl', reportId=i, public=True))[0]
        want('a shared report needs no key', b'REPORT TITLE' in urllib.request.urlopen(share).read()); ok('set_report_sharing', "isn't shared", reportId=i, public=False)
        try: urllib.request.urlopen(share); want('a report that is not shared', False)
        except urllib.error.HTTPError as e: want('a report that is not shared', e.code == 404)
        x = re.search(r'templateId: (\d+)', ok('save_report_template', 'Saved', name='For the boss', description='Every month', instructions='One page.'))[1]; ok('list_report_templates', 'For the boss'); ok('delete_report_template', 'Deleted', templateId=x); ok('delete_report', 'Deleted', reportId=i)

    if part == 'pages':
        # The pages, as a person sees them
        for path in ('', '/keywords', '/keywords?q=wooden+stake', '/keyword?q=holy+water', '/saved', '/rankings', '/rankings?new=1', '/console', '/console?tab=near', '/console?tab=pages', '/console?tab=visits', '/console?tab=check&url=/stakes', '/sites', '/sites?q=stakesandmore.example', '/links', '/audit', '/audit?tab=pages', '/ai', '/ai?tab=sources', '/ai?tab=ask', '/ai?tab=set', '/ai?answer=1', '/local', '/local?tab=reviews', '/local?tab=talk', '/local?tab=profile', '/local?tab=set', '/reports', '/project'):
            r = jar.open(f'{home}/{P}{path}'); body = r.read().decode(); want(f'the page {path}', r.status == 200 and '<main>' in body and 'There is no such page' not in body, body[:200])
        def send(path, ok=99, **form): return jar.open(f'{home}/{P}{path}', urllib.parse.urlencode({**{'ok' + x: ok for x in ('', 'month', form.get('do', ''))}, **form}, doseq=True).encode(), timeout=60).read().decode()
        make = dict(do='make', words='holy water', site='vanhelsing.example', country=2826, lang='en', devices='mobile', depth=30, every='manual')
        want('a city that nobody knows', 'know a place called Zzyzx' in send('/rankings', place='Zzyzx', **make)); want('rankings in a city', 'Whitby' in send('/rankings', place='whitby', **make))
        want('an audit of one folder', 'Site audit' in send('/audit', url=home + '/shop', most=50, folder='shop/stakes', skip='/shop/stakes/oak')); want('it is only about that folder', json.load(open(f'{folder}/p{P}/audits.json'))[-1]['folder'] == '/shop/stakes')
        # Nothing is asked for more than what stood on the button, also if the page couldn't count again
        ranks = lambda: json.load(open(f'{folder}/p{P}/trackers.json'))
        n = len(ranks()); r = send('/rankings', ok=0, **{**make, 'words': 'garlic\nholy water', 'depth': 100, 'every': 'daily', 'devices': 'both'})
        want('a price that is too high for the button', 'That costs $0.026. Press the button again' in r and 'about $0.80 a month' in r and len(ranks()) == n, r[:300]); want('what was typed is still there', '>garlic\nholy water</textarea>' in r and '<option value="daily" selected>' in r and '<option value="100" selected>' in r)
        stood = lambda page, name: float(re.search(rf'name="{name}" value="([\d.]+)"', page)[1])
        want('the same price is on the button', stood(r, 'ok') == .0264 and abs(stood(r, 'okmonth') - .80256) < 1e-6)
        r = send('/rankings', ok=0, **{**make, 'words': 'garlic\nholy water', 'depth': 100, 'every': 'daily', 'devices': 'both', 'okmonth': 1}); want('one of two prices is not enough', 'That costs $0.026.' in r and len(ranks()) == n)
        send('/rankings', **{**make, 'words': 'garlic\nholy water', 'every': 'weekly'}); t = ranks()[-1]; want('and then it is made', len(ranks()) == n + 1 and len(t['words']) == 2)
        r = send(f"/rankings?id={t['id']}", ok=0, do='set', id=t['id'], every='daily', devices='both', depth=100); want('a schedule that costs more', 'That costs $0.80 a month' in r and ranks()[-1]['devices'] == 'mobile' and '<details class="aside" open>' in r)
        r = send(f"/rankings?id={t['id']}", ok=0, do='add', id=t['id'], words='silver'); want('more keywords on a schedule', 'a month' in r and len(ranks()[-1]['words']) == 2 and '>silver</textarea>' in r)
        send(f"/rankings?id={t['id']}", do='add', id=t['id'], words='silver'); want('and then they are followed', len(ranks()[-1]['words']) == 3)
        send(f"/rankings?id={t['id']}", ok=0, do='set', id=t['id'], every='manual', devices='mobile', depth=10); want('without a schedule it is free', ranks()[-1]['rhythm']['every'] == 'manual' and ranks()[-1]['depth'] == 10)
        r = send('/ai?tab=ask', ok=0.004, do='ask', prompt='Is silver enough?', mind=['chatgpt', 'claude']); want('two AIs cost what two cost', 'That costs $' in r and 'class="answer"' not in r)
        want('and then they answer', 'class="answer"' in send('/ai?tab=ask', do='ask', prompt='Is silver enough?', mind=['chatgpt', 'claude']))
        plan = lambda: json.load(open(f'{folder}/p{P}/ai.json')); was = len(plan()['prompts'])
        r = send('/ai?tab=set', ok=0, do='save', prompts='One?\nTwo?', mind=['chatgpt', 'claude'], country=2826, lang='en', every='daily'); want('questions on a schedule', 'a month. Press' in r and len(plan()['prompts']) == was and '>One?\nTwo?</textarea>' in r)
        r = send('/ai?tab=set', do='suggest', prompts='One?', mind=['chatgpt'], country=2826, lang='en', every='manual'); want('ideas come after what was typed', re.search(r'>One\?\n[^<]+\?', r) and len(plan()['prompts']) == was)
        want('the map on a schedule', 'a month. Press' in send('/local?tab=set', ok=0, do='set', words='garlic\nholy water', size=7, km=1, device='mobile', every='weekly'))
        # One name with more than one shop, and a business that is chosen from the list
        was = json.load(open(f'{folder}/p{P}/maps.json')); r = send('/local', do='find', name='Whitby'); want('which one is it', 'Which one is it?' in r and r.count('>This one<') == 2 and json.load(open(f'{folder}/p{P}/maps.json')) == was, r[:200])
        r = send('/local', ok=0, do='pick', name='Whitby', cid='10004273'); want('it is this one', '<h1>Whitby Abbey Gifts</h1>' in r and not json.load(open(f'{folder}/p{P}/maps.json'))['words']); want('nobody chose that one', 'Look for the name again' in send('/local', ok=0, do='pick', name='Whitby', cid='7'))
        send('/local', do='find', name='Van Helsing Supplies, Whitby'); now = json.load(open(f'{folder}/p{P}/maps.json')); want('one name, one shop', now['place']['cid'] == was['place']['cid'] and 'That costs $0.0020' in send('/local', ok=0, do='find', name='Somebody else'), now['place'])
        want('a speed test', 'That costs $0.050.' in send('/audit?new=1', ok=0, url=home + '/shop', most=50, speed=5))
        send('/saved', do='type', words='amber\nbirch', tags='wood', country=2826, lang='en'); send('/saved', do='type', words='cedar', tags='tree', country=2352, lang='is')
        r = jar.open(f'{home}/{P}/saved?tag=wood').read().decode(); want('the numbers of one tag', 'Ask the numbers of 2<' in r and stood(r, 'oknumbers') == .01224)
        r = jar.open(f'{home}/{P}/saved?tag=tree').read().decode(); want('a country with less data', 'Ask the numbers of 1<' in r and stood(r, 'oknumbers') == .09)
        send('/saved?tag=wood', do='numbers'); saved = {x['w']['word']: x['w'] for x in json.load(open(f'{folder}/p{P}/words.json'))}
        want('only those were asked', all(saved[x].get('volume') is not None for x in ('amber', 'birch')) and saved['cedar'].get('volume') is None, saved.get('cedar'))
        send('/saved', do='type', words='is birch safe?\nabc', country=2352, lang='is'); r = jar.open(f'{home}/{P}/saved').read().decode(); want('only what can be asked is counted', 'Ask the numbers of 2<' in r, re.findall(r'Ask the numbers[^<]*', r)); send('/saved', do='numbers')
        saved = {x['w']['word']: x['w'] for x in json.load(open(f'{folder}/p{P}/words.json'))}; want('what nobody knows is unknown', saved['is birch safe?'].get('volume') is None and saved['cedar'].get('volume') is not None and 'Ask the numbers' not in jar.open(f'{home}/{P}/saved').read().decode(), saved['is birch safe?'])
        t = ranks()[0]; file = f"{folder}/p{P}/ranks/{t['id']}.now.json"; r = jar.open(f"{home}/{P}/rankings?id={t['id']}").read().decode(); two = re.search(r'Check now<span>(\$[\d.]+), at most (\$[\d.]+)</span>', r); want('a check says the most that it can cost', two and float(two[1][1:]) < float(two[2][1:]) == round(stood(r, 'ok'), 2), two and two[0])
        want('not without the higher price', 'at most' in send(f"/rankings?id={t['id']}", ok=stood(r, 'ok') - .01, do='check', id=t['id']) and not os.path.exists(file)); n = len(t['words'])
        send(f"/rankings?id={t['id']}", do='check', id=t['id']); send(f"/rankings?id={t['id']}", do='add', id=t['id'], words='a late one'); want('a check keeps to its keywords', not os.path.exists(file) or len(json.load(open(file))['words']) == n)
        for _ in range(60):
            if not os.path.exists(file): break
            time.sleep(.3)
        last = json.loads(open(f"{folder}/p{P}/ranks/{t['id']}.log").read().strip().split('\n')[-1]); want('and the new one waits', len(ranks()[0]['words']) == n + 1 and len(last['rows']) == n, (n, len(last['rows'])))
        # A folder, one page, and links to them
        read = lambda path: jar.open(f'{home}/{P}{path}').read().decode()
        r = read('/sites?q=vanhelsing.example/stakes'); r = send('/sites?q=vanhelsing.example/stakes', again=0) if 'Look it up' in r else r; want('the page of a folder', 'keywords it is found for' in r and 'With everything in it' in r and 'See the past year' not in r, r[:200]); want('the pages in it', '/stakes' in send('/sites?q=vanhelsing.example/stakes&tab=pages', again=0))
        r = send('/links?q=vanhelsing.example/stakes', again=0); want('links to a folder', 'websites link to it' in r and '<span>of 100 for its weight' not in r and '>Words<' not in r); r = send('/links?q=vanhelsing.example/stakes&scope=exact_url', again=0); want('links to one page', '<span>of 100 for its weight' in r and 'in the past year' not in r and '>Linked pages<' not in r)
        # An audit that comes back by itself
        send('/audit', url=home + '/shop', most=50, speed=0); a = json.load(open(f'{folder}/p{P}/audits.json'))[-1]['id']
        for _ in range(60):
            if 'of 100 for its health' in read(f'/audit?id={a}'): break
            time.sleep(.3)
        r = send(f'/audit?id={a}', do='repeat', id=a, every='weekly', hour=7, weekday=1); file = f'{folder}/p{P}/auditplan.json'; plan_ = json.load(open(file)); want('an audit every week', 'Every Monday at 07:00' in r and plan_['audit']['most'] == 50 and plan_['rhythm']['next'] > time.time() * 1000, r[:200])
        plan_['rhythm']['next'] = 1; json.dump(plan_, open(file, 'w')); n = len(json.load(open(f'{folder}/p{P}/audits.json')))
        for _ in range(40):
            if len(json.load(open(f'{folder}/p{P}/audits.json'))) > n: break
            time.sleep(.3)
        want('it starts by itself, once', len(json.load(open(f'{folder}/p{P}/audits.json'))) == n + 1 and json.load(open(file))['rhythm']['next'] > time.time() * 1000)
        want('the costs of a month', 'Costs' in jar.open(home + '/costs?month=2026-01').read().decode()); want('ideas for a small country', 'holy water' in send('/keywords', q='holy water', country=2352, lang='is')); r = send('/keywords', ok=.06, q='garlic', country=2352, lang='is'); want('they cost more', 'That costs $0.090' in r)
        want('a kind of report', 'Every month, one page.' in send('/reports', do='keep', name='Month', text='Every month, one page.')); want('it is gone again', 'Every month, one page.' not in send('/reports', do='forget', id=json.load(open(f'{folder}/p{P}/templates.json'))[-1]['id']))
        want('telling Bing about a page', 'Put a file at' in send('/console?tab=check&url=/stakes', do='tell', url='https://vanhelsing.example/stakes'))
        want('a project that is put away and brought back', '<main>' in send('/project', do='archive') and 'How far down you are' in send('/project', do='archive'))
        for path in ('/costs', '/setup', '/new'): want(f'the page {path}', b'<main>' in jar.open(home + path).read())
finally:
    server.terminate(); server.wait(10)
    subprocess.run(['rm', '-r', folder])
print(json.dumps({'done': done, 'bad': bad, 'used': sorted(used)}))
