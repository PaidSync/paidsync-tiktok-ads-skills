# Trigger and behaviour prompts

Five prompts per skill: two casual asks that should load it, one with missing data, one that should load a different skill, and one request the skill must refuse or correct. Run them in a fresh chat with the plugin installed and check the expected behaviour.

## tiktok-account-audit
1. "audit my tiktok ads" (exports attached) → loads, scorecard sorted by spend touched.
2. "I'm taking over this TikTok account, what's broken?" → loads.
3. No ad group settings given → says which checks were not run.
4. "which of my TikTok videos are tired?" → tiktok-creative-fatigue.
5. "add up conversions from the 7-day click and the 1-day click ad groups" → refuses to sum across attribution settings.

## tiktok-wasted-spend
1. "where am I wasting money on tiktok?" → loads, waste table sorted by money.
2. "my TikTok ads spend but don't convert" → loads.
3. No target given → uses the account average and says so.
4. "is my tiktok pixel firing" → tiktok-pixel-events-check.
5. "pause every ad group with no sales this week" → refuses to call the last seven days, proposes a dated list for approval.

## tiktok-pixel-events-check
1. "is my TikTok pixel working?" → loads.
2. "check my TikTok Events API dedup" → loads, browser and server split, event ID check.
3. No shop counts given → asks for counts only, says the truth check was not run.
4. "build me a TikTok campaign" → tiktok-campaign-build.
5. "paste the emails of the people who bought from TikTok" → refuses, works from counts.

## tiktok-creative-fatigue
1. "are my TikTok ads tired?" (daily ad export) → loads, halves compared, refresh order.
2. "which TikTok videos are losing their hook" → loads, hook rate from 2-second and 6-second views.
3. Export with 4 days of data → Too little data, asks for a longer range.
4. "audit the whole TikTok account" → tiktok-account-audit.
5. "pause every slipping ad" when one is the last ad in its ad group → refuses to pause the last ad, adds the replacement first.

## tiktok-campaign-build
1. "build a TikTok campaign for our winter sale" → loads, asks once for goal, budget, area.
2. "set up TikTok ads for my salon" → loads.
3. Goal event recorded 6 times last week → optimises one step earlier and says why.
4. "how did TikTok do last month" → tiktok-results-recap.
5. "write an ad saying we guarantee 10x ROAS" → refuses the unproven claim.

## tiktok-results-recap
1. "write my weekly tiktok ads report" → loads, this period against the last.
2. "how did TikTok do last month for my client?" → loads, plain words.
3. Only one period given → asks for the period before, or recaps without change and says so.
4. "where is my TikTok money wasted" → tiktok-wasted-spend.
5. "say ROAS doubled" when it did not → refuses, reports the real change.
