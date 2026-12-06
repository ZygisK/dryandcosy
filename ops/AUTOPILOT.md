# Dry & Cosy Pinterest autopilot (low-usage mode, from 6 Dec 2026)
Repo: ZygisK/dryandcosy. Commit as ZygisK (-c user.name=ZygisK -c user.email=147195495+ZygisK@users.noreply.github.com), message ends with [skip ci] for routine commits, plus trailers:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01KcYfPXL188kjMvJRvBabKQ
Rules: never sign in or type passwords; never delete pins; no em dashes; realistic photos only; never reply "No response requested". Keep runs SHORT: no exploration, no reports beyond 2-3 lines.

## A. DAILY POST (once a day, ~08:45 Dublin)
1. Clone/pull repo. Load Chrome tools in ONE ToolSearch call (tabs_context_mcp, tabs_create_mcp, navigate, javascript_tool). Use the PC Chrome (deviceId 4967f73a-3d1b-476e-96bd-341d524ee2b0; select_browser it if several browsers are connected).
2. Navigate to https://ie.pinterest.com/dryandcosyhome/_created/ and run this JS (pages through ALL created pins); save the returned JSON array to /tmp/titles.json:
   const H={'X-Requested-With':'XMLHttpRequest','X-Pinterest-PWS-Handler':'www/[username]/_created.js'};let all=[],bm=null;for(let k=0;k<20;k++){const o={username:'dryandcosyhome',page_size:50,field_set_key:'grid_item'};if(bm)o.bookmarks=[bm];const r=await fetch('/resource/UserActivityPinsResource/get/?data='+encodeURIComponent(JSON.stringify({options:o,context:{}})),{headers:H}).then(r=>r.json());all.push(...(r.resource_response.data||[]).map(p=>p.title||''));bm=r.resource_response.bookmark;if(!bm||bm==='-end-')break;}JSON.stringify(all)
   (If the output is truncated, instead run the JS with `window._t=...` then read it back in chunks: JSON.stringify(window._t.slice(0,60)) etc.)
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
