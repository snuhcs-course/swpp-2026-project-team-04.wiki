## 1. Project abstract<a name="project-abstract"></a><a name="project-gymmouse--real-time-1v1-exercise-battles"></a><a name="2-project-abstract"></a>

GymMouse turns a home workout into a 30-second push-up or squat battle. It is designed for beginners who find it hard to keep exercising alone. Players can compete online or take on a 24-stage solo arcade mixing rep battles with timed plank and chair holds. The phone judges movement locally, so camera video stays on the device.

## 2. How a match works

- **Find an opponent.** Join the queue for the same exercise or invite a friend. After 10 seconds without a live match, the main queue can supply a simulated opponent. [Matchmaking rules](#52-finding-an-opponent)
- **Play a round.** Follow the camera cue and hold the starting pose. Once play starts, rep grades earn points. A 100-point lead wins by knockout. [How scoring works](#58-game-points-the-health-bar-and-fever-time)
- **Learn from the result.** See which reps counted, review form feedback and choose a mission for next time. The exercise journal (운동일지) lets the player reopen the match later. [What the match report shows](#56-result-and-feedback)

<a name="table-of-contents"></a>

<details>
<summary>Contents and requirement index</summary>

| Reader question | Section |
| --- | --- |
| What is GymMouse? | [1. Project abstract](#1-project-abstract) |
| What does a player do in a round? | [2. How a match works](#2-how-a-match-works) |
| Who is the game for? | [3. Customer](#3-customer) |
| How does it compare with other exercise apps? | [4. Competitive landscape](#4-competitive-landscape) |
| What must each feature do? | [5. Functional requirements](#5-functional-requirements) |
| How fast, accurate and reliable should it be? | [6. Non-functional requirements](#6-non-functional-requirements) |
| How do players move between screens? | [7.1 Screen flow](#71-screen-flow) |
| What do the beta screens look like? | [7.1.1 Iteration 5 wireframes](#711-iteration-5-wireframes) |
| What should players see after a tap or an error? | [7.2 Screen inputs and failure handling](#72-screen-inputs-and-failure-handling) |
| Which rules reached the beta? | [8. Release traceability](#8-iteration-5-release-traceability) |
| When did a requirement change? | [9. Document revision history](#9-document-revision-history) |

</details>

## 3. Customer

GymMouse is designed for adults starting a home workout with a phone and no exercise equipment. Three situations shaped the requirements.

| When a beginner… | GymMouse offers… |
| --- | --- |
| Loses interest after a few solo workouts | A short match with a live opponent and a score to play for. |
| Is unsure whether a rep counts | A cue during the movement and a form report after the round. |
| Can complete only a few reps | Short arcade stages, stars to earn and a journal of past attempts. |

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

The classroom user acceptance test (UAT) covered six stories for both push-ups and squats. The marked criteria use the November 6 freeze and the November 15 tutorial revision. [Classroom criteria and procedures](Testing-Documentation#63-stories-acceptance-criteria-and-test-procedures)

For a rule that changed later, section 5.14 gives the classroom wording, the release wording and the date of the change. [Changes in the released beta](#514-changes-to-uat-key-story-criteria-after-the-freeze)

### 5.1 Creating an Account and Logging In

**User Story:** As a new user, I want to create an account, so that I can retrieve my server-saved battle records when I change phones. Arcade progress, hold records and selected missions are stored locally per account.

<details>
<summary>6 acceptance criteria for accounts</summary>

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

</details>

### 5.2 Finding an Opponent

**User Story:** As a player, I want to join the queue or invite a friend for my chosen exercise, so that I can compete against another player in a push-up or squat match.

*UAT-3 includes criterion 1 below. Its classroom script calls the card “온라인 1v1”. The beta labels it “온라인 대결” (Online battle) and adds a fallback opponent. [Release wording](#514-changes-to-uat-key-story-criteria-after-the-freeze)*

<details>
<summary>7 acceptance criteria for matchmaking and friends</summary>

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

</details>

### 5.3 Setting Up the Phone and Pose

**User Story:** As a user exercising at home, I want the app to tell me how to place my phone and myself, so that my reps are counted correctly once the battle starts.

*UAT-1 covers criteria 1–3.*

<details>
<summary>5 acceptance criteria for phone and pose setup</summary>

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

</details>

### 5.4 Counting Only Fair Reps

**User Story:** As a beginner, I want only correct push-ups or squats to count and to be told right away why a rep did not count, so that the score is fair and I can fix my form during the battle.

*UAT-2 covers criteria 1–3. The beta changed the knee-contact feedback in criterion 2. [Release wording](#514-changes-to-uat-key-story-criteria-after-the-freeze)*

<details>
<summary>4 acceptance criteria for rep judging</summary>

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

</details>

### 5.5 Battling an Opponent in Real Time

**User Story:** As a user, I want to battle a real person online, starting and ending together and seeing each score right away, so that it feels like a real-time match.

*UAT-3 covers criteria 1–4 and section 5.2 criterion 1. The beta changed matchmaking and the setup deadline. [Release wording](#514-changes-to-uat-key-story-criteria-after-the-freeze)*

<details>
<summary>4 acceptance criteria for online play</summary>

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

</details>

### 5.6 Result and Feedback

**User Story:** As a beginner, I want to see who won and what to fix in my form after each push-up or squat battle, so that I improve next time instead of only counting reps.

*UAT-4 covers criteria 1–3. The beta revised the report and journal in criteria 2 and 3. [Release wording](#514-changes-to-uat-key-story-criteria-after-the-freeze)*

<details>
<summary>4 acceptance criteria for results and coaching</summary>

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

</details>

### 5.7 Checking My Match History

**User Story:** As a returning user, I want to see my past matches and their feedback, so that I can track my progress.

<details>
<summary>3 acceptance criteria for the exercise journal</summary>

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

</details>

### 5.8 Game Points, the Health Bar and Fever Time

**User Story:** As a player, I want every rep to move a shared health bar, a big enough lead to end the battle, and a fever time near the end where my score doubles, so that the battle feels like a game and stays exciting until the last second.

*UAT-5 covers criteria 2 and 4–6. The beta changed how a shallow push-up scores under criterion 6. [Release wording](#514-changes-to-uat-key-story-criteria-after-the-freeze)*

<details>
<summary>6 acceptance criteria for scoring and fever time</summary>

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

</details>

### 5.9 Progressing Through the Arcade

**User Story:** As a solo player, I want stages with different challenges so that I can earn stars and advance through the arcade at my own pace.

<details>
<summary>3 acceptance criteria for arcade stages and holds</summary>

1. **Choose a stage**
   - Given I open Arcade (아케이드) from Play (게임 시작),
   - When I select a stage on the four-floor, 24-stage map,
   - Then I see its exercise and star objectives, including boss encounters. Floor 1 uses the base rules. On floor 2 fever starts at 15 seconds, on floor 3 the combo bonus doubles, and on floor 4 Excellent points double.
2. **Play the stage**
   - Given I select a rep battle or a timed hold,
   - When the stage starts,
   - Then a rep stage pairs me with its assigned opponent for push-ups or squats. A hold stage times a high plank or chair pose. A break in form pauses the timer and warns me. A second warning ends the stage with the stars earned so far. Zero stars leaves the stage uncleared.
3. **Review my progress**
   - Given I finish a stage,
   - When the results appear,
   - Then I see my stars and whether I cleared it. The phone saves completed stages and personal bests. I can open a detailed hold report from the result or revisit the hold in the exercise journal.

</details>

### 5.10 Learning the Rules (merged into 5.11)<a name="510-learning-the-rules"></a>

Players can reopen the tutorial from Home or 환경설정. See [5.11, criterion 5 for reopening the tutorial](#511-understanding-the-game-through-the-tutorial) and [5.2, criterion 5 for the pre-match safety notice](#52-finding-an-opponent).

### 5.11 Understanding the Game through the Tutorial

**User Story:** As a new user, I want a short tutorial that shows how a battle works, from getting ready to the report after it, so that I know what to do before my first battle.

*UAT-6 covers criteria 1–4 as revised on November 15 (Requirements Rev.2.8, Testing Rev.2.7). The beta updated the tutorial in criterion 1. [Release wording](#514-changes-to-uat-key-story-criteria-after-the-freeze)*

<details>
<summary>5 acceptance criteria for the tutorial</summary>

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

</details>

### 5.12 Choosing a Character

**User Story:** As a user who plays often, I want to choose the character that fights for me, so that the battle feels like my own game.

<details>
<summary>2 acceptance criteria for character selection</summary>

1. **Choosing**
   - Given I am on Home
   - When I tap "캐릭터", pick one of the five characters on "캐릭터 선택" (RepBot, the sixth, is the bot's) and tap "이 캐릭터로 하기"
   - Then Home shows the chosen character doing its exercise, and the choice is kept for my account

2. **In the battle**
   - Given I have chosen a character
   - When a battle starts (online or in an arcade rep stage)
   - Then my character stands on my side of the battle stage

</details>

### 5.13 Settings and Sound

**User Story:** As a user, I want to set the sound and the safety reminder and to log out, so that the app fits where and how I play.

<details>
<summary>3 acceptance criteria for settings and sound</summary>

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

</details>

### 5.14 Changes to UAT key-story criteria after the freeze

The classroom testers used the criteria recorded in Wiki revision `9bf5444`, including the November 15 tutorial revision. The table identifies each later change and its date. Interpret the November 16 and 23 test results against the classroom wording. [UAT procedures](Testing-Documentation#63-stories-acceptance-criteria-and-test-procedures)

| Story / criterion | Frozen wording (short) | Release wording (short) | Changed (date, wiki commit) |
|---|---|---|---|
| UAT-3 / 5.2-1 | Pairs me with the player waiting longest for the same exercise; both nicknames on the match-found screen | Tap “온라인 대결” (Online battle). Players match in queue order for the same exercise. After 10 s without a live player, the server assigns a simulated opponent with a generated nickname. | 2026-12-04, `b4dd65f`; reworded in `63662a4` |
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

### 7.1 Screen flow

English UI phrases in this document, including “Hold the phone still” and “Leave game”, translate the Korean interface for the reader. Korean labels and the “FEVER ×2” chip are quoted as displayed.

The Iteration 5 flow starts from 게임 시작. Choose 온라인 대결, 아케이드, or 친구와의 대전. Follow the safety and posture guidance, complete the round or hold, and open the result and detailed report. The exercise archive and character selection remain accessible from the main navigation.

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/screen-flow.png"><img width="1150" alt="Screen flow: Iteration 5 transition wireframe" src="images/class-diagram/screen-flow.png" /></a>
</p>

**Figure 7-1. [Screen flow](Design-Documentation#221-frontend).** Arrows mark transitions after a tap or a game event such as “boss R1 won”. For error messages and retry actions, see [7.2 Screen inputs and failure handling](#72-screen-inputs-and-failure-handling).

#### 7.1.1 Iteration 5 wireframes

The wireframes show the Iteration 5 app on `main` (`4ede667`, 2026-12-12). Every screen was rendered from the app's own code at phone size, with its Korean text, fonts and colors. In the camera area, a gray figure stands in for the live camera picture; the silhouette, shoulder line, cues and frame drawn over it are the app's own.

Each screen has an ID (e.g., **4-2**) above it. The arrows show what the player does or what happens next, and the caption under each screen says what it allows and what happens on failure. Select an image to open it at full size.

* **Blue arrow:** user input (tap or Back)
* **Gray dashed arrow:** automatic transition
* **Red dashed arrow:** failure case
* **Blue box:** a screen shown in another flow
* **Gray figure:** stand-in for the live camera picture

##### Flow 1. Sign-up and tutorial
ID or Google sign-up → height and weight → tutorial → home. A returning player goes straight to home.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-1-sign-up-tutorial.png"><img width="1150" src="images/wireframe/iter5/flow-1-sign-up-tutorial.png" alt="Flow 1. Sign-up and tutorial: Log in, ID sign-up, Height and weight, Tutorial · first page, Tutorial · last page, Nickname (new Google account)" /></a>

##### Flow 2. Home, character and the play menu
Home → 게임 시작 → 온라인 대결 → exercise, with the clothing tip a new account sees once. The exercise sheet opens 주간 랭킹; home opens 캐릭터.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-2-home-play-menu.png"><img width="1150" src="images/wireframe/iter5/flow-2-home-play-menu.png" alt="Flow 2. Home, character and the play menu: Home, 게임 시작, Clothing tip (new account), Online battle · exercise, Weekly rankings, Character" /></a>

##### Flow 3. Online match: matching and pose setup
Matching → match found with the safety notice → 3, 2, 1 → camera setup until both players are ready.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-3-matching-setup.png"><img width="1150" src="images/wireframe/iter5/flow-3-matching-setup.png" alt="Flow 3. Online match: matching and pose setup: Matching, Match found · safety notice, Match found · countdown, Setup · move into frame, Setup · hold still, Setup · waiting" /></a>

##### Flow 4. Battle and result
3, 2, 1, GO! → graded reps and rejected reps with their reason → FEVER → K.O. → result scene with the weekly rank.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-4-battle-result.png"><img width="1150" src="images/wireframe/iter5/flow-4-battle-result.png" alt="Flow 4. Battle and result: Countdown, Rep counted · EXCELLENT, Rep not counted, FEVER, K.O., Result · weekly rank" /></a>

##### Flow 5. Game report, coach talk and detailed report
Game report → the character's talk → next mission; the detailed report → form analysis → depth and elbow angle.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-5-report-coach-detail.png"><img width="1150" src="images/wireframe/iter5/flow-5-report-coach-detail.png" alt="Flow 5. Game report, coach talk and detailed report: Game report, Coach talk, Next mission, Detailed report, Form analysis, Depth and elbow angle" /></a>

##### Flow 6. Arcade: stages and the boss match
Arcade map → stage sheet → safety notice → battle → stage clear; the boss match at the end of a floor → floor clear.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-6-arcade.png"><img width="1150" src="images/wireframe/iter5/flow-6-arcade.png" alt="Flow 6. Arcade: stages and the boss match: Arcade map, Stage sheet, Safety notice, Stage clear, Boss match, Floor clear" /></a>

##### Flow 7. Arcade hold stage
Hold stage → hold beside the coach → warning → clear → hold report.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-7-arcade-hold.png"><img width="1150" src="images/wireframe/iter5/flow-7-arcade-hold.png" alt="Flow 7. Arcade hold stage: Hold stage, Holding, Warning, Clear, Hold report" /></a>

##### Flow 8. Friend battle
Friends → invite with an exercise → waiting room; on the friend's phone, the invite banner → accept → match found.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-8-friend-battle.png"><img width="1150" src="images/wireframe/iter5/flow-8-friend-battle.png" alt="Flow 8. Friend battle: Friends, Invite · exercise, Waiting for the friend, Invite banner (friend's phone), Accepted" /></a>

##### Flow 9. Exercise journal and settings
운동일지 with its 전체 and 경기 tabs; 환경설정, height and weight without consent, and logging out.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-9-journal-settings.png"><img width="1150" src="images/wireframe/iter5/flow-9-journal-settings.png" alt="Flow 9. Exercise journal and settings: 운동일지 · 전체, 운동일지 · 경기, Settings, Height and weight · no consent, Log out" /></a>

##### Flow 10. When something goes wrong
Sign-in failure, a declined invite, no camera, a setup timeout, leaving a battle and a lost connection. Each caption names the screen it comes from and how to recover.

<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/wireframe/iter5/flow-10-failure-cases.png"><img width="1150" src="images/wireframe/iter5/flow-10-failure-cases.png" alt="Flow 10. When something goes wrong: Google sign-in failed, Invite declined, No camera, Setup timed out, Leave the game, Reconnecting" /></a>

The Iteration 4 flows stay for reference: [Flow 1](images/wireframe/iter4/flow-1-sign-up-tutorial-1.png), [Flow 2](images/wireframe/iter4/flow-2-lobby-start-match-1.png), [Flow 3](images/wireframe/iter4/flow-3-setup-battle-1.png), [Flow 4](images/wireframe/iter4/flow-4-report-talk-archive-1.png), [Flow 5](images/wireframe/iter4/flow-5-online-battle-1.png).

### 7.2 Screen inputs and failure handling<a name="screens-functionality-inputs-and-failure-handling"></a>

| Screen | If something goes wrong |
| --- | --- |
| [Account, tutorial and Home](#721-account-tutorial-and-home) | An invalid or taken ID shows an inline message. Edit the field and submit again. |
| [Lobby, rankings and friends](#722-finding-an-opponent) | A failed ranking or friends list offers Retry. An invalid friend code shows the required format. |
| [Setup, battle and arcade](#723-getting-ready-and-playing) | Denied camera access opens Settings. A setup timeout identifies the unready player and offers another search. |
| [Results, journal and settings](#724-after-a-round-and-settings) | The journal distinguishes a failed initial load from a failed next page. Cancelling sign-out returns to Settings. |

#### 7.2.1 Account, tutorial and Home<a name="account-tutorial-and-home"></a>

**Sign-in and sign-up**

- Sign in with an ID and password, or use Google. New accounts choose a nickname of up to 12 characters. Password sign-up requires an ID of 4–20 lowercase letters, digits or underscores and a matching password of at least eight characters. A new user goes to Body info. A returning user with a valid session goes to Home.
- Invalid fields and taken IDs show an error under the field. An incorrect password keeps the player on the sign-in screen. An expired session returns there. [Account criteria](#51-creating-an-account-and-logging-in)

**Body info**

- Enter height and weight with consent, or skip to the tutorial. Both values can be edited later in Settings.
- If the app cannot load the saved values, it shows “저장된 키·몸무게를 불러오지 못했어요.” Tap “다시 시도” to retry.

**Tutorial**

- Use “다음” and “이전” to move through 24 pages covering battles, rankings, arcade, setup, scoring and reports. The last page shows where to find the exercise journal. The first page has no previous step. [Tutorial criteria](#511-understanding-the-game-through-the-tutorial)
- “건너뛰기” skips onboarding. “완료” on the last page opens Home after sign-up. When reopened from “?” or Settings, “완료” or Back returns to the previous screen. [Screen implementation](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/help_screen.dart)

**Home**

- “게임 시작” opens the play menu, “운동일지” the journal and “?” the rules. Under “캐릭터”, choose one of five characters and confirm with “이 캐릭터로 하기”. The account keeps the choice. Incoming friend invitations appear in a banner. [Character selection](#512-choosing-a-character)
- Home offers “다시 시도” if the profile fails to load. Unsaved matches show “저장하지 못한 경기 N개 · 연결되면 다시 저장해요” and retry when connectivity returns. [History](#57-checking-my-match-history)

#### 7.2.2 Finding an opponent<a name="finding-an-opponent"></a>

**Play menu and exercise selection**

- “온라인 대결” opens the exercise selector, “아케이드” the stage map and “친구와의 대전” the friends page. For an account created on this phone, the first online selection shows a clothing tip. Dismissing the exercise selector returns to the menu without joining a queue. [Play screen](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/play_screen.dart)
- Choosing push-ups or squats starts a search. “주간 랭킹” shows points by exercise and by global or friends ranking. The global tab includes the top 50 and the player’s own row. Weeks start Monday at 00:00 KST. If loading fails, “다시 시도” reloads the selected tab. [Ranking screen](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/weekly_rankings_screen.dart)

**Online lobby**

- Live players waiting for the same exercise match in arrival order. After 10 seconds without a live opponent, the server assigns a simulated player of similar skill with a generated nickname and no AI badge. [Release wording](#514-changes-to-uat-key-story-criteria-after-the-freeze)
- Cancel leaves the queue. A second connection from the same account closes the first. [Matching requirements](#52-finding-an-opponent)

**Friends and waiting room**

- Enter a code such as `nickname#0042` to add a friend, then invite them to an exercise. Only the two friends can pair. A friend game has no fallback opponent or ranking points. An invitation ends on decline, cancellation or one minute without acceptance. Each sender can have one pending invitation.
- The invite banner waits while a battle, setup, arcade stage or friends page is open. A failed friends list offers “다시 시도”. A malformed code shows “친구 코드는 닉네임#0000 모양이에요.” An unknown one shows “그런 친구 코드가 없어요. 닉네임과 번호를 확인해 주세요.” [Friend-code messages](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/viewmodels/friends_viewmodel.dart#L16-L17)

#### 7.2.3 Getting ready and playing<a name="getting-ready-and-playing"></a>

**Versus screen and safety notice**

- The VS screen shows the selected mission and “무리는 금물!” with “숨이 차거나 아프면 바로 멈춰요.” Tap “알겠어요” to acknowledge. Online, the notice closes after five seconds and a 3–2–1 countdown opens setup. Arcade waits for acknowledgement. With the repeat setting off, the notice appears until seen once.
- If both cameras have not opened within 60 seconds of matching, the game cancels with no winner and offers another search. [Setup and safety criteria](#52-finding-an-opponent)

**Pose setup**

- Prop up the phone and hold the starting pose inside the silhouette for about 1.5 seconds. Keep arms straight for a push-up or stand still for a squat. A two-line cue, a red or green frame and the “나 · 세팅 중” / “나 · 준비 완료” indicator show progress. Readiness follows a three-second countdown. Online play starts three seconds after both players are ready. [Pose criteria](#53-setting-up-the-phone-and-pose)
- A phone angle below 60°, shaking or a missing body part triggers a cue such as “손이 / 안 보여요”. Denied camera access offers Settings. Online, each player has 30 seconds of setup time, paused while green, with a 90-second limit once both cameras open. A timeout identifies the unready player and offers another search. [Release deadlines](#514-changes-to-uat-key-story-criteria-after-the-freeze)

**Online battle**

- Exercise for up to 30 seconds. A counted rep plays a hit sound. Good earns 10 points, Excellent 15 and a combo adds 5. Both phones update the bar and grades within one second. The “FEVER ×2” chip appears at 20 seconds. A red edge marks a deficit of at least 60 points. A 100-point lead ends the match by KO. [Scoring](#58-game-points-the-health-bar-and-fever-time)
- Rejected reps show a reason. A knee push-up scores zero. A moved phone shows “Hold the phone still”. The optional person check pauses scoring and asks for “확인 후 계속” when enabled. [Form criteria](#54-counting-only-fair-reps)
- Back followed by “Leave game” forfeits. A dropped connection shows “Reconnecting” while the clock runs. A player who fails to reconnect in 10 seconds loses. If both phones disconnect or the server restarts, the server voids the match. [Online battle](Design-Documentation#235-online-battle-and-matchmaking)

**Arcade map and stage sheet**

- Select an open stage to see the exercise and three star objectives. The 24 stages span four floors. Floor 2 starts fever at 15 seconds, floor 3 doubles the combo bonus and floor 4 doubles Excellent points. Fight stages use the same rep rules as online play. [Arcade criteria](#59-progressing-through-the-arcade)
- A locked stage stays closed until the previous stage has a star. Zero stars leave a stage uncleared. Losing round one ends a boss match. Leaving a stage returns to the map. [Map test](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/test/widgets/arcade_map_test.dart#L183)

**Hold stage**

- Hold a high plank or chair pose to earn stars at three time targets. A fault held for 0.5 seconds pauses credited time and gives a warning. Restoring form for 0.6 seconds resumes timing. A second warning ends the hold and preserves earned stars. The plank checks arms, knees and head. The chair pose checks hip height and inward knees. [Hold judging](Design-Documentation#232-rep-judging-on-device-ai-module)
- If the camera permission is denied, “카메라 권한이 필요해요” offers “다시 시도”. If the phone blocks further requests, “카메라 권한이 꺼져 있어요” offers “설정 열기” to open app settings. [Camera guidance](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/hold_stage_play.dart#L1298-L1307)

#### 7.2.4 After a round and settings<a name="after-a-round-and-settings"></a>

**Result, coach and detailed report**

- The result shows a win, loss or draw and both scores. Ranked games also show the weekly rank change. Open “상세 리포트 보기” for counted and rejected reps, common form issues, depth, joint angles and reps over time. Hold stages also offer a detailed report. Unsaved battle results wait on the phone for a retry. [Release wording](#514-changes-to-uat-key-story-criteria-after-the-freeze)
- “이야기 듣기” opens the coach. “다음” and “이전” step through the dialogue, with “이전” available from the second line. Choose a record or form mission, or decline with “사양할래”. The account saves missions by exercise. “돌아가기” returns and “상세 리포트로” opens the report. [Result and feedback](#56-result-and-feedback)

**Exercise journal (운동일지)**

- In “전체”, filter by week, month or all time and by exercise, including holds (“버티기”). The summary includes locally saved holds. The “경기” tab lists newest first. A battle opens its game and form reports. A hold opens its time, warnings and posture report.
- A failed load shows “기록을 불러오지 못했어요”. A failed next page shows “더 불러오지 못했어요”. [Journal criteria](#57-checking-my-match-history)

**Settings (환경설정)**

- Toggle sound (“효과음”) or the repeat safety notice (“매 경기 안전 안내”), change character or body details, or reopen “게임 규칙 다시 보기”. Turning sound off silences lobby and battle music and hit sounds. [Settings criteria](#513-settings-and-sound)
- “로그아웃” asks “로그아웃할까요?” Confirm to return to sign-in or cancel to stay on Settings. [Settings screen](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/gymrats_app/lib/screens/settings_screen.dart)

## 8. Iteration 5 release traceability<a name="iteration-5-release-traceability"></a>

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

**How the release requirements evolved**

- **Matchmaking.** The October 21 TA meeting proposed matching from exercise statistics. On November 21 the team chose to try a live opponent first. The released queue pairs waiting players in arrival order and uses recent rep history for its simulated fallback. [Team meeting decisions](Meeting-Logs)
- **Arcade and setup.** By November 25 the planned AI character selector had become a 24-stage arcade. The November 28 playtest informed the per-player setup clocks and the knee-contact correction. [Iteration 5 release record](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/iteration-5/iteration-report.md)
- **Navigation.** The December 2 review added generated fallback nicknames and improved the coach and journal navigation. [December 2 meeting decisions](Meeting-Logs#2026-12-02-iteration-5-팀-회의--unexpected-작업-확정)
- **Sound.** The team removed the voice-guidance toggle, spoken cues and text-to-speech code. Players can still control sound effects and hear battle audio. [Voice-guidance change](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/134)

## 9. Document revision history<a name="document-revision-history"></a><a name="1-document-revision-history"></a>

| Version | Date | Description |
| --- | --- | --- |
| Rev.3.12 | 2026-12-13 | Rebuild the section 7.1.1 wireframes from `main` (`4ede667`) as ten flows rendered from the app's code, with a gray stand-in figure in the camera area. |
| Rev.3.11 | 2026-12-13 | Replace the eight promotional panels with eight annotated user flows in section 7.1.1. |
| Rev.3.10 | 2026-12-13 | Restore all eight Iteration 5 wireframes below the screen flow in section 7.1.1. |
| Rev.3.9 | 2026-12-13 | Clarify arcade progression, matchmaking goals, release UI labels and screen recovery paths. |
| Rev.3.8 | 2026-12-13 | Organize requirements and screen references around player tasks. Link the six classroom acceptance stories to their frozen criteria and later release wording. |
| Rev.3.7 | 2026-12-04 | Section 7 records the friend-code error messages and the retry or settings action shown when camera permission is denied during a hold stage. |
| Rev.3.6 | 2026-12-04 | Match the screen-flow caption, lead label and fever chip to the app. Mark English UI translations and clarify the scope of #134. |
| Rev.3.5 | 2026-12-04 | Section 7 links release-specific behaviour to 5.14 and documents unavailable inputs, cancellation and retry from the release source. |
| Rev.3.4 | 2026-12-04 | UAT key-story criteria 5.2-1, 5.4-2, 5.5-2, 5.6-2, 5.6-3, 5.8-6 and 5.11-1 restored in section 5 to the frozen wording (text as of wiki `9bf5444`, used in UAT cycles 1–2 and kept in Testing Documentation 6.3); the release wording is only in 5.14 and the section 7 release traceability table, and the story headers point to 5.14. Section 7: plain wording in the per-screen table (no code names, error codes or "DD" abbreviations); Figure 7-1 caption names automatic transitions; "voice-guidance toggle" in the closing paragraph. |
| Rev.3.3 | 2026-12-04 | Section 7: replace promotional screenshots with a per-screen table of inputs, transitions and failure handling, as the guideline requires. |
| Rev.3.2 | 2026-12-04 | The UAT key-story headers (5.4, 5.5, 5.6, 5.8, 5.11) name the criteria that changed after the 11-06 freeze and now describe the Iteration 5 release; the frozen wording used in UAT cycles 1–2 stays in Testing Documentation 6.3. New 5.14 lists each change with its date and wiki commit. 5.2 criterion 4 and the "Setup and safety" row give the setup deadlines as in the server code (60 s ready deadline until both setups open, 30 s per player paused while green, 90 s limit from both setups open). The "Online and friends" row says every main-queue search accepts a simulated opponent after 10 s. |
| Rev.3.1 | 2026-12-04 | Align the release criteria with the recorded decisions on grading, matchmaking, the coach, the archive and the tutorial. Update the accuracy evidence and distinguish battle data from study data. |
| Rev.3.0 | 2026-12-04 | Update the current release requirements and UI for arcade, friends, rankings, Google sign-in, reports and setup. |
|Rev.2.15|2026-11-27|Iteration 5 P13 updates UAT-4 AC3 and 5.7 AC1 for 운동일지. Earlier UAT results retain the criteria in effect when tested.|
|Rev.2.14|2026-11-24|Iteration 5 report redesign: UAT-4 AC2 no longer requires a tip for each form issue or a per-rep table. Earlier UAT results use the frozen criteria.|
|Rev.2.13|2026-11-19|Abstract shortened to one paragraph; 5.10 Learning the Rules merged into 5.11 (its "finding the rules again" criterion is now 5.11 criterion 5, outside UAT-6; its safety criterion was 5.2 criterion 5), and 5.10 kept as a one-line pointer so the story numbers in the UAT sheet stay the same. UAT acceptance criteria (5.11 criteria 1–4) unchanged|
|Rev.2.12|2026-11-19|7: the five wireframe flows redrawn for Iteration 4 from the demo video of the release build (lobby, characters, tutorial, one-stage battle, game report with the character talk and missions, archive, online squat battle); the Iteration 3 flows kept as links; each flow split into images of at most six screens with larger text, every image linked to its full size; faces in the camera frames pixelated|
|Rev.2.11|2026-11-18|As merged on 2026-11-18: 5.6 criterion 4 says "mission" (the app's word since the UAT feedback) and now covers the mission shown on the game choice, the VS screen and in the battle, its check in the next talk, and a past report showing the character played then; 5.3 criterion 5: the cue board sits above the camera view and the battle camera draws no joint dots or skeleton; abstract and section 7 flow follow; the Accuracy row adds the off-by-default unified knee rule. UAT acceptance criteria (5.3 criteria 1–3, 5.6 criteria 1–3) unchanged|
|Rev.2.10|2026-11-18|As merged on 2026-11-17/18: new 5.3 criterion 5 (short two-line setup cue and status frame, readable from where the user exercises), new 5.4 criterion 4 (person check when someone walks behind, a build option that is off by default), new 5.6 criterion 4 (the character's talk after a battle with two goals or "사양할래", saved per account and exercise); abstract, 5.7 criterion 2, the Accuracy row (re-run on main, same result) and the section 7 flow follow the new report. UAT acceptance criteria (5.3 criteria 1–3, 5.4 criteria 1–3, 5.6 criteria 1–3) unchanged|
|Rev.2.9|2026-11-16|Iteration 4 as merged: abstract (game lobby, tutorial, characters, 기록보관소); 5.1 criterion 5 and 5.10 point to the tutorial; 5.2 starts from "게임 시작" and the safety warning is on the VS screen with the 환경설정 switch "매 경기 안전 안내"; 5.6 and 5.7 use the game report and 기록보관소; 5.9 uses the AI setup screen; new 5.12 Choosing a Character and 5.13 Settings and Sound; Privacy, Safety and Accuracy rows; section 7 lists the Iteration 4 screen flow. UAT acceptance criteria unchanged apart from screen and button names|
|Rev.2.8|2026-11-15|5.11 (UAT-6) revised to the tutorial the team built (team decision 2026-11-15): the separate rules screen became a short tutorial on the game rules, opened after sign-up and from "?"; criteria now cover the intro, getting ready, points and rules (incl. combo, fever, KO) and the report. A change after the 11-06 freeze; to be confirmed with the TA|
|Rev.2.7|2026-11-14|5.11 criterion 4 names the result report's button "상세 리포트 보기". Display wording only; the acceptance criteria are unchanged|
|Rev.2.6|2026-11-12|UAT story wording (team meeting 11-11, UAT sheet): 5.5 user story focuses on a real-time match with a real person (the health bar stays in 5.8); 5.4 and 5.8 stories reworded; 5.8 criterion 5 (fever starts) names the fever chip beside the timer of the new battle screen. Display wording only; the acceptance criteria are unchanged|
|Rev.2.5|2026-11-09|Project renamed from GymRats to GymMouse|
|Rev.2.4|2026-11-05|Section 7: the screen table removed; the flow images carry the per-screen functionality and failure handling|
|Rev.2.3|2026-11-04|UAT stories revised after the heuristic evaluation: pose guide (5.3), both-ready and live-opponent game elements without the avatar (5.5), feedback over time (5.6), fever merged into 5.8, tutorial (5.11); every story covers push-ups and squats, the squat story removed. Flow 5 from the demo video; Note paragraphs and file, branch and PR mentions taken out|
|Rev.2.2|2026-11-03|Iteration 3 as merged: push-ups and squats, the battle game and the three bot levels in the abstract; 5.1 rules screen, 5.2 Home cards and sheets, new stories 5.10–5.12; non-functional rows for the pose model, the AI evaluation and safety; section 7 redrawn with the Iteration 3 flows; revision rows in order and iteration wording taken out of the body|
|Rev.2.1|2026-11-01|Added 5.8 Squat battle and 5.9 Fever time; the six UAT key stories marked, frozen from 2026-11-06; 5.6 also ends a battle by KO; 5.4 notes the Average points of a nearly deep enough push-up|
|Rev.2.0|2026-10-22|Rewrote the page for Iteration 2: abstract limited to implemented features, target customer narrowed to home-workout beginners, seven user stories (account, matching, setup, fair rep counting, live online battle, result and feedback, history), 30-second battles, security and reliability requirements, new wireframe flows and screen table|
|Rev.1.3|2026-10-08|Replaced the wireframe images to match the app's current look and Korean on-screen text|
|Rev.1.2|2026-10-07|Added user interface requirements (wireframe and screen specification) and updated the round result requirement (5.3) to the battle flow|
|Rev.1.1|2026-10-04|Added competitive landscape, functional requirements (camera setup, push-up rep counting, round result), and non-functional requirements|
|Rev.1.0|2026-09-28|Initial version: skeleton, project abstract, and customer|
