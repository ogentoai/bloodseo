// The pages work without this. It adds tooltips to charts, shows that something is being asked, and keeps the page
// of a running audit or check fresh.
const $ = (s, el = document) => el.querySelector(s), all = (s, el = document) => [...el.querySelectorAll(s)];
const number = new Intl.NumberFormat('en', { maximumSignificantDigits: 6 });

// On a phone the menu is a strip. Show the part with this page.
{ const here = $('nav a[aria-current]'), nav = $('nav'); if (here && nav.scrollWidth > nav.clientWidth) nav.scrollLeft = here.offsetLeft - nav.clientWidth / 2 + here.offsetWidth / 2; }

const make = (kind, name, text) => { const el = document.createElement(kind); if (name) el.className = name; if (text) el.textContent = text; return el; };

// A chart says in data-chart what it shows: labels, values, and the values of the period before.
const charts = root => { for (const el of all('[data-chart]', root)) {
  const d = JSON.parse(el.dataset.chart), n = d.labels.length;
  if (!n) continue;
  const cross = make('div', 'cross'), tip = make('div', 'tip');
  const place = i => {
    const box = el.getBoundingClientRect(), x = n > 1 ? i / (n - 1) * box.width : box.width / 2;
    cross.style.left = x - 1 + 'px';
    tip.replaceChildren();
    const when = make('div', '', d.labels[i]);
    if (d.lines) {
      tip.append(when);
      for (const [k, l] of d.lines.entries()) { const row = make('div', 'c c' + k); row.append(make('i'), `${number.format(l.values[i])} ${l.name}`); tip.append(row, make('br')); }
      tip.lastChild.remove();
    } else tip.append(make('b', '', (d.money ? '$' : '') + number.format(d.values[i]) + (d.unit ? ' ' + d.unit : '')), when);
    el.append(cross, tip);
    tip.style.top = '14px';
    tip.style.left = Math.min(Math.max(8, x + 14 + tip.offsetWidth > box.width ? x - 14 - tip.offsetWidth : x + 14), box.width - tip.offsetWidth - 8) + 'px';
  };
  const off = () => { cross.remove(); tip.remove(); };
  let at = n - 1;
  el.tabIndex = 0;
  el.addEventListener('pointermove', e => { const box = el.getBoundingClientRect(); place(at = Math.max(0, Math.min(n - 1, Math.round((e.clientX - box.left) / box.width * (n - 1))))); });
  el.addEventListener('pointerleave', off);
  el.addEventListener('blur', off);
  el.addEventListener('keydown', e => { const step = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (step) { place(at = Math.max(0, Math.min(n - 1, at + step))); e.preventDefault(); } });
} };
charts(document);

// A small note next to anything with data-tip: the first line is large.
const note = make('div', 'tip');
const show = e => {
  const el = e.target.closest?.('[data-tip]');
  if (!el) return note.remove();
  const [first, ...rest] = el.dataset.tip.split('\n'), box = el.getBoundingClientRect();
  note.replaceChildren(make('b', '', first), ...rest.map(t => make('div', '', t)));
  document.body.append(note);
  note.style.left = Math.max(8, Math.min(scrollX + box.left + box.width / 2 - note.offsetWidth / 2, scrollX + innerWidth - note.offsetWidth - 8)) + 'px';
  note.style.top = scrollY + (box.bottom + note.offsetHeight + 16 > innerHeight ? box.top - note.offsetHeight - 8 : box.bottom + 8) + 'px';
};
document.addEventListener('pointerover', show);
document.addEventListener('focusin', show);
document.addEventListener('focusout', () => note.remove());

// Rows of a table that lead somewhere.
document.addEventListener('click', e => {
  const row = e.target.closest('tr[data-to]');
  if (!row || e.target.closest('a,input,button,label') || String(getSelection())) return;
  if (e.metaKey || e.ctrlKey) open(row.dataset.to); else location.href = row.dataset.to;
});

// A price that depends on a form is counted again while somebody fills it in: the lines of a field, times what every choice
// counts for. The server looks whether it is right before it asks anything.
const money = x => '$' + (x >= 1000 ? Math.round(x).toLocaleString('en') : x.toFixed(x >= .1 ? 2 : x >= .01 ? 3 : 4));
const sums = root => { for (const el of all('[data-sum]', root)) {
  const form = el.closest('form'), parts = JSON.parse(el.dataset.sum), button = el.matches('button');
  const count = () => {
    const sent = new FormData(form);
    const lines = name => new Set((sent.get(name) ?? '').split(/[\r\n]+/).map(t => t.trim().replace(/\s+/g, ' ').toLowerCase()).filter(Boolean)).size;
    const price = parts.reduce((x, p) => x * (p[0] === undefined ? p : p[1] ? sent.getAll(p[0]).reduce((y, v) => y + (p[1][v] ?? p[1]['*'] ?? 0), 0) : lines(p[0])), 1);
    (button ? $('span', el) : el).textContent = price > 0 ? el.dataset.say.replace('$', () => money(price)) : '';
    if (button) el.classList.toggle('pay', price > 0);
    el.previousElementSibling.value = price.toFixed(6);
  };
  form.addEventListener('input', count);
  // The browser's Back button puts back what somebody typed after this ran.
  const typed = () => JSON.stringify([...new FormData(form)].filter(([k]) => !k.startsWith('ok'))), first = typed();
  addEventListener('pageshow', () => { if (typed() !== first) count(); });
} };
sums(document);

// One box ticks all boxes of its table.
document.addEventListener('change', e => { if (e.target.matches('[data-all]')) for (const b of all('tbody input[type=checkbox]', e.target.closest('table'))) b.checked = e.target.checked; });

// Pressed once is enough: a question costs money.
document.addEventListener('submit', e => { const b = e.submitter; if (b && e.target.method === 'post') setTimeout(() => { b.disabled = true; if (b.matches('.pay')) b.classList.add('busy'); }); });
addEventListener('pageshow', e => { if (e.persisted) for (const b of all('button')) { b.disabled = false; b.classList.remove('busy'); } });

// A page about something that is still going on says so, and is fetched again until it is done.
const again = async () => {
  const wait = +($('[data-again]')?.dataset.again || 0);
  if (!wait) return;
  await new Promise(r => setTimeout(r, wait));
  if (!document.hidden) try {
    const text = await (await fetch(location.href)).text(), next = new DOMParser().parseFromString(text, 'text/html').querySelector('main');
    if (next && !document.activeElement?.closest('main form')) { $('main').replaceWith(next); charts(next); sums(next); }
  } catch { /* The server is away. The next try may work. */ }
  again();
};
again();

document.addEventListener('click', async e => {
  const b = e.target.closest('[data-copy]');
  if (!b) return;
  await navigator.clipboard.writeText($(b.dataset.copy).innerText);
  const was = b.textContent; b.textContent = 'Copied'; setTimeout(() => { b.textContent = was; }, 1500);
});
