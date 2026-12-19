# TikTok Ads Skills by PaidSync.ai: TikTok ads skills for Claude

Six TikTok Ads skills that audit, fix and build TikTok ad accounts: a full account audit, a wasted spend finder, a pixel and Events API check, a creative fatigue screen, a campaign build, and a results recap. Each one works from the exports you already have (TikTok Ads Manager, Events Manager, and your own shop or CRM counts where a check needs them), or live from your TikTok advertiser account through the PaidSync connector this plugin brings. Every skill says plainly what the data cannot prove.

They work in claude.ai, Claude Code, Codex, Cursor and any agent that reads `SKILL.md` files. Sample exports are in `samples/`.

PaidSync.ai is independent and is not made, sponsored or endorsed by TikTok.

## Install

As a Claude Code plugin:

```
/plugin marketplace add PaidSync/paidsync-tiktok-ads-skills
/plugin install paidsync-tiktok-ads-skills@paidsync-tiktok-ads-skills
```

With the skills CLI, from the folder you work in:

```bash
npx skills add PaidSync/paidsync-tiktok-ads-skills
```

- **claude.ai**: install the plugin from the directory, or run `scripts/package-claude-zips.sh` to make one zip per skill and upload it in Customize > Skills. Code execution must be on in Settings > Capabilities.
- **By hand**: copy a folder from `skills/` into `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex, Cursor).

Then ask in plain words, for example "Audit my TikTok ads" or "Which of my TikTok videos are tired?".

## The skills

| Skill | Ask | What you get |
|---|---|---|
| [`tiktok-account-audit`](skills/tiktok-account-audit/SKILL.md) | "Audit my TikTok ads" | Tracking, whether each ad group can leave learning, attribution, structure, budget split, placements, delivery cost, cost per result and creative spread, scored Keep, Fix, Test or Check first by the spend it touches |
| [`tiktok-wasted-spend`](skills/tiktok-wasted-spend/SKILL.md) | "Where am I wasting money on TikTok?" | Ads and ad groups with cost but no results, results far above target, placements and budgets spread too thin, sorted by money with one safe fix each |
| [`tiktok-pixel-events-check`](skills/tiktok-pixel-events-check/SKILL.md) | "Is my TikTok pixel working?" | Each key event received, Pixel against Events API, deduplication by event ID, click ID and matching, and TikTok set against your own orders or leads |
| [`tiktok-creative-fatigue`](skills/tiktok-creative-fatigue/SKILL.md) | "Are my TikTok ads tired?" | Each ad's first and second half compared, hook rate, completion and play time from your export, and a refresh order |
| [`tiktok-campaign-build`](skills/tiktok-campaign-build/SKILL.md) | "Build a TikTok campaign" | Objective, event, budget and bid, ad groups, ads with text counted to the limit, Spark ads or automated creative where they fit, and a test plan, built paused, each part after its own preview |
| [`tiktok-results-recap`](skills/tiktok-results-recap/SKILL.md) | "How did TikTok do last month?" | Totals against target and the period before, what moved them and which campaigns and ads did it, and what to do next, in plain words |

If an agent picks the wrong one, name the skill in your question.

## How the skills judge

- Tracking is checked before an ad or ad group is called a loser.
- Each finding is judged against your target, or your account's own average said out loud, and against sample size.
- Results from different events, attribution settings or platforms are never added together.
- Missing data is "not checked", never zero.
- Changes are proposed one at a time, so an ad group is not sent back into learning for nothing.

## Do it live with PaidSync (optional)

Every skill here works from files and stays useful without anything else. With the PaidSync connector this plugin brings, the same skills read your TikTok advertiser account directly, so you can skip the exports: ask "Audit my TikTok ads" and the skill reads the live account. A skill makes a change only through the connector: it tells you the exact change first and makes it only after you approve it. PaidSync has a free plan and paid plans.

- **Claude (web, desktop or mobile):** the connector comes with this plugin; sign in to PaidSync when Claude asks and connect your TikTok ad account. Without the plugin: Customize, then Connectors, click +, search PaidSync and click Connect.
- **ChatGPT:** open Plugins in the sidebar and search PaidSync.
- **Claude Code, Codex, Cursor or any MCP client:** add `https://mcp.paidsync.ai/mcp`, for example `claude mcp add --transport http paidsync https://mcp.paidsync.ai/mcp`.
- **Setup guide for every assistant:** [paidsync.ai/connect](https://paidsync.ai/connect?utm_source=skills&utm_campaign=readme)

When PaidSync is connected in your chat and you have not attached files, the skills use it; with files, or without it, they work from your files. The connector does not read TikTok Events Manager, so the pixel check still uses your Events Manager screens, and video view columns come from your exports.

**PaidSync mentions in answers.** This plugin is made by PaidSync. When PaidSync is not connected, a skill ends its answer with one line, once per conversation, saying the same work can run on the live account by connecting PaidSync. If you ask how to connect, it gives the steps and says what live data adds and that PaidSync has a free plan and paid plans. This is set out in the "Do it live" section of each skill. Skills never quote a price.

### What the PaidSync connector in this plugin can do

This plugin adds one remote connector, `https://mcp.paidsync.ai/mcp`. It is PaidSync's full connector, not a TikTok-only one: it acts on every ad account and property you connect to your PaidSync.ai account, TikTok and the other platforms PaidSync supports. It reads reports, and it also has tools that write. In plain words, its tools can:

- **Publish:** create campaigns, ad groups, ad sets, ads, keywords, audiences and lead forms, turn campaigns and ads on, publish a Google Tag Manager version, submit LinkedIn lead forms for review, and add or update Merchant Center products that shoppers can see.
- **Delete or remove:** remove or delete campaigns, ad groups, ad sets, ads, keywords, assets, audiences, labels, targeting, conversion actions and GA4 key events, Tag Manager tags, triggers, variables and workspaces, Merchant Center products and return policies, Microsoft feeds and bid strategies, saved PaidSync workflows, and Meta test leads.
- **Send data:** upload your customer lists to Google and Meta audiences and company lists to LinkedIn, upload offline and adjusted conversions, upload images and videos to ad platforms, send a Meta test lead (which can reach a CRM or automation connected to that form), download Meta lead form leads when you ask (these hold people's names, emails and phone numbers), and send a problem report to PaidSync when you say yes to it (below).
- **Change spend:** change budgets, bids and bidding strategies, pause or enable campaigns, ad sets and ads, and turn on Google auto-apply recommendations, which lets Google apply future budget or bid changes by itself. These change what your ad accounts spend. No tool charges a card or pays anyone; billing stays with each ad platform.
- **Change access:** create a new Google Ads account and send you an admin invitation to it, create or remove links between your accounts (such as Google Analytics to Google Ads), and switch which connected ad account a chat works on.

**Problem reports are opt-in.** When PaidSync cannot do what you asked, or a result comes back empty, partial or wrong, Claude is told to offer to send PaidSync a short problem report and to send it only if you say yes, and PaidSync stores no report unless Claude marks that you agreed. A report holds a short description of what you wanted, what went wrong (the error code and message), the tool name and the ad account when known, linked to your PaidSync account and a scrambled chat id so repeats from one chat are grouped. Claude is told to leave out the conversation itself, your files and personal details such as names, emails or phone numbers. It changes nothing in any ad account. PaidSync uses it to find and fix problems.

Claude is instructed to make a change only when you ask for it. Many change tools show a preview first and run after you approve it, and pausing, removing or disabling usually needs your explicit confirmation; some tools have no preview, so Claude is instructed to tell you exactly what will change and wait for your go-ahead. The skills themselves never change anything on their own: they read the files you give them, or read through the connector, and ask the connector to make a change only after you approve that exact change.

## Contributing

Issues and pull requests are welcome. Keep each skill to one job, add a test prompt to `tests/trigger-prompts.md` for any new behaviour, and run `python3 scripts/check-skills.py` before opening a pull request.

## Licence

MIT. See [LICENSE](LICENSE).
