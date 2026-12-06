# Dry & Cosy Pinterest autopilot (low-usage mode, from 6 Dec 2026)
Repo: ZygisK/dryandcosy. Commit as ZygisK (-c user.name=ZygisK -c user.email=147195495+ZygisK@users.noreply.github.com), message ends with [skip ci] for routine commits, plus trailers:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01KcYfPXL188kjMvJRvBabKQ
Rules: never sign in or type passwords; never delete pins; no em dashes; realistic photos only; never reply "No response requested". Keep runs SHORT: no exploration, no reports beyond 2-3 lines.

## A. DAILY POST (once a day, ~08:45 Dublin)
1. Clone/pull repo. Load Chrome tools in ONE ToolSearch call (tabs_context_mcp, tabs_create_mcp, navigate, javascript_tool). Use the PC Chrome (deviceId 4967f73a-3d1b-476e-96bd-341d524ee2b0; select_browser it if several browsers are connected).
2. Navigate to https://ie.pinterest.com/dryandcosyhome/_created/ and run this JS; save the returned array to /tmp/titles.json:
   const q=encodeURIComponent(JSON.stringify({options:{username:'dryandcosyhome',page_size:50,field_set_key:'grid_item'},context:{}}));(await fetch('/resource/UserActivityPinsResource/get/?data='+q,{headers:{'X-Requested-With':'XMLHttpRequest','X-Pinterest-PWS-Handler':'www/[username]/_created.js'}}).then(r=>r.json())).resource_response.data.map(p=>p.title||'')
3. python3 ops/dayqueue.py /tmp/titles.json 4 > /tmp/q.js   (it marks yesterday's posted pins and prints the queue JS)
4. Execute /tmp/q.js in that same tab. DO NOT close the tab (it posts the pins over the day).
5. Commit + push pins.yaml if changed. If "pool left" < 8, say so in one line (the weekly build refills it).
If Chrome is unreachable: tell the user in one line and stop.

## B. WEEKLY BUILD (Mondays ~07:45 Dublin, and whenever the pool is empty)
Add ~28 new pins to pins.yaml (append; status: approved), push (no [skip ci]) so the GitHub Action renders them, wait for the run, spot-check 3 rendered images in static/pins/v2/.
Mix: ~18 word pins + ~10 feeling pins. Rules in ops/daily-review.md ("30 Nov" + "4 Dec"):
- word pins: style word, new untranslatable cosy/winter words not already in pins.yaml, fields photo (Unsplash id photo-XXXX), head, meta "(n.) Language, PRO-nun-ci-ation", definition, url one of /hygge-meaning/ /hygge-winter-home-ideas/ /cosy-living-room-ideas/, board Cosy Winter Home, title "<Word> meaning: the <Language> word for ...", description + " Beautiful words for a cosy home, slow living and hygge style winter evenings. Save this word.". Find free photos in Chrome: fetch https://unsplash.com/s/photos/<query>?orientation=portrait&license=free from an unsplash.com tab and parse img[src*="images.unsplash.com/photo-"].
- feeling pins: style v4edit, pos left, img = an existing Higgsfield img URL from pins.yaml matching a /look-*/ page photo, quiet kicker, short first-person emotional head/tail, title = head+tail, NO badge, NO selling words; url the matching /look-*/ page; board Cosy Winter Home.
Use ops/stats for what is working. Keep the run efficient.
