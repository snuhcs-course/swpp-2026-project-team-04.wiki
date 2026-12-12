# **GymMouse Release Readiness Report**

Team 4 · Evidence available on December 12, 2026

## **1\. Executive Summary and Release Decision**

**Conditional Go.** The beta supports continued testing. A public release depends on two fixes: new players must be able to complete push-up setup, and valid push-ups must no longer lose points frequently because the app detects knee contact. Three testers reported that error. Both exercises met the target for counting valid reps, and squats also met the target for excluding invalid reps.

| Evaluated build | ONE store Android beta · December 3, 2026<br>4d9866b2e1983fbbb709138f7e768632bd67d8e7 |
| :---- | :---- |
| Beta period | December 7–11, 2026\. All respondents used the same build. |
| Participants | Six external respondents (E1–E6) and three in-class respondents (C1–C3). |
| Evidence | Nine surveys, 175 telemetry events from nine accounts including team accounts, 995 nginx requests and 40 stored matches. |

All 40 stored matches produced a form report. All six external testers rated rule comprehension at least 4/5. The API returned no 5xx errors and handled 99% of measured requests in 125 ms or less. These observations support the core game loop. Push-up setup passed in only one of four online attempts, and four of nine respondents reported setup friction.

## **2\. Quantitative Telemetry Analysis**

### **2.1 Results against the Beta Testing Plan**

| Planned criterion | Beta evidence | Assessment |
| :---- | :---- | :---- |
| At least 3 of 4 external testers finish first online setup unaided. | 3/6 rated registration through first play at least 4/5. Online setup passed for 1/4 push-up attempts (three timeouts) and 5/5 squat attempts. | Unaided completion was not recorded. The survey proxy reached 50%, below the planned 75%. |
| At least 85% of main searches find an opponent. Median successful wait ≤15 s, with ≥3 testers and ≥8 searches. | All 14 searches that were not cancelled found an opponent (100%). Of 23 starts across eight accounts, nine were cancelled before 10 s. Median successful wait was 10.0 s. | Matchmaking succeeded in 14/14 non-cancelled searches. Wait and search-volume targets were met. Including cancellations, 14/23 starts converted to matches (60.9%, below the planned 85%). Unique tester count was unverified. |
| At least 3 of 4 understand and follow in-game guidance. | 5/6 external testers said feedback matched their movement and 6/6 understood the rules (ratings ≥4/5). | Survey proxies met the target. Following cues was not directly observed. |
| At least 3 of 4 count both exercises within one rep of their own count. | 4/6 external testers met the criterion for both exercises (6/9 including C1–C3). By exercise: push-ups 4/6, squats 5/6. | Four met the absolute target. The proportion, 67%, fell short of 75%. |

The plan called for four external testers and task sheets. Six external testers returned surveys instead. We retain their actual denominators throughout.

### **2.2 What happened during matchmaking**

The December 11 query paired search starts with outcomes. All 14 searches that remained active until an opponent was assigned succeeded (14/14, 100%). Across all 23 starts, nine users cancelled after 0.7–9.8 s, six of them between 8.2 and 9.8 s. The game offers a skill-matched virtual opponent after 10 s. The maximum successful wait was 10.1 s. Friend invitations matched in 2/2 attempts. No search returned an error. The timing alone does not establish why users cancelled.

### **2.3 Reliability, response time and feature use**

| Measure | Observed result and scope |
| :---- | :---- |
| Android ANR rate (target \<1%) and crash reports |  None of the 14 sessions contained an unfinished tracked workflow, and all 81 tutorial, setup, or matchmaking flows recorded an end event.  |
| API response time (target \<500 ms) | Across 995 nginx requests, median 6 ms, p95 28 ms and p99 125 ms. All were below 500 ms at the server. Handset network time was excluded. |
| HTTP errors | No 5xx responses. There were 24 client-side 4xx responses, including expired logins. |
| Online play and tutorial | 13 online attempts: seven ended by KO, three by exit and three by setup timeout. Of six tutorial opens, two completed and four skipped. |
| Reports and return use | 40/40 stored matches had a form report. Report views totalled 26\. Three of nine accounts returned on at least two days. |
| Exercise-specific measure | The judge excluded 158 of 504 recorded attempts (31.3%) for form. Section 3 compares this with independent labels and tester reports. |

We collected telemetry through December 10 and updated the matchmaking results on December 11\. The short observation window, team accounts and one account responsible for 21/40 matches limit generalization. Features without a separate counter have unknown usage. A consolidated final-day extract was still pending.


## **3\. App-Specific AI Quality Evaluation**

### **3.1 Controlled replay on the beta build**

On December 4, Team 4 replayed the recorded movements on beta build 4d9866b. The same labels produced the same results as the November 28 run. The targets were set before evaluation: count at least 90% of valid reps (M1), exclude at least 90% of invalid reps (M2), and give the correct rejection reason for at least 80% of invalid reps (M3).

**Supplemental recordings (November 18).** We used the fixed push-up targets as a reference for these additional recordings. After seeing the results, we corrected three squat labels and also checked how often the push-up feedback matched when similar rejection reasons were grouped together.

| Exercise | M1 | M2 | M3 |
| :---- | :---- | :---- | :---- |
| Push-up | 90.0% | 70.0% | 66.7% |
| Squat | 100% | 96.8% | 54.8% |

Exact rejection-reason agreement remains the benchmark for the shipped push-up judge. For squats, three clips were relabelled after review, once the verdicts were known. With the original labels reported in the plan, M1 was 55.0% (11 of 20); with the corrected labels, it was 100% (10 of 10). The judge counted valid squats reliably, but some shallow attempts produced no feedback, lowering M3.

**Iteration 3 versus the final build.** Iteration 3 used the fixed recordings. The final row uses the November 18 supplemental recordings. The two samples do not support a direct estimate of improvement.

| Push-up evaluation | M1 | M2 | M3 |
| :---- | :---- | :---- | :---- |
| Iteration 3 | 79.4% | 90.8% | 59.9% |
| Final beta build | 90.0% | 70.0% | 36.7%  |

On the final supplemental set, valid-rep counting met the target; invalid-rep exclusion and rejection-reason agreement fell below target. Head-only movements and belly-supported reps accounted for most missed faults. On the separate held-out web benchmark, valid-rep recognition rose from 28.0% with the calibrated rules to 56.3% with the learned judge. With ideal rep boundaries the same model reached 78.1% balanced accuracy, suggesting that finding each rep is a priority.

### **3.2 Evidence from Beta Use**

**Rep counts.** Six external testers compared the app’s count with their own when clothing and movement did not interfere. The app was within one rep for 5 of 6 testers on squats and 4 of 6 on push-ups. For squats, four reported an exact match, one a one-rep difference and one a two-rep difference. One tester reported a push-up discrepancy of at least five reps. Each exercise has the same six respondents.

**Squat setup and overall feedback.** All five recorded online squat setup attempts succeeded. In the survey, five of six external testers said the app’s form feedback matched their movement.

**Push-up knee detection.** Across 40 matches, the app excluded 158 of 504 attempts (31.3%) for form. Knee contact was the most frequent issue in 12 match reports. Three external testers (E1, E5 and E6) reported a knee-contact warning while their knees were off the floor. They suggested loose clothing or nearby objects as possible causes. The reports do not establish how many warnings were false. A separate controlled replay showed a similar pattern: on two clips labelled as valid push-ups, the app counted nine reps and also issued three knee-contact rejections.

### **3.3 Release assessment**

Squats met both counting targets. Improving feedback for shallow squats remains a usability priority. Push-ups met the valid-rep target on the supplemental set, but false knee warnings can take points away from valid reps, while accepted invalid reps can award points unfairly. Public release remains conditional on reducing false knee warnings on new recordings and raising push-up M2 to at least 90%, as specified in section 5.2.

## **4\. Defects, Regression Evidence and Test Readiness**

### **4.1 Open beta defects**

| ID and severity | Evidence and user impact | Status |
| :---- | :---- | :---- |
| D1 · High | Three testers (E1, E5, E6) reported knee-contact warnings while their knees were off the floor. A false rejection can change the score and the winner. | Open. Public-release blocker. |
| D2 · High | E4, E5 and C1 reported difficult push-up setup. Only 1/4 online attempts passed. Median setup time against a bot was 26.7 s. Missing body parts was the last recorded reason in 24 cases. | Open. Public-release blocker. |
| D4 · Medium | E5 could not tell where to place the phone on the first attempt. Poor framing can prevent setup from completing. | Open. Verify alongside D2. |

### **4.2 Regression evidence**

Automated testing of the beta build passed 6,141 Flutter tests and 430 Django tests. Ten Flutter tests were skipped. Line coverage was 99.6% for models, 98.9% for view models, 97.6% for services, 98.3% for views and 98% for Django. Integration testing covered the core game flow, and a separate replay checked exercise judging.

On December 4, the beta build reproduced the November 28 verdicts on all 48 recordings when scored with the same labels. The later analysis in section 3 re-examined those recordings without changing the app.

The beta tutorial showed players where to find their exercise history. Players opened reports 26 times, although the data do not show how many found them through the tutorial. Virtual opponents also appeared under generated names. The survey did not measure whether testers noticed the names.

## **5\. Final Readiness Assessment and Hypothetical Action Plan**

### **5.1 Remaining risks**

| Area | Assessment |
| :---- | :---- |
| Core play and usability | All 40 stored matches generated reports. Push-up setup remains the main obstacle before play; only two of six tutorial visits reached completion. |
| AI quality and fairness | Squat counting was strong on the corrected recordings. False knee warnings and accepted invalid push-ups can affect a competitive result. These are the highest release risks. |
| Stability and performance | No 5xx responses, native crashes, or ANRs were observed. Both server response times and end-to-end handset response times met their respective targets. |
| Privacy and deployment | Camera video stays on the device and telemetry uses allowlisted fields. Retention enforcement still needs verification. Recovery on a replacement instance took 4 min 27 s; moving the production IP and reconnecting an installed app remain unverified. |

### **5.2 Priorities before a public release**

| Priority and action | How to verify completion |
| :---- | :---- |
| 1 · Show phone placement and name the body part missing from the frame (D2, D4). | At least 3/4 new testers finish first online setup unaided. At least 80% of online push-up setup attempts pass. |
| 2 · Reduce false knee-contact warnings (D1). Recalibrate on examples with loose clothing and background objects. | On new labelled recordings, no more than 5% of valid push-ups trigger a knee warning. Raise push-up M2 from 70.0% to at least 90% on the final supplemental set and verify the improvement on new recordings. |
| 3 · Improve detection of rep starts and ends. A missed rep cannot be classified correctly. | Replay both exercises against the 90%/90%/80% targets. Use the corrected squat labels and report both exact and grouped rejection reasons for push-ups. Report the original fixed-set results separately to track regressions. |
| 4 · Explain the wait before a virtual opponent can join. | Repeat the beta query with cancellations included. Target ≥85% successful searches and a median successful wait ≤15 s. |
| 5 · Rehearse production-IP transfer. | From an installed app, reconnect, finish a match and retrieve its saved result after the transfer. |

Release decision: keep the beta available while priorities 1 and 2 are open. Reassess public release when both pass on new testers and recordings. For the final evidence cutoff, reconcile all three in-class responses with the December 11 telemetry extract.
