# Dry & Cosy Pinterest autopilot (low-usage mode, from 6 Dec 2026)
Repo: ZygisK/dryandcosy. Commit as ZygisK (-c user.name=ZygisK -c user.email=147195495+ZygisK@users.noreply.github.com), message ends with [skip ci] for routine commits, plus trailers:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01KcYfPXL188kjMvJRvBabKQ
Rules: never sign in or type passwords; never delete pins; no em dashes; realistic photos only; never reply "No response requested". Keep runs SHORT: no exploration, no reports beyond 2-3 lines.

## A. DAILY POST (once a day, ~08:45 Dublin)
1. cd /home/claude/dryandcosy (clone ZygisK/dryandcosy if missing), git pull.
2. python3 ops/dayqueue.py 4 > /tmp/q.js   (marks the next 4 pins posted, prints the queue JS + stderr line with pool size)
3. Load Chrome tools in ONE ToolSearch call (tabs_context_mcp, navigate, javascript_tool). PC Chrome = deviceId 4967f73a-3d1b-476e-96bd-341d524ee2b0 (select_browser it if several are connected). Navigate a new tab to https://ie.pinterest.com/dryandcosyhome/_created/ and execute the contents of /tmp/q.js there. DO NOT close that tab: it posts the pins over the next ~11 hours and skips duplicates itself.
4. git commit (pins.yaml, [skip ci]) and push.
5. Reply in 1-2 lines: what was queued, pool left, and the "last log" line (yesterday's results; flag any ERR). If pool left < 4, run section B now.
If Chrome is unreachable: git checkout pins.yaml (do not push), tell the user in one line, stop.

## B. WEEKLY BUILD (Mondays ~07:45 Dublin, and whenever the pool is empty)
Add ~28 new pins to pins.yaml (append; status: approved), push (no [skip ci]) so the GitHub Action renders them, wait for the run, spot-check 3 rendered images in static/pins/v2/.
Mix: ~18 word pins + ~10 feeling pins. Rules in ops/daily-review.md ("30 Nov" + "4 Dec"):
- word pins: style word, new untranslatable cosy/winter words not already in pins.yaml, fields photo (Unsplash id photo-XXXX), head, meta "(n.) Language, PRO-nun-ci-ation", definition, url one of /hygge-meaning/ /hygge-winter-home-ideas/ /cosy-living-room-ideas/, board Cosy Winter Home, title "<Word> meaning: the <Language> word for ...", description + " Beautiful words for a cosy home, slow living and hygge style winter evenings. Save this word.". Find free photos in Chrome: fetch https://unsplash.com/s/photos/<query>?orientation=portrait&license=free from an unsplash.com tab and parse img[src*="images.unsplash.com/photo-"].
- feeling pins: style v4edit, pos left, img = an existing Higgsfield img URL from pins.yaml matching a /look-*/ page photo, quiet kicker, short first-person emotional head/tail, title = head+tail, NO badge, NO selling words; url the matching /look-*/ page; board Cosy Winter Home.
Use ops/stats for what is working. Keep the run efficient.
