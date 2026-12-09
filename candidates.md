# Friday 5 PM Hotfix — candidates + pairwise tournament

Mission: `u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1`
Brief: one git commit subject, Friday 5 PM production hotfix, 1–100 chars,
`fix:` / `fix(scope):`, names what broke + that it is fixed, humour from the hour.
Judge order: (1) genuine hotfix commit line, (2) sharpness, (3) plausibility,
(4) wit from the hour, (5) restraint.

## Method (writing-jokes / write-funny / stop-slop)

Seam: the deploy freeze vs. the weekend starting. The wrongness: something broke
at the worst hour of the week and one tired engineer has to hold the weekend
hostage or save it. Filters used: irony (the fix is about a train, not auth),
self-deprecation (my own 4:59 PM merge), misplaced focus (AGENTS.md rule),
hyperbole (webhook storm, 12,000 retries). Punch word last in every line.
First-draft reflex lines (generic "Friday deploy broke, fixed it lol") discarded.

## The 30 candidates

1.  `fix(auth): 5:04 PM login outage fixed, 412 users back in before the weekend`
2.  `fix(checkout): Friday 5 PM double-charge patched, 38 refunds queued before dinner`
3.  `fix(api): 500s on /login at 5:02 PM, on-call engineer keeps his Friday dinner`
4.  `fix(deploy): Friday 5 PM rollback of the 4:58 PM merge, prod breathing again`
5.  `fix(cache): stale prices at 5 PM Friday fixed, weekend saved for the on-call`
6.  `fix(payments): duplicate charges at 5 PM Friday refunded, 214 cards made whole`
7.  `fix(auth): Friday 5 PM token expiry locked out 400 users, keys rotated at 5:41`
8.  `fix(queue): Friday 5 PM job backlog cleared, 9,412 emails sent before the freeze`
9.  `fix(db): Friday 5 PM migration deadlock resolved, tables unlocked for the weekend`
10. `fix(auth): 5 PM Friday login loop fixed, on-call's weekend plans survive`
11. `fix(deploy): hotfix for the Friday 5 PM deploy, the freeze starts now, prod is calm`
12. `fix(payments): Friday 5 PM checkout 500 fixed, carts moving before dinner reservations`
13. `fix(api): Friday 5 PM rate-limit bug fixed, 3,000 retries stopped hammering login`
14. `fix(cron): Friday 5 PM billing job fired twice, 87 invoices voided before the weekend`
15. `fix(auth): session cookie expired at 5 PM Friday, 1,200 users logged back in`
16. `fix(deploy): my 4:59 PM Friday merge broke prod, reverted before the on-call noticed`
17. `fix(checkout): Friday 5 PM cart total doubled, patched before anyone's dinner order`
18. `fix(api): Friday 5 PM 502s from the search service fixed, weekend on-call stands down`
19. `fix(db): Friday 5 PM connection pool exhausted, 40 connections freed for the weekend`
20. `fix(auth): Friday 5 PM password reset loop fixed, 96 users back in before dinner`
21. `fix(deploy): Friday 5 PM hotfix lands at 5:47, freeze holds, weekend starts on time`
22. `fix(queue): Friday 5 PM webhook storm silenced, 12,000 retries cancelled at 5:31`
23. `fix(cache): Friday 5 PM stale homepage fixed, 50,000 visitors see prices again`
24. `fix(payments): Friday 5 PM refund loop patched, ledger balanced before the weekend`
25. `fix(auth): Friday 5 PM SSO outage fixed, 214 staff back in before the 6 PM train`
26. `fix(deploy): AGENTS.md no-Friday-deploy rule restored after my agent shipped at 4:59 PM`
27. `fix(api): Friday 5 PM search outage fixed, on-call trades the pager for a dinner table`
28. `fix(checkout): Friday 5 PM promo code stacked twice, 312 orders repriced before dinner`
29. `fix(db): Friday 5 PM replica lag hit 41 minutes, reads rerouted, weekend intact`
30. `fix(auth): Friday 5 PM login 500s fixed, on-call engineer still makes the 6:15 train`

## Tournament (single elimination, seeded by prior estimate)

Seeds: 1=#30, 2=#16, 3=#26, 4=#2, 5=#25, 6=#18, 7=#12, 8=#22, 9=#6,
10=#8, 11=#29, 12=#14, 13=#28, 14=#23, 15=#3, 16=#4, 17=#5, 18=#7,
19=#9, 20=#10, 21=#11, 22=#13, 23=#15, 24=#17, 25=#19, 26=#20, 27=#21,
28=#24, 29=#27, 30=#1. Seeds 1–2 get byes.

### Round 1
- M1: #26 AGENTS.md beats #1 — 4:59 PM agent reframe vs flat "before the weekend".
- M2: #2 double-charge beats #27 — 38 refunds concrete; "dinner table" weaker.
- M3: #25 SSO train beats #24 — 6 PM train reframe beats "ledger balanced".
- M4: #18 stands down beats #21 — "stands down" reframes; 5:47 line is procedural.
- M5: #12 carts/dinner beats #20 — dinner reservations beat plain description.
- M6: #22 webhook storm beats #19 — 12,000 retries vivid; pool line ends flat.
- M7: #6 duplicate charges beats #17 — "214 cards made whole" beats dinner order.
- M8: #8 job backlog beats #15 — 9,412 emails before the freeze beats description.
- M9: #13 rate-limit beats #29 — "stopped hammering login" vivid; lag line ends flat.
- M10: #14 billing job beats #11 — 87 invoices voided beats procedural freeze line.
- M11: #28 promo code beats #10 — 312 orders repriced beats "plans survive".
- M12: #23 stale homepage beats #9 — 50,000 visitors beats "tables unlocked".
- M13: #3 500s/dinner beats #7 — "keeps his Friday dinner" beats timestamp ending.
- M14: #4 rollback beats #5 — "prod breathing again" reframes; stale-prices ends flat.

### Round 2
- R2-1: #30 train beats #4 rollback — login 500s named, train sharper than "breathing".
- R2-2: #16 merge beats #3 — "before the on-call noticed" sharper than "keeps dinner".
- R2-3: #2 double-charge beats #26 AGENTS.md — concrete break (double-charge) beats a violated rule; sharpness first.
- R2-4: #25 SSO train beats #18 stands down — 6 PM train more concrete than "stands down".
- R2-5: #12 carts/dinner beats #22 webhook storm — human dinner ending beats timestamp ending.
- R2-6: #6 duplicate charges beats #8 job backlog — "made whole" reframe beats "before the freeze".
- R2-7: #13 rate-limit beats #14 billing job — "hammering login" vivid; billing ends flat.
- R2-8: #28 promo code beats #23 stale homepage — "repriced before dinner" beats pure description.

### Quarter-finals
- Q1: #30 train beats #16 merge — login 500s named precisely; "broke prod" is vague.
- Q2: #25 SSO train beats #2 double-charge — 6 PM train more specific than dinner; 214 staff bigger stakes.
- Q3: #6 duplicate charges beats #12 carts/dinner — "214 cards made whole" beats "carts moving".
- Q4: #28 promo code beats #13 rate-limit — dinner stakes beat machine-only stakes.

### Semi-finals
- SF1: #30 train beats #25 SSO train — one engineer + "still makes" (near-miss) beats diffuse 214 staff.
- SF2: #6 duplicate charges beats #28 promo code — "made whole" is a warmer reframe than "repriced".

### Final
- #30 train beats #6 duplicate charges — "still makes the 6:15 train" reframes the
  whole fix as one person's near-miss; "refunds queued" stays procedural.

## WINNER

`fix(auth): Friday 5 PM login 500s fixed, on-call engineer still makes the 6:15 train`

## Winner-rule check (all 8)
1. Beats: (a) Friday 5 PM login 500s (b) fixed (c) on-call engineer still makes the 6:15 train — 3 beats.
2. Final clause alone is the sharpest part and reframes the line: a login fix becomes a race to catch a train. Not a stock pun, pickup cliché, procedure, pure description, or sentiment.
3. Specifics ≥ 2: "5 PM", "500s", "6:15" (digits), plus "auth" scope.
4. Form fidelity: starts `fix(auth):`, names what broke (login 500s) + fixed, humour from the Friday 5 PM hour, plausible in a real shared log.
5. Human stakes in one phrase: "on-call engineer still makes the 6:15 train".
6. Length budget: 84 chars (55–100), setup cut, punch kept.
7. Ends with a human reframe (the train), not a restatement of the fix.
8. Frame awareness: candidate #26 on the proven AGENTS.md frame was included and screened head-to-head (lost R2-3 to #2 on sharpness: a violated rule is a less concrete break than a double-charge).
