# Project: GymMouse — Real-Time 1v1 Exercise Battles

## Table of contents
* [1. Document Revision History](#1-document-revision-history)
* [2. Project Abstract](#2-project-abstract)
* [3. Customer](#3-customer)
* [4. Competitive Landscape](#4-competitive-landscape)
* [5. Functional Requirements](#5-functional-requirements)
* [6. Non-Functional Requirements](#6-non-functional-requirements)
* [7. User Interface Requirements](#7-user-interface-requirements)

## 1. Document Revision History

|Version|Date|Description|
|-------|----|-----------|
|Rev.1.0|2026-09-28|Initial version: skeleton, project abstract, and customer|
|Rev.1.1|2026-10-04|Added competitive landscape, functional requirements (camera setup, push-up rep counting, round result), and non-functional requirements|
|Rev.1.2|2026-10-07|Added user interface requirements (wireframe and screen specification) and updated the round result requirement (5.3) to the battle flow|
|Rev.1.3|2026-10-08|Replaced the wireframe images to match the app's current look and Korean on-screen text|
|Rev.2.0|2026-10-22|Rewrote the page for Iteration 2: abstract limited to implemented features, target customer narrowed to home-workout beginners, seven user stories (account, matching, setup, fair rep counting, live online battle, result and feedback, history), 30-second battles, security and reliability requirements, new wireframe flows and screen table|
|Rev.2.1|2026-11-01|Added 5.8 Squat battle and 5.9 Fever time; the six UAT key stories marked, frozen from 2026-11-06; 5.6 also ends a battle by KO; 5.4 notes the Average points of a nearly deep enough push-up|
|Rev.2.2|2026-11-03|Iteration 3 as merged: push-ups and squats, the battle game and the three bot levels in the abstract; 5.1 rules screen, 5.2 Home cards and sheets, new stories 5.10–5.12; non-functional rows for the pose model, the AI evaluation and safety; section 7 redrawn with the Iteration 3 flows; revision rows in order and iteration wording taken out of the body|
|Rev.2.3|2026-11-04|UAT stories revised after the heuristic evaluation: pose guide (5.3), both-ready and live-opponent game elements without the avatar (5.5), feedback over time (5.6), fever merged into 5.8, tutorial (5.11); every story covers push-ups and squats, the squat story removed. Flow 5 from the demo video; Note paragraphs and file, branch and PR mentions taken out|
|Rev.2.4|2026-11-05|Section 7: the screen table removed; the flow images carry the per-screen functionality and failure handling|
|Rev.2.5|2026-11-09|Project renamed from GymRats to GymMouse|
|Rev.2.6|2026-11-12|UAT story wording (team meeting 11-11, UAT sheet): 5.5 user story focuses on a real-time match with a real person (the health bar stays in 5.8); 5.4 and 5.8 stories reworded; 5.8 criterion 5 (fever starts) names the fever chip beside the timer of the new battle screen. Display wording only; the acceptance criteria are unchanged|
|Rev.2.7|2026-11-14|5.11 criterion 4 names the result report's button "상세 리포트 보기". Display wording only; the acceptance criteria are unchanged|
|Rev.2.8|2026-11-15|5.11 (UAT-6) revised to the tutorial the team built (team decision 2026-11-15): the separate rules screen became a short tutorial on the game rules, opened after sign-up and from "?"; criteria now cover the intro, getting ready, points and rules (incl. combo, fever, KO) and the report. A change after the 11-06 freeze; to be confirmed with the TA|
|Rev.2.9|2026-11-16|Iteration 4 as merged: abstract (game lobby, tutorial, characters, 기록보관소); 5.1 criterion 5 and 5.10 point to the tutorial; 5.2 starts from "게임 시작" and the safety warning is on the VS screen with the 환경설정 switch "매 경기 안전 안내"; 5.6 and 5.7 use the game report and 기록보관소; 5.9 uses the AI setup screen; new 5.12 Choosing a Character and 5.13 Settings and Sound; Privacy, Safety and Accuracy rows; section 7 lists the Iteration 4 screen flow. UAT acceptance criteria unchanged apart from screen and button names|
|Rev.2.10|2026-11-18|As merged on 2026-11-17/18: new 5.3 criterion 5 (short two-line setup cue and status frame, readable from where the user exercises), new 5.4 criterion 4 (person check when someone walks behind, a build option that is off by default), new 5.6 criterion 4 (the character's talk after a battle with two goals or "사양할래", saved per account and exercise); abstract, 5.7 criterion 2, the Accuracy row (re-run on main, same result) and the section 7 flow follow the new report. UAT acceptance criteria (5.3 criteria 1–3, 5.4 criteria 1–3, 5.6 criteria 1–3) unchanged|
|Rev.2.11|2026-11-18|As merged on 2026-11-18: 5.6 criterion 4 says "mission" (the app's word since the UAT feedback) and now covers the mission shown on the game choice, the VS screen and in the battle, its check in the next talk, and a past report showing the character played then; 5.3 criterion 5: the cue board sits above the camera view and the battle camera draws no joint dots or skeleton; abstract and section 7 flow follow; the Accuracy row adds the off-by-default unified knee rule. UAT acceptance criteria (5.3 criteria 1–3, 5.6 criteria 1–3) unchanged|
|Rev.2.12|2026-11-19|7: the five wireframe flows redrawn for Iteration 4 from the demo video of the release build (lobby, characters, tutorial, one-stage battle, game report with the character talk and missions, archive, online squat battle); the Iteration 3 flows kept as links; each flow split into images of at most six screens with larger text, every image linked to its full size; faces in the camera frames pixelated|
|Rev.2.13|2026-11-19|Abstract shortened to one paragraph; 5.10 Learning the Rules merged into 5.11 (its "finding the rules again" criterion is now 5.11 criterion 5, outside UAT-6; its safety criterion was 5.2 criterion 5), and 5.10 kept as a one-line pointer so the story numbers in the UAT sheet stay the same. UAT acceptance criteria (5.11 criteria 1–4) unchanged|
|Rev.2.14|2026-11-24|Iteration 5 report redesign: UAT-4 AC2 no longer requires a tip for each form issue or a per-rep table. Earlier UAT results use the frozen criteria.|
|Rev.2.15|2026-11-27|Iteration 5 P13 updates UAT-4 AC3 and 5.7 AC1 for 운동일지. Earlier UAT results retain the criteria in effect when tested.|
| Rev.3.0 | 2026-12-04 | Update the current release requirements and UI for arcade, friends, rankings, Google sign-in, reports and setup. |
| Rev.3.1 | 2026-12-04 | Align the release criteria with the recorded decisions on grading, matchmaking, the coach, the archive and the tutorial. Update the accuracy evidence and distinguish battle data from study data. |
| Rev.3.2 | 2026-12-04 | The UAT key-story headers (5.4, 5.5, 5.6, 5.8, 5.11) name the criteria that changed after the 11-06 freeze and now describe the Iteration 5 release; the frozen wording used in UAT cycles 1–2 stays in Testing Documentation 6.3. New 5.14 lists each change with its date and wiki commit. 5.2 criterion 4 and the "Setup and safety" row give the setup deadlines as in the server code (60 s ready deadline until both setups open, 30 s per player paused while green, 90 s limit from both setups open). The "Online and friends" row says every main-queue search accepts a simulated opponent after 10 s. |
| Rev.3.3 | 2026-12-04 | Section 7: replace promotional screenshots with a per-screen table of inputs, transitions and failure handling, as the guideline requires. |
| Rev.3.4 | 2026-12-04 | UAT key-story criteria 5.2-1, 5.4-2, 5.5-2, 5.6-2, 5.6-3, 5.8-6 and 5.11-1 restored in section 5 to the frozen wording (text as of wiki `9bf5444`, used in UAT cycles 1–2 and kept in Testing Documentation 6.3); the release wording is only in 5.14 and the section 7 release traceability table, and the story headers point to 5.14. Section 7: plain wording in the per-screen table (no code names, error codes or "DD" abbreviations); Figure 7-1 caption names automatic transitions; "voice-guidance toggle" in the closing paragraph. |
| Rev.3.5 | 2026-12-04 | Section 7 links release-specific behaviour to 5.14 and documents unavailable inputs, cancellation and retry from the release source. |
| Rev.3.6 | 2026-12-04 | Match the screen-flow caption, lead label and fever chip to the app. Mark English UI translations and clarify the scope of #134. |
| Rev.3.7 | 2026-12-04 | Section 7 records the friend-code error messages and the retry or settings action shown when camera permission is denied during a hold stage. |

## 2. Project Abstract

GymMouse is a real-time 1v1 push-up and squat battle game for people who find it hard to keep exercising alone at home. On-device pose estimation (Google ML Kit) and the rep judge score the player’s movement and display form cues. Players can enter main online matchmaking, invite a friend, or progress through the solo arcade. The arcade includes push-ups, squats, high plank, and chair holds. Battles and completed holds provide reports, and the exercise archive shows past activity. Camera frames stay on the phone.

## 3. Customer

**General audience**
* Adults who want to exercise at home with no equipment, but find working out alone boring and hard to keep up.

**Primary target: home-workout beginners**

GymMouse is designed for people who are new to exercise.
Short 30-second battles, a simple rule for what counts as a rep, and plain feedback after each match are all chosen for beginners.
Experienced lifters can play too, but they are not the group we design for.

**Specific customer types**
* **The bored quitter:** Knows push-ups are good for them but stops after a few days of solo workouts. Plays a quick match whenever they have a minute, and the live opponent gives them a reason to come back.
* **The unsure beginner:** Worries about doing push-ups wrong (half reps, knees on the floor) and does not want a gym or a personal trainer. Uses the rep-by-rep judging and the post-match feedback to learn proper form.
* **The not-yet-able:** Cannot do many push-ups yet. Can practise in early arcade stages and see progress through stage stars and past reports.

## 4. Competitive Landscape

We compare GymMouse with **Push Up Arena**, a 1v1 push-up battle app, and **Kemtai**, an AI form-correction fitness app.
Push Up Arena is competitive but only counts reps, while Kemtai coaches form but is a solo workout.
GymMouse is an exergame that combines both: a live 1v1 game with fair, explained rep judging.

| | Push Up Arena | Kemtai | GymMouse |
|---|:---:|:---:|:---:|
| Real-time 1v1 match against another person | O | X | O |
| Live opponent on a shared health bar, reps and grades as they happen | X | X | O |
| Reason shown right away when a rep is not counted | X | O | O |
| Form feedback after the workout | X | O | O |
| Reps graded and scored as a game (combo, fever, KO) | X | X | O |
| A second exercise (squats) judged with its own rules | X | O | O |
| Solo arcade with staged AI and hold exercises | X | X | O |

## 5. Functional Requirements

### 5.1 Creating an Account and Logging In

**User Story:** As a new user, I want to create an account, so that I can retrieve my server-saved battle records when I change phones. Arcade progress, hold records and selected missions are stored locally per account.

**Acceptance Criteria:**

1. **Sign up**
   - Given the sign-up screen is open
   - When I enter a nickname (up to 12 characters), an ID (4–20 lowercase letters, digits, or `_`), and a password (8 or more characters) twice, and tap "Sign up"
   - Then GymMouse creates my account and signs me in. I can enter or skip my body details before the first-run tutorial and Home.

2. **Invalid or taken ID**
   - Given the sign-up screen is open
   - When a field breaks its rule or the ID is already in use
   - Then GymMouse shows the problem under that field (e.g., "This ID is already in use") and does not create the account

3. **Wrong password**
   - Given the log-in screen is open
   - When I enter a wrong ID or password
   - Then GymMouse shows "The ID or password is incorrect" and stays on the log-in screen

4. **Staying logged in**
   - Given I logged in before and did not log out
   - When I open the app again
   - Then GymMouse skips the log-in screen and opens Home

5. **Tutorial after sign-up**
   - Given I have just created my account
   - When the app opens for the first time with it
   - Then GymMouse shows the tutorial of 5.11 once, with "건너뛰기", "이전", "다음" and "완료", and then opens Home; a later log-in with this account on this phone goes straight to Home


6. **Google sign-in and body settings**
   - A returning Google user signs in directly. A new Google user confirms a nickname before account creation. The optional height and weight screen saves values only with consent.

---

### 5.2 Finding an Opponent

*Criterion 1 is part of UAT key story UAT-3 (see 5.5) and is kept as frozen; the Iteration 5 release behaviour of this criterion is in [5.14](#514-changes-to-uat-key-story-criteria-after-the-freeze).*

**User Story:** As a player, I want to start an online duel or invite a friend for my chosen exercise.

**Acceptance Criteria:**

1. **Online match**
   - Given I am on Home
   - When I tap "게임 시작", then the "온라인 1v1" card, and choose push-up or squat on the exercise sheet
   - Then GymMouse opens the online lobby, searches, and pairs me with the player who has been waiting longest **for the same exercise**, then shows both nicknames on the match-found screen
2. **Friend battle.** Open 친구와의 대전, add a friend using their nickname and tag, and invite them for the chosen exercise. The invited player can accept within one minute. Decline, expiry, or sender cancellation ends the invitation.
3. **Cancel search.** The cancel action exits the queue.
4. **Setup timeout and retry.** After the safety reminder closes, the online VS screen counts down 3–2–1 and opens setup automatically. From match-found, a 60-second ready deadline applies until both phones have opened their setup cameras. Once both setups are open, each player has 30 seconds of setup time; it stops while that player's pose is green and runs again when the pose is lost. The server also ends the setup 90 seconds after both setups opened (three setup times) if the match has not started. A timeout cancels the match with no winner and offers another search.
5. **Safety reminder.** “무리는 금물!” opens before setup with “알겠어요”. Online it dismisses after five seconds. Arcade waits for acknowledgement. The setting controls whether it repeats every match.
6. **Weekly rankings.** Open 주간 랭킹 from the online exercise sheet. Results are separated by exercise and can be filtered to friends. The week starts Monday at 00:00 KST. Main online games award 10 for KO wins, 5 for other wins, 3 for draws, 1 for regular losses, and 0 for forfeits or disconnect losses. Only human players receive points in simulated matches. A ranked result opens immediately. Its rank-change display uses a server-confirmed position when available. Friend and arcade results do not show a weekly rank change.
7. **Clothing tip.** On the first tap of 온라인 대결 by an account created on this phone, a clothing tip appears before exercise selection. Acknowledging it opens the exercise sheet. Later taps, ordinary sign-ins, arcade and friend battles skip this tip.

### 5.3 Setting Up the Phone and Pose

*UAT key story — UAT-1, criteria 1–3, for push-ups and squats, frozen from 2026-11-06 ([test plan](Testing-Documentation#6-acceptance-testing))*

**User Story:** As a user exercising at home, I want the app to tell me how to place my phone and myself, so that my reps are counted correctly once the battle starts.

**Acceptance Criteria:**

1. **Phone placement guide**
   - Given the pose setup screen is open
   - When the phone is not standing up enough (under 60° from the floor), is shaking, or the body parts the exercise needs are not all visible (push-up: head, shoulders, elbows and wrists; squat: the whole body, standing 2 to 3 m away)
   - Then GymMouse tells me what to fix (e.g., "Stand the phone up more", "Move back a little", "Left wrist not visible")

2. **Pose guide**
   - Given the phone is placed correctly
   - When the setup screen shows my camera view
   - Then a body silhouette (cut-out guide) for the chosen exercise shows where my body should be (push-up: head, shoulders and hands on the floor; squat: standing, whole body), and the hints tell me how to match it (e.g., "Move back a little", "Face the camera")

3. **Ready and start**
   - Given my phone is placed correctly and I match the pose guide
   - When I hold the start position for about 1.5 seconds (push-up: straight arms; squat: standing still)
   - Then GymMouse marks me ready by itself after a 3-second countdown, and the battle starts 3 seconds after both players are ready

4. **Camera permission denied**
   - Given I have not allowed camera access
   - When the setup screen opens
   - Then GymMouse tells me to allow the camera and offers a button that opens the phone's settings

5. **Readable from where I exercise**
   - Given the pose setup is shown on the battle screen (arcade rep battle or online battle)
   - When I am where the exercise is done (squat: about 2.5 m from the phone; push-up: about 1 m)
   - Then the hint of criteria 1–3 is a short two-line cue in large type with an icon (e.g., "폰을 더 / 세워요", "손이 / 안 보여요", "실루엣에 / 맞춰요", "그대로 / 멈춰요" with a hold bar, "준비 / 완료!") on a board above the camera view, with both players' ready chips ("나 · 세팅 중", "나 · 준비 완료") under it, so the cue covers nothing of my body; the names, clock and scores come back with the countdown. The camera area has a status frame: green when the pose is right, red when something must be fixed; a new cue waits until the one shown has been up for 600 ms, and the full sentence stays as the screen-reader label
   - From the countdown on, the frame is green for a counted rep and amber (Average) or red (no points) while a rep's sign is shown; the reject sign, the lines and the silhouettes are drawn larger and bolder, the camera shows no joint dots or skeleton (in the setup or the battle), and the squat round shows no line of text. How reps are judged does not change

---

### 5.4 Counting Only Fair Reps

*UAT key story — UAT-2, criteria 1–3, for push-ups and squats, frozen from 2026-11-06 ([test plan](Testing-Documentation#6-acceptance-testing)). The criteria below are as frozen (wording used in UAT cycles 1–2, as in [Testing Documentation 6.3](Testing-Documentation#63-stories-acceptance-criteria-and-test-procedures)); for the Iteration 5 release behaviour of criterion 2, see [5.14](#514-changes-to-uat-key-story-criteria-after-the-freeze).*

**User Story:** As a beginner, I want only correct push-ups or squats to count and to be told right away why a rep did not count, so that the score is fair and I can fix my form during the battle.

**Acceptance Criteria:**

1. **Valid rep**
   - Given a battle is running and I am in the start position (push-up: straight arms; squat: standing)
   - When I lower my body far enough and come back up to the start position (push-up: arms straight again; squat: standing again)
   - Then my count goes up by one and a hit sound plays

2. **Rejected rep**
   - Given a battle is running
   - When a rep is too shallow, or for push-ups my arms do not straighten, my shoulders tilt, my knees or belly are on the floor, or my arms never bend, or for squats I do not stand back up
   - Then the rep is not counted and the reason appears at once (e.g., "Go lower", "Knees up", "Sit lower")

3. **Phone moved**
   - Given a battle is running
   - When the phone tilts or shakes
   - Then reps finished during that time are not counted and GymMouse shows "Hold the phone still"

4. **Someone walks behind me (build option, off by default)**
   - Given the app was built with the person check on (build flag `S2_PERSON_GUARD=true`; the normal build leaves it off) and I have finished the pose setup
   - When the tracked pose suddenly jumps to another place, a change of size lasts 200 ms or more (e.g., the pose model switches to a person behind me), the camera stops, or I am lost for more than 750 ms
   - Then the unfinished rep is dropped, scoring pauses while the match clock keeps running, an online battle stops sending my pose, and "사람을 다시 확인해 주세요. 횟수 기록이 일시 중단됐어요." asks me to tap "확인 후 계속"; the reps counted before are kept. The check compares body positions only and does not identify people, so a similar person or a slow change can pass it

---

### 5.5 Battling an Opponent in Real Time

*UAT key story — UAT-3, criteria 1–4 and 5.2 criterion 1, for push-ups and squats, frozen from 2026-11-06 ([test plan](Testing-Documentation#6-acceptance-testing)). The criteria below and 5.2 criterion 1 are as frozen (wording used in UAT cycles 1–2, as in [Testing Documentation 6.3](Testing-Documentation#63-stories-acceptance-criteria-and-test-procedures)); for the Iteration 5 release behaviour of criterion 2 and 5.2 criterion 1, see [5.14](#514-changes-to-uat-key-story-criteria-after-the-freeze).*

**User Story:** As a user, I want to battle a real person online, starting and ending together and seeing each score right away, so that it feels like a real-time match.

**Acceptance Criteria:**

1. **Game elements with a live opponent**
   - Given an online battle is running
   - When either player's rep is counted or rejected
   - Then the shared health bar, the grade labels (Average, Good, Excellent, combo), the fever time and the KO rule of 5.8 apply to both players on both phones within a second, the server keeps one clock and one score, and no camera video is sent

2. **Both set up before the start**
   - Given a match has been found
   - When one of the two players has not finished the pose setup
   - Then the battle does not start and the other player sees "준비 완료" with a waiting note; it starts 3 seconds after both are ready, and a player who is not ready within 60 seconds cancels the match for both

3. **Short network drop**
   - Given an online battle is running
   - When my connection drops
   - Then GymMouse shows "Reconnecting" while the timer keeps running; if I am not back within 10 seconds, I lose by disconnection

4. **Leaving the battle**
   - Given an online battle has started
   - When I press Back and tap "Leave game"
   - Then I forfeit and the match is recorded as my loss

---

### 5.6 Result and Feedback

*UAT key story — UAT-4, criteria 1–3, for push-ups and squats, frozen from 2026-11-06 ([test plan](Testing-Documentation#6-acceptance-testing)). Criteria 1–3 below are as frozen (wording used in UAT cycles 1–2, as in [Testing Documentation 6.3](Testing-Documentation#63-stories-acceptance-criteria-and-test-procedures)); for the Iteration 5 release behaviour of criteria 2 and 3, see [5.14](#514-changes-to-uat-key-story-criteria-after-the-freeze).*

**User Story:** As a beginner, I want to see who won and what to fix in my form after each push-up or squat battle, so that I improve next time instead of only counting reps.

**Acceptance Criteria:**

1. **Round ends**
   - Given a 30-second battle is running
   - When the timer reaches zero, or one player gets 100 game points ahead (KO)
   - Then GymMouse stops counting and shows win, loss, or draw with both final scores

2. **Form feedback**
   - Given the game report is shown
   - When I tap "자세 피드백 전체 보기"
   - Then GymMouse shows my counted and rejected reps, my top form issues (push-up: e.g., losing depth late in the round, left-right imbalance; squat: e.g., not deep enough, knees caving in) each with one tip to fix it, depth and joint-angle charts, reps over time, and a per-rep record

3. **Feedback over time**
   - Given I have played several battles
   - When I open "기간별 통계" in 기록보관소 and choose all records, this month or this week
   - Then GymMouse shows, per exercise, my average counted reps, a date–reps graph and how often each form issue occurred in that period

4. **Talking it over with my character**
   - Given the game report of a battle with a form report is shown (an arcade rep battle, an online battle, or a saved battle reopened from 운동일지)
   - When I tap "이야기 듣기" on the character card under the score row
   - Then my character goes through the battle one line at a time (the character I played in that battle; for a battle saved before this was kept, my current one): my counted reps against my latest 5 earlier battles of the exercise, my pace, the main form issue with its fix, and a praise; the lines are built by fixed rules from the battle's numbers, not by a language model
   - “다음” advances one line. From the second line, “이전” revisits the immediately preceding line. The first line has no earlier line to revisit.
   - The coach offers a record mission, a form mission, or “사양할래”. The selection is saved for this account and exercise on this phone. The next battle can show the chosen mission and its outcome without changing the score.
   - The character ending follows a statement ending in *-다* or an instruction ending in *-라*. Questions keep their ordinary endings. For GYM마우스, the question is “다음 판 미션을 정할 차례다찍! 뭐로 할까?” and the farewell is “오늘 이야기는 여기까지다찍! 자세한 건 상세 리포트에서 볼 수 있어.”
   - At the end, “돌아가기” returns to the result and “상세 리포트로” opens the detailed report. A player can also open “상세 리포트 보기” directly from the game report.

---

### 5.7 Checking My Match History

**User Story:** As a returning user, I want to see my past matches and their feedback, so that I can track my progress.

**Acceptance Criteria:**

1. **Archive**
   - Given I am logged in
   - When I tap "운동일지" on Home and open the "경기" tab
   - Then I see battles and locally saved holds by date, newest first. A battle row identifies the opponent, exercise and outcome. A hold row opens its time, warnings and posture report.

2. **A past battle**
   - Given the 경기 tab of 운동일지 is open
   - When I tap a match
   - Then GymMouse opens that battle's game report, and the “상세 리포트 보기” preview opens the detailed feedback for that match

3. **Saving fails**
   - Given the server cannot be reached when a battle ends
   - When I return to Home
   - Then GymMouse shows "저장하지 못한 경기 N개 · 연결되면 다시 저장해요" and saves them when the connection is back

---

### 5.8 Game Points, the Health Bar and Fever Time

*UAT key story — UAT-5, criteria 2, 4–6, for push-ups and squats, frozen from 2026-11-06 ([test plan](Testing-Documentation#6-acceptance-testing)). The criteria below are as frozen (wording used in UAT cycles 1–2, as in [Testing Documentation 6.3](Testing-Documentation#63-stories-acceptance-criteria-and-test-procedures)); for the Iteration 5 release behaviour of criterion 6, see [5.14](#514-changes-to-uat-key-story-criteria-after-the-freeze).*

**User Story:** As a player, I want every rep to move a shared health bar, a big enough lead to end the battle, and a fever time near the end where my score doubles, so that the battle feels like a game and stays exciting until the last second.

**Acceptance Criteria:**

1. **Health bar**
   - Given a battle is running
   - When either player earns points
   - Then the bar between the two scores starts at 50:50 and moves 0.5 percentage points toward the scorer for every point of difference, with the lead shown as "+15 앞섬", "−60 추격 중" or "동점"

2. **Graded reps and combo**
   - Given a battle is running
   - When I complete a counted rep
   - Then it earns Good 10 points, or Excellent 15 when it went 1.6 times deeper than the pass depth (push-up: head depth; squat: hip depth), plus a combo bonus of 5 when it comes within 1.5 s of my previous counted rep, and the grade and points appear at once. During fever, the separate status chip reads "FEVER ×2"

3. **Danger**
   - Given a battle is running
   - When I fall 60 or more points behind
   - Then the edge of the screen flashes red until I am closer than that

4. **KO**
   - Given a battle is running
   - When one player gets 100 points ahead
   - Then the battle ends at once with "K.O." and the leader wins; otherwise the higher score wins at time-up, then the higher counted reps, else a draw

5. **Fever starts**
   - Given a battle is running
   - When the fever time begins at 20 s of the 30-second round
   - Then the screen clearly shows "FEVER ×2" in the chip beside the timer until the round ends

6. **Double score**
   - Given fever is on
   - When I complete a counted rep
   - Then it earns twice the game points the same rep earns before fever and the health bar moves toward me accordingly; a rejected rep still earns no points, the same as before fever

---

### 5.9 Progressing Through the Arcade

**User Story:** As a solo player, I want short stages with different challenges so that I can practise and advance at my own pace.

**Acceptance Criteria:**

1. Open 아케이드 from 게임 시작. The map presents 24 stages across four floors, including boss encounters. Each stage states its exercise and star objectives. Floor 1 uses the base rules. On floor 2 fever begins at 15 seconds, on floor 3 the combo bonus doubles and on floor 4 Excellent points double.
2. Rep stages use push-ups or squats and a stage-assigned opponent. Hold stages use a high plank or chair pose. A broken hold pauses credited time and warns the player. A second warning ends the hold. The result keeps stars already earned for credited hold time. Finishing with zero stars leaves the stage uncleared.
3. Results show stars and completion feedback. Completed stages and best stars persist locally. Hold results offer a detailed report and appear in the exercise archive.

### 5.10 Learning the Rules

Merged into 5.11: the rules are taught by the tutorial, which also opens again from Home and 환경설정 (5.11 criterion 5); the safety advice is on the VS screen (5.2 criterion 5).


### 5.11 Understanding the Game through the Tutorial

*UAT key story — UAT-6, criteria 1–4, for push-ups and squats, frozen from 2026-11-06 and revised by the team on 2026-11-15 ([test plan](Testing-Documentation#6-acceptance-testing)). Criteria 1–4 below are as frozen with the 2026-11-15 revision (wording used in UAT cycles 1–2, as in [Testing Documentation 6.3](Testing-Documentation#63-stories-acceptance-criteria-and-test-procedures)); for the Iteration 5 release behaviour of criterion 1, see [5.14](#514-changes-to-uat-key-story-criteria-after-the-freeze).*

**User Story:** As a new user, I want a short tutorial that shows how a battle works, from getting ready to the report after it, so that I know what to do before my first battle.

**Acceptance Criteria:**

1. **Opening the tutorial**
   - Given I have just signed up, or I tap "?" on Home
   - When the tutorial opens
   - Then its first page shows that GymMouse is a 1:1 battle with push-ups or squats against a person or a bot, and "완료" on the last page takes me to Home; it replaces the separate rules screen

2. **A battle and getting ready**
   - Given I go on from the first page
   - When I read the push-up pages and then the squat pages
   - Then each exercise starts with a 30-second 1:1 battle and how to get ready (push-up: fit the body inside the green line; squat: stand facing the phone with the whole body visible)

3. **Points and rules**
   - Given I go on to the rules pages of an exercise
   - When I read them
   - Then they explain, with example screens and in battle order, that every rep pushes the health bar, the Excellent / Good / Average (push-ups only) / Fail points, the combo (+5 for a Good or better within 1.5 s), the fever time (the last 10 s, ×2) and the KO at a 100-point lead

4. **After the battle**
   - Given I reach the last page of an exercise
   - When I read it
   - Then it shows that a report comes after the battle and that the form feedback is opened from it; the squat pages follow the push-up pages

5. **Opening the tutorial again** (not part of UAT-6)
   - Given I am on Home or in 환경설정
   - When I tap "?" (게임 규칙) or "게임 규칙 다시 보기"
   - Then the tutorial opens, and "완료" or Back returns to where I was

---

### 5.12 Choosing a Character

**User Story:** As a user who plays often, I want to choose the character that fights for me, so that the battle feels like my own game.

**Acceptance Criteria:**

1. **Choosing**
   - Given I am on Home
   - When I tap "캐릭터", pick one of the five characters on "캐릭터 선택" (RepBot, the sixth, is the bot's) and tap "이 캐릭터로 하기"
   - Then Home shows the chosen character doing its exercise, and the choice is kept for my account

2. **In the battle**
   - Given I have chosen a character
   - When a battle starts (online or in an arcade rep stage)
   - Then my character stands on my side of the battle stage

---

### 5.13 Settings and Sound

**User Story:** As a user, I want to set the sound and the safety reminder and to log out, so that the app fits where and how I play.

**Acceptance Criteria:**

1. **Sound**
   - Given 환경설정 is open
   - When I switch "효과음" off or on
   - Then the music in the lobby and the battle and the hit sound of each counted rep stop or play from then on; music and hit effects share this control. The unused “음성 안내” toggle was removed

2. **Safety reminder**
   - Given 환경설정 is open
   - When I switch "매 경기 안전 안내" off
   - Then the safety reminder of 5.2 criterion 5 is shown only until I have seen it once

3. **Profile and log-out**
   - Given 환경설정 is open
   - When I change my character, or tap "로그아웃" and confirm "로그아웃할까요?"
   - Then the new character is used from then on, or GymMouse logs me out and opens the log-in screen

### 5.14 Changes to UAT key-story criteria after the freeze

The UAT key-story criteria were frozen on 2026-11-06, and UAT cycles 1 (2026-11-16) and 2 (2026-11-23) used the frozen wording kept in [Testing Documentation 6.3](Testing-Documentation#63-stories-acceptance-criteria-and-test-procedures) (UAT-6 with its 2026-11-15 revision). Section 5 keeps the frozen wording of these criteria; the table below records how the Iteration 5 release behaves differently, and the cycle 1–2 results apply to the frozen wording. "Frozen wording" means the wording used in UAT cycles 1–2 and preserved in Testing Documentation 6.3, which is the text of this page as of wiki commit `9bf5444`.

| Story / criterion | Frozen wording (short) | Release wording (short) | Changed (date, wiki commit) |
|---|---|---|---|
| UAT-3 / 5.2-1 | Pairs me with the player waiting longest for the same exercise; both nicknames on the match-found screen | FIFO pairing per exercise; with no live player after 10 s the server assigns a simulated opponent with a generated nickname | 2026-12-04, `b4dd65f`; reworded in `63662a4` |
| UAT-2 / 5.4-2 | Rejected rep not counted, reason at once (e.g., "Go lower", "Knees up", "Sit lower") | Knee reason "무릎을 바닥에서 떼요"; a knee push-up adds zero valid reps and zero points, also in fever, without an Average grade | 2026-12-04, `63662a4` |
| UAT-3 / 5.5-2 | A player not ready within 60 s cancels the match for both | Setup expires according to the server limits in 5.2 criterion 4 | 2026-12-04, `b4dd65f` |
| UAT-4 / 5.6-2 | "자세 피드백 전체 보기"; top form issues each with one tip; per-rep record | No tip per issue and no per-rep record | 2026-11-24, `aab1393` |
| | | Button "상세 리포트 보기" | 2026-12-04, `b4dd65f` |
| UAT-4 / 5.6-3 | "기간별 통계" in 기록보관소; all records, this month or this week; per exercise average counted reps, date–reps graph and form-issue frequency | "운동일지" from Home; period and exercise filter (incl. "버티기") in the "전체" tab; summary for that period and exercise, incl. locally saved holds | 2026-11-27, `5ccb92a`; filter spelling in `63662a4` |
| UAT-5 / 5.8-6 | A rejected rep still earns no points | A shallow push-up with an elbow angle of 120° or less can earn Average (5, 10 in fever) without a valid rep; knee push-ups and other ungraded rejections stay at zero | 2026-12-04, `63662a4` |
| UAT-6 / 5.11-1 | First page: a 1:1 battle with push-ups or squats against a person or a bot; "완료" takes me to Home | 24-page tutorial introducing online battles, weekly rankings and arcade; last page shows 운동일지 and reopening a past report | 2026-12-04, `b4dd65f`; reworded in `63662a4` |

## 6. Non-Functional Requirements

| Category | Requirement |
|---|---|
| Performance | On-device pose estimation (the ML Kit accurate model) must run at 15 FPS or higher during setup and a battle on the Samsung Galaxy S22 and Galaxy S23. Earlier measurements on the 32 push-up recordings ranged from 17–26 FPS (S22, S23 Ultra, S26 FE, S947N). These measurements cover only the listed devices and exercise. |
| Response Latency | The result of my own rep (score increase or rejection reason) must appear on screen within 300 ms after the rep is completed. |
| Opponent Sync | The opponent's score and rep results must update on my screen within 1 second of their rep. |
| Accuracy | On the frozen 32-clip push-up set, the target for counting valid reps (M1) is 90%, for rejecting invalid reps (M2) 90%, and for giving the correct reason (M3) 80%. The November 28 battle judge at `d10d0dc` reached 52/63 (82.5%), 158/207 (76.3%) and 88/207 (42.5%) respectively. All three missed their targets. The battle path enables the MLP and knee evidence. [Evaluation and earlier results](Testing-Documentation#52-results) |
| Privacy | Camera video and images stay on the phone. Online battles relay joint coordinates for live play. A saved form report may include derived measurements and selected normalized stick-figure poses. Height and weight are stored with consent. Recent eligible results inform simulated opponents’ skill estimates. Telemetry events and beta study exports exclude images and joint coordinates. |
| Safety | The VS screen shows “무리는 금물!” with “숨이 차거나 아프면 바로 멈춰요.” before setup. The player can acknowledge it with “알겠어요”. The repeat setting controls future appearances. |
| Security | All app–server traffic uses HTTPS and WSS. Passwords are stored on the server only as bcrypt hashes, and the login token is stored encrypted on the phone. |
| Reliability | An online battle continues through a network drop of up to 10 seconds without losing either player's score. A match that could not be saved waits on the phone and is saved when the connection is back. |

## 7. User Interface Requirements

English UI phrases in this document, including “Hold the phone still” and “Leave game”, translate the Korean interface for the reader. Korean labels and the “FEVER ×2” chip are quoted as displayed.

The Iteration 5 flow starts from 게임 시작. Choose 온라인 대결, 아케이드, or 친구와의 대전. Follow the safety and posture guidance, complete the round or hold, and open the result and detailed report. The exercise archive and character selection remain accessible from the main navigation.

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/screen-flow.png"><img width="1150" alt="Screen flow: Iteration 5 transition wireframe" src="images/class-diagram/screen-flow.png" /></a>
</p>

**Figure 7-1. Screen flow.** This transition wireframe is reproduced from Figure 2 in [Design Documentation](Design-Documentation#221-frontend). The arrows show user inputs and automatic transitions between screens; labels such as "boss R1 won" or "accepted" mark automatic ones. Click the image for the full size. The figure shows the transitions only; the inputs that are allowed or not allowed on each screen and the handling of failures are given in the table below.

### Screens: functionality, inputs and failure handling

Each row cites the requirement it comes from: "5.2-4" is section 5.2, criterion 4; "6 Safety" is a row of section 6; "Design Documentation 2.3.6" is a section of the [Design Documentation](Design-Documentation). The table describes the release; references to 5.14 identify criteria whose classroom UAT wording differed.

| Screen | What the user does (allowed inputs) | What happens | Failure / not-allowed cases |
|---|---|---|---|
| **Login / Sign-up / Google sign-up** | Log in with ID and password. Sign up with a nickname (up to 12 characters), an ID (4–20 lowercase letters, digits or `_`) and a password (8 or more characters) entered twice, then "Sign up". Google sign-in; a new Google user confirms a nickname (5.1-1, 5.1-6). | Sign-up creates the account, signs the user in and opens Body info (5.1-1). A returning Google user is signed in directly (5.1-6). A user who logged in before and did not log out skips this screen and goes to Home (5.1-4). | A field that breaks its rule, or an ID already in use: the problem is shown under that field (e.g., "This ID is already in use") and no account is created (5.1-2). Wrong ID or password: "The ID or password is incorrect", stays on the log-in screen (5.1-3). A new Google account is asked to choose a nickname first (5.1-6, Design Documentation 2.3.9). An expired sign-in returns to the log-in screen (Design Documentation 2.2.1). |
| **Body info** (new account) | Enter height and weight with consent, or skip (5.1-1, 5.1-6). | Values are saved only with consent; then the first-run tutorial opens (5.1-1, Design Documentation 2.2.1). Values can be edited later in 환경설정 (release traceability, Accounts). | If saved values cannot be loaded, "저장된 키·몸무게를 불러오지 못했어요." appears with "다시 시도" (app at `320f578`). |
| **Tutorial** | "건너뛰기", "이전", "다음", "완료"; Back when reopened (5.1-5, 5.11-5). | 24 pages: online battles, weekly rankings, arcade, then push-up and squat pages (getting ready, points, combo, fever, KO, report) and where to find 운동일지 ([5.14 UAT-6](#514-changes-to-uat-key-story-criteria-after-the-freeze), 5.11-2 to 5.11-4). After sign-up it is shown once and "완료" opens Home; reopened from "?" or "게임 규칙 다시 보기", "완료" or Back returns to where the user was (5.1-5, 5.11-5). | The first page has no previous button. On the last page, “완료” finishes the tutorial. [App source](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/help_screen.dart) |
| **Home** | Tap 게임 시작, 운동일지, "?" (게임 규칙), or "캐릭터" → 캐릭터 선택, pick one of five characters and "이 캐릭터로 하기" ([5.14 UAT-3](#514-changes-to-uat-key-story-criteria-after-the-freeze), 5.7-1, 5.11-5, 5.12-1). | Opens the chosen screen. A chosen character is shown on Home doing its exercise and kept for the account (5.12-1). A friend's invite appears as a banner above the page (Design Documentation 2.2.1). | Battles that could not be saved: "저장하지 못한 경기 N개 · 연결되면 다시 저장해요"; they are saved when the connection is back (5.7-3, 6 Reliability). If the profile cannot be loaded, Home shows "정보를 불러오지 못했어요" with "다시 시도" (app at `320f578`). |
| **Play (게임 시작)** | Tap one of three cards: 온라인 대결, 아케이드, 친구와의 대전 ([5.14 UAT-3](#514-changes-to-uat-key-story-criteria-after-the-freeze), 5.2-2, 5.9-1, Design Documentation 2.3.1). | 온라인 대결 opens the exercise sheet, 아케이드 the arcade map, 친구와의 대전 the friends page. On the first tap of 온라인 대결 by an account created on this phone, a clothing tip appears first; acknowledging it opens the exercise sheet (5.2-7). | Dismissing the exercise sheet returns to 게임 시작 without joining a match. [App source](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/play_screen.dart) |
| **Exercise sheet + Weekly rankings** | Choose push-ups or squats; open 주간 랭킹 and switch exercise and global / friends ([5.14 UAT-3](#514-changes-to-uat-key-story-criteria-after-the-freeze), 5.2-6). | Choosing an exercise joins the main queue for it ([5.14 UAT-3](#514-changes-to-uat-key-story-criteria-after-the-freeze)). Rankings show this week's points (week starts Monday 00:00 KST) per exercise; global shows the top 50 plus the user's own row (5.2-6, Design Documentation 2.3.8). | If the ranking cannot load, the list area shows an error and “다시 시도”. Tapping it reloads the currently selected exercise and ranking tab. [App source](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/weekly_rankings_screen.dart) |
| **Online lobby (matching)** | Wait, or cancel (5.2-3). | Live players of the same exercise are paired FIFO. With no live player after 10 s, a simulated opponent of the nearest skill is assigned with a generated nickname, shown without an AI badge ([5.14 UAT-3](#514-changes-to-uat-key-story-criteria-after-the-freeze)). | Cancel exits the queue (5.2-3). A second connection with the same account closes the first (Design Documentation 2.3.5). |
| **Friends + waiting room** | Add a friend by nickname and tag (e.g. `nickname#0042`); invite the friend for an exercise; the invited player accepts or declines (5.2-2, Design Documentation 2.3.9). | An accepted invite pairs only these two players; a friend battle never gets a simulated opponent and never counts for the ranking (5.2-2, Design Documentation 2.3.5). | The invitation ends on decline, on expiry after one minute, or when the sender cancels (5.2-2). One pending invite per inviter (Design Documentation 2.3.9). The invite banner waits while a battle, its setup, an arcade stage or the friends page is open (Design Documentation 2.2.1). If the friend list cannot be loaded, the page offers "다시 시도" (app at `320f578`). A malformed friend code shows “친구 코드는 닉네임#0000 모양이에요.” An unknown code shows “그런 친구 코드가 없어요. 닉네임과 번호를 확인해 주세요.” [App messages](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/viewmodels/friends_viewmodel.dart#L16-L17) |
| **Versus + safety notice** | "알겠어요" on "무리는 금물!" (5.2-5). | The notice shows "숨이 차거나 아프면 바로 멈춰요." before setup (6 Safety). Online it closes after five seconds; arcade waits for "알겠어요". Online, the VS screen then counts 3–2–1 and opens setup automatically (5.2-4, 5.2-5). The chosen mission is shown (5.6-4). With "매 경기 안전 안내" off, the notice is shown only until seen once (5.13-2). | Online: if both setup cameras are not open within 60 s of match-found, the match is cancelled with no winner and another search is offered (5.2-4). |
| **Pose setup (online / arcade)** | Prop the phone up, step into the silhouette, hold the start position about 1.5 s (push-up: straight arms; squat: standing still). There is no start button (5.3-1 to 5.3-3, Design Documentation 2.3.3). | A two-line cue on a board above the camera, a status frame (green right, red to fix) and ready chips ("나 · 세팅 중", "나 · 준비 완료") (5.3-5). Ready after a 3-s countdown; the battle starts 3 s after both players are ready; the other player sees "준비 완료" with a waiting note (5.3-3, [5.14 UAT-3](#514-changes-to-uat-key-story-criteria-after-the-freeze)). | Phone under 60°, shaking, or body parts not visible: a cue tells what to fix (e.g., "폰을 더 / 세워요", "손이 / 안 보여요") (5.3-1, 5.3-5). Camera not allowed: a message and a button that opens the phone's settings (5.3-4). Online: 30 s of setup time per player, paused while green, and a 90-s limit from both setups open; a timeout cancels the match with no winner, explains who was unready and offers retry (5.2-4, [5.14 UAT-3](#514-changes-to-uat-key-story-criteria-after-the-freeze), release traceability). |
| **Online battle** | Do push-ups or squats for 30 s; Back then "Leave game" (5.5-4, 5.6-1). | Each counted rep plays a hit sound and earns Good 10 / Excellent 15 plus combo +5; the health bar, grade labels and "FEVER ×2" chip (from 20 s) update on both phones within a second; red screen edge when 60+ points behind; a 100-point lead ends by "K.O." (5.4-1, 5.5-1, 5.8-1 to 5.8-5). | Rejected rep: not counted, reason shown at once (e.g., "무릎을 바닥에서 떼요"); a knee push-up earns zero ([5.14 UAT-2](#514-changes-to-uat-key-story-criteria-after-the-freeze), [5.14 UAT-5](#514-changes-to-uat-key-story-criteria-after-the-freeze)). Phone moved: reps not counted, "Hold the phone still" (5.4-3). Connection drop: "Reconnecting", timer keeps running; not back in 10 s = loss by disconnection (5.5-3). "Leave game" = forfeit loss (5.5-4). Both players gone or a server restart: the battle is void (Design Documentation 2.3.5). Person check (build option, off by default): scoring pauses and "확인 후 계속" is asked (5.4-4). |
| **Arcade map + stage sheet** | Choose an open stage; its sheet states the exercise and the star objectives (5.9-1). | 24 stages on four floors with floor rules (fever from 15 s, combo ×2, Excellent ×2); fight stages are rep battles against a stage-assigned opponent with the rules and failure cases of the online battle row, minus the network cases (5.9-1, 5.9-2, Design Documentation 2.3.4). Every exit returns to the map (Design Documentation 2.2.1). | A stage opens only when the one before has a star (Design Documentation 2.3.6); tapping a locked stage leaves the map open without opening its stage sheet. [Map test](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/test/widgets/arcade_map_test.dart#L183). Boss: losing R1 ends the match (Design Documentation 2.3.6). Finishing with zero stars leaves the stage uncleared (5.9-2). |
| **Hold stage** | Set up, then hold a high plank or chair pose (5.9-2, Design Documentation 2.3.6). | Time is credited only while the pose is held; stars at the stage's three times (5.9-2, Design Documentation 2.3.6). | A pose broken for 0.5 s gives a warning and pauses the time; held again for 0.6 s the time runs again; the second warning ends the hold, keeping the stars already earned (5.9-2, Design Documentation 2.3.6). Faults: plank — bent arms, knees down, head down; chair — hips too high, knees coming in (Design Documentation 2.3.2). When camera permission is denied, the app shows “카메라 권한이 필요해요” with “다시 시도”. If the phone blocks further permission requests, it shows “카메라 권한이 꺼져 있어요” with “설정 열기”, which opens the app settings. [Camera guidance](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/hold_stage_play.dart#L1298-L1307) |
| **Result + Coach + Detailed report** | On the result: "이야기 듣기", "상세 리포트 보기". In the coach: "다음", "이전", a record or form mission or "사양할래", then "돌아가기" or "상세 리포트로" ([5.14 UAT-4](#514-changes-to-uat-key-story-criteria-after-the-freeze), 5.6-4). | The result shows a victory, defeat or draw scene and both scores; after a ranked online battle the rank ladder shows the weekly rank change (5.6-1, 5.2-6, Design Documentation 2.3.7). The coach speaks one line at a time and saves the chosen mission per account and exercise (5.6-4). The detailed report shows counted and rejected reps, top form issues, depth and joint-angle charts and reps over time ([5.14 UAT-4](#514-changes-to-uat-key-story-criteria-after-the-freeze)). Hold results also offer a detailed report (5.9-3). | "이전" is not offered on the first line (5.6-4). Friend and arcade results show no weekly rank change (5.2-6). A result that could not be saved waits on the phone (5.7-3, 6 Reliability). |
| **운동일지 (History)** | "전체" tab: choose a period (this week, month, all) and "전체", "푸시업", "스쿼트" or "버티기". "경기" tab: tap a row ([5.14 UAT-4](#514-changes-to-uat-key-story-criteria-after-the-freeze), 5.7-1, 5.7-2, Design Documentation 2.3.7). | 전체 shows the summary for that period and exercise, incl. locally saved holds ([5.14 UAT-4](#514-changes-to-uat-key-story-criteria-after-the-freeze)). 경기 lists battles and holds by date, newest first; a battle row opens its game report and "상세 리포트 보기", a hold row its time, warnings and posture report (5.7-1, 5.7-2). | If records cannot be loaded, "기록을 불러오지 못했어요" appears; a failed next page shows "더 불러오지 못했어요" (app at `320f578`). |
| **Settings (환경설정)** | "효과음" on/off, "매 경기 안전 안내" on/off, change character, edit height and weight, "게임 규칙 다시 보기", "로그아웃" and confirm "로그아웃할까요?" (5.11-5, 5.13-1 to 5.13-3, release traceability). | Sound off stops the lobby and battle music and the hit sound; the safety switch controls the VS notice; log-out opens the log-in screen (5.13-1 to 5.13-3). | Cancelling the logout confirmation keeps the player signed in and on the settings screen. [App source](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/settings_screen.dart) |

## Iteration 5 release traceability

The December 3 One Store beta used `4d9866b`. The December 4 documentation snapshot at `320f578` has the same app and server source. Cycle 2 was run on November 23 (`ad8a6f7`) using the criteria and screens in effect then. [Release comparison](https://github.com/snuhcs-course/swpp-2026-project-team-04/compare/4d9866b...320f578)

| Feature | Release behaviour |
| --- | --- |
| Accounts | Google login supports new and returning users. New Google users select a nickname before signup. Height and weight are optional and editable in settings. |
| Online and friends | Main-queue live players match FIFO within each exercise. Every main-queue search (not friend battles) agrees to a simulated opponent, so a main-queue search that finds no live player within 10 seconds receives a simulated opponent of comparable skill with a generated nickname. Friend battles use a friend invitation and separate entry. |
| Ranking | Weekly global and friend rankings are split by exercise. Weeks begin Monday at 00:00 KST. Eligible main-queue games award 10 for KO win, 5 for win, 3 for draw, 1 for ordinary loss, and 0 for a player forfeiting or disconnecting. Simulated players do not earn points. |
| Setup and safety | Online play enters setup after the VS countdown and safety notice. From match-found, a 60-second ready deadline applies until both setup cameras open. After that each player has 30 seconds of setup time that pauses while that player's pose is green, and the server ends the setup 90 seconds after both setups opened if the match has not started. A timeout cancels the match with no winner, explains who was unready and offers retry. |
| Arcade | Rep-based battles and high-plank and chair-hold stages award stars and unlock later stages. Arcade does not contribute to online rank. |
| Results and reports | Win, defeat and draw are visually distinct. The result card and exercise archive open the detailed report. Reports compare the current account's sessions. Coach dialogue supports replay of the previous line. |
| Tutorial and privacy | The tutorial introduces online play, weekly ranking, arcade and the exercise archive. Video stays on device. Live online pose relay and saved form reports use numeric pose data as described in section 6. Beta study records exclude joint coordinates. |

The October 21 TA meeting proposed matching from exercise statistics. On November 21 the team chose to try a real opponent first. The shipped main queue uses FIFO for live players and recent rep history for its fallback. The initial AI character-selection plan became the 24-stage arcade by November 25. The November 28 playtest informed the per-player setup clocks and knee correction. The December 2 review added the fallback nickname, removed voice guidance (the toggle, spoken cues and text-to-speech code) and improved coach and archive navigation. The sound-effects setting and battle audio remain available. [Voice-guidance change #134](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/134). [Team meeting decisions](Meeting-Logs) · [Merge artifact](https://claude.ai/artifact/Pe5GgEvrv9brdQ1M5LRF6U) · [Release traceability](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/iteration-5/iteration-report.md)
