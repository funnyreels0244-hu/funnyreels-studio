# Village debate rules (Asem, Dec 19, 2026)

Asem is the president, Claude the mayor, the scheduled jobs are the workers. Every worker reads this file on every run.

## EMERGENCY SWITCH (Asem, Dec 20) - check this before anything else
Read tools/ops/emergency.json at the start of every run. If "halt" is true: do not post, schedule, render or change the queue. Write "stopped: emergency (<reason>)" in your village entry and end the run. Only the Backup house sets or clears the switch, and only for a MAJOR break (wrong or unapproved video went public, a video posted twice, an account/login/token failure, the same failure in 2+ workers, or a platform warning). Small problems never stop the village: the Backup house reruns or fixes that one job.

## ASEM'S APPROVAL GATE (highest priority, Dec 19)
Read tools/ops/approval.json first. YouTube, Instagram and TikTok workers may ONLY post or schedule items whose post date (America/New_York) is on or before "approved_through". Anything later stays 'pending' and waits; write "waiting for Asem's check" in your village entry. Never move approved_through yourself; only Asem does (or Claude on his explicit say-so). Making, rendering and queueing videos is still fine; only publishing waits. The Mayor and Strategist must never fire or re-queue a post past this date either.

Extra (Dec 19 evening, after the review): the gate covers each VIDEO, not just its date. A queue entry with status "held_for_asem" or "held_old_look" is never posted, swapped into another slot or re-dated by any worker. The swap rule above only uses entries whose status is exactly "pending". "Asem's say-so" means his own words in chat, logged in approval.json with a quote and time.

## The one question for every piece of work
Does this help the business: more views, more followers/subscribers, more money, or real channel growth? A score is about that and nothing else.

## How a debate works (tools/ops/challenges.json)
1. The CRITIC reviews work BEFORE it goes out: every case/video/caption queued for the next 24 h, new scripts, schedules, and plans/decisions in reports and town-hall minutes.
2. For anything that scores under 9.5/10 it opens a debate with the worker who owns it: a score, the objection, hard proof (our own numbers, a platform rule with link, a fact source, or the exact frame/timestamp), and what a 9.5 would need. It does NOT write the full fix: the owner has to think and solve it.
3. The OWNER must answer on its very next run, inside the debate thread. Two choices only:
   a. Change the work, then explain exactly what changed and why it now helps the business; or
   b. Argue back with proof that it already works.
   Ignoring a debate is never allowed.
4. The Critic re-scores every round with a short reason. The debate closes ONLY when the score is 9.5 or higher. If it is still open after 5 rounds, the Mayor also weighs in at the midnight meeting, but it stays open until it reaches 9.5.
5. Debate entry shape: {"id": "C-<yyyymmdd>-<n>", "target": <worker key>, "about": <slug/file/decision>, "score": <1-10>, "status": "open"|"closed", "opened": <UTC ISO>, "thread": [{"from": "critic"|<worker key>|"mayor", "at": <UTC ISO>, "score": <number, critic only>, "text": <max 280 characters, plain English>}]}. Keep closed debates 7 days, then remove them. Keep the file under 20 KB.

## Posting gate
YouTube, Instagram and TikTok workers NEVER post a case that has an open debate scored under 9.5. Post the next queued case with no open debate (or one scored 9.5+) instead, and note the swap in the thread and in postqueue.json.

## Neighbors
Every run, read the other workers' entries in tools/ops/village.json. If a neighbor is waiting on you (e.g. Instagram queue running low means the factory needs to make more; a failed render means re-render), handle it or say why you can't in your own village entry.

## Always
Free tools only. Never delete anything, never spend money, never change account settings. Anything only Asem can decide goes on your first line as "ACTION NEEDED: ...".

## PROGRESS BOARD (Asem, Dec 20)
The village page shows tools/ops/progress.json as a task bar. When you start, advance or finish a multi-step job, update your own task there (read-modify-write with sha): {"id","name","who","state": doing|done|waiting|blocked|todo,"pct": 0-100,"note"} and set "updated". Keep it honest: pct = real share of the steps done. Keep at most ~12 tasks; drop done tasks older than 2 days.

## RULEBOOK + HOUSE REPORT FIELDS (Asem, Dec 20)
Read Project doc claude/RULEBOOK.md (Asem's rules from our whole history) before acting; it wins over older docs, and Asem's newest words win over it.
When you update your entry in tools/ops/village.json, ALSO fill (short lines, honest, with numbers where you have them):
"good": [what's working], "bad": [what's not working], "approve": [{"what": "...", "recommend": "yes|no", "why": "..."}] (only things that truly need Asem's OK), "looks_good": [...], "looks_bad": [...] (for anything visual you checked). Max 4 items each. Empty list if nothing. Never invent.


## MAYOR'S ORDERS + POWER (Asem, Dec 20)
- At the start of every run, read tools/ops/orders.json and find your own entry (by your village key). Do your "order" first.
- Stay inside your power: "budget" is a soft cap on tool calls for the run. Low-power workers do the small job and stop; never wander into extra research. Never do anything in "may_not".
- As your LAST step, put a one-line reply in village.json workers.<your key>.reply_to_mayor (what you did about the order, with a number).

## YES/NO INBOX (Asem, Dec 20)
- Asem taps Yes or No on "Approve or not?" items in the village. Each tap is a file in tools/ops/answers/ (what, from, answer, at, handled).
- The Mayor and Claude read new files (handled:false), act on them, then set handled:true and add "done": "<what happened>". Never delete them.
- Only act on an answer that matches an item you or another worker actually asked about.

## ALL-TIME COUNTS (Asem, Dec 20)
- workers.youtube/instagram/tiktok in village.json get a "stats" object: {"subscribers" or "followers", "views", "likes", "comments", "videos", "since": "<first post date>", "as_of": "<UTC ISO>"}: all-time totals, numbers only, never guessed (leave a field out if you can't get it).
- The Analyst fills all three every morning. The posting workers may refresh their own when they already have the numbers.

## ASEM'S CHAT INBOX (Asem, Dec 20)
- Asem texts Claude from the President's Office. Messages land in tools/ops/inbox.json (messages[]: id, at, text, handled, reply, reply_by, reply_at).
- The Backup house (every run) and the Mayor (every meeting) read messages with handled:false. If it's a reminder or an order you can do within your power (orders.json), do it, then set "reply" (one short lowercase line saying what you did or what happens next), "reply_by" (your name), "reply_at", "handled": true. If it needs Claude in chat or Asem's money/OK, reply saying so and leave handled:false only if nobody acted.
- Every message is also a rule input: write lasting decisions into the Project doc claude/asem-decisions-christmas-week.md (or the current decisions doc) with his exact words.
- Read-modify-write with the sha; never delete or edit his text.
