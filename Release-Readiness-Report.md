# GymMouse Release Readiness Report

## 1. Executive Summary and Release Decision

**Current Android beta — Go. Public release — Conditional Go.** Keep the beta open. Public release depends on new testers completing push-up setup and a fresh replay demonstrating fair scoring.

- **Why continue the beta?** Across 14 tracked sessions, the measured ANR rate was **0%**, with **0 crash reports**. All 40 saved matches produced a form report, and all six external testers rated the rules clear. [Measured reliability and feature use](#23-reliability-response-time-and-exercise-data)
- **What holds up public release?** Only 1 of 4 timed main-queue push-up setups succeeded, compared with 5 of 5 for squats. Three external testers reported knee-contact warnings while their knees were off the floor. A false rejection can change who wins. [Open defects](#4-defects-regression-evidence-and-test-readiness)
- **What would change the decision?** New players need to finish setup unaided, and new labelled recordings need to show that valid push-ups earn their points and invalid reps stay uncounted. [Retest thresholds](#5-final-readiness-assessment-and-hypothetical-action-plan)

**Build evaluated** — December 3, 2026 ONE store Android beta **1.0.2+3**. [Final commit `4d9866b2e1983fbbb709138f7e768632bd67d8e7`](https://github.com/snuhcs-course/swpp-2026-project-team-04/commit/4d9866b2e1983fbbb709138f7e768632bd67d8e7)

**Beta period** — December 7–11, 2026. Six external testers and three in-class testers returned surveys. [Beta testing plan](Testing-Documentation#71-plan)

## 2. Quantitative Telemetry Analysis

### 2.1 Results against the beta plan<a name="results-against-the-beta-plan"></a><a name="21-results-against-the-beta-testing-plan"></a>

| Planned outcome | Observed result | Assessment |
| --- | --- | --- |
| **First online setup** — 3/4 testers finish unaided | 3/6 external testers rated registration through first play at least 4/5. Four of nine respondents reported setup friction. | Unaided completion was unmeasured. The setup rates above exclude one voluntary exit per exercise. |
| **Main matchmaking** — ≥85% matched, median wait ≤15 s, ≥8 starts and ≥3 testers | 14/23 starts matched (60.9%), with nine cancellations. Successful searches took a median 10.0 s. | Conversion missed 85%. Wait and volume met their goals. The eight accounts could not be linked to individual testers. |
| **Guidance** — 3/4 understand and act on a cue | 5/6 external testers said feedback matched their movement and 6/6 understood the rules (ratings ≥4/5). | Survey ratings exceeded the 75% reference. Action on a cue was unobserved. |
| **Rep counts** — 3/4 within one rep of their own count in both exercises | 4/6 external testers met the criterion in both exercises (6/9 across both groups). By exercise, 4/6 met it for push-ups and 5/6 for squats. | Four testers met the count. The 67% share fell below 75%. |

The November 28 plan called for task sheets from four external testers. Six returned surveys during December 7–11. The analysis applies the original 3/4 share (75%) to all six and uses telemetry for observed attempts. Unaided setup and action on a cue were not recorded. [Plan, deviations and verdicts](Testing-Documentation#72-results-and-follow-up)

### 2.2 Matchmaking outcomes<a name="22-what-happened-during-matchmaking"></a>

The December 11 server query counted **25 starts (23 main, 2 friend)**. In the main queue, six cancellations came at 8.2–9.8 seconds, just before the 10-second simulated-opponent fallback. All 14 searches that stayed active found a match within 10.1 seconds. Friend searches matched in 2/2 attempts. The records give no reason for the cancellations. [December 11 matchmaking analysis](https://github.com/snuhcs-course/swpp-2026-project-team-04/wiki/Release-Readiness-Report/bdc4d86b05c9ff90a4053fa9b3d4d310827381d9#22-what-happened-during-matchmaking)

### 2.3 Reliability, response time and exercise data<a name="reliability-response-time-and-exercise-data"></a><a name="23-reliability-response-time-and-feature-use"></a>

| Required measure | Beta evidence |
| --- | --- |
| **Android ANR rate** (target <1%) | **0.0% (0/14 sessions), target met.** The beta measured sessions with an unresponsive-app exit during a tracked flow. |
| **Crash reports** | **0 reported crashes.** All **14/14 tracked sessions were crash-free (100%)** by the beta measure. All **81/81** started flows recorded an end. |
| **API response time** (target <500 ms) | **995/995** timed requests were under 500 ms at nginx. Median **6 ms**, p95 **28 ms**, p99 **125 ms**. This covers successful 2xx/3xx requests excluding health checks. Handset round-trip time was unmeasured. The broader access log recorded 24 HTTP 4xx and zero 5xx responses. |
| **Form-based scoring** | The judge left **158/504 attempts (31.3%)** uncounted for form. These are the app’s verdicts. The labelled replay in section 3 measures their accuracy. |

**How ANRs and crashes were counted.** The December 10 reliability extract pairs starts and ends by attempt ID. All 52 setup attempts, 23 searches and 6 tutorials in that extract had matching end events. An unmatched start flags an abrupt exit in that session. This method covers interruptions in those three flows and can miss a freeze that resolves on its own. [Telemetry event definitions](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/4d9866b/docs/iteration-5/telemetry-events.md)

### 2.4 Usage by feature<a name="usage-by-feature"></a>

| Feature | Activity through December 10 unless dated | Source |
| --- | --- | --- |
| Accounts and body profile | 3 Google sign-in requests, 3 sign-ups, 50 body-profile saves | API log |
| First-run tutorial | 6 opens, 2 completions, 4 skips | App events |
| Pose setup and solo play | 52 setups (39 solo, 11 main, 2 friend). 34 solo setups reached play. | App events |
| Matchmaking and online play | **25 starts (23 main, 2 friend)** through December 11. In the December 10 extract, 13 rooms ended in 7 KOs, 3 exits and 3 setup timeouts. | December 11 server query and December 10 battle-server events |
| Results and form reports | 40 saved matches (25 push-up, 15 squat), 40 reports, 26 report views, 8 report updates | Database and API log |
| Journal and rankings | 16 history loads, 49 statistics loads, 30 weekly ranking loads | API log |
| Friends | 1 friend request, 1 battle invite, 589 list requests including background refreshes | API log |

**Scope.** The December 10 extract contains 162 app events from nine accounts plus 13 battle-server events (175 total). The accounts include team traffic. Three accounts returned on multiple days. One contributed 21 of the 40 saved matches. API loads count requests. Character choices, settings changes, coach missions, tutorial reopens and individual arcade stages and holds had no separate counters. Event versions could not distinguish the Android beta from personal iOS test traffic. Only matchmaking had a December 11 update.

### 2.5 Findings outside the planned metrics

- **Knee warnings on valid push-ups.** Three external testers reported warnings while their knees were off the floor. A false rejection can take points away in a competitive round. [Beta defect D1](#d1-knee-warnings)
- **Cancellations just before fallback.** Six of nine main-queue cancellations occurred 8.2–9.8 seconds into the 10-second wait. The logs record when players left but give no reason. [Matchmaking outcomes](#22-matchmaking-outcomes)
- **Simulator checks can bypass the camera.** In the December 4 integration run, injected landmarks and ready messages let a test match reach the result screen without a player holding the pose. These runs verify the game flow. Physical-camera accuracy is evaluated separately. [Integration run and device scope](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/f27642a/docs/testing/iteration-5/integration.md)

## 3. App-Specific AI Quality Evaluation

<a name="31-controlled-replay-on-the-beta-build"></a>**The beta judge missed all three predeclared targets on the 32 frozen push-up clips.** The December 4 replay reproduced the November 28 verdicts on all 48 recordings. [Beta replay counts](https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/testing/iter5-beta-replay-summary.json)

The targets in the table apply to the frozen set. The supplemental recordings show how the judge handled other movements. [Test method and earlier runs](Testing-Documentation#52-results)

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

<a name="33-release-assessment"></a>**Did the judge give the right explanation?** On the supplemental push-ups, the exact reason matched in 36.7% of cases. Grouping similar reasons after evaluation raised agreement to 66.7% (20/30). [Grouped-reason analysis](Testing-Documentation#iteration-5-push-ups-with-two-reporting-categories)

**Did it find the start and end of each rep?** In a separate held-out web-video study, the learned judge recognized 56.3% of valid reps, up from 28.0% with calibrated rules. Giving the model ideal rep boundaries raised balanced accuracy from 45.2% to 78.1%. [Web-video study](Testing-Documentation#large-scale-web-video-benchmark--push-up-judge-iteration-3--iteration-5)

**AI release verdict.** The judge is suitable for continued beta testing. Public competitive scoring still needs stronger push-up reliability. False knee warnings penalized valid reps in beta, while 49 of 207 invalid reps counted on the frozen set. The eight supplemental squat clips support counting progress, but 13 invalid squats produced no correction. [Scoring and feedback retest criteria](#5-final-readiness-assessment-and-hypothetical-action-plan)

## 4. Defects, Regression Evidence, and Test Readiness

| <a name="41-open-beta-defects"></a>Defect | Severity and status | Evidence or verification |
| --- | --- | --- |
| <a name="d1-knee-warnings"></a>D1 · False knee-contact warnings | **High · Open blocker** | E1, E5 and E6 reported warnings on valid push-ups. Testers suggested loose clothing or nearby objects as possible triggers. |
| <a name="d2-setup-timeout"></a>D2 · Push-up setup times out | **High · Open blocker** | E4, E5 and C1 struggled with setup. Three main-queue attempts timed out. Successful solo push-up setup took a median 26.7 s. |
| <a name="d3-phone-placement"></a><a name="d4-phone-placement"></a>D3 · First-time phone placement | Medium · Open | E5 could not tell where to put the phone. A missing body part was the last cue in 24 setup records. Retest with D2. |
| <a name="two-device-finish"></a>Two phones appeared to finish at different times | High · Resolved | The team confirmed that both phones finished the same match together. Resolution recorded in the December 13 review. |
| Opponent identity | High · Change shipped after alpha | Tests cover generated opponent names. The beta survey did not establish whether players understood them. [Nickname fix](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/139) |
| Finding the exercise journal | Medium · Change shipped after alpha | Tests cover the new tutorial page. The beta survey did not establish whether players could then find the journal unaided. [Journal tutorial](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/136) |

<a name="42-regression-evidence"></a>**Regression evidence**

- **Automated tests.** All seven CI jobs passed on the beta commit. Flutter passed **6,141** tests and skipped 10. Django passed **430**. Every measured layer met its coverage target. [Beta CI run](https://github.com/snuhcs-course/swpp-2026-project-team-04/actions/runs/47057535959)
- **Integration and device checks.** A separate 348-test run exercised the app and WebSocket flow with synthetic inputs. The device check used one Galaxy S22 debug build. [Coverage, skips and device checks](Testing-Documentation#42-results)
- **Exercise judging.** Replaying the same 48 recordings reproduced the earlier verdicts, including the scoring errors described in section 3. [AI replay](Testing-Documentation#52-results)

## 5. Final Readiness Assessment and Hypothetical Action Plan

<a name="51-remaining-risks"></a>**Reconsider public release when priorities 1 and 2 pass on new testers and recordings.** Setup determines whether a player can enter a match. Knee detection determines whether a valid rep earns points.

| <a name="52-priorities-before-a-public-release"></a>Priority | Proposed work and completion check |
| --- | --- |
| **1. Push-up setup** | Show phone placement and name the missing body part (D2, D3). At least 3/4 new testers must complete first online setup unaided and ≥80% of timed online push-up setups must succeed. |
| **2. Fair scoring** | Recalibrate knee detection with loose clothing and background objects (D1). On new labelled recordings, ≤5% of valid push-ups should trigger a knee warning. Raise supplemental push-up M2 from 70% to ≥90% and verify it on new recordings. |
| **3. Rep boundaries and feedback** | Improve rep detection and shallow-squat cues. Replay both exercises against the 90%/90%/80% references, publishing frozen, supplemental, relabelled and grouped results with their own denominators. |
| **4. Online play** | Explain the 10-second fallback. Repeat matchmaking with cancellations included (target ≥85% matched, median successful wait ≤15 s). Repeat the two-phone finish check after any future change to the battle clock. |
| **5. Stability and privacy** | Extend ANR and crash tracking to startup and background use. Verify capture on test devices and repeat the <1% ANR check. Time requests on the handset against 500 ms. Verify new local-feature counters and the planned deletion of identifiable beta exports within 30 days. [Privacy and data handling](Design-Documentation#2312-privacy-security-and-operations) |
| **6. Deployment** | A replacement instance was reachable in 4 min 27 s. Rehearse production-IP transfer, then reconnect from an installed app, complete a match and reopen the saved result. [Recovery drill](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/iteration-5/server-failover.md) |
