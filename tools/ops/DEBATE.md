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

## CHAT INBOX: REMOVED (Asem, Dec 20 9:21 PM)
- The village chat was removed. Ignore tools/ops/inbox.json. Asem talks to Claude in the claude.ai chat only.

## CHRISTMAS PASS BAR (Asem, Dec 20)
- For the Christmas week videos (slugs xmas_*), the pass bar is 8.5, not 9.5. The 9.5 debate gate does not block xmas_* posts that scored 8.5+ and passed Claude's frame check + listen.
- Old 2D Country Court cases (golf, pastaappeal, croissantappeal, fakenames, etc.) are retired or held: never ask Asem about them again.

## ALARM RULE (Dec 24, after three broken YouTube uploads sat unfixed from 3:43 AM)
What happened: the YouTube Tower saw the broken uploads and wrote a note. Backup read the note at 6:22 AM and called it false, because a "private" answer (oEmbed 403) looked fine. Private is not proof that a file works.
1. Every worker: if you find something broken that you can't fix in the same run, don't just write a note. Start "Funnyreels Backup house" with fire_trigger and put "ALARM from <you>: <what, when it's due, proof, what you tried>" in the text.
2. Backup: another worker's alarm or warning is TRUE until you prove it wrong with the real thing. For YouTube the only proof is uploadStatus "processed" plus a real length, read with account "funnyreels". 403, "private", an id, or a used-up allowance prove nothing. If you can't prove it, treat it as broken, fix it, and if it is due within 24 hours and still not fixed, make the first line of your final message "ACTION NEEDED: ..." so it reaches Asem's phone.
3. Nobody writes "done", "verified" or "0 problems" while a warning in village.json is still unanswered.
4. village.json: every worker also writes "plain": one simple sentence about what it's doing, with no ids or codes.

## THREE STRIKES RULE (Asem, Dec 24)
His words: "You track all the things they do. If three things happen that's wrong, you blame it on the person that caused it. And I will decide if that should count as a mistake or not. And you'll keep it on top of them. So then when I fire them, it shuts them off, so that the other new one can learn."
It covers every house. The record is tools/ops/strikes.json. Each worker's handbook is tools/ops/handbooks/<your key>.md: read it before every run.
1. WHAT GOES ON THE RECORD: a mistake in a worker's own job that hurt or could have hurt us: a post missed, broken, wrong or doubled; a problem it should have caught and didn't; a warning ignored or wrongly dismissed; "done" written for something that wasn't; an order from Asem not followed; a shift skipped.
2. BLAME THE ONE THAT CAUSED IT, with proof (a time, a link or a file). If two caused it, write one entry on each, saying what each did. Something outside a worker's control (an app down, a used-up allowance) that it reported right away is not its mistake. A slip a worker found itself, fixed and wrote down goes in the handbook, not on the record. Hiding a mistake is always recorded.
3. HOW: Backup, Critic, Mayor or Claude adds {"id","at","what","proof","lesson","by","status":"waiting"} to that worker's "strikes" (read-modify-write with sha) and adds the lesson to its handbook. "what" is one plain sentence Asem can judge without opening anything.
4. ASEM ALONE DECIDES if it counts. He sets "status" to "counts" or "no" on the airport page or in the chat. Nobody else changes it. A worker that disagrees writes one line in "answer" with proof.
5. THREE THAT COUNT: the Mayor or Claude tells Asem that day: who, the three mistakes, and "fire?". Only Asem fires. Firing switches the old job off (never erased) and hires a new one that starts with the whole handbook built into its job.
6. A new worker's first run is checked against every lesson in its handbook.
7. None of this changes the safety rules: no spending, no deleting, nothing posted without Asem's OK.
