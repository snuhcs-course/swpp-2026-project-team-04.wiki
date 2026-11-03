# Project: GymRats — Real-Time 1v1 Exercise Battles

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
|Rev.2.1|2026-11-01|Added 5.8 Squat battle and 5.9 Fever time; marked the six UAT key stories (5.3, 5.4, 5.5, 5.6, 5.8, 5.9) chosen for acceptance testing, frozen from 2026-11-06; 5.6 criterion 1 also ends a battle by KO; 5.4 notes the Average game points of a nearly deep enough push-up|
|Rev.2.3|2026-11-03|5.4 note: the judge changes of PR #32 (bottom by bent elbows, lock-out by the less extended arm)|
|Rev.2.2|2026-11-03|Iteration 3 as merged (PRs #13–#29, `main` `e6b16fe`): title and abstract cover push-ups and squats, the battle game and the three bot levels; 5.1 adds the rules screen after sign-up; 5.2 rewritten for the Home cards, the exercise sheet, matching per exercise, the bot level sheet and the safety reminder; Iteration 3 notes under 5.3–5.9 without changing the frozen UAT criteria; new stories 5.10 Game points and the health bar, 5.11 Choosing the bot's level, 5.12 Learning the rules; non-functional rows for the pose model, the AI module evaluation and safety; 7 redrawn with the Iteration 3 wireframe flows and screen table|

## 2. Project Abstract

GymRats is an Android exergame that turns push-ups and squats into a 30-second, real-time 1v1 battle.
Working out alone at home is easy to skip, and beginners cannot tell whether their reps are done right; GymRats makes every workout a short game against a live opponent and checks every rep.
A user signs up, reads the rules once, picks an avatar, chooses push-ups or squats, and is matched online or plays the AI rival at one of three levels.
The phone stands on the floor and its camera runs a pose model on the device, so video never leaves the phone.
A rep counts only when the body goes low enough and comes all the way back up; a rejected rep shows the reason at once.
Each counted rep earns points by how well it was done, a combo adds more, the last 10 seconds double every point, and a 100-point lead ends the battle by KO.
Each player sees a health bar between the scores and the opponent as a 3D avatar copying their movement.
The result shows who won and, for push-ups, a form report; every match is saved to the user's history.

## 3. Customer

**General audience**
* Adults who want to exercise at home with no equipment, but find working out alone boring and hard to keep up.

**Primary target: home-workout beginners**

GymRats is designed for people who are new to exercise.
Short 30-second battles, a simple rule for what counts as a rep, and plain feedback after each match are all chosen for beginners.
Experienced lifters can play too, but they are not the group we design for.

**Specific customer types**
* **The bored quitter:** Knows push-ups are good for them but stops after a few days of solo workouts. Plays a quick match whenever they have a minute, and the live opponent gives them a reason to come back.
* **The unsure beginner:** Worries about doing push-ups wrong (half reps, knees on the floor) and does not want a gym or a personal trainer. Uses the rep-by-rep judging and the post-match feedback to learn proper form.
* **The not-yet-able:** Cannot do many push-ups yet. Starts with squat battles and the beginner-level AI rival, and moves up as the bar and the points show progress.

## 4. Competitive Landscape

We compare GymRats with **Push Up Arena**, a 1v1 push-up battle app, and **Kemtai**, an AI form-correction fitness app.
Push Up Arena is competitive but only counts reps, while Kemtai coaches form but is a solo workout.
GymRats is an exergame that combines both: a live 1v1 game with fair, explained rep judging.

| | Push Up Arena | Kemtai | GymRats |
|---|:---:|:---:|:---:|
| Real-time 1v1 match against another person | O | X | O |
| Opponent shown as an avatar that follows their real movement | X | X | O |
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
   - Then GymRats creates my account, logs me in, and opens Home

2. **Invalid or taken ID**
   - Given the sign-up screen is open
   - When a field breaks its rule or the ID is already in use
   - Then GymRats shows the problem under that field (e.g., "This ID is already in use") and does not create the account

3. **Wrong password**
   - Given the log-in screen is open
   - When I enter a wrong ID or password
   - Then GymRats shows "The ID or password is incorrect" and stays on the log-in screen

4. **Staying logged in**
   - Given I logged in before and did not log out
   - When I open the app again
   - Then GymRats skips the log-in screen and opens Home

5. **Rules after sign-up** *(Iteration 3)*
   - Given I have just created my account
   - When the app opens for the first time with it
   - Then GymRats shows the three game-rule pages once ("체력 바 줄다리기", "점수는 이렇게 쌓여요", "끝까지, 안전하게") with "건너뛰기", "다음" and "시작하기", and then opens Home; a later log-in goes straight to Home (see 5.12)

---

### 5.2 Finding an Opponent

**User Story:** As a beginner who wants a quick workout, I want the app to find me an opponent for the exercise I choose, so that I can start a match without arranging one.

**Acceptance Criteria:**

1. **Online match**
   - Given I am on Home
   - When I tap the "온라인 1v1" card and choose push-up or squat on the exercise sheet
   - Then GymRats opens the online lobby, searches, and pairs me with the player who has been waiting longest **for the same exercise**, then shows both nicknames on the match-found screen

2. **Practice against AI**
   - Given I am on Home
   - When I tap the "AI 1v1" card, choose the exercise, and choose a level (초보, 중수, 고수) on the bot sheet
   - Then GymRats starts a match against the AI rival at that level, shown as "AI 봇 · 초보" (or 중수 / 고수) on the match-found, battle and result screens

3. **Cancel search**
   - Given GymRats is searching for an opponent
   - When I tap "매칭 취소", or press Back and confirm
   - Then GymRats takes me out of the queue and returns to Home

4. **Match cancelled before start**
   - Given an online match has been found
   - When either player leaves, or a player is not ready within 60 seconds
   - Then GymRats cancels the match for both players and shows "Match cancelled"

5. **Safety reminder** *(Iteration 3)*
   - Given a match has been found, online or against the AI
   - When the match-found screen opens
   - Then GymRats shows the reminder "무리하지 마세요" before the pose setup can start; online it closes by itself after 5 seconds so the 60-second ready deadline is not used up

6. **Closing a sheet**
   - Given the exercise sheet or the bot sheet is open
   - When I close it without choosing
   - Then GymRats stays on Home

---

### 5.3 Setting Up the Phone and Pose

*UAT key story (UAT-1, criteria 1–3): chosen for acceptance testing in Iteration 3 and frozen from 2026-11-06. The test plan is in [Testing Documentation 6](Testing-Documentation#6-acceptance-testing).*

**User Story:** As a user exercising at home, I want the app to tell me how to place my phone and myself, so that my reps are counted correctly once the battle starts.

**Acceptance Criteria:**

1. **Placement guide**
   - Given the pose setup screen is open
   - When the phone is not standing up enough (under 60° from the floor), is shaking, or my head, shoulders, elbows, and wrists are not all visible
   - Then GymRats tells me what to fix (e.g., "Stand the phone up more", "Move back a little", "Left wrist not visible")

2. **Ready and start**
   - Given my phone is placed correctly
   - When I hold a push-up position with straight arms for about 1.5 seconds
   - Then GymRats marks me ready by itself after a 3-second countdown, and the battle starts 3 seconds after both players are ready

3. **Camera permission denied**
   - Given I have not allowed camera access
   - When the setup screen opens
   - Then GymRats tells me to allow the camera and offers a button that opens the phone's settings

*Note (Iteration 3, not part of the UAT): for a squat battle the phone stands upright 2 to 3 m in front of the player, and setup needs the whole body, head to ankles, in view and standing ("정면을 보고 전신이 보이도록 서 주세요."); the search screen already says where to put the phone. The safety reminder (5.2 criterion 5) comes before the setup for every match.*

---

### 5.4 Counting Only Fair Reps

*UAT key story (UAT-2, criteria 1–3): chosen for acceptance testing in Iteration 3 and frozen from 2026-11-06. The test plan is in [Testing Documentation 6](Testing-Documentation#6-acceptance-testing).*

**User Story:** As a beginner, I want only correct push-ups to count and to be told right away why a rep did not count, so that the score is fair and I can fix my form during the battle.

**Acceptance Criteria:**

1. **Valid rep**
   - Given a battle is running and I start with straight arms
   - When I lower my body far enough and push back up until my arms are straight
   - Then my score goes up by one and a beep plays

2. **Rejected rep**
   - Given a battle is running
   - When a rep is too shallow, my arms do not straighten, my shoulders tilt, my knees or belly are on the floor, or my arms never bend
   - Then the rep is not counted and the reason appears at once (e.g., "Go lower", "Knees up")

3. **Phone moved**
   - Given a battle is running
   - When the phone tilts or shakes
   - Then reps finished during that time are not counted and GymRats shows "Hold the phone still"

*Note (Iteration 3, not part of the UAT): a counted rep also earns game points, Good 10 or Excellent 15 when it went 1.6 times deeper than the pass depth, plus a combo bonus of 5 when it comes within 1.5 s of the previous counted rep (5.10). A push-up rejected only for depth ("Go lower") whose elbows bent to 120° or less still earns the Average game points (5, doubled in fever) and raises the health bar; it is not counted as a rep. Since PR #22 the judge also requires the shoulders to drop at least 0.68 shoulder widths (a head nod alone is "Go lower") and rejects a kneeling bow or lifted shins at the top as "Knees up"; since PR #32 (from the AI evaluation) elbows bent to 100° or less also count as the bottom, and a rep closes only when the less extended arm straightens to 172°. Game points (Average 5, Good 10, Excellent 15, combo, fever, KO) are defined in the battle rules of the Design Documentation.*

---

### 5.5 Battling an Opponent in Real Time

*UAT key story (UAT-3, criteria 1, 3, 4 and 5.2 criterion 1): chosen for acceptance testing in Iteration 3 and frozen from 2026-11-06. The test plan is in [Testing Documentation 6](Testing-Documentation#6-acceptance-testing).*

**User Story:** As a user in an online battle, I want to see my opponent move and score live, so that it feels like working out against a real person.

**Acceptance Criteria:**

1. **Live opponent**
   - Given an online battle is running
   - When my opponent moves or scores a rep
   - Then I see their avatar copy their movement and their score go up, without any camera video being sent

2. **My avatar**
   - Given I chose one of the three SOMA sportswear avatars in Profile (네이비 트레이닝, 코랄 액티브, 세이지 스튜디오)
   - When I join my next online match
   - Then my opponent sees me as that avatar

3. **Short network drop**
   - Given an online battle is running
   - When my connection drops
   - Then GymRats shows "Reconnecting" while the timer keeps running; if I am not back within 10 seconds, I lose by disconnection

4. **Leaving the battle**
   - Given an online battle has started
   - When I press Back and tap "Leave game"
   - Then I forfeit and the match is recorded as my loss

*Note (Iteration 3, not part of the UAT): the opponent's avatar is shown from about a 45° side view so that depth is visible; for push-ups it moves on a fixed-contact rig driven by the opponent's measured shoulder depth, for squats it follows the opponent's live pose. The battle screen also shows both game scores, the health bar, the grade of each rep ("+15 GOOD", "콤보 6") and the fever and danger states of 5.10.*

---

### 5.6 Seeing the Result and Form Feedback

*UAT key story (UAT-4, criteria 1–2): chosen for acceptance testing in Iteration 3 and frozen from 2026-11-06. The test plan is in [Testing Documentation 6](Testing-Documentation#6-acceptance-testing).*

**User Story:** As a beginner, I want to see who won and what to fix in my form after each battle, so that I improve next time instead of only counting reps.

**Acceptance Criteria:**

1. **Round ends**
   - Given a 30-second battle is running
   - When the timer reaches zero, or one player gets 100 game points ahead (KO)
   - Then GymRats stops counting and shows win, loss, or draw with both final scores

2. **Form feedback**
   - Given the result is shown
   - When I tap "See form feedback"
   - Then GymRats shows my counted and rejected reps, my top form issues (e.g., losing depth late in the round, left-right imbalance) each with one tip to fix it, head-depth and elbow-angle charts, reps over time, and a per-rep record

*Note (Iteration 3, not part of the UAT): the result shows both game scores large with the counted reps under them, how the battle ended ("KO로 이겼어요!", "N점 차이로 이겼어요!", "유효 횟수로 이겼어요!"), the counted, rejected and accuracy figures, and the number of Excellent, Good and Average reps. At time-up the higher game score wins, then the higher counted reps, else a draw. The form report exists for push-up battles only; a squat battle has no "자세 피드백 보기" button and its history row reads "피드백 없음". "다시 매칭" starts a new search with the same exercise and bot level.*

---

### 5.7 Checking My Match History

**User Story:** As a returning user, I want to see my past matches and their feedback, so that I can track my progress.

**Acceptance Criteria:**

1. **Home summary**
   - Given I am logged in
   - When I open Home
   - Then I see the two battle cards and my 3 latest matches, each with the opponent, the exercise and date, both game scores ("150 : 90"; a match saved before Iteration 3 shows reps, "3회 : 5회") and a one-line feedback summary; my personal best per exercise ("개인 최고 220점", or "32회" for a best without points, or "—") is on the exercise sheet that opens from either card

2. **History tab**
   - Given I am logged in
   - When I open the History tab and tap a match
   - Then GymRats lists all my matches from newest to oldest and opens the saved form feedback of the match I tapped

3. **Saving fails**
   - Given the server cannot be reached when a battle ends
   - When I return to Home
   - Then GymRats shows how many matches are not saved yet and saves them when the connection is back

---

### 5.8 Squat Battle

*UAT key story (UAT-5, criteria 1–3): chosen for acceptance testing in Iteration 3 and frozen from 2026-11-06. The test plan is in [Testing Documentation 6](Testing-Documentation#6-acceptance-testing).*

**User Story:** As a beginner who cannot do many push-ups yet, I want to battle with squats too, so that I can compete with an exercise I am able to do.

**Acceptance Criteria:**

1. **Choosing squat**
   - Given I am on Home
   - When I choose squat and start a match against the AI rival
   - Then the setup, battle, and result screens are for squats and name the exercise

2. **Squat setup**
   - Given the squat setup screen is open
   - When my whole body is not visible or I am not standing
   - Then GymRats tells me what to fix; when I stand fully in view, the battle starts as in 5.3

3. **Fair squats**
   - Given a squat battle is running
   - When I squat low enough and stand back up
   - Then my count goes up by one; when a squat is too shallow, it is not counted and the reason appears at once (e.g., "Sit lower")

*Online squat battles are not part of this story or the UAT.* *Note (Iteration 3): the code does match squat players online in their own queue (PR #17); a squat battle against the AI is saved to the history with its points (PR #28); the squat rejection messages are "Sit lower / 엉덩이를 무릎 높이까지 내려요" and "Stand up tall / 끝까지 일어나요".*

---

### 5.9 Fever Time

*UAT key story (UAT-6, criteria 1–3): chosen for acceptance testing in Iteration 3 and frozen from 2026-11-06. The test plan is in [Testing Documentation 6](Testing-Documentation#6-acceptance-testing).*

**User Story:** As a user who is behind near the end of a battle, I want a fever time where my reps score double, so that the battle stays exciting until the last second and I still have a chance to win.

**Acceptance Criteria:**

1. **Fever starts**
   - Given a battle is running
   - When the fever time begins near the end of the round (at 20 s of the 30-second round)
   - Then the screen clearly shows that fever is on until the round ends

2. **Double score**
   - Given fever is on
   - When I complete a valid rep
   - Then it earns twice the game points the same rep earns before fever, and the health bar moves toward me accordingly

3. **Rejected rep**
   - Given fever is on
   - When a rep is rejected with the knees on the floor
   - Then it earns no points and my score does not change, the same as before fever

*Note (Iteration 3): fever starts at 20 s of the 30-second round and is shown by the "FEVER ×2" chip in place of the timer label and the cyan clock; the danger edge and KO of 5.10 apply during fever as well.*

---

### 5.10 Game Points and the Health Bar

**User Story:** As a player, I want every rep to move a shared health bar and a big enough lead to end the battle, so that the battle feels like a game and not only a count.

**Acceptance Criteria:**

1. **Health bar**
   - Given a battle is running
   - When either player earns points
   - Then the bar between the two scores starts at 50:50 and moves 0.5 percentage points toward the scorer for every point of difference, with the lead shown as "+15 리드", "−60 추격 중" or "동점"

2. **Graded reps and combo**
   - Given a battle is running
   - When I complete a counted rep
   - Then it earns Good 10 points, or Excellent 15 when it went 1.6 times deeper than the pass depth, plus a combo bonus of 5 when it comes within 1.5 s of my previous counted rep, and the label ("+15 GOOD · 콤보 6", "+30 GOOD · 콤보 6 · 점수 2배") appears at once

3. **Danger**
   - Given a battle is running
   - When I fall 60 or more points behind
   - Then the edge of the screen flashes red until I am closer than that

4. **KO**
   - Given a battle is running
   - When one player gets 100 points ahead
   - Then the battle ends at once with "K.O." and the leader wins; otherwise the higher score wins at time-up, then the higher counted reps, else a draw

---

### 5.11 Choosing the Bot's Level

**User Story:** As a beginner, I want to pick how strong the AI rival is, so that I can win sometimes and still be challenged later.

**Acceptance Criteria:**

1. **Three levels**
   - Given I chose the exercise for an AI battle
   - When the bot sheet "어떤 봇과 붙어볼까요?" opens
   - Then I can pick 초보 (5–7 reps, 실수가 잦아요), 중수 (8–10, 가끔 콤보) or 고수 (10–14, 콤보가 많아요)

2. **Level kept**
   - Given I finished an AI battle
   - When I tap "다시 매칭" on the result
   - Then the next search uses the same exercise and level

---

### 5.12 Learning the Rules

**User Story:** As a new user, I want to read the game rules once before my first battle and find them again later, so that I understand the bar, the points and the safety advice.

**Acceptance Criteria:**

1. **After sign-up**
   - Given I have just signed up
   - When the app opens Home for the first time
   - Then the three rule pages are shown first, and "시작하기" (or "건너뛰기") takes me to Home; they are not shown again on later log-ins with this account on this phone

2. **From Home**
   - Given I am on Home
   - When I tap "?" (게임 규칙)
   - Then the same pages open with "확인" at the end, and Back returns to Home


## 6. Non-Functional Requirements

| Category | Requirement |
|---|---|
| Performance | On-device pose estimation (ML Kit `accurate` model since PR #22) must run at 15 FPS or higher during setup and a battle on the Samsung Galaxy S22 and Galaxy S23. Measured 17–26 FPS on the 32 Iteration 3 recordings (S22, S23 Ultra, S26 FE, S947N). |
| Response Latency | The result of my own rep (score increase or rejection reason) must appear on screen within 300 ms after the rep is completed. |
| Opponent Sync | The opponent's score and avatar must update on my screen within 1 second of their movement. |
| Accuracy | For correct push-ups, the valid rep count must match a manual count with at least 90% accuracy, and at least 90% of intentionally incorrect reps must be rejected. Measured on the frozen 32-case set as M1 count accuracy ≥ 90%, M2 rejection rate ≥ 90%, M3 right reason ≥ 80% ([Testing Documentation 5](Testing-Documentation#5-ai-module-testing)); first run 2026-11-03: M1 46.0%, M2 91.3%, M3 57.0%, so M1 and M3 are not met yet. |
| Privacy | Camera video and images never leave the device. Only joint coordinates, the chosen avatar, rep results with their grade and game points, and the form report (measurements and a few normalized poses) are sent to the server. |
| Safety | Every match shows the reminder "무리하지 마세요" before the setup, and the rules screen ends with the safety page. A rep done with the form broken is never counted, and there is no reward for speed beyond the 1.5 s combo window. |
| Security | All app–server traffic uses HTTPS and WSS. Passwords are stored on the server only as bcrypt hashes, and the login token is stored encrypted on the phone. |
| Reliability | An online battle continues through a network drop of up to 10 seconds without losing either player's score. A match that could not be saved waits on the phone and is saved when the connection is back. |

## 7. User Interface Requirements

The wireframe follows the screens as merged for Iteration 3 (`main` `e6b16fe`, 2026-11-03) and shows the app's Korean on-screen text as it appears in the app.
The screens are captured from the Iteration 3 build (1080 × 2400); screens that did not change since Iteration 2 (log-in, sign-up, pose setup, matching failures) keep their Iteration 2 images. Flow 5 uses frames from Woohyun's phone recordings of an online battle against the emulator's synthetic opponent (debug build, 2026-11-03), with faces pixelated.
Each screen has an ID (e.g., **4-2**) that is used in the table below, where button names are given in English.
Flows 1 and 2 show a battle against the AI rival; Flow 5 shows the online battle for push-ups and for squats.

* **Blue arrow:** user input (tap or Back)
* **Gray dashed arrow:** automatic transition
* **Red dashed arrow:** failure case
* **Blue tag:** a screen shown in another flow image

#### Flow 1. Starting a match (Iteration 3)
Home → exercise sheet → bot level sheet (AI) or online lobby → matching → match found with the safety reminder → pose setup; failure cases: Home load failed, connection lost while searching, leaving a match.

![Flow 1: Starting a match](images/wireframe/iter3/flow-1-start-match.png)

#### Flow 2. Battle and result (Iteration 3)
Battle with the health bar, grades, combo, danger edge, fever and KO → result with both scores → form feedback.

![Flow 2: Battle and result](images/wireframe/iter3/flow-2-battle-result.png)

#### Flow 3. Sign up, rules and log in (Iteration 3)
Sign-up → the three rule pages (once) → Home; log-in → Home; "?" on Home → the rule pages.

![Flow 3: Sign up, rules and log in](images/wireframe/iter3/flow-3-sign-up-rules.png)

#### Flow 4. History and profile (Iteration 3)
Home → History tab with game points → saved form feedback; Home → Profile with the three SOMA avatars.

![Flow 4: History and profile](images/wireframe/iter3/flow-4-history-profile.png)

#### Flow 5. Online battle, push-up and squat (Iteration 3)
Pose setup → waiting for the opponent → the battle with the opponent's avatar, grades and fever → the result on the same screen.

![Flow 5: Online battle](images/wireframe/iter3/flow-5-online-battle.png)

The Iteration 2 flows stay for reference: [Flow 1](images/wireframe/flow-1-start-match.png), [Flow 2](images/wireframe/flow-2-battle-result.png), [Flow 3](images/wireframe/flow-3-sign-up-log-in.png), [Flow 4](images/wireframe/flow-4-history-profile.png).

#### Screens

| ID | Screen | What the user can do | Failure handling |
|---|---|---|---|
| 8-1 ~ 8-4 | Log in, Sign up | Log in with ID and password, or create an account (logged in right after); a saved login skips this screen | 8-3: wrong ID or password, or no connection; 8-4: a message under each invalid field or a taken ID; an expired login returns to 8-1 |
| 11-1 ~ 11-3 | Game rules (3 pages) | Read the health bar, the points and fever, and the safety page; "건너뛰기" / "다음" / "시작하기" after sign-up, "확인" from "?" on Home | Shown once per account after sign-up; always available from "?" |
| 1-1 ~ 1-3 | Home (Home tab) | Open the "온라인 1v1" or "AI 1v1" card; see the 3 latest matches with game points; open the rules ("?"), Profile, or log out (1-3) | 1-2: "정보를 불러오지 못했어요" with "다시 시도"; an unsent-match note when the server could not be reached |
| 1-4 | Exercise sheet | Choose 푸쉬업 or 스쿼트, each with the personal best in points ("개인 최고 220점", "32회" or "—") | Closing the sheet stays on Home |
| 1-5 | Bot level sheet | Choose 초보 (5~7), 중수 (8~10) or 고수 (10~14) | Closing the sheet stays on Home |
| 2-0 | Online lobby | Searching starts at once for the chosen exercise; placement hint (push-up: phone on the floor about 1 m ahead; squat: upright 2–3 m ahead, whole body in view); cancel | 2-2: connection lost, retry; 2-3: cancel dialog on Back |
| 2-1 ~ 2-3 | Matching (AI) | Wait for the AI rival at the chosen level ("초보 AI 상대를 찾는 중"); cancel | 2-3: cancel dialog on Back |
| 3-0 | Safety reminder | Read "무리하지 마세요" and tap "확인" (online: closes by itself after 5 s) | Back asks whether to leave the game |
| 3-1, 3-2 | Match found | See both names ("AI 봇 · 초보" or the opponent's nickname) and the rules; start pose setup | 3-2: leaving before the start cancels the match for both players |
| 4-1 ~ 4-5 | Pose setup | Follow placement hints (push-up: head, shoulders, elbows and wrists in view; squat: stand with the whole body in view); become ready automatically after holding the pose; wait for the opponent | 4-3: camera access denied; 4-4: pose error ("카메라 다시 준비"); 4-5: match cancelled if a player leaves or is not ready in 60 s |
| 4-6 ~ 4-8 | Pose setup, online | Push-up (4-6) or squat (4-7) ready: "자세 확인! 3초 후 자동으로 준비해요", then "준비 완료" while waiting for the opponent (4-8) | The hints keep running; leaving cancels the match |
| 5-1 ~ 5-7 | Battle | Do push-ups or squats; see both game scores and counted reps, the timer, the health bar ("나 57% / 상대 43%"), the lead pill ("+15 리드", "−60 추격 중"), the grade label ("+15 GOOD · 콤보 6") or the rejection reason ("카운트 안 됨 · 깊이 부족"), the opponent's avatar; the danger edge when 60 points behind (5-3); "FEVER ×2" from 20 s (5-4); leave (5-7) | 5-5: camera failed; 5-6: reconnecting, a loss if not back in 10 s; leaving after the start is a forfeit |
| 5-8, 5-9 | Online battle | Same panel as 5-1 ~ 5-4 with the opponent's avatar above (push-up rig from the side, or the live squat pose), "+5 AVERAGE", "+15 EXCELLENT", "+20 GOOD · 점수 2배" | 5-6: reconnecting; leaving after the start is a forfeit |
| 7-4 | Online result | On the battle screen: 승리 / 패배 / 무승부, how it ended ("K.O.로 끝났어요", "종료 사유: time_up"), both scores and counted reps, Excellent / Good / Average; "자세 피드백 보기" (push-up only), "홈으로 돌아가기" | 7-3: "Match void" when the battle server restarted |
| 6-1, 6-2 | Time up, K.O. | See "승리! / 아쉽게 졌어요 / 무승부" with both scores, or "K.O." when a 100-point lead ends the round; tap "결과 보기" | 7-3: "Match void" when the battle server restarted |
| 7-1 | Result | See WIN / LOSE / DRAW, how it ended ("KO로 이겼어요!"), both scores and counted reps, counted / rejected / accuracy, Excellent / Good / Average counts; open form feedback (push-up only); "홈으로"; "다시 매칭" with the same exercise and level | – |
| 7-2 | Form feedback | See counted and rejected reps, average depth, top form issues with tips and an example animation, depth and elbow-angle charts, pace, and a per-rep record | 9-4: "Could not load feedback" with "Try again" when opened from history |
| 9-1 ~ 9-4 | History (History tab) | Scroll all matches with their game points and feedback summary; tap a push-up match to open its saved feedback (a squat row reads "피드백 없음") | 9-2: "Could not load records" with "Try again"; 9-3: empty state before the first match |
| 10-1, 10-2 | Profile | Choose 1 of the 3 SOMA sportswear avatars (search, 운동복 filter, 3D preview) | 10-2: "Could not save" message, choose again |
