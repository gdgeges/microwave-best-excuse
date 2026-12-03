# LESSONS — The Microwave's Best Excuse (u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

## Rounds
- R1: Fee null re-confirmed (an early fetch returned cache-mixed JSON for OTHER competitions — re-fetched 3× with cache-busting until all agreed on slug/fee/deadline). Gate: one line, 1–280 chars, deterministic (two runs byte-identical).
- R2: Three genuine writes of main.py: draft A (carousel/showroom phase) → replaced by the "Gary" draft → final polish adding the closer "took the warmth with him". Final 128 chars: the heating was Gary's job, and Gary retired in 2019. Deterministic verified.
- R3 (coordinator): bundle with parent chain → kit check 14/0 first try.

## What worked
- A named scapegoat (Gary) + a specific retirement year: concrete beats abstract appliance jokes.
- Cache-busting re-fetches when API responses disagree with the requested slug.

## What did not work / pitfalls
- First requirements fetch was cache-mixed with other competitions' data — never trust a single fetch when the slug in the payload doesn't match the request.
- An exec inspecting PRIOR entries' directories tripped an execution-risk flag mid-task; the builder stopped touching those dirs entirely. Lesson: don't poke around other entries' workdirs; everything needed is in the kit + requirements.

## Best method / next time
Same one-liner pipeline. Add: verify the returned payload's slug matches the requested slug before trusting fee/deadline data.

## Optimization rounds (2026-12-03, pre-freeze; freeze 21:00 CST, deadline 23:00 CST)

Scoring rubric for every round, taken from the judge brief in priority order, each 1–5:
C1 reads as the microwave's own excuse for cold food while the plate kept spinning, as a one-liner;
C2 funny on the first read (surprising twist, straight face, or one specific detail beats a generic complaint);
C3 single-line economy (one sentence, no hashtag/stage direction/second sentence doing the work);
C4 appliance's own voice; C5 light, playful, clean. Total /25.
Swap rule: a challenger replaces the incumbent only on a CLEAR overall win, never on a tie.

Incumbent at the start of optimization (128 chars): "Spinning, lighting up and beeping are my job; the heating was Gary's job, and Gary retired in 2019 and took the warmth with him."
Incumbent scores: C1 5, C2 5, C3 4, C4 5, C5 5 = 24. (C3 docked: one sentence, but a 128-char two-clause build.)

### Round 4 — NEW angle: workplace bureaucracy (union rules, performance review, contracts, quiet quitting)

| # | Candidate (chars) | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | My performance review said focus on my strengths, so I spun, glowed and beeped beautifully and left the heating to someone qualified. (133) | 5 | 4 | 3 | 5 | 5 | 22 |
| 2 | Union rules: I do the spinning, the light and the beep; heating is a different local, and they walked out in March. (115) | 5 | 4 | 4 | 5 | 5 | 23 |
| 3 | I was hired to spin and beep; the heating was in the job description of the part that quit without giving notice. (113) | 5 | 4 | 4 | 5 | 5 | 23 |
| 4 | HR told me I was doing too much, so I kept the spinning and the show and quietly quit the heating back in February. (115) | 5 | 3 | 5 | 5 | 5 | 23 |
| 5 | My contract covers rotation, illumination and one loud beep; heating was an unpaid extra I finally stopped doing. (113) | 5 | 4 | 5 | 5 | 5 | 24 |
| 6 | I got written up for cold food once, so now I spin extra confidently and hope the performance distracts you. (108) | 4 | 4 | 4 | 5 | 5 | 22 |
| 7 | Management cut my heating hours but kept my spinning full-time, so blame the rota, not the performer. (101) | 5 | 3 | 5 | 5 | 5 | 23 |
| 8 | I have been on a spin-only contract since the restructure; the heating department closed and nobody told your soup. (115) | 5 | 4 | 4 | 5 | 5 | 23 |

Head-to-head: best challenger #5 (24) vs incumbent (24) — a tie on total. On the brief's ordered criteria the first difference is C2: the incumbent's Gary is a named person with a retirement year and the closer "took the warmth with him", which is exactly the "one specific detail" the brief rewards; #5's contract clause is crisp but abstract, with no person, date, or twist of that weight. #5 wins C3 (113 vs 128 chars), but C2 outranks C3 and the gap there is bigger than the economy gap.
Verdict: KEPT incumbent, all 8 discarded. Bureaucracy framing ties the Gary line at best; an abstract institution (union, HR, contract) is colder and less repeatable out loud than one named scapegoat. Do not re-run the pure-bureaucracy angle.

### Round 5 — NEW angle: blame the food, the plate, and physics (frozen-center density, plate stole the heat, turntable as stage)

| # | Candidate (chars) | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | I heated the plate, the plate heated the air, the air filed a complaint; your soup in the middle was simply outvoted. (117) | 4 | 4 | 4 | 5 | 5 | 22 |
| 2 | The middle was frozen solid enough to have its own weather system; I spin things, I do not defrost geology. (107) | 4 | 5 | 4 | 4 | 5 | 22 |
| 3 | Your leftovers arranged themselves into a cold spot with legal representation; I turned them fairly and lost the case. (118) | 4 | 4 | 4 | 4 | 5 | 21 |
| 4 | I gave the heat to the plate first because it asked nicely; by the time your food's turn came, the beep had already happened. (125) | 4 | 4 | 3 | 5 | 5 | 21 |
| 5 | The turntable is a dance floor and I am the DJ now; heating left the set list three songs ago. (94) | 4 | 4 | 5 | 5 | 5 | 23 |
| 6 | I spun it 47 times so evenly that every side got an equal share of no heat whatsoever. (86) | 5 | 5 | 5 | 5 | 5 | 25 |
| 7 | The steam was special effects and the spinning was real; only one of us was ever hired to actually cook. (104) | 4 | 4 | 4 | 4 | 5 | 21 |
| 8 | That frozen center has the density of a small moon; I orbit things for a living, I do not warm moons. (101) | 4 | 5 | 5 | 4 | 5 | 23 |

Head-to-head: best challenger #6 (25) vs Gary incumbent (24). C1: at worst a tie — #6 states the premise more literally than the incumbent ever does (spinning quantified at 47 turns; "no heat whatsoever" said outright, where Gary only implies the cold food), and its boast "I did my part perfectly" is excuse-shaped deflection. C2: challenger wins — "an equal share of no heat" is a deadpan mathematical twist that lands as a laugh on first read, where Gary's closer is warm and charming rather than laugh-first; the brief's judge picks the funnier line and rewards one specific detail (47). C3: challenger wins by much more (86 vs 128 chars, one clean clause chain, nothing wasted). C4 and C5: tied. The challenger wins the first differing criterion and wins a later one by a wide margin, and loses none — a clear overall win under the brief's own decision procedure.
Verdict: SWAPPED. New incumbent (86 chars): "I spun it 47 times so evenly that every side got an equal share of no heat whatsoever." Verified after the swap: two local runs byte-identical, single line, 86 chars, gate-valid. Recorded risk: #6 carries no causal scapegoat, so if a judge weighs causal completeness under C1 it could score 4 there (24, level with Gary); it was still kept because its C2/C3 margins are wide and the brief orders C1 as on-subject recognition, not causal completeness. Most food/plate-blame lines failed C1 for the opposite reason: they implied the microwave DID heat something (the plate, the air) and bent the stopped-heating premise. Do not re-run plate-stole-the-heat variants.

### Round 6 — NEW angle: the confession / performer (only performing for the kitchen audience, the act was the show all along)

Incumbent for this round is the Round 5 winner (86 chars, 25/25): "I spun it 47 times so evenly that every side got an equal share of no heat whatsoever."

| # | Candidate (chars) | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | Confession: I have been faking the cooking part for months; the spinning, the light and the beep were the whole show. (117) | 4 | 4 | 4 | 5 | 4 | 21 |
| 2 | I only ever heated food while someone was watching through the door; you looked away, so I just kept turning. (109) | 4 | 4 | 4 | 5 | 4 | 21 |
| 3 | I am a turntable with a light show and commitment issues; the heating was a phase I grew out of last spring. (108) | 5 | 4 | 4 | 5 | 5 | 23 |
| 4 | Between us, the beep is the only honest thing I do; the spinning is theatre and the heating retired with my dignity. (116) | 4 | 4 | 4 | 5 | 4 | 21 |
| 5 | I performed heating for years out of habit; tonight I finally admitted I am a carousel that glows. (98) | 5 | 4 | 5 | 5 | 5 | 24 |
| 6 | The light, the spin, the beep, that is the whole act; heating was an encore I stopped doing in 2022. (100) | 5 | 4 | 5 | 5 | 5 | 24 |
| 7 | I kept spinning so you would think something was happening; something was, it just was not cooking. (99) | 4 | 4 | 5 | 5 | 4 | 22 |
| 8 | I am not broken, I am retired from heating and doing farewell laps; the beep is my goodbye speech. (98) | 5 | 4 | 5 | 5 | 5 | 24 |

Head-to-head: best challengers #5, #6, #8 (24 each) vs incumbent (25) — no tie to break, the incumbent leads outright. Against the strongest, #5: C1 tied; C2 goes to the incumbent ("an equal share of no heat" is a hard first-read laugh; "a carousel that glows" is a sweet image that reads charming before it reads funny, and the brief warns that a line people would repeat out loud beats one that only reads as clever); C3 also goes to the incumbent (86 vs 98 chars, and the punch lands earlier). #6 borrows Gary's retired-in-a-year device without a person to retire, so it inherits the old incumbent's trick at lower power.
Verdict: KEPT incumbent, all 8 discarded. The confession angle systematically loses C1 or C5: a confession admits fault instead of excusing it, and several lines tip melancholy or deceptive (sour edge) where the brief wants playful. Do not re-run confession/performer variants.

## Optimization summary (2026-12-03)
- 3 rounds, 24 fresh candidates, 3 new angles (bureaucracy / food-plate-physics / confession-performer). One swap, in Round 5.
- Final line (86 chars): "I spun it 47 times so evenly that every side got an equal share of no heat whatsoever."
- Why it beat the long-standing Gary line: it states the brief's premise outright (spun a specific 47 times, zero heat), carries one specific detail and a deadpan twist in a single short sentence, and is the most repeatable out loud of all 25 lines scored. Gary remains the runner-up and the fallback if a future round ever shows the no-scapegoat risk (recorded in Round 5) actually costing games.
- Angles proven weak and not to repeat: pure bureaucracy (ties at best, abstract), plate-stole-the-heat (bends the stopped-heating premise), confession/performer (admits rather than excuses, tips sour).
