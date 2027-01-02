#!/usr/bin/env python3
"""Works with a stand-in for treg that loses answers, says no and is slow, and kills the program in the middle of its work.
In the end the books have to agree: every question was paid once, and every cent is on the page Costs.

    python3 bench/live.py ./bloodseo [first|ranks|lost|capped|changed|limit|rounds|own|alone]

The last two have an account of their own at DataForSEO. That one can't give an answer again that got lost, so there the rule is
another one: nothing is asked again by itself, and what got lost is on the page Costs as maybe paid.

Nothing leaves this computer. The nine parts run next to each other, each with its own stand-in, in about a minute."""
import collections, concurrent.futures, http.cookiejar, json, os, re, signal, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request

program, here = os.path.abspath(sys.argv[1]), os.path.dirname(os.path.abspath(__file__))
PARTS = ('first', 'ranks', 'lost', 'capped', 'changed', 'limit', 'rounds', 'own', 'alone')
OWN = {'login': 'dracula@vanhelsing.example', 'password': 'garlic'}
if len(sys.argv) < 3:
    all_ = [subprocess.Popen([sys.executable, '-I', __file__, program, x]) for x in PARTS]
    sys.exit(max(x.wait() for x in all_))
part = sys.argv[2]
root = tempfile.mkdtemp(prefix=f'bloodseo-{part}-'); folder = root + '/real'
DEMO, TREG, REAL = (int(os.environ.get('PORTS', 7992)) + 3 * PARTS.index(part) + i for i in range(3))
home, bad, done = f'http://localhost:{REAL}', [], 0
quiet = dict(stdout=subprocess.DEVNULL, stderr=open(root + '/treg.log', 'w'))
running, began = {}, time.time()


def up(port, path='/health'):
    for _ in range(80):
        try: return urllib.request.urlopen(f'http://localhost:{port}{path}', timeout=1).status
        except urllib.error.HTTPError as e: return e.code
        except OSError: time.sleep(.1)
    raise SystemExit(f'nothing on port {port}')


def start(**env):
    running['real'] = subprocess.Popen([program, '--data', folder, '--port', str(REAL)], env={**{k: v for k, v in os.environ.items() if not k.startswith(('DATAFORSEO_', 'TREG_'))}, 'TREG_URL': f'http://localhost:{TREG}', 'DATAFORSEO_URL': f'http://localhost:{TREG}', **env}, stdout=subprocess.DEVNULL, stderr=open(root + '/real.log', 'a'))
    up(REAL)


def kill(how=signal.SIGKILL):
    t = time.time(); running['real'].send_signal(how); running['real'].wait(20); return time.time() - t


def want(what, ok, saw=''):
    global done
    done += 1
    if not ok: bad.append(f'{what}: {str(saw)[:400]}')
    if '-v' in sys.argv: print(f'{time.time() - began:5.1f} {what}', flush=True)


def paid(what): return [x for x in treg('/books')['paid'] if what in x['path']]


def treg(path): return json.load(urllib.request.urlopen(f'http://localhost:{TREG}{path}', timeout=10))


def call(tool, **args):
    r = urllib.request.Request(home + '/mcp', json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call', 'params': {'name': tool, 'arguments': args}}).encode(), {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    try: r = json.load(urllib.request.urlopen(r, timeout=45))['result']
    except TimeoutError: return f'{tool} took too long', True
    return r['content'][0]['text'], r['isError']


def page(path, **form):
    # What the person read on the button: more than it costs
    if form: form = {**{'ok' + x: 99 for x in ('', 'month', form.get('do', ''))}, **form}
    try:
        r = jar.open(home + path, urllib.parse.urlencode(form, doseq=True).encode() if form else None, timeout=45)
        return r.status, r.read().decode()
    except urllib.error.HTTPError as e: return e.code, e.read().decode()


def until(what, test, secs=200):
    """Mostly this takes seconds. But when treg is gone three times in a row, a job waits a minute, and then two."""
    end = time.time() + secs
    while time.time() < end:
        r = test()
        if r: return r
        time.sleep(.3)
    want(what + ' in time', False)


try:
    running['demo'] = subprocess.Popen([program, 'demo', '--data', root + '/demo', '--port', str(DEMO)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); up(DEMO)
    running['treg'] = subprocess.Popen([sys.executable, '-I', here + '/treg.py', str(TREG), str(DEMO)], **quiet); up(TREG, '/books')

    # Two parts work without curl, with the program's own way to talk to others
    bare = dict(PATH='/nowhere') if part in ('lost', 'alone') else {}
    start(**bare); key = json.load(open(folder + '/settings.json'))['key']
    jar = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    want('the first page asks for a website', 'Which website is it about?' in page(f'/login?key={key}')[1])
    s, body = page('/new', site='https://www.vanhelsing.example/shop', name='', brand='Van Helsing Supplies', country='2826', lang='en'); want('a new project', s == 200 and 'Take a first look' in body, body)
    P = json.load(open(folder + '/projects.json'))[0]['id']; p = {'projectId': str(P)}
    want('no token yet', 'needs a token' in page(f'/{P}', do='look')[1])
    if part != 'alone': want('a wrong token', 'know this token' in page('/setup', token='wrong')[1]); want('a right token', 'that ends with <code>oken' in page('/setup', token=' treg_test_token ')[1])

    if part == 'own':
        # A check is going on through treg when the account comes, and what treg asked is still fetched there
        t = re.search(r'tracker (\d+)', call('create_rank_tracker', **p)[0])[1]; call('add_rank_tracking_keywords', trackerId=t, keywords=['hawthorn', 'mirror', 'crossbow'], **p); call('run_rank_tracker', trackerId=t, maxCostCredits=5000, **p); until('the tasks at treg', lambda: paid('organic/task_post'))
        text = page('/setup', do='own', **{**OWN, 'password': 'wrong'})[1]; want('a wrong login', 'take this login' in text and OWN['login'] in text and 'details class="aside" open' in text, text)
        text = page('/setup', do='own', **OWN)[1]; want('a right login', f'asks DataForSEO as <code>{OWN["login"]}' in text and 'garlic' not in text, text)
        log = f'{folder}/p{P}/ranks/{t}.log'; until('the check', lambda: os.path.exists(log)); x = json.loads(open(log).read()); want('the check is whole', len(x['rows']) == 3 and not x['missed'] and [y.get('own') for y in paid('organic/task_post')] == [None], x)
        text = page('/costs')[1]; want('what is left in both', '$0.87' in text and 'left at treg' in text and '$41.50' in text and 'left at DataForSEO' in text, text)
        text = call('whoami')[0]; want('whoami', 'an account of its own, and has a token of treg.to' in text, text)

    if part in ('first', 'own'):
        if part == 'first': want('what is left', '$0.87' in page('/costs')[1])
        # An answer that gets lost at DataForSEO is asked again by whoever presses the button again
        for _ in range(1 if part == 'first' else 9):
            s, body = page(f'/{P}', do='look')
            if os.path.exists(f'{folder}/p{P}/audits.json'): break
        want('the first look', 'visits a month from Google' in body, body)
        # The audit of a website that doesn't exist ends by itself
        until('the audit', lambda: 'answer' in call('get_audit_status', auditId=str(json.load(open(f'{folder}/p{P}/audits.json'))[0]['id']), **p)[0])

        # One of everything, while the line breaks now and then
        near = {'latitude': 54.4863, 'longitude': -0.6133, 'radiusKm': 10}; shop = dict(businessName='Van Helsing Supplies')
        tools = [('research_keywords', dict(seeds=[{'seed': 'wooden stake'}])), ('get_keyword_metrics', dict(keywords=['holy water', 'garlic necklace'])), ('get_keyword_metrics', dict(keywords=['holy water'], locationName='Whitby,England,United Kingdom')),
                 ('get_serp_results', dict(queries=['holy water', 'site:vanhelsing.example stakes'], depth=20)), ('get_domain_overview', dict(domain='stakesandmore.example')), ('get_ranked_keywords', dict(target='vanhelsing.example')), ('get_domain_keyword_suggestions', dict(domain='stakesandmore.example')),
                 ('find_serp_competitors', dict(keywords=['holy water', 'wooden stake'])), ('get_backlinks_overview', dict(target='vanhelsing.example')), ('get_backlinks_profile', dict(target='vanhelsing.example')), ('explore_prompt', dict(prompt='Where can I buy a good wooden stake?', models=['chat_gpt', 'gemini', 'google_ai_mode', 'perplexity', 'claude'])),
                 ('get_business_profile', shop), ('get_business_reviews', shop), ('get_business_updates', shop), ('get_google_business_questions', shop), ('search_local_businesses', dict(near=near, categories=['hardware_store'])), ('get_local_serp_results', dict(keyword='vampire hunting shop')),
                 ('get_local_rank_grid', dict(keyword='holy water', target={'name': 'Van Helsing Supplies'}, center={'latitude': 54.4863, 'longitude': -0.6133}, gridSize=5, spacingKm=1)), ('list_google_analytics_properties', {}), ('search_news', dict(query='vampires')), ('search_google_jobs', dict(keyword='night watch')), ('search_web', dict(query='vampire hunters')), ('get_brand_profile', dict(domain='vanhelsing.example')), ('get_website_styleguide', dict(domain='vanhelsing.example')), ('scrape_page', dict(url='https://vanhelsing.example/', jsonInstructions='The name and the year')),
                 ('search_web', dict(query='vampire hunters', freshness='last_month')), ('get_serp_results', dict(queries=['garlic', 'how to kill a vampire'], finalUrls=True))]
        def one(x):
            for _ in range(3 if part == 'first' else 9):
                text, wrong = call(x[0], **p, **x[1])
                # What opens hidden addresses can get lost too, and is asked again with the next call
                if not wrong and 'pending' not in text[:20] and (part == 'first' or 'goto?' not in text and ('finalUrls' not in x[1] or '/vanhelsing.example/' in text)): return True, text
            return False, text
        for x, (ok, text) in zip(tools, concurrent.futures.ThreadPoolExecutor(6).map(one, tools)):
            want(x[0], ok, text)
            # Nobody can read a page behind an address of Google, and a tail of Google makes two pages of one
            want(f'{x[0]} {json.dumps(x[1])[:60]} shows no hidden address', 'goto?' not in text and 'srsltid' not in text, text)
            if x[0] == 'get_serp_results': want('it says what is hidden' if 'finalUrls' not in x[1] else 'it opens them', ('finalUrls: true opens them' in text) == ('finalUrls' not in x[1]) and ('/vanhelsing.example/' in text) == ('finalUrls' in x[1]), text)
        # These need each other
        for x in (('list_search_console_sites', {}), ('set_search_console_site', dict(siteUrl='sc-domain:vanhelsing.example')), ('get_search_console_performance', {})): ok, text = one(x); want(x[0], ok, text)

    if part == 'first':
        # Answers get lost after they were paid. The next time they are free.
        n = len(treg('/books')['paid']); treg('/mode/lossy'); text, wrong = call('get_backlinks_overview', target='holywaterdirect.example', **p); treg('/mode/fine')
        text, wrong = call('get_backlinks_overview', target='holywaterdirect.example', **p); want('a lost answer', not wrong and 'referringDomains' in text, text); prints = collections.Counter(x['print'] for x in treg('/books')['paid'][n:]); want('it was paid once', prints and max(prints.values()) == 1, prints)
        # What people read when it can't be done
        treg('/mode/poor'); text, wrong = call('get_domain_overview', domain='garlicworld.example', **p); want('no money', wrong and 'not enough money left at treg' in text, text)
        treg('/mode/unconnected'); text, wrong = call('get_search_console_performance', startDate='2026-01-01', endDate='2026-01-07', **p); want('Google is not connected', wrong and 'treg.to/app#connections' in text, text)
        treg('/mode/gone'); t0 = time.time(); text, wrong = call('get_domain_overview', domain='batwatch.example', **p); want('treg is gone', wrong and "can't be reached" in text and time.time() - t0 < 15, text); want('the costs still open', page('/costs')[0] == 200)
        treg('/mode/fine'); text, wrong = call('get_domain_overview', domain='batwatch.example', **p); want('and there again', not wrong, text)
        page('/costs', limit='0.10'); n = len(treg('/books')['paid']); text, wrong = call('get_domain_overview', domain='repelall.example', **p); want('the limit of a day', wrong and 'that you allow a day' in text and len(treg('/books')['paid']) == n, text)

    if part == 'ranks':
        # A check of 130 keywords on two devices, and the program is killed twice
        words = [f'{a} {b}'.strip() for a in ('wooden stake', 'holy water', 'garlic', 'silver bullets', 'coffin nails') for b in ('', *(f'number {i}' for i in range(20)))]
        t = re.search(r'tracker (\d+)', call('create_rank_tracker', devices='both', **p)[0])[1]
        for i in range(0, len(words), 100): call('add_rank_tracking_keywords', trackerId=t, keywords=words[i:i + 100], **p)
        want('a check starts', 'started' in call('run_rank_tracker', trackerId=t, maxCostCredits=5000, **p)[0])
        until('the first tasks', lambda: len(paid('organic/task_post')) >= 2); kill(); start()
        until('all tasks', lambda: len(paid('organic/task_post')) >= 3); time.sleep(1); kill(); start()
        log = f'{folder}/p{P}/ranks/{t}.log'; until('the check', lambda: os.path.exists(log) and open(log).read().count('\n') == 2)
        rows = [json.loads(l) for l in open(log)]
        want('every keyword was looked up on both devices', [len(r['rows']) for r in rows] == [len(words)] * 2 and not any(r['missed'] for r in rows), [(len(r['rows']), r['missed']) for r in rows])
        want('three batches were paid', len(paid('organic/task_post')) == 3, len(paid('organic/task_post')))

    if part == 'lost':
        # The button is pressed three times at once, the answer gets lost, keywords come along, the program is killed, and the computer sleeps for hours
        words = ['wooden stake', 'holy water', 'garlic', 'silver bullets', 'coffin nails']
        t = re.search(r'tracker (\d+)', call('create_rank_tracker', devices='both', **p)[0])[1]; call('add_rank_tracking_keywords', trackerId=t, keywords=words, **p)
        treg('/mode/lossy'); press = lambda _: page(f'/{P}/rankings?id={t}', do='check', id=t); list(concurrent.futures.ThreadPoolExecutor(3).map(press, range(3)))
        until('a batch without an answer', lambda: paid('organic/task_post')); call('add_rank_tracking_keywords', trackerId=t, keywords=['hawthorn', 'mirror'], **p); kill()
        now = f'{folder}/p{P}/ranks/{t}.now.json'; x = json.load(open(now)); x['at'] -= 4 * 3600_000; json.dump(x, open(now, 'w')); treg('/mode/fine'); start(**bare)
        log = f'{folder}/p{P}/ranks/{t}.log'; until('the check', lambda: os.path.exists(log) and open(log).read().count('\n') == 2); rows = [json.loads(l) for l in open(log)]
        want('the check is whole', all(len(x['rows']) >= len(words) and not x['missed'] for x in rows), [(len(x['rows']), x['missed']) for x in rows])
        want('the batch that got lost was paid once', len(paid('organic/task_post')) == 1 + (len(rows[0]['rows']) > len(words)), len(paid('organic/task_post')))

    def again():
        # A job that has to wait goes on now, and not in a minute
        for f in os.listdir(folder + '/todo'): x = json.load(open(f'{folder}/todo/{f}')); x['after'] = 0; json.dump(x, open(f'{folder}/todo/{f}', 'w'))
    waits = lambda: any(json.load(open(f'{folder}/todo/{f}')).get('tries') for f in os.listdir(folder + '/todo'))

    if part == 'capped':
        # While treg says no for a while, nothing that is paid gets lost
        t = re.search(r'tracker (\d+)', call('create_rank_tracker', **p)[0])[1]; call('add_rank_tracking_keywords', trackerId=t, keywords=['wooden stake', 'holy water', 'garlic', 'silver bullets', 'coffin nails'], **p); log = f'{folder}/p{P}/ranks/{t}.log'
        call('run_rank_tracker', trackerId=t, maxCostCredits=5000, **p); until('the batch', lambda: paid('organic/task_post'))
        for no in ('capped', 'nowhere'):
            treg('/mode/' + no); until(f'the check waits while treg is {no}', waits); want('nothing is given up', not os.path.exists(log) and 'goes on by itself' in page(f'/{P}/rankings')[1])
            kill(); [json.dump({**json.load(open(f'{folder}/todo/{f}')), 'after': 0, 'tries': 0}, open(f'{folder}/todo/{f}', 'w')) for f in os.listdir(folder + '/todo')]; start()
        treg('/mode/fine'); again(); until('the check', lambda: os.path.exists(log)); want('it is whole, and paid once', len(json.loads(open(log).read())['rows']) == 5 and len(paid('organic/task_post')) == 1, open(log).read())

    if part == 'changed':
        # Two questions were agreed, and ten more come while they wait
        call('save_ai_visibility_tracker', engines=['chatgpt'], prompts=[{'text': f'Is garlic {i} enough?'} for i in range(2)], **p); treg('/mode/gone'); r = call('run_ai_visibility_check', maxCostUsd=.01, **p)[0]; want('two answers were agreed', '2 answers for about $0.0080' in r, r); until('the round waits', waits)
        call('save_ai_visibility_tracker', engines=['chatgpt', 'claude', 'perplexity'], prompts=[{'text': f'Is silver {i} enough?'} for i in range(10)], **p); treg('/mode/fine'); again(); runs = lambda: json.load(open(f'{folder}/p{P}/airuns.json'))[-1]; until('the round', lambda: runs()['state'] != 'running')
        want('two were asked', runs()['done'] == runs()['all'] == 2 and len(paid('llm_scraper')) == 2 and not paid('llm_responses') and abs(runs()['cost'] - .008) < 1e-6, runs())

    if part == 'limit':
        # A map of three batches doesn't fit in the limit of a day, so not even the first one is asked
        os.makedirs(f'{folder}/p{P}', exist_ok=True)
        json.dump({'place': {'name': 'Van Helsing Supplies', 'cid': '13', 'lat': 54.4858, 'lng': -.6206}, 'words': [{'id': 900 + i, 'word': f'stake {i}'} for i in range(5)], 'size': 7, 'km': 1}, open(f'{folder}/p{P}/maps.json', 'w'))
        page('/costs', limit='0.10'); page(f'/{P}/local', do='look'); why = lambda: json.load(open(f'{folder}/p{P}/maps.json'))['why']; until('the map is refused', why); want('all of it or nothing', 'costs about $0.15' in why() and not paid('maps/task_post'), why())
        page('/costs', limit='5'); page(f'/{P}/local', do='look'); until('the map', lambda: os.path.exists(f'{folder}/p{P}/maps/904.log')); want('three batches', len(paid('maps/task_post')) == 3 and not why(), len(paid('maps/task_post')))

    if part == 'rounds':
        # AI answers, a map and reviews at the same time, and killed in the middle
        call('save_ai_visibility_tracker', engines=['chatgpt', 'gemini', 'google_ai_overview', 'google_ai_mode', 'perplexity', 'claude'], prompts=[{'text': f'Is a {w} enough against {n} vampires?'} for w in ('stake', 'bottle of holy water') for n in ('two', 'three', 'four')], **p)
        call('set_ai_visibility_schedule', enabled=True, scheduleInterval='daily', **p)
        kill(signal.SIGTERM); x = json.load(open(f'{folder}/p{P}/ai.json')); x['rhythm']['next'] = 1; json.dump(x, open(f'{folder}/p{P}/ai.json', 'w'))
        json.dump({'place': {'name': 'Van Helsing Supplies', 'cid': '13', 'lat': 54.4858, 'lng': -.6206}, 'words': [{'id': 901, 'word': 'holy water'}, {'id': 902, 'word': 'garlic'}], 'size': 5, 'km': 1}, open(f'{folder}/p{P}/maps.json', 'w'))
        start(); list(concurrent.futures.ThreadPoolExecutor(4).map(lambda x: page(f'/{P}/local', do=x), ('look', 'look', 'reviews', 'reviews')))
        until('the map is asked', lambda: paid('maps/task_post')); kill(); start(); time.sleep(3); kill(); start()
        until('the round', lambda: json.load(open(f'{folder}/p{P}/airuns.json'))[0]['state'] != 'running')
        run = json.load(open(f'{folder}/p{P}/airuns.json'))[0]; want('all six answer every question', run['state'] == 'done' and run['done'] == 36 and run['failed'] == 0, run)
        until('the map', lambda: os.path.exists(f'{folder}/p{P}/maps/902.log')); m = json.loads(open(f'{folder}/p{P}/maps/902.log').read().split('\n')[0]); want('every point of the map', len(m['places']) == 25 and 999 not in m['places'], m['places'])
        until('the reviews', lambda: os.path.exists(f'{folder}/p{P}/maps/reviews.json')); want('reviews', len(json.load(open(f'{folder}/p{P}/maps/reviews.json'))['rows']) > 5)
        want('one map and one time the reviews, although both buttons were pressed twice', [len(paid(x + '/task_post')) for x in ('maps', 'reviews')] == [1, 1], [len(paid(x + '/task_post')) for x in ('maps', 'reviews')])

    if part == 'own':
        # What people read when it can't be done
        treg('/mode/poor'); text, wrong = call('get_domain_overview', domain='garlicworld.example', **p); want('no money', wrong and 'not enough money left at DataForSEO' in text, text)
        treg('/mode/lossy'); n = len(treg('/books')['paid']); text, wrong = call('get_backlinks_overview', target='holywaterdirect.example', **p); want('a lost answer', wrong and 'If you ask again, you pay again' in text, text)
        want('it was asked once', max(collections.Counter(x['print'] for x in treg('/books')['paid'][n:]).values()) == 1); want('it is in the costs', 'no answer, maybe paid' in page('/costs')[1])
        text, wrong = call('get_local_rank_grid', keyword='hawthorn', target={'name': 'Van Helsing Supplies'}, center={'latitude': 54.4863, 'longitude': -0.6133}, gridSize=3, **p); want('a map with lost points is still a map', not wrong and text.count('no answer') == 9, text)
        treg('/mode/fine')
        # Without the account treg does everything again. But what waits for an answer there doesn't get it anymore, and the page says so first
        call('add_rank_tracking_keywords', trackerId=t, keywords=['silver', 'ash', 'bell'], **p); call('run_rank_tracker', trackerId=t, maxCostCredits=5000, **p); until('tasks at DataForSEO', lambda: [x for x in paid('organic/task_post') if x.get('own')]); text = page('/setup', do='forget_own')[1]
        if os.listdir(folder + '/todo'): want('it asks first', 'only this account can get' in text and 'name="sure"' in text, text)
        until('the check', lambda: not os.listdir(folder + '/todo'))
        want('the account is forgotten', 'I have an account at DataForSEO' in page('/setup', do='forget_own', sure='1')[1] and 'dataforseo_login": ""' in open(folder + '/settings.json').read()); n = len(treg('/books')['paid']); text, wrong = call('get_domain_overview', domain='batwatch.example', **p); new = treg('/books')['paid'][n:]; want('treg does it again', not wrong and new and not any(x.get('own') for x in new), (text, new))

    if part == 'alone':
        # Only an account at DataForSEO, from the environment, and no token of treg
        mine = dict(bare, DATAFORSEO_LOGIN=OWN['login'], DATAFORSEO_PASSWORD=OWN['password'])
        kill(signal.SIGTERM); start(**mine); text = page('/setup')[1]
        want('the account comes from the environment', text.count('from the environment') == 1 and 'name="login"' in text and not json.load(open(folder + '/settings.json'))['dataforseo_login'], text)
        text, wrong = call('search_web', query='vampire hunters', **p); want('treg is missing for the rest', wrong and 'needs a token of treg.to' in text, text)
        ranks = lambda words: (t := re.search(r'tracker (\d+)', call('create_rank_tracker', devices='both', **p)[0])[1], call('add_rank_tracking_keywords', trackerId=t, keywords=words, **p))[0]
        check = lambda t: call('run_rank_tracker', trackerId=t, maxCostCredits=5000, **p)
        why = lambda t: next(x for x in json.load(open(f'{folder}/p{P}/trackers.json')) if str(x['id']) == t)['why']
        # The answer to a batch gets lost. Nobody asks it again, also after a restart, until somebody presses the button
        for n, how in enumerate(('lossy', 'halfway')):
            treg('/mode/' + how); t = ranks([f'{how} {i}' for i in range(5)]); check(t); until(f'the check gives up when DataForSEO is {how}', lambda: 'you pay again' in why(t)); kill(); start(**mine); time.sleep(2)
            want(f'it was asked once when DataForSEO is {how}', len(paid('organic/task_post')) == n + 1, len(paid('organic/task_post')))
        # Now it works, and the program is killed twice
        words = [f'{a} {b}'.strip() for a in ('wooden stake', 'holy water', 'garlic') for b in ('', *(f'number {i}' for i in range(25)))]
        treg('/mode/fine'); n = len(paid('organic/task_post')); t = ranks(words); check(t)
        until('the first tasks', lambda: len(paid('organic/task_post')) > n); kill(); start(**mine); time.sleep(1); kill(); start(**mine)
        call('save_ai_visibility_tracker', engines=['chatgpt', 'gemini', 'perplexity', 'claude'], prompts=[{'text': f'Is a {w} enough against {n} vampires?'} for w in ('stake', 'bottle of holy water') for n in ('two', 'three', 'four')], **p); call('run_ai_visibility_check', maxCostUsd=1, **p)
        log = f'{folder}/p{P}/ranks/{t}.log'; until('the check ends', lambda: os.path.exists(log) or why(t)); rows = [json.loads(l) for l in open(log)] if os.path.exists(log) else []
        want('every keyword has a place, or the page says why not', why(t) if not rows else sum(len(x['rows']) + x['missed'] for x in rows) >= 2 * len(words) and (why(t) or not any(x['missed'] for x in rows)), ([(len(x['rows']), x['missed']) for x in rows], why(t)))
        runs = lambda: json.load(open(f'{folder}/p{P}/airuns.json'))[-1]; until('the round', lambda: runs()['state'] != 'running'); want('every question has an answer, or says why not', runs()['done'] == 24, runs())
        # An audit starts over when the program stops, and doesn't test the speed of a page a second time
        treg('/mode/slow'); page(f'/{P}/audit', do='start', url=f'http://localhost:{DEMO}/shop', most='5', speed='2'); until('a speed test', lambda: paid('lighthouse')); time.sleep(1); kill(); treg('/mode/fine'); start(**mine)
        audit = lambda: json.load(open(f'{folder}/p{P}/audits.json'))[-1]; until('the audit', lambda: audit()['state'] in ('done', 'failed')); want('the audit is whole', audit()['state'] == 'done' and len(paid('lighthouse')) == 4, (audit(), len(paid('lighthouse'))))
        # Nobody pressed a button twice, so nothing went out twice, lost or not
        again = {k: v for k, v in collections.Counter((x['path'], x['print']) for x in treg('/books')['paid']).items() if v > 1}; want('nothing was asked twice', not again, again)

    until('no more jobs', lambda: not os.listdir(folder + '/todo'))
    # What treg held and didn't take comes off the books. Mostly the program looks after a minute, and here right away
    def settled():
        f = folder + '/held.json'; held = json.load(open(f)) if os.path.exists(f) else []
        if any(x['next'] for x in held): json.dump([{**x, 'next': 0} for x in held], open(f + '.new', 'w')); os.replace(f + '.new', f)
        open_ = {x['id'] for x in treg('/books')['paid'] if x.get('settled') is False}
        return all(x['id'] in open_ for x in held)
    until('the books are settled', settled, 60); secs = kill(signal.SIGTERM); want('it stops at once', secs < 4, secs)

    # The books
    books = treg('/books'); theirs = sum(x['micro'] for x in books['paid'])
    ours = [json.loads(l) for f in os.listdir(folder + '/spent') for l in open(f'{folder}/spent/{f}')]
    # What came here is in the books to the cent. What got lost at DataForSEO is there too, and says that it is maybe paid
    came, lost = [x for x in books['paid'] if not x.get('lost')], [x for x in books['paid'] if x.get('lost')]; maybe = [x for x in ours if x['maybe']]
    real = {x['id']: x['cost'] * 1e6 for x in ours if x['own'] and not x['maybe']}; mine = {x['id']: x['micro'] for x in came if x.get('own')}
    want('every cent at treg is written down', abs(sum(x['micro'] for x in came if not x.get('own')) - sum(x['cost'] for x in ours if not x['own'] and not x['maybe']) * 1e6) < 1, ours)
    # A program that is killed can have its answer and no time to write it down, and it can't know whether its question got there
    lost += [x for x in came if x.get('own') and x['id'] not in real]; kills = 3 if part == 'alone' else 0
    want('every cent at DataForSEO is written down', all(abs(mine.get(k, 0) - v) < 1 for k, v in real.items()) and len(mine) - len(real) <= kills, {k: (mine.get(k), real.get(k)) for k in {*mine, *real} if abs(mine.get(k, 0) - real.get(k, 0)) > 1})
    need, have = (collections.Counter(x['path'] for x in l) for l in (lost, maybe))
    want('what got lost is maybe paid', not need - have and sum((have - need).values()) <= kills and sum(x['cost'] for x in maybe) * 1e6 >= sum(x['micro'] for x in lost) - 1, (need, have))
    twice = {k: v for k, v in collections.Counter((x['path'], x['print']) for x in came).items() if v > 1}; want('nothing was paid twice', not twice, twice)
    want('no question is still open', json.load(open(folder + '/open.json')) == [], open(folder + '/open.json').read())
    want('nothing cost more than the most that treg expected', 'TOO DEAR' not in open(root + '/treg.log').read(), open(root + '/treg.log').read())
    print(f"{part}: {len(books['paid'])} questions paid, ${theirs / 1e6:.2f} together. treg said {', '.join(f'{v} times {k}' for k, v in sorted(books['said'].items()))}.")
finally:
    for x in running.values(): x.kill(); x.wait()
    if not bad: subprocess.run(['rm', '-r', root])
print(f'{part}: {done - len(bad)} of {done} as they should be, in {time.time() - began:.0f} seconds' + (f'. The files are in {root}' + ''.join('\n  no: ' + x for x in bad) if bad else ''), flush=True)
sys.exit(1 if bad else 0)
