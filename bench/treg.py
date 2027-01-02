#!/usr/bin/env python3
"""A stand-in for treg.to, to test with: it works by the same rules, and everything that can go wrong does.

    python3 bench/treg.py PORT DEMO_PORT [--calm]

The numbers come from `bloodseo demo` on DEMO_PORT. Rules from treg's own source (github.com/superdesigndev/treg) and from
what the real one did on 2 January 2027: a token in X-Treg-Token, a refusal before anything is sent when a question can cost
more than X-Treg-Route-Max-Cost, one payment for one Idempotency-Key for a day, X-Treg-Error on its own refusals. For what goes in the queue it holds the highest price, and
takes less when the first answer is there. In answers that come right away, Google hides the address of every page. It keeps
books: GET /books.

Behind /v3/ it is DataForSEO itself, for who has an account there. That one works by other rules, from its docs and from what the
real one answers to a wrong login: a login and a password, the cost in the answer, status 200 for nearly everything, and no labels,
so who asks twice pays twice."""
import base64, hashlib, http.server, json, os, random, re, select, socket, socketserver, sys, threading, time, urllib.error, urllib.request

TOKEN = 'treg_test_token'
LOGIN = 'dracula@vanhelsing.example', 'garlic'
OPERATOR = re.compile(r'\b(?:allinanchor|allintext|allintitle|allinurl|cache|define|definition|filetype|id|inanchor|info|intext|intitle|inurl|link|site):', re.I)


def held(path, tasks):
    """What a question can cost at most, in dollars."""
    t = tasks[0] if tasks else {}
    limit = t.get('limit', 100)
    pages = lambda x: -(-x.get('depth', 10) // 10)
    twice = lambda x: 2 if x.get('priority') == 2 else 1
    # It costs a fraction of a cent, and still it holds five until it is done
    if path == 'treg.web.extract.structured': return 0.05
    if path.startswith(('google-', 'contextdev.', 'treg.')): return 0 if path.startswith('google-') else 0.02 if path.startswith('contextdev.') else 0.0009
    p = path.split('/', 1)[1]
    if '/task_get' in p or 'locations' in p or 'categories' in p: return 0
    if p.startswith('dataforseo_labs/'):
        if 'historical_rank' in p: return 0.15
        if 'domain_rank_overview' in p: return 0.01212
        if 'keyword_overview' in p: limit = max(1, len(t.get('keywords', [])))
        if 'related_keywords' in p: limit = min(limit, {0: 1, 1: 9, 2: 73, 3: 585, 4: 4681}[t.get('depth', 1)])
        return 0.012 + 0.00012 * limit
    if p.startswith('serp/google/organic'):
        unit = 0.0006 if p.endswith('task_post') else 0.002
        return sum(unit * twice(x) * (pages(x) * (5 if OPERATOR.search(x['keyword']) else 1) + bool(x.get('load_async_ai_overview')) + 1) for x in tasks)
    if p == 'serp/google/jobs/task_post': return sum(0.0006 * twice(x) * pages(x) for x in tasks)
    if p == 'serp/google/maps/task_post': return sum(0.0006 * twice(x) * -(-x.get('depth', 100) // 100) for x in tasks)
    if p.endswith('ai_mode/task_post') or p.endswith('llm_scraper/task_post'): return sum(0.0012 * twice(x) for x in tasks)
    if p == 'business_data/google/reviews/task_post': return sum(0.00075 * twice(x) * pages(x) for x in tasks)
    if p == 'business_data/google/extended_reviews/task_post': return sum(0.00075 * twice(x) * (-(-x.get('depth', 20) // 20) + 2) for x in tasks)
    if p == 'business_data/google/my_business_updates/task_post': return sum(twice(x) * (0.0015 + 0.00075 * pages(x)) for x in tasks)
    if p == 'business_data/business_listings/search/live': return 0.012 + 0.00036 * limit
    if p.startswith('backlinks/'): return {'summary': 0.024, 'history': 0.024324}.get(p.split('/')[1], 0.024 + 0.000036 * limit)
    if p.startswith('business_data/'): return 0.0054
    if 'ai_mode' in p or 'llm_scraper' in p: return 0.004
    if 'perplexity' in p: return 0.005861
    if 'claude' in p: return 0.0245
    if 'lighthouse' in p: return 0.005
    if 'search_volume' in p: return 0.09
    if p == 'appendix/goto_url_converter': return 0.001
    return 0.002


HIDDEN = 'https://google.com/goto?url='
# The demo doesn't test the speed of pages
SPEED = {'status_code': 20000, 'tasks': [{'id': 'speed', 'status_code': 20000, 'result': [{'categories': {x: {'score': .9} for x in ('performance', 'accessibility', 'best-practices', 'seo')}, 'audits': {x: {'numericValue': 900} for x in ('largest-contentful-paint', 'cumulative-layout-shift', 'total-blocking-time')}}]}]}


def hide(x):
    """An answer with the addresses behind Google's own."""
    veil = lambda u: HIDDEN + base64.urlsafe_b64encode(u.encode()).decode().rstrip('=')
    if isinstance(x, list): return [hide(y) for y in x]
    if isinstance(x, str): return re.sub(r'\]\((https?://[^)\s]+)\)', lambda m: f']({veil(m[1])})', x)
    if not isinstance(x, dict): return x
    out = {k: hide(v) for k, v in x.items()}
    if str(x.get('url', '')).startswith('http'): out['url'] = veil(x['url']); out['domain'] = 'google.com' if 'domain' in x else None
    return out


def unhide(urls):
    """Every second one of ours has a tail of Google, and what starts with `broken` doesn't open."""
    real = [(u, base64.urlsafe_b64decode(u[len(HIDDEN):] + '==').decode()) for u in dict.fromkeys(urls)]
    return json.dumps({'status_code': 20000, 'tasks': [{'status_code': 20000, 'result': [{'goto': u, 'url': None if '//broken' in r else r + ('?srsltid=AY6E' if i % 2 else '')} for i, (u, r) in enumerate(real)]}]}).encode()


class Books:
    def __init__(self):
        self.lock, self.labels, self.tasks, self.mine, self.paid, self.said, self.mode, self.n = threading.RLock(), {}, {}, {}, [], {}, 'fine', 0


books, dice, calm = Books(), random.Random(int(os.environ.get('DICE', 13))), False


class Door(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(self, *_): pass
    do_POST = do_GET = lambda self: self.work()

    def answer(self, status, body, **more):
        with books.lock: books.said[status] = books.said.get(status, 0) + 1
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        for k, v in more.items(): self.send_header(k.replace('_', '-'), str(v))
        self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(data))); self.end_headers(); self.wfile.write(data)

    def break_off(self):
        self.close_connection = True; self.connection.shutdown(socket.SHUT_RDWR)

    def refuse(self, status, kind, **more):
        self.answer(status, {'detail': {'error': kind, 'message': f'stand-in: {kind}'}}, X_Treg_Error=1, X_Treg_Error_Code=kind, X_Treg_Call_Id=f'r{time.time_ns()}', **more)

    def work(self):
        body = self.rfile.read(int(self.headers.get('Content-Length') or 0))
        if self.path == '/books':
            with books.lock: return self.answer(200, {'paid': books.paid, 'said': books.said, 'tasks': len(books.tasks)})
        if self.path.startswith('/mode/'):
            books.mode = self.path[6:]; return self.answer(200, {})
        if books.mode == 'gone': return self.break_off()
        if self.path.startswith('/v3/'): return self.dataforseo(self.path[4:], body)
        if self.headers.get('X-Treg-Token') != TOKEN: return self.refuse(401, 'unauthorized')
        if self.path == '/auth/me': return self.answer(200, {'org_id': 7, 'org': 'Test'})
        if self.path.startswith('/orgs/7/balance'): return self.answer(200, {'balance_micro': 870000})
        if self.path.startswith('/calls/'):
            with books.lock: x = next((x for x in books.paid if x['id'] == self.path[7:]), None)
            if not x: return self.refuse(404, 'not_found')
            return self.answer(200, {'call': {}, 'charged_micro': x['micro'], 'async_task': x.get('first') and {'status': 'settled' if x['settled'] else 'pending', 'settled_micro': x['micro'] if x['settled'] else None}})
        if not self.path.startswith('/call/'): return self.refuse(404, 'not_found')
        path = self.path[6:]; label = self.headers.get('Idempotency-Key', '')
        tasks = json.loads(body) if body else []
        if not isinstance(tasks, list): tasks = []
        # The names in the catalog of treg start with whose they are, and its paths with who sells it. Those aren't the same.
        # And of Google Analytics it only knows the names
        if path.startswith(('contextdev/', 'google-analytics/')): return self.refuse(404, 'target_not_found')
        most = held(path, tasks)
        with books.lock:
            books.n += 1; n = books.n; luck = 1 if calm else dice.random()
        if books.mode == 'poor' and most: return self.refuse(402, 'insufficient_balance')
        if books.mode == 'capped': return self.refuse(429, 'daily_cap_reached')
        if books.mode == 'nowhere': return self.answer(404, b'<h1>Not Found</h1>')
        if books.mode == 'unconnected' and path.startswith('google-'): return self.refuse(404, 'credential_missing')
        if luck < .03: return self.refuse(429, 'share_busy', Retry_After=1)
        if luck < .06: return self.refuse(503, 'upstream_busy', Retry_After=1)
        if luck < .07: return self.answer(524, b'<html>A timeout occurred</html>')
        ceiling = self.headers.get('X-Treg-Route-Max-Cost')
        if ceiling and most > float(ceiling) + 1e-9: return self.refuse(402, 'route_max_cost')
        print_ = hashlib.sha256(path.encode() + b'\n' + body).hexdigest()
        if label:
            with books.lock:
                was = books.labels.get(label)
                if not was: books.labels[label] = {'print': print_, 'done': None}
            if was:
                if was['print'] != print_: return self.refuse(422, 'idempotency_mismatch')
                if not was['done']: return self.refuse(409, 'idempotency_in_progress', Retry_After=1)
                data, micro, ref = was['done']
                return self.answer(200, data, X_Treg_Idempotent_Replay='true', X_Treg_Cost_Micro=0, X_Treg_Original_Cost_Micro=micro, X_Treg_Call_Id=ref)
        m = re.search(r'/task_get/(?:advanced/)?(.+)$', path)
        if m and m[1] in books.tasks and time.time() < books.tasks[m[1]]:
            return self.answer(200, {'status_code': 20000, 'tasks': [{'id': m[1], 'status_code': 40602, 'status_message': 'Task In Queue.', 'result': None}]}, X_Treg_Cost_Micro=0, X_Treg_Call_Id=f'c{n}')
        if m:
            # The first answer of a batch settles all of it: Google's results are cheaper when nobody tampered with them
            with books.lock:
                for x in books.paid:
                    if x.get('first') == m[1] and not x['settled']: x['micro'] -= 600 * x['tasks'] if 'serp/google/organic' in x['path'] else 0; x['settled'] = True
        try:
            if path.endswith('goto_url_converter'): data, micro = unhide(tasks[0]['goto_urls']), 1000
            elif 'lighthouse' in path: data, micro = json.dumps(SPEED).encode(), 5000
            else:
                r = urllib.request.urlopen(urllib.request.Request(f'http://localhost:{demo}/call/{path}', body or None, {'Content-Type': 'application/json'}), timeout=60)
                data, micro = r.read(), int(r.headers.get('X-Treg-Cost-Micro') or 0)
                if path.endswith(('organic/live/advanced', 'news/live/advanced')) and not tasks[0].get('resolve_goto_urls'): data = json.dumps(hide(json.loads(data))).encode()
        except urllib.error.HTTPError as e:
            if label:
                with books.lock: del books.labels[label]
            return self.answer(400, e.read(), X_Treg_Call_Id=f'c{n}', X_Treg_Cost_Micro=0)
        if micro > most * 1_020_000 + 1: print(f'TOO DEAR {path}: {micro} and at most {most * 1e6}', file=sys.stderr, flush=True)
        with books.lock:
            if path.endswith('/task_post'):
                # Some are ready soon and some take a while.
                for t in json.loads(data)['tasks']: books.tasks[t['id']] = time.time() + dice.choice((0, 1, 3, 6))
            queued = path.endswith('/task_post')
            if micro: books.paid.append({'path': path, 'micro': micro, 'print': print_, 'label': label, 'id': f'c{n}', **({'first': json.loads(data)['tasks'][0]['id'], 'tasks': len(tasks), 'settled': False} if queued else {})})
            if label:
                if micro: books.labels[label]['done'] = (data, micro, f'c{n}')
                else: del books.labels[label]
        # It was paid, and the answer gets lost on the way.
        if luck > .95 and not calm or books.mode == 'lossy' and micro: return self.break_off()
        self.answer(200, data, X_Treg_Cost_Micro=micro, X_Treg_Call_Id=f'c{n}', **({'X_Treg_Reserved_Micro': micro} if queued and micro else {}))


    def dataforseo(self, path, body):
        say = lambda status, code, text, tasks=None: self.answer(status, {'version': 'stand-in', 'status_code': code, 'status_message': text, 'cost': 0, 'tasks': tasks})
        if self.headers.get('Authorization') != 'Basic ' + base64.b64encode(':'.join(LOGIN).encode()).decode(): return say(401, 40100, 'You are not authorized to access this resource.')
        if path == 'appendix/user_data':
            with books.lock: left = 41.5 - sum(x['micro'] for x in books.paid if x.get('own')) / 1e6
            return say(200, 20000, 'Ok.', [{'status_code': 20000, 'result': [{'login': LOGIN[0], 'money': {'total': 50, 'balance': round(left, 6)}}]}])
        if not path.startswith(('serp/', 'dataforseo_labs/', 'backlinks/', 'keywords_data/', 'business_data/', 'on_page/', 'ai_optimization/', 'appendix/')): return say(404, 40400, 'Not Found.')
        with books.lock:
            books.n += 1; luck = 1 if calm else dice.random()
        m = re.search(r'/task_get/(?:advanced/)?(.+)$', path)
        if m:
            with books.lock: ready = books.mine.get(m[1])
            if ready is None: return say(200, 20000, 'Ok.', [{'id': m[1], 'status_code': 40001, 'status_message': 'This ID Is Used by Another Client, Check the ID.', 'cost': 0, 'result': None}])
            if time.time() < ready: return say(200, 20000, 'Ok.', [{'id': m[1], 'status_code': 40602, 'status_message': 'Task In Queue.', 'cost': 0, 'result': None}])
        # Nobody asked anybody yet, so this is free
        if body and books.mode == 'poor': return say(402, 40200, 'Payment Required.')
        if luck < .03: return say(200, 40202, 'Rate limit per minute exceeded.')
        if luck < .06: return self.answer(503, b'<html>503 Service Temporarily Unavailable</html>')
        tasks = json.loads(body) if body else []
        try:
            if path.endswith('goto_url_converter'): data, micro = json.loads(unhide(tasks[0]['goto_urls'])), 1000
            elif 'lighthouse' in path: data, micro = json.loads(json.dumps(SPEED)), 5000
            else:
                r = urllib.request.urlopen(urllib.request.Request(f'http://localhost:{demo}/call/dataforseo/{path}', body or None, {'Content-Type': 'application/json'}), timeout=60)
                data, micro = json.loads(r.read()), int(r.headers.get('X-Treg-Cost-Micro') or 0)
                if path.endswith(('organic/live/advanced', 'news/live/advanced')) and not tasks[0].get('resolve_goto_urls'): data = hide(data)
        except urllib.error.HTTPError as e: return say(200, 20000, 'Ok.', [{'status_code': 40501, 'status_message': 'Invalid Field: ' + e.read().decode()[:80], 'cost': 0, 'result': None}])
        # It says again what a task cost when somebody fetches it, and that isn't another payment
        if m: micro = 0
        data['cost'] = .0042 if m else micro / 1e6
        with books.lock:
            ref = f'own-{books.n}-{len(books.paid)}'
            if path.endswith('/task_post'):
                for x in data['tasks']: books.mine[x['id']] = time.time() + dice.choice((0, 1, 3, 6))
            elif not m: data['tasks'][0]['id'] = ref
            # Something in front of it gives up, or the line breaks, and it was paid all the same
            lost = bool(micro) and (luck < .08 or luck > .95 and not calm or books.mode == 'lossy' or books.mode == 'halfway' and path.endswith('/task_post'))
            paid = {'path': 'dataforseo/' + path, 'micro': micro, 'print': hashlib.sha256(path.encode() + b'\n' + body).hexdigest(), 'id': data['tasks'][0]['id'], 'own': True, 'lost': lost}
            if micro: books.paid.append(paid)
        # Or it breaks down halfway a list of tasks, and says that nothing was paid
        if books.mode == 'halfway' and lost: return say(500, 50000, 'Internal Error.')
        # A speed test takes a while, so that the program can be killed in the meantime. Then nobody gets the answer
        if books.mode == 'slow' and 'lighthouse' in path: time.sleep(4)
        if micro and select.select([self.connection], [], [], 0)[0] and not self.connection.recv(1, socket.MSG_PEEK):
            paid['lost'] = True; return
        if lost: return self.answer(504, b'<html>504 Gateway Time-out</html>') if luck < .08 else self.break_off()
        self.answer(200, data)


class Server(http.server.ThreadingHTTPServer):
    request_queue_size, daemon_threads = 128, True
    def server_bind(self):
        # The usual one looks up the name of this computer first, which can take half a minute.
        socketserver.TCPServer.server_bind(self); self.server_name, self.server_port = self.server_address


if __name__ == '__main__':
    calm, demo = '--calm' in sys.argv, int(sys.argv[2])
    Server(('127.0.0.1', int(sys.argv[1])), Door).serve_forever()
