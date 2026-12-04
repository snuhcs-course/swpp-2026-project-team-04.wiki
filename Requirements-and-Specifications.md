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
|Rev.2.7|2026-11-14|5.11 criterion 4 names the result report's button "자세 피드백 전체 보기". Display wording only; the acceptance criteria are unchanged|
|Rev.2.8|2026-11-15|5.11 (UAT-6) revised to the tutorial the team built (team decision 2026-11-15): the separate rules screen became a short tutorial on the game rules, opened after sign-up and from "?"; criteria now cover the intro, getting ready, points and rules (incl. combo, fever, KO) and the report. A change after the 11-06 freeze; to be confirmed with the TA|
|Rev.2.9|2026-11-16|Iteration 4 as merged: abstract (game lobby, tutorial, characters, 기록보관소); 5.1 criterion 5 and 5.10 point to the tutorial; 5.2 starts from "게임 시작" and the safety warning is on the VS screen with the 환경설정 switch "매 경기 안전 안내"; 5.6 and 5.7 use the game report and 기록보관소; 5.9 uses the AI setup screen; new 5.12 Choosing a Character and 5.13 Settings and Sound; Privacy, Safety and Accuracy rows; section 7 lists the Iteration 4 screen flow. UAT acceptance criteria unchanged apart from screen and button names|
|Rev.2.10|2026-11-18|As merged on 2026-11-17/18: new 5.3 criterion 5 (short two-line setup cue and status frame, readable from where the user exercises), new 5.4 criterion 4 (person check when someone walks behind, a build option that is off by default), new 5.6 criterion 4 (the character's talk after a battle with two goals or "사양할래", saved per account and exercise); abstract, 5.7 criterion 2, the Accuracy row (re-run on main, same result) and the section 7 flow follow the new report. UAT acceptance criteria (5.3 criteria 1–3, 5.4 criteria 1–3, 5.6 criteria 1–3) unchanged|
|Rev.2.11|2026-11-18|As merged on 2026-11-18: 5.6 criterion 4 says "mission" (the app's word since the UAT feedback) and now covers the mission shown on the game choice, the VS screen and in the battle, its check in the next talk, and a past report showing the character played then; 5.3 criterion 5: the cue board sits above the camera view and the battle camera draws no joint dots or skeleton; abstract and section 7 flow follow; the Accuracy row adds the off-by-default unified knee rule. UAT acceptance criteria (5.3 criteria 1–3, 5.6 criteria 1–3) unchanged|
|Rev.2.12|2026-11-19|7: the five wireframe flows redrawn for Iteration 4 from the demo video of the release build (lobby, characters, tutorial, one-stage battle, game report with the character talk and missions, archive, online squat battle); the Iteration 3 flows kept as links; each flow split into images of at most six screens with larger text, every image linked to its full size; faces in the camera frames pixelated|
|Rev.2.13|2026-11-19|Abstract shortened to one paragraph; 5.10 Learning the Rules merged into 5.11 (its "finding the rules again" criterion is now 5.11 criterion 5, outside UAT-6; its safety criterion was 5.2 criterion 5), and 5.10 kept as a one-line pointer so the story numbers in the UAT sheet stay the same. UAT acceptance criteria (5.11 criteria 1–4) unchanged|
|Rev.2.14|2026-11-24|Iteration 5 report redesign: UAT-4 AC2 no longer requires a tip for each form issue or a per-rep table. Earlier UAT results use the frozen criteria.|
|Rev.2.15|2026-11-27|Iteration 5 P13 updates UAT-4 AC3 and 5.7 AC1 for 운동일지. Earlier UAT results retain the criteria in effect when tested.|

## 2. Project Abstract

GymMouse is a real-time 1v1 push-up and squat battle game for people who find it hard to keep exercising alone at home. Each phone counts only correct reps with on-device pose estimation (Google ML Kit) and our rep judge, and tells you right away why a rep did not count. After the 30-second battle a game report shows the result and your form, and your character talks you through the battle and offers a mission for the next one. You can battle an AI bot at three levels or a real opponent online; camera video never leaves your phone.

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
* **The not-yet-able:** Cannot do many push-ups yet. Starts with squat battles and the beginner-level AI rival, and moves up as the bar and the points show progress.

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
| AI rival with selectable levels for solo practice | X | X | O |

## 5. Functional Requirements

### 5.1 Creating an Account and Logging In

**User Story:** As a new user, I want to create an account, so that my match records stay with me even if I change phones.

**Acceptance Criteria:**

1. **Sign up**
   - Given the sign-up screen is open
   - When I enter a nickname (up to 12 characters), an ID (4–20 lowercase letters, digits, or `_`), and a password (8 or more characters) twice, and tap "Sign up"
   - Then GymMouse creates my account, logs me in, and opens Home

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

---

### 5.2 Finding an Opponent

**User Story:** As a beginner who wants a quick workout, I want the app to find me an opponent for the exercise I choose, so that I can start a match without arranging one.

**Acceptance Criteria:**

1. **Online match**
   - Given I am on Home
   - When I tap "게임 시작", then the "온라인 1v1" card, and choose push-up or squat on the exercise sheet
   - Then GymMouse opens the online lobby, searches, and pairs me with the player who has been waiting longest **for the same exercise**, then shows both nicknames on the match-found screen

2. **Practice against AI**
   - Given I am on Home
   - When I tap "게임 시작", then the "AI 1v1" card, choose the exercise and a level (초보, 중수, 고수) on the AI setup screen and tap "대결 시작"
   - Then GymMouse starts a match against the AI rival at that level, shown as "AI 봇 · 초보" (or 중수 / 고수) on the match-found, battle and result screens

3. **Cancel search**
   - Given GymMouse is searching for an opponent
   - When I tap "매칭 취소", or press Back and confirm
   - Then GymMouse takes me out of the queue and returns to Home

4. **Match cancelled before start**
   - Given an online match has been found
   - When either player leaves, or a player is not ready within 60 seconds
   - Then GymMouse cancels the match for both players and shows "Match cancelled"

5. **Safety reminder**
   - Given a match has been found, online or against the AI
   - When the VS screen opens before the pose setup
   - Then GymMouse shows the reminder "무리하지 마세요" with "확인" before the pose setup can start; online it closes by itself after 5 seconds so the 60-second ready deadline is not used up; with "매 경기 안전 안내" off in 환경설정 it is shown only until I have seen it once

6. **Closing a sheet**
   - Given the exercise sheet or the AI setup screen is open
   - When I close it without choosing
   - Then GymMouse goes back to "게임 시작"

7. **Playing again with the last setup**
   - Given I have played before
   - When I tap "최근 설정으로 다시 하기" in "게임 시작"
   - Then GymMouse starts a search with the same mode, exercise and level as my last match

---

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
   - Given the pose setup is shown on the battle screen (AI or online battle)
   - When I am where the exercise is done (squat: about 2.5 m from the phone; push-up: about 1 m)
   - Then the hint of criteria 1–3 is a short two-line cue in large type with an icon (e.g., "폰을 더 / 세워요", "손이 / 안 보여요", "실루엣에 / 맞춰요", "그대로 / 멈춰요" with a hold bar, "준비 / 완료!") on a board above the camera view, with both players' ready chips ("나 · 세팅 중", "나 · 준비 완료") under it, so the cue covers nothing of my body; the names, clock and scores come back with the countdown. The camera area has a status frame: green when the pose is right, red when something must be fixed; a new cue waits until the one shown has been up for 600 ms, and the full sentence stays as the screen-reader label
   - From the countdown on, the frame is green for a counted rep and amber (Average) or red (no points) while a rep's sign is shown; the reject sign, the lines and the silhouettes are drawn larger and bolder, the camera shows no joint dots or skeleton (in the setup or the battle), and the squat round shows no line of text. How reps are judged does not change

---

### 5.4 Counting Only Fair Reps

*UAT key story — UAT-2, criteria 1–3, for push-ups and squats, frozen from 2026-11-06 ([test plan](Testing-Documentation#6-acceptance-testing))*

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

*UAT key story — UAT-3, criteria 1–4 and 5.2 criterion 1, for push-ups and squats, frozen from 2026-11-06 ([test plan](Testing-Documentation#6-acceptance-testing))*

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

*UAT key story — UAT-4, criteria 1–3, for push-ups and squats, frozen from 2026-11-06; criterion 2 revised for Iteration 5 on 2026-11-24 and criterion 3 on 2026-11-27 ([test plan](Testing-Documentation#6-acceptance-testing))*

**User Story:** As a beginner, I want to see who won and what to fix in my form after each push-up or squat battle, so that I improve next time instead of only counting reps.

**Acceptance Criteria:**

1. **Round ends**
   - Given a 30-second battle is running
   - When the timer reaches zero, or one player gets 100 game points ahead (KO)
   - Then GymMouse stops counting and shows win, loss, or draw with both final scores

2. **Form feedback**
   - Given the game report is shown
   - When I tap "자세 피드백 전체 보기"
   - Then GymMouse shows my counted and rejected reps, my top form issues (push-up: e.g., losing depth late in the round, left-right imbalance; squat: e.g., not deep enough, knees caving in), depth and joint-angle charts, and reps over time

3. **Feedback over time**
   - Given I have played several battles
   - When I open "운동일지" from Home and choose a period and an exercise filter in the "전체" tab ("전체", "푸쉬업", "스쿼트" or "버티기")
   - Then I see the summary for the selected period and exercise in that tab, including locally saved holds when the hold filter is selected

4. **Talking it over with my character**
   - Given the game report of a battle with a form report is shown (AI or online battle, or a past battle opened from 기록보관소)
   - When I tap "이야기 듣기" on the character card under the score row
   - Then my character goes through the battle one line at a time (the character I played in that battle; for a battle saved before this was kept, my current one): my counted reps against my latest 5 earlier battles of the exercise, my pace, the main form issue with its fix, and a praise; the lines are built by fixed rules from the battle's numbers, not by a language model
   - At the end it asks for the next mission ("다음 판 미션, 뭐로 할까…?", in the character's own line ending) and offers two missions for my next battle of this exercise (one record mission, one weak-point mission) and "사양할래"; a picked mission is saved for my account and this exercise on this phone, "사양할래" removes it, and Back saves nothing. "건너뛰기" on the card goes straight to the mission question, and "자세 기록 표로 보기 ›" under the card opens the form feedback of criterion 2
   - When I next choose this exercise, the mission is shown before and during the battle: a "미션!" sticker on the exercise's card (AI setup screen and online exercise sheet) and, on the AI setup screen, the mission row; "이번 판 미션!" with the mission on the VS screen; and in the battle a mission chip under the valid counts (e.g., "미션 12/20") and "미션 성공!" once when it is reached. The mission does not change the game's points
   - In the next talk about this exercise, my character first recalls the mission set before that battle ("지난번 미션 기억나…?"), shows a result card with the mission's number beside this battle's ("성공!" or how many were missing), and then offers the next mission (the same again, a step up or an easier one, and "사양할래")

---

### 5.7 Checking My Match History

**User Story:** As a returning user, I want to see my past matches and their feedback, so that I can track my progress.

**Acceptance Criteria:**

1. **Archive**
   - Given I am logged in
   - When I tap "운동일지" on Home and open the "경기" tab
   - Then I see my matches from newest to oldest, each with the opponent, exercise, date, my score and result ("승", "패", "KO승" or "무"); my personal best per exercise ("최고 220점", or "최고 32회" for a best without points) is on the exercise sheet and the AI setup screen

2. **A past battle**
   - Given the 경기 tab of 운동일지 is open
   - When I tap a match
   - Then GymMouse opens that battle's game report, and "자세 기록 표로 보기" opens its saved form feedback

3. **Saving fails**
   - Given the server cannot be reached when a battle ends
   - When I return to Home
   - Then GymMouse shows "저장하지 못한 경기 N개 · 연결되면 다시 저장해요" and saves them when the connection is back

---

### 5.8 Game Points, the Health Bar and Fever Time

*UAT key story — UAT-5, criteria 2, 4–6, for push-ups and squats, frozen from 2026-11-06 ([test plan](Testing-Documentation#6-acceptance-testing))*

**User Story:** As a player, I want every rep to move a shared health bar, a big enough lead to end the battle, and a fever time near the end where my score doubles, so that the battle feels like a game and stays exciting until the last second.

**Acceptance Criteria:**

1. **Health bar**
   - Given a battle is running
   - When either player earns points
   - Then the bar between the two scores starts at 50:50 and moves 0.5 percentage points toward the scorer for every point of difference, with the lead shown as "+15 리드", "−60 추격 중" or "동점"

2. **Graded reps and combo**
   - Given a battle is running
   - When I complete a counted rep
   - Then it earns Good 10 points, or Excellent 15 when it went 1.6 times deeper than the pass depth (push-up: head depth; squat: hip depth), plus a combo bonus of 5 when it comes within 1.5 s of my previous counted rep, and the label ("+15 GOOD · 콤보 6", "+30 GOOD · 콤보 6 · 점수 2배") appears at once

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

### 5.9 Choosing the Bot's Level

**User Story:** As a beginner, I want to pick how strong the AI rival is, so that I can win sometimes and still be challenged later.

**Acceptance Criteria:**

1. **Three levels**
   - Given I chose the exercise for an AI battle
   - When the AI setup screen ("RepBot과 겨룰 종목과 난이도를 골라요") opens
   - Then I can pick 초보 (5–7 reps, 실수가 잦아요), 중수 (8–10, 가끔 콤보) or 고수 (10–14, 콤보가 많아요)

2. **Level kept**
   - Given I finished an AI battle
   - When I tap "다시 대결" on the game report, or "최근 설정으로 다시 하기" in "게임 시작"
   - Then the next battle uses the same exercise and level

---

### 5.10 Learning the Rules

Merged into 5.11: the rules are taught by the tutorial, which also opens again from Home, "게임 시작" and 환경설정 (5.11 criterion 5); the safety advice is on the VS screen (5.2 criterion 5).


### 5.11 Understanding the Game through the Tutorial

*UAT key story — UAT-6, criteria 1–4, for push-ups and squats, frozen from 2026-11-06 and revised by the team on 2026-11-15 ([test plan](Testing-Documentation#6-acceptance-testing))*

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
   - Given I am on Home, in "게임 시작" or in 환경설정
   - When I tap "?" (게임 규칙), "규칙 보기" or "게임 규칙 다시 보기"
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
   - When a battle starts (online or against RepBot)
   - Then my character stands on my side of the battle stage

---

### 5.13 Settings and Sound

**User Story:** As a user, I want to set the sound and the safety reminder and to log out, so that the app fits where and how I play.

**Acceptance Criteria:**

1. **Sound**
   - Given 환경설정 is open
   - When I switch "효과음" off or on
   - Then the music in the lobby and the battle and the hit sound of each counted rep stop or play from then on; the "음성 안내" switch is also there, but no screen speaks yet (the spoken setup hints were dropped after testing on the phones)

2. **Safety reminder**
   - Given 환경설정 is open
   - When I switch "매 경기 안전 안내" off
   - Then the safety reminder of 5.2 criterion 5 is shown only until I have seen it once

3. **Profile and log-out**
   - Given 환경설정 is open
   - When I change my character, or tap "로그아웃" and confirm "로그아웃할까요?"
   - Then the new character is used from then on, or GymMouse logs me out and opens the log-in screen

## 6. Non-Functional Requirements

| Category | Requirement |
|---|---|
| Performance | On-device pose estimation (the ML Kit accurate model) must run at 15 FPS or higher during setup and a battle on the Samsung Galaxy S22 and Galaxy S23. Measured 17–26 FPS on the 32 recordings of the AI evaluation set (S22, S23 Ultra, S26 FE, S947N). |
| Response Latency | The result of my own rep (score increase or rejection reason) must appear on screen within 300 ms after the rep is completed. |
| Opponent Sync | The opponent's score and rep results must update on my screen within 1 second of their rep. |
| Accuracy | For correct push-ups, the valid rep count must match a manual count with at least 90% accuracy, and at least 90% of intentionally incorrect reps must be rejected. Measured on the frozen 32-case set as M1 count accuracy ≥ 90%, M2 rejection rate ≥ 90%, M3 right reason ≥ 80% ([Testing Documentation 5](Testing-Documentation#5-ai-module-testing)); first run 2026-11-03: M1 46.0%, M2 91.3%, M3 57.0%; after the 2026-11-03 tuning and with the Iteration 4 judge (2026-11-16, and re-run unchanged on 2026-11-18): M1 79.4%, M2 90.8%, M3 59.9%, so M1 and M3 are not met yet. A unified knee rule, a build option that is off by default, gave M1 81.0%, M2 87.4%, M3 63.3% on the same set (2026-11-18), so the normal build keeps the rule above. |
| Privacy | Camera video and images never leave the device. Only joint coordinates, the chosen character, rep results with their grade and game points, and the form report (measurements and a few normalized poses) are sent to the server. |
| Safety | The VS screen shows the reminder "무리하지 마세요" before the setup of every match (or only until it was seen once, if "매 경기 안전 안내" is off in 환경설정). A rep done with the form broken is never counted, and there is no reward for speed beyond the 1.5 s combo window. |
| Security | All app–server traffic uses HTTPS and WSS. Passwords are stored on the server only as bcrypt hashes, and the login token is stored encrypted on the phone. |
| Reliability | An online battle continues through a network drop of up to 10 seconds without losing either player's score. A match that could not be saved waits on the phone and is saved when the connection is back. |

## 7. User Interface Requirements

The wireframe follows the screens of the Iteration 4 release build (`main` 7680df6, 2026-11-18) and shows the app's Korean on-screen text as it appears in the app.
The screens are frames of the team's Iteration 4 demo video (2026-11-18, recorded on a Galaxy phone; faces pixelated): sign-up and the tutorial, the lobby and character select, a push-up battle against the AI bot (중수), the game report with the character's talk and a mission, and an online squat battle that ends in a K.O.
Each flow is split into images of at most six screens so that the text stays readable; click an image to open it at full size. Each screen has an ID (e.g., **4-2**) shown above its image in the flows; the captions and the arrows give what the user can do on each screen and what happens on failure.

* **Blue arrow:** user input (tap or Back)
* **Gray dashed arrow:** automatic transition
* **Red dashed arrow:** failure case
* **Blue tag:** a screen shown in another flow image

#### Flow 1. Sign up and tutorial
Log in, or sign up → the game tutorial (intro, then push-up and squat: setup, grades, combo, fever, K.O.; once after sign-up) → lobby; "?", "규칙 보기" and "게임 규칙 다시 보기" open the tutorial again.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-1-sign-up-tutorial-1.png"><img width="1000" alt="Flow 1: Sign up and tutorial (1/2)" src="images/wireframe/iter4/flow-1-sign-up-tutorial-1.png" /></a>

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-1-sign-up-tutorial-2.png"><img width="1000" alt="Flow 1: Sign up and tutorial (2/2)" src="images/wireframe/iter4/flow-1-sign-up-tutorial-2.png" /></a>

#### Flow 2. Lobby, character and starting a match
Lobby → character select; lobby → 게임 시작 → AI 1v1 (exercise and bot level) or online 1v1 (exercise sheet with the "미션!" sticker) → matching → safety reminder → versus → pose setup.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-2-lobby-start-match-1.png"><img width="1000" alt="Flow 2: Lobby, character and starting a match (1/3)" src="images/wireframe/iter4/flow-2-lobby-start-match-1.png" /></a>

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-2-lobby-start-match-2.png"><img width="1000" alt="Flow 2: Lobby, character and starting a match (2/3)" src="images/wireframe/iter4/flow-2-lobby-start-match-2.png" /></a>

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-2-lobby-start-match-3.png"><img width="1000" alt="Flow 2: Lobby, character and starting a match (3/3)" src="images/wireframe/iter4/flow-2-lobby-start-match-3.png" /></a>

#### Flow 3. Pose setup and battle
Silhouette and two-line cue until the pose fits and the phone stands still → countdown → one battle stage with both characters, grades, misses with their reason, fever → time up → result banner.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-3-setup-battle-1.png"><img width="1000" alt="Flow 3: Pose setup and battle (1/2)" src="images/wireframe/iter4/flow-3-setup-battle-1.png" /></a>

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-3-setup-battle-2.png"><img width="1000" alt="Flow 3: Pose setup and battle (2/2)" src="images/wireframe/iter4/flow-3-setup-battle-2.png" /></a>

#### Flow 4. Game report, character talk and archive
Game report → the character's talk (reps, the biggest form problem, a choice of two missions or "사양할래") → back to the report; form records and the rep table; 기록보관소 → a past battle's report.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-4-report-talk-archive-1.png"><img width="1000" alt="Flow 4: Game report, character talk and archive (1/2)" src="images/wireframe/iter4/flow-4-report-talk-archive-1.png" /></a>

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-4-report-talk-archive-2.png"><img width="1000" alt="Flow 4: Game report, character talk and archive (2/2)" src="images/wireframe/iter4/flow-4-report-talk-archive-2.png" /></a>

#### Flow 5. Online battle, squat
Pose setup with the opponent's status → countdown → combo and fever → K.O. → KO win → game report.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-5-online-battle-1.png"><img width="1000" alt="Flow 5: Online battle (1/2)" src="images/wireframe/iter4/flow-5-online-battle-1.png" /></a>

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter4/flow-5-online-battle-2.png"><img width="1000" alt="Flow 5: Online battle (2/2)" src="images/wireframe/iter4/flow-5-online-battle-2.png" /></a>

The draw.io source of the five flows is [gymrats-wireframe-iter4.drawio](images/wireframe/iter4/gymrats-wireframe-iter4.drawio). The Iteration 3 flows stay for reference: [Flow 1](images/wireframe/iter3/flow-1-start-match.png), [Flow 2](images/wireframe/iter3/flow-2-battle-result.png), [Flow 3](images/wireframe/iter3/flow-3-sign-up-rules.png), [Flow 4](images/wireframe/iter3/flow-4-history-profile.png), [Flow 5](images/wireframe/iter3/flow-5-online-battle.png); the Iteration 2 flows: [Flow 1](images/wireframe/flow-1-start-match.png), [Flow 2](images/wireframe/flow-2-battle-result.png), [Flow 3](images/wireframe/flow-3-sign-up-log-in.png), [Flow 4](images/wireframe/flow-4-history-profile.png).

## 8. Iteration 5 release requirements

This supplement describes the submitted release. Earlier acceptance criteria remain the reference for the frozen Cycle 2 UAT.

| Feature | Release behaviour |
| --- | --- |
| Accounts | Google login supports new and returning users. New Google users select a nickname before signup. Height and weight are optional and editable in settings. |
| Online and friends | Main-queue live players match FIFO within each exercise. After 10 seconds, an opted-in search can receive a simulated opponent of comparable skill with a generated nickname. Friend battles use a friend invitation and separate entry. |
| Ranking | Weekly global and friend rankings are split by exercise. Weeks begin Monday at 00:00 KST. Eligible main-queue games award 10 for KO win, 5 for win, 3 for draw, 1 for ordinary loss, and 0 for a player forfeiting or disconnecting. Simulated players do not earn points. |
| Setup and safety | Online play enters setup after the VS countdown and safety notice. Player clocks pause at green readiness and resume when readiness is lost. After both cameras open, the server observes a 90-second maximum. Timeout explains who was unready and offers retry. |
| Arcade | Rep-based battles and high-plank and chair-hold stages award stars and unlock later stages. Arcade does not contribute to online rank. |
| Results and reports | Win, defeat and draw are visually distinct. The result card and exercise archive open the detailed report. Reports compare the current account's sessions. Coach dialogue supports replay of the previous line. |
| Tutorial and privacy | The tutorial introduces online play, weekly ranking, arcade and the exercise archive. Camera video and joint coordinates stay on device. |

[Release traceability](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/iteration-5/iteration-report.md)
