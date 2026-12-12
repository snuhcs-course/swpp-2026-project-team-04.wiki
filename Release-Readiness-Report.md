## 1. Executive Summary and Release Decision<a name="gymmouse-release-readiness-report"></a>

**Conditional Go. Keep the Android beta open. Public release depends on two fixes.**

- **Help players start a push-up match.** Only 1 of 4 timed push-up setups in the main queue succeeded. All 5 timed squat setups succeeded.
- **Score valid push-ups fairly.** Three external testers reported knee-contact warnings while their knees were off the floor. A false rejection can change who wins.

Across 14 tracked sessions the measured ANR rate was **0%**, with **0 crash reports**. All 40 saved matches produced a form report, and all six external testers rated the rules clear.

**Build evaluated** — December 3, 2026 ONE store Android beta. [Final commit `4d9866b2e1983fbbb709138f7e768632bd67d8e7`](https://github.com/snuhcs-course/swpp-2026-project-team-04/commit/4d9866b2e1983fbbb709138f7e768632bd67d8e7)

**Beta period** — December 7–11, 2026. Six external testers and three in-class testers returned surveys. [Beta testing plan](Testing-Documentation#71-plan)

## 2. Quantitative Telemetry Analysis

### Results against the beta plan<a name="21-results-against-the-beta-testing-plan"></a>

| Planned outcome | Observed result | Assessment |
| --- | --- | --- |
| **First online setup** — 3/4 testers finish unaided | 3/6 external testers rated registration through first play at least 4/5. Four of nine respondents reported setup friction. | Unaided completion was unmeasured. The setup rates above exclude one voluntary exit per exercise. |
| **Main matchmaking** — ≥85% matched, median wait ≤15 s, ≥8 starts and ≥3 testers | 14/23 starts matched (60.9%), with nine cancellations. Successful searches took a median 10.0 s. | Conversion missed 85%. Wait and volume met their goals. The eight accounts could not be linked to individual testers. |
| **Guidance** — 3/4 understand and act on a cue | 5/6 external testers said feedback matched their movement and 6/6 understood the rules (ratings ≥4/5). | Survey ratings exceeded the 75% reference. Action on a cue was unobserved. |
| **Rep counts** — 3/4 within one rep of their own count in both exercises | 4/6 external testers met the criterion in both exercises (6/9 across both groups). By exercise, 4/6 met it for push-ups and 5/6 for squats. | Four testers met the count. The 67% share fell below 75%. |

<a name="22-what-happened-during-matchmaking"></a>The plan called for task sheets from four external testers. Six returned surveys. The December 11 main-queue query showed that six cancellations came at 8.2–9.8 seconds, just before the 10-second simulated-opponent fallback. All 14 searches that stayed active found a match within 10.1 seconds. Friend searches matched in 2/2 attempts. The records give no reason for the cancellations. [December 11 matchmaking analysis](https://github.com/snuhcs-course/swpp-2026-project-team-04/wiki/Release-Readiness-Report/bdc4d86b05c9ff90a4053fa9b3d4d310827381d9#22-what-happened-during-matchmaking)

### Reliability, response time and exercise data<a name="23-reliability-response-time-and-feature-use"></a>

| Required measure | Beta evidence |
| --- | --- |
| **Android ANR rate** (target <1%) | **0.0% (0/14 sessions), target met.** The beta measured sessions with an unresponsive-app exit during a tracked flow. |
| **Crash reports** | **0 reported crashes.** All **14/14 tracked sessions were crash-free (100%)** by the beta measure. All **81/81** started flows recorded an end. |
| **API response time** (target <500 ms) | **995/995** timed requests were under 500 ms at nginx. Median **6 ms**, p95 **28 ms**, p99 **125 ms**. This covers successful 2xx/3xx requests excluding health checks. Handset round-trip time was unmeasured. The broader access log recorded 24 HTTP 4xx and zero 5xx responses. |
| **Form-based scoring** | The judge left **158/504 attempts (31.3%)** uncounted for form. These are the app’s verdicts. The labelled replay in section 3 measures their accuracy. |

**How ANRs and crashes were counted.** The app pairs each start and end by attempt ID. All 52 setup attempts, 23 searches and 6 tutorials had matching end events. An unmatched start flags an abrupt exit in that session. This method covers interruptions in those three flows and can miss a freeze that resolves on its own. [Telemetry event definitions](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/4d9866b/docs/iteration-5/telemetry-events.md)

### Usage by feature

| Feature | Activity through December 10 | Source |
| --- | --- | --- |
| Accounts and body profile | 3 Google sign-in requests, 3 sign-ups, 50 body-profile saves | API log |
| First-run tutorial | 6 opens, 2 completions, 4 skips | App events |
| Pose setup and solo play | 52 setups (39 solo, 11 main, 2 friend). 34 solo setups reached play. | App events |
| Matchmaking and online play | 23 starts (21 main, 2 friend). Of 13 rooms, 7 ended by KO, 3 by exit and 3 by setup timeout. | App and battle-server events |
| Results and form reports | 40 saved matches (25 push-up, 15 squat), 40 reports, 26 report views, 8 report updates | Database and API log |
| Journal and rankings | 16 history loads, 49 statistics loads, 30 weekly ranking loads | API log |
| Friends | 1 friend request, 1 battle invite, 589 list requests including background refreshes | API log |

**Scope.** The December 10 extract contains 162 app events from nine accounts plus 13 battle-server events (175 total). The accounts include team traffic. Three accounts returned on multiple days. One contributed 21 of the 40 saved matches. API loads count requests. Character choices, settings changes, coach missions, tutorial reopens and individual arcade stages and holds had no separate counters. Event versions could not distinguish the Android beta from personal iOS test traffic. Only matchmaking had a December 11 update.

## 3. App-Specific AI Quality Evaluation

<a name="31-controlled-replay-on-the-beta-build"></a>**The beta judge missed all three predeclared targets on the 32 frozen push-up clips.** The December 4 replay reproduced the November 28 verdicts on all 48 recordings. The targets below apply to the frozen set. The supplemental recordings show how the judge handled other movements. [Beta replay counts](https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/testing/iter5-beta-replay-summary.json) · [Test method and earlier runs](Testing-Documentation#52-results)

| Recordings and judge | Valid reps counted (M1) | Invalid reps left uncounted (M2) | Correct reason given (M3) |
| --- | ---: | ---: | ---: |
| Frozen push-up targets | ≥90% | ≥90% | ≥80% |
| Frozen push-ups · Iteration 3 | 79.4% | 90.8% | 59.9% |
| **Frozen push-ups · final beta** | **82.5% (52/63)** | **76.3% (158/207)** | **42.5% (88/207)** |
| Supplemental push-ups · final beta | 90.0% (9/10) | 70.0% (21/30) | 36.7% (11/30) |
| Supplemental squats · original labels | 55.0% (11/20) | 100% (20/20) | 50.0% (10/20) |
| Supplemental squats · revised labels | 100% (10/10) | 96.8% (30/31) | 54.8% (17/31) |

<a name="32-evidence-from-beta-use"></a>**Push-ups.** Head nods and belly-supported movements accounted for 41 of 49 invalid frozen-set reps that scored. Two valid supplemental clips showed the opposite problem. The app counted nine reps and also issued three knee-contact rejections. In beta, knee contact was the top issue in 12 match reports. Three testers reported false warnings, and one reported a count discrepancy of at least five reps. The field false-warning rate is unknown.

**Squats.** Four external testers reported an exact count, one a one-rep difference and one a two-rep difference. The team corrected labels on three supplemental clips after seeing the verdicts. With the revised labels, 13 invalid squats produced no event. They earned no points, but the player received no cue. [Label correction and replay](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/042832c/gymrats_app/test/ai_eval/results/2026-12-11_squat-relabel_p18.md)

<a name="33-release-assessment"></a>**Feedback labels and missed reps.** Grouping similar push-up reasons after evaluation raised supplemental M3 to 66.7% (20/30). Exact agreement was 36.7%. In a separate held-out web-video study, valid-rep recognition rose from 28.0% with calibrated rules to 56.3% with a learned judge. Giving that model ideal rep boundaries raised balanced accuracy from 45.2% to 78.1%, pointing to missed rep starts and ends. [Grouped reasons](Testing-Documentation#iteration-5-push-ups-with-two-reporting-categories) · [Web-video study](Testing-Documentation#large-scale-web-video-benchmark--push-up-judge-iteration-3--iteration-5)

## 4. Defects, Regression Evidence, and Test Readiness

| <a name="41-open-beta-defects"></a>Defect | Severity and status | Evidence or verification |
| --- | --- | --- |
| D1 · False knee-contact warnings | **High · Open blocker** | E1, E5 and E6 reported warnings on valid push-ups. Testers suggested loose clothing or nearby objects as possible triggers. |
| D2 · Push-up setup times out | **High · Open blocker** | E4, E5 and C1 struggled with setup. Three main-queue attempts timed out. Successful solo push-up setup took a median 26.7 s. |
| D4 · First-time phone placement | Medium · Open | E5 could not tell where to put the phone. A missing body part was the last cue in 24 setup records. Retest with D2. |
| Two phones appeared to finish at different times | High · Open from alpha | A synchronized two-phone retest is outstanding. |
| Opponent identity and journal discovery | High / medium · Changes shipped after alpha | Tests cover the generated opponent names and the new tutorial page. The beta survey did not establish whether players understood the names or found the journal unaided. [Nickname fix](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/139) · [Journal tutorial](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/136) |

<a name="42-regression-evidence"></a>**Regression evidence.** All seven CI jobs passed on the beta commit. Flutter passed **6,141** tests and skipped 10. Django passed **430**. Every measured layer met its coverage target. A separate 348-test run covered the app and WebSocket flow with synthetic inputs. The device check used one Galaxy S22 debug build. [Beta CI run](https://github.com/snuhcs-course/swpp-2026-project-team-04/actions/runs/47057535959) · [Coverage, skips and device checks](Testing-Documentation#42-results) · [AI replay](Testing-Documentation#52-results)

## 5. Final Readiness Assessment and Hypothetical Action Plan

<a name="51-remaining-risks"></a>**Reconsider public release when priorities 1 and 2 pass on new testers and recordings.** Setup determines whether a player can enter a match. Knee detection determines whether a valid rep earns points.

| <a name="52-priorities-before-a-public-release"></a>Priority | Proposed work and completion check |
| --- | --- |
| **1. Push-up setup** | Show phone placement and name the missing body part (D2, D4). At least 3/4 new testers must complete first online setup unaided and ≥80% of timed online push-up setups must succeed. |
| **2. Fair scoring** | Recalibrate knee detection with loose clothing and background objects (D1). On new labelled recordings, ≤5% of valid push-ups should trigger a knee warning. Raise supplemental push-up M2 from 70% to ≥90% and verify it on new recordings. |
| **3. Rep boundaries and feedback** | Improve rep detection and shallow-squat cues. Replay both exercises against the 90%/90%/80% references, publishing frozen, supplemental, relabelled and grouped results with their own denominators. |
| **4. Online play** | Explain the 10-second fallback. Repeat matchmaking with cancellations included (target ≥85% matched, median successful wait ≤15 s). Compare clocks and final scores on two phones in the same match. |
| **5. Stability and privacy** | Extend ANR and crash tracking to startup and background use. Verify capture on test devices and repeat the <1% ANR check. Time requests on the handset against 500 ms. Verify new local-feature counters and the planned deletion of identifiable beta exports within 30 days. [Privacy and data handling](Design-Documentation#2312-privacy-security-and-operations) |
| **6. Deployment** | A replacement instance was reachable in 4 min 27 s. Rehearse production-IP transfer, then reconnect from an installed app, complete a match and reopen the saved result. [Recovery drill](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/iteration-5/server-failover.md) |
