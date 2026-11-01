# Project: GymRats — Real-Time 1v1 Push-Up Battles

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

## 2. Project Abstract

GymRats is an Android exergame that turns push-ups into a 30-second, real-time 1v1 battle.
Working out alone at home is easy to skip, and beginners cannot tell whether their reps are done right.
GymRats solves both: every workout becomes a short game against a live opponent, and every rep is checked.
A user signs up, picks an avatar, and is matched with another player online, or practices against an AI rival.
The phone stands on the floor, and its camera runs a pose model on the device, so video never leaves the phone.
A rep counts only when the body goes low enough and the arms straighten again.
A rejected rep shows the reason at once, such as "Go lower" or "Knees up", and moving the phone voids the rep.
During the battle, each player sees both live scores and the opponent as a 3D avatar that copies the opponent's real movement.
When time is up, the app shows who won and a form report with depth and elbow-angle charts, a per-rep record, and the top issues to fix.
Every match and its report are saved to the user's history on the server, so progress can be checked on any phone.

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

---

### 5.2 Finding an Opponent

**User Story:** As a beginner who wants a quick workout, I want the app to find me an opponent, so that I can start a match without arranging one.

**Acceptance Criteria:**

1. **Online match**
   - Given I am on Home
   - When I tap "Online 1v1 battle"
   - Then GymRats pairs me with the player who has been waiting longest and shows both nicknames on the match-found screen

2. **Practice against AI**
   - Given I am on Home
   - When I tap "1v1 vs AI"
   - Then GymRats starts a match against the AI rival RepBot

3. **Cancel search**
   - Given GymRats is searching for an opponent
   - When I tap "Cancel matching", or press Back and confirm
   - Then GymRats takes me out of the queue and returns to Home

4. **Match cancelled before start**
   - Given an online match has been found
   - When either player leaves, or a player is not ready within 60 seconds
   - Then GymRats cancels the match for both players and shows "Match cancelled"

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

*Note (Iteration 3, not part of the UAT): a push-up rejected only for depth ("Go lower") whose elbows bent to 120° or less still earns the Average game points (5, doubled in fever) and raises the health bar; it is not counted as a rep. Game points (Average 5, Good 10, Excellent 15, combo, fever, KO) are defined in the battle rules of the Design Documentation.*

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
   - Given I chose one of the 25 avatars in Profile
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

---

### 5.7 Checking My Match History

**User Story:** As a returning user, I want to see my past matches and their feedback, so that I can track my progress.

**Acceptance Criteria:**

1. **Home summary**
   - Given I am logged in
   - When I open Home
   - Then I see my personal best and my 3 latest matches, each with a one-line feedback summary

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

*Online squat battles are not part of this story or the UAT.*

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

## 6. Non-Functional Requirements

| Category | Requirement |
|---|---|
| Performance | On-device pose estimation must run at 15 FPS or higher during setup and a battle on the Samsung Galaxy S22 and Galaxy S23. |
| Response Latency | The result of my own rep (score increase or rejection reason) must appear on screen within 300 ms after the rep is completed. |
| Opponent Sync | The opponent's score and avatar must update on my screen within 1 second of their movement. |
| Accuracy | For correct push-ups, the valid rep count must match a manual count with at least 90% accuracy, and at least 90% of intentionally incorrect reps must be rejected. |
| Privacy | Camera video and images never leave the device. Only joint coordinates, the chosen avatar, and rep results are sent to the server. |
| Security | All app–server traffic uses HTTPS and WSS. Passwords are stored on the server only as bcrypt hashes, and the login token is stored encrypted on the phone. |
| Reliability | An online battle continues through a network drop of up to 10 seconds without losing either player's score. |

## 7. User Interface Requirements

The wireframe follows the screens implemented in Iteration 2 and shows the app's Korean on-screen text as it appears in the app.
Each screen has an ID (e.g., **4-2**) that is used in the table below, where button names are given in English.
The flows show an online battle; a battle against the AI rival RepBot follows the same steps (see the note in Flow 2).

* **Blue arrow:** user input (tap or Back)
* **Gray dashed arrow:** automatic transition
* **Red dashed arrow:** failure case
* **Blue tag:** a screen shown in another flow image

#### Flow 1. Starting a match
![Flow 1: Starting a match](images/wireframe/flow-1-start-match.png)

#### Flow 2. Battle and result
![Flow 2: Battle and result](images/wireframe/flow-2-battle-result.png)

#### Flow 3. Sign up and log in
![Flow 3: Sign up and log in](images/wireframe/flow-3-sign-up-log-in.png)

#### Flow 4. History and profile
![Flow 4: History and profile](images/wireframe/flow-4-history-profile.png)

#### Screens

| ID | Screen | What the user can do | Failure handling |
|---|---|---|---|
| 8-1 ~ 8-4 | Log in, Sign up | Log in with ID and password, or create an account (logged in right after); a saved login skips this screen | 8-3: wrong ID or password, or no connection; 8-4: a message under each invalid field or a taken ID; an expired login returns to 8-1 |
| 1-1 ~ 1-3 | Home (Home tab) | Start an online battle or an AI battle; see personal best and the 3 latest matches; open Profile; log out (1-3) | 1-2: "Could not load your info" with "Try again" |
| 2-1 ~ 2-3 | Matching | Wait for the next waiting player (or RepBot); cancel | 2-2: connection lost, "Find online opponent" to retry; 2-3: cancel dialog on Back |
| 3-1, 3-2 | Match found | See both nicknames and the rules; start pose setup | 3-2: leaving before the start cancels the match for both players |
| 4-1 ~ 4-5 | Pose setup | Follow placement hints; become ready automatically after holding the pose; wait for the opponent | 4-4: camera access denied or pose error ("Prepare camera again"); 4-5: match cancelled if a player leaves or is not ready in 60 s |
| 5-1 ~ 5-5 | Battle | Do push-ups; see both scores, the timer, the opponent's avatar, and rejection reasons; leave (5-5) | 5-3: camera failed; 5-4: reconnecting, a loss if not back in 10 s; leaving after the start is a forfeit |
| 6-1, 7-1 | Time up, Result | See win, loss, or draw with both scores; open form feedback; go Home | 7-3: "Match void" when the battle server restarted |
| 7-2 | Form feedback | See counted and rejected reps, average depth, top form issues with tips, depth and elbow-angle charts, pace, and a per-rep record | 9-4: "Could not load feedback" with "Try again" when opened from history |
| 9-1 ~ 9-4 | History (History tab) | Scroll all matches; tap one to open its saved feedback | 9-2: "Could not load records" with "Try again"; 9-3: empty state before the first match |
| 10-1, 10-2 | Profile | Choose 1 of 25 avatars with search, category filter, and 3D preview | 10-2: "Could not save" message, choose again |
