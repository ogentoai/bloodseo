# How a report looks

A report is one page of HTML that a busy person reads. They know their business, and they never did SEO. The first screen tells them what to do. The rest shows why.

## The parts, in this order

1. **The verdict** (`p.verdict`): what to do first, in one short sentence, and in a second one what they get out of it.
2. **What to do** (`ol.plan`): one to three things, the most important one first. Each starts with a verb, names the page, and says how much is in it. Each leads to its part below.
3. **The parts** (`section.move`), one for each thing in the plan, with the same words as heading:
   - `.facts`: two or three numbers with a few words under them: how often it is searched, where they are now, how much work it is.
   - **Do this**: steps that somebody can follow without asking you anything. Give the exact title, the exact heading, the list of what goes on the page. If it is your proposal, call it a draft.
   - **Why**: two or three short reasons, each a sentence of its own, with what you don't know for sure.
4. **The numbers**: tables that they work with after the plan. One line above each says what it is for. At most five columns, with the rows that matter marked (`class="pick"`). After eight rows, put the rest in a closed `<details>`.
5. **How this was made**: the skill, the date, what came from where, and what nobody could find out.

If there is nothing worth doing, say so in the verdict, and say when to look again.

If the project has a template for this kind of report, and the person asks for it or for what it describes, its sections and its tone come first. The rules below always stay.

## How to write

- Plain words and short sentences. One thought in each. No exclamation marks, and nothing that sounds like an advertisement.
- Say what a number means. "Fewer than 1 in 100 people who see you click" says more than "CTR 0.8%".
- Keep apart what was measured, what is an estimate, and what you think. Never make up a number. Never turn searches into people, or visits into sales.
- Say a limit once, where it matters. What went wrong while you worked belongs under "How this was made", or nowhere.
- Leave out every line that the reader wouldn't miss.
- Before you save, read only the headings and the steps. Could somebody start with that this afternoon?

## Title and summary

- The title is the kind of report, and what it is about if that isn't simply their website: "SEO audit", "Keyword research: holy water". Use the same words in `<title>` and `<h1>`. No date, unless an older report with this title stays: then add the month.
- The summary has at most 2,500 characters: the verdict, the first thing to do with what it brings, and the numbers behind it. It is all that some people and agents ever read.

## What the page can't do

- Load anything: no letters, scripts, styles or pictures from somewhere else. All styles are in one `<style>`.
- Run a script. Charts are SVG or bars of CSS, and their numbers are in the text too.
- Be larger than 500,000 bytes. Most reports have 10,000 to 30,000.
- Links to other pages open in a new tab: `target="_blank" rel="noopener"`.
- The page has to be complete, from `<!doctype html>` to `</html>`.

## After you saved it

Answer in the chat with at most three short lines: the verdict, the first thing to do, and what you need from them, if anything. Then the link. Write one line in the research log of the project with `update_project_context`.

## A page to start from

Copy it, keep the styles, and replace the words in capitals.

```html
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>REPORT TITLE</title>
<style>
:root{--ink:#2b0b2e;--soft:#6b5a7d;--line:#ddd5e8;--blood:#c8102e;--wash:#f8f6fc}
*{box-sizing:border-box}
body{margin:0;background:#fff;color:var(--ink);font:17px/1.6 "Avenir Next","Segoe UI",system-ui,sans-serif}
main{max-width:760px;margin:0 auto;padding:0 24px 72px}
.edge{height:10px;background:var(--blood)}
h1{font-size:34px;line-height:1.15;letter-spacing:-.02em;margin:44px 0 6px}
h2{font-size:23px;line-height:1.25;margin:52px 0 10px}
h3{font-size:17px;margin:22px 0 4px}
p{margin:0 0 12px} a{color:var(--blood)} .by{color:var(--soft)}
.verdict{font-size:23px;line-height:1.4;margin:26px 0 30px}
.plan{padding-left:26px;margin:0} .plan li{padding:9px 0 9px 6px;border-bottom:1px solid var(--line)} .plan a{font-weight:700;color:var(--ink);text-decoration-color:var(--blood)} .plan span{display:block;color:var(--soft);font-size:16px}
.facts{display:flex;flex-wrap:wrap;gap:10px 40px;margin:16px 0} .facts b{display:block;font-size:30px;line-height:1.1;letter-spacing:-.02em} .facts span{color:var(--soft);font-size:15px}
.do{background:var(--wash);border-radius:10px;padding:4px 20px 10px;margin:16px 0} .do li{margin:7px 0}
table{width:100%;border-collapse:collapse;font-size:16px;margin:12px 0} th{text-align:left;font-weight:500;color:var(--soft);font-size:15px} th,td{padding:8px 14px 8px 0;border-bottom:1px solid var(--line);vertical-align:top} .n{text-align:right;font-variant-numeric:tabular-nums} .pick td{font-weight:700} .pick td:first-child{box-shadow:-10px 0 0 #fff,-13px 0 0 var(--blood)}
.bar{display:block;height:8px;border-radius:0 4px 4px 0;background:var(--blood)}
details{margin:10px 0} summary{cursor:pointer;color:var(--soft)}
@media print{.edge{-webkit-print-color-adjust:exact;print-color-adjust:exact} section{break-inside:avoid}}
</style></head>
<body><div class="edge"></div><main>
<h1>REPORT TITLE</h1>
<p class="by">WEBSITE, MARKET, DATE</p>
<p class="verdict">WHAT TO DO FIRST. WHAT THAT BRINGS.</p>
<ol class="plan">
<li><a href="#one">VERB, PAGE OR THING</a><span>HOW MUCH IS IN IT, est. searches a month</span></li>
</ol>
<section class="move" id="one"><h2>VERB, PAGE OR THING</h2>
<div class="facts"><div><b>1,900</b><span>est. searches a month</span></div><div><b>#8</b><span>your place now</span></div></div>
<div class="do"><h3>Do this</h3><ol><li>STEP<ul><li>EXACT WORDS (draft)</li></ul></li></ol></div>
<h3>Why</h3><ul><li>REASON</li><li>WHAT WE DON'T KNOW</li></ul></section>
<h2>THE NUMBERS</h2><p>WHAT THIS TABLE IS FOR.</p>
<table><thead><tr><th>Keyword</th><th class="n">Searches a month, est.</th><th class="n">Difficulty</th><th>Page</th></tr></thead>
<tbody><tr class="pick"><td>KEYWORD</td><td class="n">1,900</td><td class="n">12</td><td>/PAGE</td></tr></tbody></table>
<h2>How this was made</h2>
<p>Made with the skill SKILL NAME of Blood SEO on DATE.</p>
<ul><li>WHAT CAME FROM WHERE</li><li>WHAT NOBODY COULD FIND OUT</li></ul>
</main></body></html>
```
