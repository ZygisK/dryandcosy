# Dry & Cosy Pinterest autopilot (low-usage mode, from 6 Dec 2026)
Repo: ZygisK/dryandcosy. Commit as ZygisK (-c user.name=ZygisK -c user.email=147195495+ZygisK@users.noreply.github.com), message ends with [skip ci] for routine commits, plus trailers:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01KcYfPXL188kjMvJRvBabKQ
Rules: never sign in or type passwords; never delete pins; no em dashes; realistic photos only; never reply "No response requested". Keep runs SHORT: no exploration, no reports beyond 2-3 lines.

## A. QUEUE (every 2 days, from the main Claude session; fresh sessions cannot reach the PC Chrome)
1. cd /home/claude/dryandcosy, git pull.
2. python3 ops/dayqueue.py 8 > q.js  (next 8 approved pins, slots 09:00/12:30/16:00/19:45 Dublin over 2 days; marks them posted)
3. In the PC Chrome open https://ie.pinterest.com/dryandcosyhome/_created/ in a new tab, run JSON.parse(localStorage.dc_log||'[]').slice(-10) to read the last run's results, then execute q.js there. LEAVE THE TAB OPEN (title becomes "DC autopilot: 8 queued").
4. Commit pins.yaml [skip ci] and push. If pool left < 8, do section B (build ~16) before the next queue.
5. Schedule the next run in 2 days (send_later into the same session). Reply in 2 lines.

## B. WEEKLY BUILD (Mondays ~07:45 Dublin, and whenever the pool is empty)
Add ~28 new pins to pins.yaml (append; status: approved), push (no [skip ci]) so the GitHub Action renders them, wait for the run, spot-check 3 rendered images in static/pins/v2/.
Mix: ~18 word pins + ~10 feeling pins. Rules in ops/daily-review.md ("30 Nov" + "4 Dec"):
- word pins: style word, new untranslatable cosy/winter words not already in pins.yaml, fields photo (Unsplash id photo-XXXX), head, meta "(n.) Language, PRO-nun-ci-ation", definition, url one of /hygge-meaning/ /hygge-winter-home-ideas/ /cosy-living-room-ideas/, board Cosy Winter Home, title "<Word> meaning: the <Language> word for ...", description + " Beautiful words for a cosy home, slow living and hygge style winter evenings. Save this word.". Find free photos in Chrome: fetch https://unsplash.com/s/photos/<query>?orientation=portrait&license=free from an unsplash.com tab and parse img[src*="images.unsplash.com/photo-"].
- feeling pins: style v4edit, pos left, img = an existing Higgsfield img URL from pins.yaml matching a /look-*/ page photo, quiet kicker, short first-person emotional head/tail, title = head+tail, NO badge, NO selling words; url the matching /look-*/ page; board Cosy Winter Home.
Use ops/stats for what is working. Keep the run efficient.

## 13 Dec: in-page queue abandoned
The queued tab kept getting closed or discarded by Chrome (Memory Saver), so queued pins never posted (8-12 Dec lost).
New mode: ONE wake per day (send_later chain, ~18:13 UTC). Each wake: python3 ops/postnow.py 3 > now.js, run now.js in a pinterest tab, markposted the returned slugs (posts the next 3 approved pins, 12s apart, in a pinterest tab (check Created list for dupes first), marks them posted, pushes, schedules the next day. If pool < 3, build ~15 (section B) first.

## 16 Dec 2026: PAUSED
User's final review (15 Dec): not worth it, changing direction. Daily posting chain stopped. Site stays live. f-five-more-minutes may or may not have posted (Chrome froze).
