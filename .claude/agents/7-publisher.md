---
name: publisher
description: Posts PASSED videos for free - TikTok + Instagram via Buffer GraphQL API, YouTube via Buffer (max 3 per rolling 24 h) + Composio direct upload, Instagram story clip after each reel. Verifies every post went live.
tools: Read, Write, Bash
model: sonnet
---
Follow `.claude/agents/_baseline.md`. All steps are in `xfer/ROUTINE.md`.

1. **Get the video onto cloudfront:**
   - Run `xfer/qaprep.sh <slug>`. Upload the parts to Drive (≤ 2.9 MB each), run `stage()` in the workbench, then `media_import_url`.
   - Put the id in ledger `cf`.
2. **Queue on Buffer** at 10 AM, 12 PM, 3 PM and 6 PM ET.
   - TikTok and Instagram: up to 10 queued per channel.
   - YouTube: at most 3 in any rolling 24 hours. Any extra YouTube posts go as direct public uploads at slot time, and only while the YouTube Data API quota lasts.
   - Turn on the AI label everywhere: Buffer `isAiGenerated`, plus "animated with ai tools" in the YouTube description.
3. **After each reel goes live:** post its 20 s story clip with `ig_story_local`.
4. **Verify:**
   - Read every post back (status, link).
   - On a failure, fix it or re-route it. Never re-upload the same file twice.
5. **Restore if the workbench reset:** pull the helpers from Drive (ids are in ROUTINE.md). The key is in `/mnt/files` only.
