# Love God. — Daily Content Guide

> **Read `SAINT_PETER_PLAN.md` first (Dustin's decision, Dec 10, 2026).** Saint Peter now owns the post plan: how many posts, which kinds and what times. His plan overrides the "20 posts/day" table, its totals and the "Volume plan" below. Everything else in this guide still applies.

This is the rulebook for the daily posting run. Follow it exactly.

## The page
- Facebook Page name: **Love God.** (a Christian / Bible page, formerly a gamer page, ~2,500 followers)
- Category: Digital Creator. In Facebook's Content Monetization program.
- Owner: Dustin. Goal: earn from Facebook through reach and engagement.
- Tone: warm, encouraging, broadly Christian (not tied to one denomination). Original writing only.

## New verse-graphic look: paper style (Dustin's decision, Nov 17, 2026; starts Thu Nov 19)
- Dustin chose a new look for **verse graphics**: light paper background (like a reference image he liked), with everything else in our colors: teal `#51B5A9` heading and corner graphics, deeper teal `#2A7F76` verse text (for readability), yellow `#F8E34C` highlight bars. Size 1080 x 1350 (4:5).
- Make them with `tools/paper.py` → `card(ref, verse_lines, hi, tag, out, motif, layout, accent)`:
  - `ref` = big heading, e.g. `PSALM 84:11a` (mark partial verses); the small line under it reads "KING JAMES VERSION".
  - `verse_lines` = exact KJV wording with explicit line breaks; `hi` = index of the one key line to highlight in yellow.
  - `tag` = 1–2 short lines of **original** encouragement on yellow bars (never copied from another page), e.g. "You won't go under. / He's in the water with you."
  - "Love God." signature at the bottom.
- **The corner graphics must be different every time (Dustin, Nov 17).** Always get them from `paper.pick()` (pass `exclude=[motifs already used that day]` for the 2nd/3rd card of a day). It reads `ornament-log.csv`, picks the least-recently-used of 15 motifs (waves, sun, wheat, cross, branch, moon, sparkles, mountains, heart, flower, anchor, book, rainbow, candle, crown), never one used in the last 8 paper cards, and alternates corner layout and color. Where it fits, you may choose a motif that matches the verse (e.g. waves for water, moon for night), as long as it isn't in the last 8.
- After scheduling, log each paper card with `paper.log(date, post_time, ref, motif, layout, accent)` (appends to `ornament-log.csv`) and commit it with the verse log.
- **Through Nov 23 (test):** 2 of the 3 daily verse graphics use the paper style and 1 stays solid teal (rotate which time slot stays teal). Note in the preview which posts are paper style. The Nov 23 evaluation compares paper vs teal verse graphics (reach, reactions, shares); then Dustin decides whether all verse graphics go paper style.
- Engagement, humor and reels keep the solid-teal look below unless Dustin says otherwise.

## Brand look (every graphic)
- Size: 1080 x 1080 PNG.
- Background: solid teal `#51B5A9`. No gradient, no vignette, no pictures.
- Main text: yellow `#F8E34C`, font **Lora** (weight 600). No drop shadow, no outline.
- Verse reference: white `#FFFFFF`, Poppins Medium, all caps, under a short white line. Example: `ISAIAH 41:10a (KJV)`.
- Signature: "Love God." in yellow Lora at the bottom center.
- Use `tools/brand.py` → `card(lines, out, ref=..., size=...)`. Keep at least ~90px side margins; shrink `size` for long verses.

## Bible version: King James Version (KJV) from Oct 29, 2026 (Dustin's decision, Oct 27, 2026)
- **All new posts from Oct 29, 2026 on use the KJV only.** Posts through Oct 28 used NASB 1995; leave those as they are.
- Never quote from memory. Look up every verse's exact KJV wording online (for example biblehub.com/<book>/<ch>-<v>.htm, the "King James Bible" line, or kingjamesbibleonline.org) before using it. Keep the KJV spelling and punctuation; drop the italics; LORD in caps where the KJV prints it.
- Partial verse → mark it, e.g. `Isaiah 41:10a`.
- Every verse graphic shows `(KJV)` in the reference, e.g. `ISAIAH 41:10a (KJV)`. Every verse post caption ends with `Scripture: KJV`.
- Every verse post needs an **original caption longer than the verse** (reflection, encouragement, prayer or question). KJV wording is old-fashioned, so the caption can put the verse's meaning in plain words.
- Reels: show `Scripture: King James Version (KJV)` as the small notice line (`reel.make(..., notice=reel.KJV_NOTICE)`). No Lockman notice on KJV reels.
- The KJV is public domain in the US, so there is no verse limit and no Lockman credit for KJV posts.

## Verse log
- Log every verse posted in `verse-log.csv` (date, reference, number of verses, post time, version). Use it to keep verses varied and avoid repeating one too soon.
- NASB history (Lockman 1,000-verse limit): 24 different NASB verses were posted Oct 24 – Oct 28, 2026. No new NASB verses are added after Oct 28, so the NASB count stays at 24 and no 900/1,000 warnings are needed. Don't reuse NASB wording; if a verse that was posted in NASB comes up again, quote it in KJV.
- The preview summary shows the number of KJV verses in tomorrow's posts (no running 1,000 total needed).

## Old daily mix at 8 posts/day (Oct 25 – Dec 4, 2026; replaced by 20/day below)
Times are based on Metricool's best-time data for the Page (peaks around 10 AM–12 PM and 4–6 PM; weakest before 7 AM and after 9 PM).
| Time | Type |
|---|---|
| 8:00 AM | Verse graphic |
| 10:00 AM | **Morning reel** — "start your day" verse, upbeat music |
| 11:00 AM | Text post (no image) — short reflection ending in a question or prompt |
| 12:00 PM | Verse graphic |
| 3:00 PM | Engagement graphic (fill in the blank, "Type AMEN if…", this-or-that) |
| 5:00 PM | Verse graphic |
| 6:00 PM | Humor or relatable church-life graphic (kind, never mocking) |
| 8:00 PM | **Night reel** — peaceful / rest / trust verse, calm music |

- Goal right now: reach new people who want faith content. Reels for discovery; captions built to be shared ("Share this with someone who…", "Tag a friend who…").
- Once a week (Sundays), check Metricool's getBestTimeToPostByNetwork (facebook, America/New_York) and the Page's post analytics. If the best hours have clearly shifted, adjust the times and tell Dustin.

## 20 posts/day: 8 picture posts + 12 videos (Dustin's decision, Dec 3, 2026; replaces the 8-post table above)
Dustin: "I want 20 posts a day to go out now. I want to do 8 picture posts and 12 videos." Starts with the posts for **Sat Dec 5, 2026** and stays until Dustin changes it. No text-only posts in this mix.

| # | Time (ET) | Type |
|---|---|---|
| 1 | 7:00 AM | Video: morning verse reel |
| 2 | 8:00 AM | Picture: verse graphic (paper) |
| 3 | 9:00 AM | Video: verse reel |
| 4 | 10:00 AM | Video: verse reel |
| 5 | 10:30 AM | Picture: engagement graphic (fill in the blank, this-or-that, "Type AMEN if…") |
| 6 | 11:00 AM | Video: question reel (a short reflection that ends in a question to answer in the comments; no verse needed) |
| 7 | 11:30 AM | Picture: verse graphic (paper) |
| 8 | 12:00 PM | Video: verse reel |
| 9 | 1:00 PM | Video: verse reel |
| 10 | 2:00 PM | Picture: prayer prompt graphic (invite prayer requests or pray for something specific) |
| 11 | 3:00 PM | Video: engagement reel ("Type AMEN if…", this-or-that, fill in the blank) |
| 12 | 3:30 PM | Picture: engagement graphic |
| 13 | 4:00 PM | Video: verse reel |
| 14 | 5:00 PM | Picture: verse graphic (solid teal) |
| 15 | 5:30 PM | Video: prayer reel (a short original prayer on screen; "Type AMEN") |
| 16 | 6:00 PM | Picture: humor / church-life graphic |
| 17 | 7:00 PM | Video: verse reel |
| 18 | 7:30 PM | Picture: verse graphic (paper) |
| 19 | 8:00 PM | Video: night verse reel (rest / peace / trust) |
| 20 | 9:30 PM | Video: night verse reel (rest / peace / trust) |

- **Video spacing (Dustin, Dec 4, 2026: "Make sure no video is coming out back to back on the same hour." / "I want them always to be an hour apart."):** videos are always at least one hour apart. Never schedule two videos within the same hour; keep at least 60 minutes between any two videos (the table above already does this: videos are on the hour, pictures fill the :30 slots). Before scheduling, check the day's video times; if a change (a swap, Dustin's own reel, a moved post) would put two videos less than 60 minutes apart, move a picture into that slot or shift the video instead. Don't repeat the old Dec 4 pattern (reels at 3:30 + 4:00 and 7:00 + 7:30 + 8:00).
- Totals: 8 pictures (4 verse graphics, 2 engagement, 1 prayer prompt, 1 humor) and 12 videos (9 verse reels, 1 question reel, 1 engagement reel, 1 prayer reel). About 13 different verses a day; never the same verse twice in a day. Reusing verses from `verse-log.csv` is fine with a new caption and wording, but not within about 3 weeks.
- File names: pictures `p1.png`…`p8.png` in time order; videos `v1.mp4`…`v12.mp4` in time order, each with a `vN.jpg` poster frame.
- Videos are all made with `tools/reel.py`. Give each of the 12 a different music track (there are 12 original tracks in `tools/`: morning, sunrise, joy, praise, hope, walk and grace for daytime; psalm, still, night, lullaby and worship_bed for evening). Vary scene count (2–3), pacing and the opening line so the 12 don't look like copies of each other.
- Captions: every post gets its own original caption; no two captions in a day open the same way. Keep inviting comments, shares and tags, but vary the call to action.
- Watch for repetitive-content signals (falling reach per post, Facebook warnings) and tell Dustin if they show up.

## Volume plan (Dustin's decision, Oct 24, 2026)
- **8 posts/day for the first 30 days: Oct 25 – Nov 23, 2026**, continued through Dec 4. **From Dec 5, 2026: 20 posts/day (8 pictures + 12 videos), Dustin's decision Dec 3** (see the 20-post table above). Do not change volume on your own.
- **Nov 23 run: 30-day evaluation.** In that morning's preview message, include a short 30-day report from Metricool analytics and the Professional Dashboard if available: total reach/views, followers gained, best and worst post types, best times, and earnings if visible. Then recommend whether to move toward 20 posts/day. Dustin decides; keep 8/day until he says otherwise.
- Dustin's goal: eventually 20 posts/day, earning $20–$40/day at first, with $100/day as the long-term target. The test window is 60 days.
- If Dustin approves more posts, use this mix as a guide:

| Posts/day | Reels | Verse graphics | Text | Engagement | Humor | Prayer prompt |
|---|---|---|---|---|---|---|
| 12 | 2 | 4 | 2 | 2 | 1 | 1 |
| 16 | 3 | 5 | 3 | 2 | 2 | 1 |
| 20 | 3 | 6 | 4 | 3 | 2 | 2 |

- At 20/day use the exact times and types in the 20-post table (8 pictures + 12 videos, Dustin's mix, which replaces the 20/day row of the mix table). For other volumes Dustin approves later (only after Dustin approves), spread posts between 7:00 AM and 10:00 PM, putting more of them in the peak windows (about 9 AM–1 PM and 3–7 PM) and fewer early or late; reels around 10 AM, 1 PM (when there are 3) and 8 PM; don't put two verse graphics back to back; keep humor in the evening.
- Prayer prompt = a graphic or text post inviting people to share prayer requests or pray for something specific (no verse needed).
- Keep about half of each day non-verse to avoid repetitive, mass-produced patterns. Reusing popular verses already in verse-log.csv (with a new caption and design wording) is fine at 16–20 posts/day, as long as the same verse isn't used twice in one day or too close together.
- Each week, include a one-line reach/engagement trend in the preview message (Metricool analytics), so Dustin can see how the ramp is landing.
- Goal right now: reach new people who want faith content. Reels for discovery; captions built to be shared ("Share this with someone who…", "Tag a friend who…").

## Reels
- Make with `tools/reel.py` → `make(scenes, ref, music, out, notice=KJV_NOTICE)`: 1080x1920, 15 seconds, 2–3 scenes, verse text in yellow Lora on teal, white reference, "Love God." and the KJV notice line.
- Use explicit line breaks (`\n`) so lines break naturally; check frames so no single word sits alone on a line.
- Music: rotate the original tracks in `tools/` (`music_morning_15s.wav` for morning reels; `music_night_15s.wav` for night reels; `music_hope_15s.wav` and `worship_bed_15s.wav` to vary). Never use copyrighted music.
- Save as `media/YYYY-MM-DD/v1.mp4` … `v12.mp4` in time order, each with a `vN.jpg` poster frame (before Dec 5: `r1.mp4` morning and `r2.mp4` night).
- Schedule with `facebookData` `{"type":"REEL","title":"<short title | reference>"}` and the video URL in `media`.
- Never use the same verse twice in one day across reels and graphics.
- Vary verses, topics and prompts day to day. Never repeat a caption. Avoid near-identical posts (Meta penalizes repetitive, mass-produced content).
- Every post should invite engagement (comment, share, tag, type a word).
- No made-up statistics, no fake engagement numbers on graphics, no real people's names.

## Automatic scheduling (Dustin's decision, Dec 3, 2026; replaces the approval wait below)
- **Each morning run schedules tomorrow's posts in Metricool right away (about 8 AM Eastern), with no waiting for approval.** Dustin: "Let's move to automatic from 8am. If I decide to change I will tell you." This stays in place until Dustin says otherwise.
- The morning run still builds the posts, publishes the preview page and notifies Dustin, but the preview and notification say the posts are **already scheduled** and he can reply to change or cancel any of them.
- After scheduling, check getScheduledPosts for tomorrow: every planned post must be there. Retry any missing post once; if it still isn't scheduled, say exactly which posts are missing in the notification.
- No 10 PM wake-up is needed. If Dustin asks for changes or says "cancel tomorrow", update or delete those posts in Metricool (and the graphics/logs) and confirm.
- Log the verses and paper cards right after scheduling.

## Old approval rule (Oct 26 – Dec 3, 2026; replaced by automatic scheduling above)
- **Nothing goes to Metricool until Dustin confirms, or until 10 PM Eastern that day passes with no reply (see below).** Each run builds tomorrow's posts and a preview, then waits for his reply.
- Approval = a clear OK such as "post it", "approved" or "fine to post". Then schedule all posts and log the verses.
- Changes requested → redo them, republish the preview, and ask again. "Cancel tomorrow" → schedule nothing.
- **10 PM auto-post (Dustin's decision Nov 3, 2026; reconfirmed Nov 9, 2026: "always send to Metricool if I don't respond by 10pm"):** each run sets a 10 PM Eastern wake-up (send_later) in its own session to carry this out; if Dustin hasn't approved, asked for changes, or cancelled by 10:00 PM Eastern on the day the preview goes out, schedule the posts as previewed at that point (same as an approval), log the verses, and notify him that they were auto-scheduled. If he asked for changes and hasn't confirmed the revised preview by 10 PM, auto-post the latest revised version. "Cancel tomorrow" always wins: nothing posts.
- The preview page and notification say: "Not scheduled yet: waiting for your OK. If no reply by 10 PM tonight, these will be scheduled automatically."
- Reading Metricool analytics (Sunday trend, best times, Nov 23 report) is fine without approval.

## Daily workflow (scheduled run at about 7:45 AM Eastern)
1. Read this guide and `verse-log.csv`.
2. Plan tomorrow's posts using the 20-post table (8 pictures + 12 videos); look up each verse's KJV wording.
3. Make the 8 pictures with `tools/paper.py` / `tools/brand.py` and the 12 videos with `tools/reel.py`; save to `media/YYYY-MM-DD/` (tomorrow's date) as `p1.png`…`p8.png` and `v1.mp4`…`v12.mp4` plus `v1.jpg`…`v12.jpg` poster frames, and the plan as `posts.json`.
4. Commit and push to `main`. Image links: `https://raw.githubusercontent.com/onelifemediallc-sudo/lovegod-media/main/media/YYYY-MM-DD/pN.png`. Check each link returns 200.
5. Schedule right away (automatic scheduling, from Dec 3, 2026): schedule each post in Metricool (brand/blog id `7633380`, timezone `America/New_York`, network `facebook`, `facebookData.type` = `POST`, `autoPublish` true; reels as `REEL` with the poster as `videoThumbnailUrl`) for tomorrow at its time (check getScheduledPosts first so nothing is doubled, and again after to confirm all are there; retry any missing post once). Then append the day's verses to `verse-log.csv` (version KJV) and paper cards to `ornament-log.csv`, commit and push.
6. Publish the preview page (based on `tools/preview_template.html`) marked "Already scheduled. Reply to change or cancel any post.", showing every post in time order with graphic, caption, time, and the number of KJV verses in tomorrow's posts. Notify Dustin that tomorrow's posts are scheduled, with the preview link, and name any post that didn't get scheduled.
7. If Dustin asks for changes after scheduling, update or delete those posts in Metricool (and the graphic/log) and confirm.

## Dustin's own reels
- Dustin will sometimes record reels of himself (a verse thought, a prayer, a testimony). These are the page's most valuable content.
- If he sends one for a given day, write the caption, schedule it, and use it in place of that day's automated reel (morning or night, whichever fits) instead of adding an extra reel. Mark it "Dustin's reel" in the preview.
- If he posts one himself directly on Facebook, keep the automated schedule as is.
