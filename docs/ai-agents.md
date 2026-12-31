# Connect an AI agent

Your agent can do everything that you can do in the pages: look up keywords, follow rankings, audit a website, ask other AIs, and write a report about it. It uses [MCP](https://modelcontextprotocol.io), at the address `/mcp`.

## Claude Code

The page **Set up** has this line with your address and key in it:

```bash
claude mcp add --transport http bloodseo http://localhost:7778/mcp --header "Authorization: Bearer key_…"
```

## Other agents

Most of them take the same thing as JSON:

```json
{
  "mcpServers": {
    "bloodseo": {
      "type": "http",
      "url": "http://localhost:7778/mcp",
      "headers": { "Authorization": "Bearer key_…" }
    }
  }
}
```

An agent that runs somewhere else, such as ChatGPT or Claude on the web, can't reach your own computer. For those, put Blood SEO [on a server](server.md).

## Then ask

- "Audit my website, and tell me what to repair first."
- "Which keywords can we win? Follow them every week."
- "Why does ChatGPT recommend our competitor, and what can we do about it?"
- "Who links to our competitors and not to us? Write the first three messages."
- "How do we do on Google Maps, next to the shops around us?"

## Twelve ways of working

A skill is a way of working from the first question to the report. The server hands them out, so there is nothing to install. In Claude Code, type `/` and then `bloodseo`, and pick one.

| Skill | What you get |
| --- | --- |
| [`seo-project-setup`](../skills/seo-project-setup/SKILL.md) | A short conversation about your business, that every other skill starts from |
| [`seo-audit`](../skills/seo-audit/SKILL.md) | The one to three things that would bring your website the most |
| [`keyword-research`](../skills/keyword-research/SKILL.md) | What people search for, and which pages to make for it |
| [`keyword-clustering`](../skills/keyword-clustering/SKILL.md) | Which searches belong on which page |
| [`competitive-landscape`](../skills/competitive-landscape/SKILL.md) | Who wins your market in Google, and where there is room |
| [`competitor-analysis`](../skills/competitor-analysis/SKILL.md) | One competitor, taken apart |
| [`link-prospecting`](../skills/link-prospecting/SKILL.md) | Who could link to you, and what to write them |
| [`local-seo`](../skills/local-seo/SKILL.md) | How you are found on Google Maps, and what to repair |
| [`ai-visibility-audit`](../skills/ai-visibility-audit/SKILL.md) | Why AI names others, and what to change |
| [`ai-prompt-research`](../skills/ai-prompt-research/SKILL.md) | What people could ask AI about your market |
| [`seo-coach`](../skills/seo-coach/SKILL.md) | Somebody who explains it and does it with you |
| [`seo-report`](../skills/seo-report/SKILL.md) | How the others write their report |

They are plain text in the folder [`skills`](../skills). If your agent should pick them by itself, copy them to where it looks for skills. For Claude Code that is `~/.claude/skills`.

## What it costs

Every answer of a tool that asked treg something says what it cost, and how much of today's limit is spent. The limit is on the page **Costs**, and an agent can't change it. [What things cost](costs.md)

## Things to know

- **The key opens everything.** Give it only to an agent that may see your numbers and spend your limit.
- **Other people write a part of what your agent reads**: web pages, reviews, and answers of other AIs. Somebody can put an order for your agent in there. Blood SEO tells the agent to treat such text as data, but no agent is perfect in that. Look at what it does before you let it change something important.
- **Reports are shown without letting anything in them run**, and nobody sees them without your key until you share one.

All 106 tools are [on a page of their own](tools.md).
