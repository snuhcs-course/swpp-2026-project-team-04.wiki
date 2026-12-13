## 1. Design overview<a name="1-how-a-rep-becomes-a-score"></a><a name="how-a-rep-becomes-a-score"></a><a name="project-gymmouse--exercise-battles-online-with-friends-and-in-the-arcade"></a>

- **The phone judges the movement.** Google ML Kit reads joint positions from camera frames. The Flutter app uses those positions to judge the push-up and give immediate form feedback. Video stays on the phone. [How the rep judge works](#232-rep-judging-on-device-ai-module)
- **Both players see the score.** The phone sends the rep grade over a WebSocket. The Dart battle server keeps the shared clock, applies the scoring rules and sends the updated scores to both phones. Solo arcade battles use the same rules locally. [Online battle sequence](#235-online-battle-and-matchmaking)
- **The result goes into the journal.** Django saves each player’s result in SQLite. The phone’s form report carries the same match identifier, so the player can reopen the score and feedback together. [How matches and reports are stored](#223-database)

### 1.1 Contents<a name="table-of-contents"></a>

| Development question | Section |
| --- | --- |
| How does a movement become a saved score? | [1. Design overview](#1-design-overview) |
| What runs on each device and server? | [2.1 System architecture](#21-system-architecture) |
| Where are the libraries and source files? | [2.1.2 External libraries](#212-external-libraries) and [2.1.3 Repository layout](#213-repository-layout) |
| How do the classes and database fit together? | [2.2 Class diagrams](#22-class-diagrams) |
| How are the game modes and APIs implemented? | [2.3 Implementation details](#23-implementation-details) |
| How do the shared judges and repositories work? | [2.4 Design patterns](#24-design-patterns) |
| Which components and styles should screens use? | [2.5 UI design system](#25-ui-design-system) |
| What changed between versions? | [3. Document revision history](#3-document-revision-history) |

## 2. System design

### 2.1 System Architecture

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/architecture/system-architecture.png"><img width="1000" alt="Figure 1. System architecture" src="images/architecture/system-architecture.png" /></a>
</p>

*Click a figure to open it at full size.*

| Part | Runs on | Responsibility |
|---|---|---|
| App (Phone A, Phone B) | Android · Flutter · MVVM | Camera, ML Kit pose estimation, rep and hold judging, pose setup, the arcade (AI opponents, stars, progress), characters and effects, game report, character's talk, exercise journal (운동일지), tutorial |
| Battle server | AWS Lightsail · Dart | Matching per exercise (FIFO, friend pairing, simulated opponents), setup and ready sync, the 30-second clock, scoring with the app's own game code, results |
| REST API | AWS Lightsail · Django REST Framework | Accounts (ID/password and Google), friends and invites, matches and form reports, statistics, weekly rankings, telemetry |
| Database | SQLite on the same instance | Users, friends, invites, matches, form reports, online battles, telemetry events (2.2.3) |

**Network interfaces.** On a single Lightsail instance in Seoul, nginx routes HTTPS requests to Django and WebSocket connections to the Dart battle server.

| Interface | What crosses it |
| --- | --- |
| App → Django REST API (HTTPS) | Authenticated requests for accounts, friends, results, rankings and telemetry. The app sends its JWT in the authorization header. |
| App ↔ Dart battle server (WSS) | One connection from lobby to result carries rep grades, score updates and up to 10 sets of pose keypoints per second. Video and audio stay on the phone. |
| Battle server → Django (loopback) | The server checks the JWT with `GET /api/users/me`. Internal endpoints with a shared secret save results, retrieve skill estimates and record battle telemetry. |

#### 2.1.1 Architectural decisions<a name="architectural-decisions"></a>

| Decision | Why |
|---|---|
| Pose estimation and judging on the phone | Video never leaves the phone, a rep is judged without network delay, and the server needs no GPU. |
| WebSocket for battles, REST for the rest | During a battle both phones send small messages at any moment; everything else is plain request and response. |
| Separate Dart battle server next to Django | The battle server keeps sockets, timers, and match state in memory; Django stays stateless. Dart lets the server import the app's protocol and game code. |
| Server owns the clock and the score | Both phones start together and see the same result; a rep after the end does not count. The phone still decides whether a rep is valid (no protection against a modified app). |
| One game-scoring library for phone and server | `BattleRules`, `BattleGame`, and `PlayerGameScore` are pure Dart, so the arcade (scored on the phone) and online battles (scored on the server) give the same points for the same reps. |
| Arcade runs fully on the phone | A stage needs no opponent online, works on a slow network, and keeps progress per account on the phone. Arcade fights are still saved as matches for the archive and skill estimates. |
| SQLite | Few concurrent players, no separate database process. The database URL is a setting (`dj-database-url`), so PostgreSQL is a configuration change. Backed up off the host twice a day (2.3.12). |
| MVVM with interfaces at the edges | Screens read view-model state; services sit behind interfaces, so tests use in-memory versions (2.4). |

#### 2.1.2 External libraries<a name="external-libraries"></a>

| Library | Used for |
|---|---|
| `camera` | Camera preview and frame stream |
| `google_mlkit_pose_detection` | On-device pose estimation (33 landmarks, accurate model) |
| `provider` | Passing repositories and view models to screens |
| `http` | REST calls (`ApiClient`) |
| `dart:io` `WebSocket` | Battle connection on the phone and on the server |
| `flutter_secure_storage` | JWT, character, settings, missions, arcade progress |
| `google_sign_in` | Google ID token for sign-in |
| `permission_handler` | Camera permission |
| `just_audio` | Background music and hit sounds |
| `fl_chart` | Charts in the reports and exercise journal |
| `webview_flutter` | Still declared but unused since the 3D avatars were removed |
| Django 5.2, Django REST Framework, SimpleJWT, PyJWT, bcrypt, gunicorn, dj-database-url | REST API, JWT log-in, Google ID token check, password hashing, app server, database setting |
| `cryptography` 46.0.3 | Python backend used by PyJWT to verify Google’s RS256 ID-token signatures against Google’s public keys. [Server dependencies](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/4d9866b/server/requirements.txt) |

#### 2.1.3 Repository layout

| Path from the repository root | What lives there |
| --- | --- |
| `gymrats_app/lib/screens/` and `gymrats_app/lib/viewmodels/` | Flutter screens and the state each screen displays. |
| `gymrats_app/lib/services/pose/` | Camera landmarks, rep judging and exercise-specific feedback. |
| `gymrats_app/lib/shared/battle_protocol.dart` | Messages shared by the Flutter client and the Dart battle server. |
| `server/bin/server.dart` and `server/lib/` | WebSocket entry point, live matches, the shared clock and matchmaking. |
| `server/accounts/`, `server/matches/` and `server/telemetry/` | Django APIs for accounts, saved results and usage events. |
| `gymrats_app/test/` and `server/tests/` | Client, judge and backend tests. |

[Source tree for the evaluated beta](https://github.com/snuhcs-course/swpp-2026-project-team-04/tree/4d9866b)

---

### 2.2 Class Diagrams

| To trace… | Use these figures |
| --- | --- |
| A screen action through Flutter, including the exercise judge and account services | [Figures 2–5 · Client classes](#221-frontend) |
| A battle message from the Dart server to a Django service | [Figure 6 · Server classes](#222-backend) |
| How a match, its form report and its players are related | [Figure 7 · Database schema](#223-database) |

The diagrams use the December 4 source snapshot at `320f578`. Editable sources are in `images/diagram-src/`.

#### 2.2.1 Frontend

**Screen flow.** From Play (게임 시작), a player can enter online matchmaking, invite a friend or open the arcade. Figure 2 follows each route through play and back to the journal.

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/screen-flow.png"><img width="1150" alt="Figure 2. Screen flow" src="images/class-diagram/screen-flow.png" /></a>
</p>

**Figure 3. Battles, rep judging, and opponents.**

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/client-battle.png"><img width="1150" alt="Figure 3. Client battle classes" src="images/class-diagram/client-battle.png" /></a>
</p>

* **Two battle screens.** `BattleScreen` plays every arcade fight and boss round against a bot. `OnlineBattleScreen` plays online and friend battles; the server owns that battle's clock and score, so it drives `RepCounterViewModel` and `OnlineBattleSession` directly.
* **One camera, one judge.** `RepCounterViewModel` owns the camera, ML Kit, the judge, and the phone tilt monitor from the pose setup to the end of the round.
* **Judges behind one interface.** `judgeFor(exercise)` returns an `ExerciseRepJudge`: `PushUpJudgeAdapter` around `RepJudge`, or `SquatRepJudge` (2.4.2).
* **Bots behind one interface.** `BotOpponent` implements `OpponentSource` and plans its round from a `BotPace`. An arcade stage's `ArcadeAiLevel` and the older `BotDifficulty` are both paces (2.4.1).
* **Arcade inputs.** `ArcadeMatchups` turns a stage into a `Matchup`, a `BotOpponent` at the stage's level, and the floor's `BattleRules`. The battle itself is an ordinary `BattleViewModel`.

**Figure 4. Arcade, stages, and hold judging.**

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/client-arcade.png"><img width="1150" alt="Figure 4. Client arcade classes" src="images/class-diagram/client-arcade.png" /></a>
</p>

* **Data.** `ArcadeCatalog` holds 4 floors and 24 stages as constants. `ArcadeStage` is a sealed class with three kinds: fight, hold, and boss.
* **One arcade view model.** `ArcadeViewModel` sits above the navigator, so the map and every stage share the account's `ArcadeProgress`. `finishBattle()` reads a finished battle and returns a sealed `ArcadeBattleOutcome` (stage ended, boss break, or left).
* **Navigation.** `ArcadeFlow` is the only place that opens arcade screens. Every exit goes back to the map, never home.
* **Stars.** `ArcadeStarJudge` is a set of pure functions over an `ArcadeRound` (won, KO, rejects, longest combo, excellent reps) or a hold time. It never re-judges a rep.
* **Holds.** `HoldStageViewModel` runs a hold stage: setup with `SetupViewModel`, then `HoldJudge`. `HoldJudge` combines a pose-specific `HoldPoseReader` with the shared `HoldTimeline` (2.4.3).

**Figure 5. App shell, accounts, friends, rankings, reports, and archive.**

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/client-app.png"><img width="1150" alt="Figure 5. Client app classes" src="images/class-diagram/client-app.png" /></a>
</p>

* **App shell.** `main()` creates every repository and store once. `GymRatsApp` provides them with Provider and keeps the app-wide view models (auth, help, settings, character, arcade) above the navigator. Its home is an auth gate: log-in → body info (new account) → tutorial (new account) → home.
* **Repositories.** Every REST call goes through `ApiClient`. `AuthRepository`, `UserRepository`, `FriendRepository`, and `RankingsRepository` turn JSON into models; view models never see JSON. A 401 clears the saved token and returns to log-in (2.4.4).
* **Friend invites anywhere.** `FriendInviteAlertViewModel` polls for invites while signed in, and `FriendInviteOverlay` shows the banner above every page. It waits while a battle, its setup, an arcade stage, or the friends page is open.
* **Reports.** `ResultViewModel` builds the game report, `RankingLadderViewModel` the rank change after a ranked battle, `CoachViewModel` the character's talk, and `FeedbackViewModel` the detailed report.

#### 2.2.2 Backend

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/backend.png"><img width="1150" alt="Figure 6. Backend classes" src="images/class-diagram/backend.png" /></a>
</p>

* **Battle server.** `BattleServer` keeps players, the FIFO queue, and matches in memory. It reaches Django only through `ApiAuthenticator` (JWT check) and `HttpResultStore`, which implements `BattleResultStore`, `BattleTelemetry`, and `SkillSource`.
* **Simulated opponents.** `SkillIndex` (refreshed every 5 minutes from `/internal/skills`) gives each player's skill estimate and the nearest other account. `SimulatedPlayer` plays at that account's level under a made-up nickname (2.3.5).
* **Django apps.** `accounts` (users, Google sign-in, friends, invites), `matches` (history, form reports, statistics, weekly rankings, internal endpoints), and `telemetry`.

#### 2.2.3 Database

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/er-diagram.png"><img width="1150" alt="Figure 7. Database schema" src="images/class-diagram/er-diagram.png" /></a>
</p>

* **Match** has one row per player per battle. `(user, client_id)` is unique, so a retried save never duplicates a battle. An online battle uses the battle server's `result_id` as `client_id`.
* **MatchFeedback** is keyed like `Match` and joined on read, so the phone's form report may arrive before or after the battle server's result.
* **OnlineBattle** is written when a battle starts. After a battle-server restart, lost battles become `void` instead of getting a guessed result. `kind` (main, friend, legacy) decides what counts for the weekly ranking.
* **FriendRequest** allows one row per pair either way round. **FriendBattleInvite** allows one pending invite per inviter.
* Arcade progress and hold records are not in the database; they stay on the phone (2.3.6).

---

### 2.3 Implementation Details

#### 2.3.1 Game modes

The play menu (게임 시작) offers three modes. Push-up and squat battles share the same setup, rep judges and scoring rules across all three. Arcade holds have a separate judge and award stars for time held.

| Mode | Opponent | Who keeps the clock and score | Saved as |
|---|---|---|---|
| Online battle (온라인 대결) | Next player in the exercise's queue, or a simulated player after 10 s | Battle server | `Match` per real player (counts for the weekly ranking) |
| Friend battle (친구와의 대전) | The invited friend only | Battle server | `Match` per player (never ranked) |
| Arcade (아케이드) | AI character at the stage's level, or the floor's owner in a hold or boss stage | Phone | Fights: `Match` posted by the phone. Holds: on the phone only. Stars: on the phone only |

The AI 1v1 mode with beginner (초보), intermediate (중수) and advanced (고수) levels was replaced by the arcade in Iteration 5 because the strongest level was too easy for good players and the levels were too close together. `BotDifficulty` stays in the code only so older records and their rematch action (다시 대결) still work.

#### 2.3.2 Rep judging (on-device AI module)

The pose model is Google ML Kit Pose Detection, used as it is (accurate model, stream mode). Our work is deciding which movement counts as one rep.

**Pipeline.** `CameraService` frame → `PoseEstimator` (33 landmarks; a frame that arrives while the last one is still processed is dropped) → `ExerciseRepJudge.update()` → `RepEvent` (valid or rejected with a reason) → `RepCounterViewModel.reps` → game layer.

**Push-ups (`RepJudge.forBattle()`)**, phone propped up (60° or more) in front of the head:

1. **Depth from the head.** From the front the elbow angle barely changes, so depth is how far the nose drops below the top pose, measured in shoulder widths. Values are smoothed (time constant 65 ms); landmarks under 0.6 likelihood are ignored.
2. **State machine** (`RepPhase`): arms straight (155°+) for 0.25 s → *up*; depth 0.35 → *descending*; depth 1.1 with the shoulders down → *bottom*; back to depth 0.25 with straight arms → rep closed. An attempt over 12 s, or no nose for 0.5 s, is dropped.
3. **Verdict.** A binary validity MLP (64/32) decides whether the closed rep is valid; it must also reach depth 1.1. A knee MLP (32/16) and per-frame knee evidence (`KneeFrameClassifier`) turn a rep into `kneesDown`. Other faults use geometric rules.
4. **Phone moved.** A valid rep that closes while the phone is flagged as moved (2.3.3) becomes `phoneMoved`.

**Squats (`SquatRepJudge`)**, phone propped up about 2–3 m in front: depth = 1 − (thigh length now ÷ thigh length standing), so 0 is standing and 1 has the hips at knee height. A rep must reach 0.75 and stand up again.

| Reason | Exercise | Message on screen |
|---|---|---|
| `insufficientDepth` | push-up | Lower your chest (가슴을 더 내려요) |
| `incompleteExtension` | push-up | Fully extend your arms (팔을 끝까지 펴요) |
| `kneesDown` | push-up | Lift your knees off the floor (무릎을 바닥에서 떼요) |
| `armsStraight` | push-up | Bend your arms to lower yourself (팔을 굽혀서 내려요) |
| `bellyDown` | push-up | Lift your belly off the floor (배를 바닥에서 떼요) |
| `shouldersNotLevel` | push-up | Level your shoulders (어깨를 수평으로 맞춰요) |
| `notFloorPushUp` | push-up | Do the push-up on the floor (바닥에서 푸시업해요) |
| `shallowSquat` | squat | Lower your hips to knee height (엉덩이를 무릎 높이까지 내려요) |
| `standUpFully` | squat | Stand all the way up (끝까지 일어나요) |
| `phoneMoved` | both | Keep the phone still (폰을 고정해 주세요) |

**Holds (arcade only).** A hold is not a rep, so it has its own judge: `HoldJudge` reads each frame with the pose's reader and times it with `HoldTimeline` (2.3.6, 2.4.3).

* High plank (`HighPlankReader`): set up like a push-up top; faults are bent arms, knees down, and head down. It reuses the push-up judge's metrics and knee classifier.
* Chair pose (`ChairHoldReader`): set up standing like a squat, then sit; faults are hips too high and knees coming in. It reuses the squat judge's thigh rule.

**Testability.** Judges are pure Dart with an injected clock, so unit tests and the evaluation replay feed them recorded landmarks. Accuracy results (M1–M3) are in the [Testing Documentation](Testing-Documentation).

#### 2.3.3 Pose setup and phone placement

`SetupChecker` decides when a player may start. Checks run in order and the first failure is shown as a short cue (`SetupHintShort`) on a board above the camera.

| Check | Rule | Cue |
|---|---|---|
| Phone angle | 60° or more from flat for 0.4 s (gravity sensor) | Stand the phone more upright (폰을 더 / 세워요) |
| Phone still | Gyroscope under 0.4 rad/s for 0.4 s | Hold the phone still (폰을 / 고정해요) |
| Someone in view, distance | Body box 35%–90% of the frame | Step back or move closer (한 걸음 / 뒤로, 조금 더 / 가까이) |
| Facing | Nose and both eyes seen, nose near the shoulder midpoint | Face the camera (정면을 / 봐요) |
| Body parts | Head, shoulders, elbows, hands (squat: also hips, knees, feet) | Hand out of view (손이 / 안 보여요) |
| Position | Push-up: both arms 155°+, not upright. Squat: standing inside the silhouette | Get into push-up position or match the silhouette (푸시업 / 자세로, 실루엣에 / 맞춰요) |

All checks passing for 1.5 s makes the player ready; failing for 0.5 s clears it. There is no start button: 3 s after ready the round starts by itself (arcade) or the phone sends `match.ready` (online).

**First main match after sign-up.** Before exercise selection, the play screen asks `ClothingTipViewModel` whether the current account signed up on this phone. `ClothingTipStore` keeps the per-account flag across app restarts. `ClothingTipDialog` explains that loose clothing can make pose detection harder. This one-time notice is separate from the repeatable VS safety reminder.

**Online setup deadlines**

| Once… | The server allows… | On expiry |
| --- | --- | --- |
| The match is found | 60 s for both setup cameras to open (`readyTimeoutMs`). | Cancel with `ready_timeout`. |
| Both cameras are open | 30 s per player (`battleSetupTimeout`). Each clock pauses while that player is green or ready and resumes when the pose is lost. | Cancel with `setup_timeout` if either clock runs out before the start. |
| Both cameras are open, even if both clocks pause | 90 s total until the match starts (`setupLimitMs`). | Cancel with `setup_timeout`. |

A setup cancellation records no winner.

**Phone moved during the round.** When the round starts, `PhoneTiltMonitor.lock()` stores the angle. A lean of 10° or more, or shaking over 1.2 rad/s, held for 0.4 s, flags the phone as moved. The sensors are read in Kotlin and sent over an event channel.

#### 2.3.4 Battle game rules

Coded once in `BattleRules`. The phone uses them in the arcade and the battle server uses them online.

| Item | Value |
|---|---|
| Round | 30 s: 20 s base + 10 s fever |
| Good | counted rep, 10 points |
| Excellent | counted rep reaching 1.6 × pass depth, 15 points |
| Average | push-up rejected for depth with the elbows bent to 120° or less, 5 points, not counted. A knee push-up earns 0 (MISS +0). Squats have no Average |
| Combo | +5 for a counted rep within 1.5 s of the previous one |
| Fever | all points ×2 from 20 s |
| Health bar | starts 50:50; a 100-point lead ends the battle by KO |
| Danger | red screen edge while 60 or more points behind |
| Winner at time-up | game score, then counted reps, else draw |

An arcade floor may change one rule (2.3.6). The change is applied with `ArcadeFloorRule.applyTo(BattleRules)`, so the rest of the game code is unchanged.

#### 2.3.5 Online battle and matchmaking

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/online-battle-sequence.png"><img width="800" alt="Figure 8. Online battle message sequence" src="images/class-diagram/online-battle-sequence.png" /></a>
</p>

The client and server share one message contract. Update the protocol before changing either endpoint. [Battle protocol](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/iteration-2-protocol.md)

**Matching.**

* **Main queue.** Real players in the same exercise queue are paired at once, first come first served. [Iteration 5 matchmaking rules](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/iteration-5/matchmaking.md)
* **Simulated opponent.** If a player who sent `accept_virtual: true` waits 10 s (the app sends it on every main-queue search, not on friend battles, so players do not opt in), the server starts a match with a simulated player. Its strength copies the account whose skill estimate is closest; its nickname is made up. The server plays it through setup, ready, reps, and the same end rules, so the phone uses the normal online flow. Only the real player's result is saved.
* **Skill estimate.** Per exercise, the median valid reps of the latest 5 countable battles (online, arcade, or older AI battles). A KO of 10 s or more is scaled to 30 s; shorter KOs and forfeits are skipped. No history means the average of all players, or 9.
* **Friend battle.** `queue.join` with `friend_id` is paired only with that friend, who must name this player back. It never gets a simulated opponent and never counts for the ranking.

| Item | Value |
|---|---|
| Battle length | 30 s, timed by the server |
| Start countdown | 3 s after both players are ready |
| Ready deadline | 60 s after `match.found`; applies only until both setups are open (cancel reason `ready_timeout`) |
| Setup time | From both setups open: 30 s per player, running only while that player is not green; match cancelled (`setup_timeout`) if not started 90 s after both setups opened |
| Simulated opponent wait | 10 s |
| Reconnect grace | 10 s (the clock keeps running) |
| Heartbeat | `session.ping` every 5 s; 15 s of silence means disconnected |
| Pose frames | at most 1 per 100 ms per player, up to 33 joints, relayed and never stored |

**Rules both sides rely on.**

* **Identity** comes from the JWT, never from a message. A second connection with the same account closes the first.
* **Rep numbers.** `rep_seq` starts at 1 per player per match. A repeated number gets the stored answer again; a gap is refused and the phone resends in order. The phone never sends a score.
* **Results.** KO at a 100-point lead; at time-up the higher score, then more counted reps, else a draw. Leaving after the start is a `forfeit` loss; not returning within 10 s is a `disconnect_timeout` loss. Both players gone, or a server restart, makes the battle `void`.
* **Character.** `avatar_id` in `queue.join` carries the player's character id. The server passes it to the opponent without reading it.

#### 2.3.6 Arcade

The arcade is a single-player ladder: a building with 4 floors of 6 stages each, played in order. Each floor is a gym with its owner, a floor rule, and a boss match at the end. 5F shows as Under construction (공사중) once 4F is cleared.

| Floor | Gym | Owner (holds, boss) | Floor rule | AI levels |
|---|---|---|---|---|
| 1F | Neighborhood gym (동네 체육관) | 물렁범 | none | LV 1–4 |
| 2F | City gym (시립 체육관) | 펭뚱이 | fever from 15 s | LV 5–8 |
| 3F | Boxing gym (복싱장) | 그루 | combo bonus ×2 | LV 9–12 |
| 4F | National training center (국가대표 훈련장) | 곰탱이 | Excellent ×2 | LV 13–16 |

Every floor has the same order: fight · fight · hold (high plank) · fight · hold (chair) · boss.

| Stage kind | How it plays | ★ | ★★ | ★★★ |
|---|---|---|---|---|
| Fight | One exercise against an AI character at the stage's level | win | win + the stage's condition (at most N rejects, combo N, or N Excellent) | KO win |
| Hold | Hold the pose; the owner judges | time 1 | time 2 | time 3 (stage ends) |
| Boss | R1 push-ups, then R2 squats, against the owner. Losing R1 ends the match | win both | win both + N Excellent in total | KO both |

* **AI levels.** `ArcadeAiLevel` LV 1–16 go up with the stage order. LV 1 plays like the old 초보; each level adds one valid rep to both ends of the range (LV 1: 5–7, LV 16: 20–22), with fewer mistakes and more deep reps.
* **Hold timing** (`HoldTimeline`). Time runs only while the pose is held. A pose broken for 0.5 s gives a warning and pauses the time; held again for 0.6 s, the time runs again. The second warning ends the stage. Star times grow by floor (1F plank 15/20/30 s, 4F plank 30/45/60 s).
* **Progress.** `ArcadeProgress` keeps the most stars of each stage (0–3). A stage opens when the one before has a star, and replaying never loses stars. It is saved per account in secure storage as `{"v":1,"best":[24 numbers]}`.
* **Records.** Fights and boss rounds are saved as matches named like `STAGE 8 · 물렁범`, so they appear in 운동일지 and count for skill estimates. Holds are saved on the phone as `HoldRecord`s (newest 100) with their own report.

#### 2.3.7 Reports, the character's talk, and the archive

**Form report.** During a round `RepCounterViewModel` records a sample every 100 ms (depth, elbow angles, shoulder tilt, hip angle, and more), one `RepRecord` per judged rep, and a few stick-figure poses. No image is stored. At the end, the report is kept on the phone (`FileFormReportStore`, newest 20) and uploaded with the match (arcade) or under the online battle's `result_id`.

**Game report (`ResultScreen`).** Opens with a victory, defeat, or draw scene, then shows the result, both scores, a preview card (score, counted and rejected reps), and the entries to the character's talk and the detailed report. After a ranked online battle, the rank ladder shows the weekly rank change.

**Detailed report (`FeedbackScreen`).** `ReportMetrics` computes a form score from the measured axes. The relative weights are 0.30 for accuracy, 0.25 for depth, 0.20 for late-round form and 0.15 for left–right balance (push-ups only). It divides by the sum of the weights actually measured. Tempo is excluded from this score. It also shows counted reps, estimated kcal and lifted weight (body weight from settings, or 65 kg), highlights, and the trend over recent battles of the same account. `FormAnalyzer` supplies the findings.

**Character's talk (`CoachScreen`).** `CoachScript` builds every line by rules from the battle's numbers, never with a language model: last mission result → summary → pace → form → praise → a choice of two missions (or Decline (사양할래)). The user's character speaks; for a past battle, the character played in it. The previous-line control is available after the first line. On the closing page, 돌아가기 returns to the game report and 상세 리포트로 opens its detailed feedback. The chosen mission is stored per account and exercise (`GoalStore`) and shown before and during the next battle of that exercise.

**Exercise journal (운동일지, `HistoryScreen`).** The All tab (전체) summarizes a period (this week, month, all) for push-ups, squats, or holds. The Matches tab (경기) lists battles and holds by day, page by page; a row opens its report.

#### 2.3.8 Weekly rankings

`GET /api/matches/rankings/weekly` ranks this week's points by exercise. A week starts on Monday 00:00 KST.

| Result | Points |
|---|---|
| KO win | 10 |
| Other win (including the opponent leaving) | 5 |
| Draw | 3 |
| Loss | 1 |
| Loss by own forfeit or disconnect | 0 |

* Only main-queue online battles stored by the battle server count. Friend battles and battles the phone posts (arcade) never count.
* **Global** lists the top 50 plus the user's own row. **Friends** ranks the user and their friends with the same points.
* The database sums and ranks the points (window function), so a request reads only the top rows.

#### 2.3.9 REST API

Base URL `https://52.78.38.225/api`. Authenticated app requests use a bearer JWT (valid 30 days). Sign-up, log-in, Google log-in and health are public. Internal server routes use the separate loopback and shared-secret checks described below. Errors come as `{"detail": ...}`.

| Method | Path | Purpose |
|---|---|---|
| POST | `/auth/signup`, `/auth/login` | ID/password account → `{token, user}` |
| POST | `/auth/google` | `{id_token, nickname?}`. A new Google account without `nickname` gets 404 `signup_required` |
| GET | `/users/me` | Profile, bests per exercise, last match |
| POST | `/users/me/body` | Height and weight, with consent |
| GET, POST | `/matches` | History page (`limit`, `before` cursor) / save a match (idempotent by `client_id`) |
| GET | `/matches/stats` | Every battle of a period as compact points with issue codes, for 운동일지 |
| GET | `/matches/rankings/weekly` | `scope` (global, friends), `exercise` |
| GET | `/matches/{id}/feedback` | Stored form report |
| PUT | `/matches/feedback/{client_id}` | Upload a form report |
| GET | `/friends` | My code (`nickname#0042`), friends, requests, invites to me |
| POST | `/friends/requests`, `/friends/requests/{id}/accept`, `…/decline` | Friend requests by code |
| POST | `/friends/invites` | `{friend_id, exercise, character?}`; one pending invite per inviter, open for 1 minute |
| GET, POST | `/friends/invites/{id}`, `…/accept`, `…/decline`, `…/cancel` | Invite state and answers |
| POST | `/telemetry/events` | Batch of app events (tutorial, setup, matching) |
| POST | `/internal/battles/start`, `/internal/results`, `/internal/battles/void`, `/internal/battles/recover`, `/internal/skills`, `/internal/telemetry/battle` | Battle server only: loopback, `X-Results-Secret`, not forwarded by nginx |

#### 2.3.10 Implementation decisions

| Decision | Choice | Reason |
|---|---|---|
| Pose model | ML Kit `accurate` (not our own model) | Real-time on the phone with 33 landmarks. `base` misread a straight plank's hip; `accurate` costs 2–4 fps and stays above 15 fps. |
| Push-up verdict | Head-depth state machine + small MLPs + geometric rules | The state machine finds reps reliably from the front; the MLPs fix the cases rules missed (knee push-ups, partial reps). |
| Hold judging | Separate `HoldJudge` (reader + timeline), not a rep judge | A hold has time and warnings, not reps; sharing the timeline makes a new pose one reader and one bundle. |
| Arcade data | Dart constants checked against the design's JSON by a test | No parsing at run time and no server dependency; a typo fails CI. |
| Arcade progress | On the phone per account | Works offline and needs no server table; the cost is that it does not follow the account to another phone. |
| Simulated opponents | Server-side, at the nearest account's skill, after 10 s | Few concurrent players would otherwise wait forever; the phone needs no special flow. |
| Skill index | Built every 5 minutes, searched by binary search | Building is O(n log n) off the request path; a lookup is O(log n). 200 concurrent clients had a real-opponent wait p99 of 1.61 s on loopback. |
| Saving results | Idempotent `client_id` / `result_id` | A retry after a timeout never saves a battle twice. |
| History paging | Cursor (`before`) | A battle saved while scrolling does not shift the pages. |
| Character's talk | Rules, no language model | The same battle always gives the same lines; every line is testable; nothing leaves the phone. |
| Characters | Flat drawings from a bundled JSON rig, painted by Flutter | One drawing serves every screen; a character travels as a short id. |
| Voice guidance | Removed in Iteration 5 | No screen used it after phone testing; music and hit sounds stay. |

#### 2.3.11 Who owns what

Each owner reviews changes to their area. For work across components, agree on the battle protocol, REST endpoint or class interface first. Figures 3–6 show those boundaries.

| Area | Main components | Owner |
|---|---|---|
| Push-up and squat judging, pose setup, evaluation | `RepJudge`, `SquatRepJudge`, `SetupChecker`, the evaluation set | Sangwoo Hahn (with Hyunwoo Song for the push-up recordings) |
| Online setup, telemetry, reports, 운동일지 | `OnlineBattleSession` setup clocks, `Telemetry`, `ReportMetrics`, `HistoryViewModel`, body settings | Hyunwoo Song |
| Accounts, friends, matchmaking, rankings, server operations | Django apps, Google sign-in, `FriendRepository`, `SkillIndex`, `SimulatedPlayer`, weekly rankings, health check and backup | Jinyoung Park |
| Arcade, holds, UI design, characters | `ArcadeCatalog`, `ArcadeViewModel`, `HoldJudge`, arcade and hold screens, auth screens, tutorial, result scenes and rank ladder, report design, character's talk | Woohyun Song |
| Battle server core, protocol, integration | `BattleServer`, protocol document, socket isolation, integration verification | Sangwoo Hahn (PM in Iteration 5) |

**Iteration 5 contributions by owner, November 21–December 4**

* **Woohyun Song:** arcade art, stage rules, screens, high-plank and chair holds, the user's character in holds; sign-in screens; defeat and draw scenes; friend battle UI; tutorial (24 pages); rankings design and rank ladder; UI refresh; report redesign; coach back button; safety notice.
* **Jinyoung Park:** Google sign-in and body info; friends and friend battles; simulated opponents and skill matching, made-up nicknames; weekly rankings; matching load test; health check, off-host backup, failover rehearsal; clothing tip; app icon.
* **Hyunwoo Song:** implementation of P12 online setup timeout ([#86](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/86)). Hyunwoo was the sole worker on P12. Subsequent work included online setup, auto start, and per-player paused clocks; telemetry; game report and report entry; account-scoped report comparison; 운동일지 with hold reports; body settings; online end fixes; voice guidance removal.
* **Sangwoo Hahn (PM):** setup readiness; push-up depth grading and knee push-ups at 0 points; P10 protocol; ranking index; socket isolation; pose evaluation (P18); integration verification (P19); iteration report.

#### 2.3.12 Privacy, security, and operations

* **Privacy.** Camera frames, images, and audio never leave the phone. The network carries joint coordinates, rep events, scores, and form reports (numbers and stick-figure points). Height and weight are optional and stored only with consent. The six app telemetry events and the server battle-end event exclude joint coordinates. The beta study also excludes them from its exports.
* **Accounts.** Passwords are bcrypt hashes; Google accounts have no password and are checked against Google's keys. The JWT is kept in Android secure storage.
* **Transport and secrets.** The app uses only HTTPS and WSS. Server secrets live in an environment file, never in Git or the APK. `/internal/*` needs loopback, no forwarding header, and the shared secret.
* **December 12 server configuration.** After the evaluated beta, the team merged a change so that the HTTP listener returns 404 for API requests. The API uses HTTPS. [PR #147](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/147)
* **Trust.** The phone judges its own reps and the server trusts it; a modified app could send false reps (out of scope).
* **Operations.** systemd runs a health check every 30 s (only the failing service is restarted after 3 failures), an off-host SQLite backup every 12 h, and certificate renewal every 6 h. The restore was rehearsed on a temporary instance.

---

### 2.4 Design Patterns

The battle screen can switch exercises through `ExerciseRepJudge`. The view models can load data through a repository interface. The examples below show how the concrete judges, bot strategies, hold readers and repositories fulfill those contracts.

| Pattern | Where |
|---|---|
| **MVVM** | Every screen reads a `ChangeNotifier` view model; services and models do the work |
| **Strategy** | `BotPace` (2.4.1), `ExerciseRepJudge` (2.4.2), `HoldPoseReader` (2.4.3), `OpponentSource` |
| **Adapter** | `PushUpJudgeAdapter` (2.4.2) |
| **Repository** | `AuthRepository`, `UserRepository`, `FriendRepository`, `RankingsRepository`, and the stores (2.4.4) |
| **Observer** | `ChangeNotifier` + Provider for screens; `Stream<RepEvent>` from the counter to the battle |
| **State machine** | `RepPhase` (rep judge), `HoldState` (hold timeline), the battle server's match status (`preparing → scheduled → playing → finished · cancelled · void`) |
| **Sealed result types** | `ArcadeStage`, `ArcadeBattleOutcome`: `switch` must handle every case |
| **Idempotency key** | `client_id` / `result_id` and `rep_seq` make retries safe |

#### 2.4.1 Strategy: how an AI opponent plays (`BotPace`)

* **Where.** `models/bot_difficulty.dart` (`BotPace`, `BotDifficulty`), `models/arcade_ai_level.dart` (`ArcadeAiLevel`), `services/opponent/bot_opponent.dart` (`BotOpponent`), `viewmodels/arcade_viewmodel.dart` (`ArcadeMatchups.botOf`).
* **Problem.** The bot was written for the three AI 1v1 levels. The arcade needs 16 levels with their own numbers, but the same planning logic (rep timing, tiring, combos, deep reps).
* **Why this pattern.** A pace is only numbers, so `BotOpponent` takes any `BotPace` and plans the round the same way. Alternatives were a 16-way `switch` inside `BotOpponent`, or a second bot class; both would duplicate the planning code.
* **Benefit.** The arcade added no code to the bot. A level is tuned in one row, and tests can pass any pace.

```dart
abstract interface class BotPace {
  int get fewestValid;  int get mostValid;
  int get fewestRejected;  int get mostRejected;
  double get deepShare;  double get comboChance;
}

enum ArcadeAiLevel implements BotPace {
  lv1(1, 5, 7, 1, 3, 0, 0),
  // ...
  lv16(16, 20, 22, 0, 1, 0.4, 0.1);
}

// BotOpponent.planRound: the same plan for every pace
final validCount = fewestValid +
    random.nextInt(atPace(difficulty.mostValid) - fewestValid + 1);

// ArcadeMatchups.botOf: an arcade opponent brings its own pace
static BotOpponent botOf(Matchup matchup, {required double passDepth}) =>
    switch (matchup.opponent.pace) {
      final pace? => BotOpponent(passDepth: passDepth, difficulty: pace),
      null => BotOpponent.forMatchup(matchup, passDepth: passDepth),
    };
```

| Role | Component |
|---|---|
| Strategy interface | `BotPace` |
| Concrete strategies | `ArcadeAiLevel` (LV 1–16), `BotDifficulty` (older AI 1v1 levels) |
| Context | `BotOpponent` (plans and plays the round) |
| Client | `ArcadeMatchups.botOf` picks the pace from the stage |

#### 2.4.2 Adapter and Strategy: one judge interface for every exercise

* **Where.** `services/pose/exercise_judge.dart` (`ExerciseRepJudge`, `judgeFor`), `services/pose/push_up_judge_adapter.dart`, `services/pose/rep_judge.dart`, `services/pose/squat_rep_judge.dart`.
* **Problem.** `RepJudge` was built for push-ups only, with its own API (`updateWithPhoneTilt`, `config.bottomDepth`) and a tested behavior we did not want to touch. Squats needed a different judge, but the counter, game layer, and bot should not care which exercise runs.
* **Why this pattern.** An adapter wraps `RepJudge` behind the common interface without changing it, and also feeds it a fresh phone tilt with every frame. `judgeFor` picks the strategy per exercise. Rewriting `RepJudge` to the new interface would have risked the evaluated push-up behavior.
* **Benefit.** `RepCounterViewModel`, `BattleGame`, and `BotOpponent` read only `ExerciseRepJudge`. Adding an exercise means one judge and one setup rule.

```dart
abstract interface class ExerciseRepJudge {
  RepUpdate update(PoseFrame frame);
  void reset();
  void abandon();
  double get minLikelihood;
  double get passDepth;
}

ExerciseRepJudge judgeFor(ExerciseType exercise, {RepClock? clock}) =>
    switch (exercise) {
      ExerciseType.pushUp => PushUpJudgeAdapter(RepJudge.forBattle(clock: clock)),
      ExerciseType.squat => SquatRepJudge(clock: clock),
    };

class PushUpJudgeAdapter implements ExerciseRepJudge {
  final RepJudge judge;
  @override
  RepUpdate update(PoseFrame frame) =>
      judge.updateWithPhoneTilt(frame, _freshTilt());
  @override
  double get passDepth => judge.config.bottomDepth;
  // reset() and abandon() forget the last tilt, then call the judge
}
```

| Role | Component |
|---|---|
| Target interface | `ExerciseRepJudge` |
| Adaptee | `RepJudge` (push-up judge, unchanged) |
| Adapter | `PushUpJudgeAdapter` |
| Other concrete strategy | `SquatRepJudge` |
| Factory | `judgeFor(exercise)` |
| Client | `RepCounterViewModel` |

#### 2.4.3 Strategy with composition: hold judging

* **Where.** `services/pose/hold_judge.dart` (`HoldJudge`, `HoldTimeline`), `services/pose/hold_pose_definition.dart` (`HoldPoseReader`, `HoldPoseDefinition`), `services/pose/hold_poses.dart`, `high_plank_hold.dart`, `chair_hold.dart`.
* **Problem.** Two hold poses read the body very differently, but the timing rules (time only while held, warnings, pause and resume, two warnings end) must be exactly the same.
* **Why this pattern.** The part that differs is a `HoldPoseReader` strategy; the part that is the same is `HoldTimeline`. `HoldJudge` composes one of each. Inheritance (an abstract hold judge with two subclasses) would mix timing and reading in one class and make the timeline hard to test alone.
* **Benefit.** `HoldTimeline` is tested with synthetic readings and a fake clock. A new pose is one reader plus one `HoldPoseDefinition` registered in `HoldPoses.of`; the screen and the view model stay as they are.

```dart
abstract interface class HoldPoseReader {
  HoldReading read(PoseFrame frame, {required Duration at, bool counting});
}

abstract final class HoldPoses {
  static HoldPoseDefinition of(HoldPose pose) => switch (pose) {
    HoldPose.plank => highPlankHold,
    HoldPose.chair => chairHold,
  };
}

class HoldJudge {
  HoldJudge({required this.definition, required Duration endsAt})
    : _reader = definition.createReader(),
      _timeline = HoldTimeline(endsAt: endsAt, entry: definition.entry);

  HoldProgress frame(PoseFrame frame, Duration at) {
    if (!started || progress.ended) return progress;
    final reading = _reader.read(frame, at: at);
    return _timeline.update(reading, at);
  }
}
```

| Role | Component |
|---|---|
| Strategy interface | `HoldPoseReader` (`HoldGuideReader` adds guide lines) |
| Concrete strategies | `HighPlankReader`, `ChairHoldReader` |
| Shared algorithm | `HoldTimeline` |
| Context | `HoldJudge` |
| Factory / registry | `HoldPoses.of(pose)` returning a `HoldPoseDefinition` |
| Client | `HoldStageViewModel` |

#### 2.4.4 Repository: hiding where data lives

* **Where.** `services/auth/auth_repository.dart`, `services/user/user_repository.dart` and `server_user_repository.dart`, `services/friends/friend_repository.dart`, `services/rankings/rankings_repository.dart`, and the stores (`GoalStore`, `ArcadeProgressStore`, `FormReportStore`, `HoldRecordStore`, `CharacterStore`, …).
* **Problem.** View models need profiles, matches, friends, and progress, but should not know about HTTP, JSON, secure storage, files, or retry queues. Tests and demos must run without a server.
* **Why this pattern.** Each data source sits behind an interface. The app wires the server or secure-storage version in `main()`; tests pass `InMemory*` or `Memory*` versions. Calling `ApiClient` from view models would spread JSON parsing and error handling over every screen.
* **Benefit.** Offline handling (`ServerUserRepository` queues unsent saves), token expiry, and storage format changes stay in one class. Almost all view-model tests use in-memory repositories.

```dart
abstract interface class UserRepository {
  Future<UserProfile> fetchProfile();
  Future<void> saveMatch(MatchRecord record, {FormReport? report});
  Future<void> saveFeedback(String resultId, FormReport report);
  Future<MatchPage> fetchHistory({String? cursor, int limit = 20});
}

// main.dart: production wiring
GymRatsApp(
  authRepository: ServerAuthRepository(api: api, store: SecureTokenStore()),
  userRepository: ServerUserRepository(api: api, auth: auth),
  friendRepository: ServerFriendRepository(api: api),
  arcadeStore: SecureArcadeProgressStore(),
  // ...
);
```

| Role | Component |
|---|---|
| Repository interfaces | `AuthRepository`, `UserRepository`, `FriendRepository`, `RankingsRepository`, `*Store` |
| Server implementations | `ServerAuthRepository`, `ServerUserRepository`, `ServerFriendRepository`, `ServerRankingsRepository` (over `ApiClient`) |
| Local implementations | `Secure*Store`, `File*Store` |
| Test implementations | `InMemory*Repository`, `Memory*Store` |
| Clients | View models (`HomeViewModel`, `FriendsViewModel`, `ArcadeViewModel`, …) |

---

### 2.5 UI Design System

Every screen uses one set of colors, fonts, spacing, and corner radius, defined in `AppTheme` (`AppColors`, `AppFonts`, `AppSpacing`, `AppRadius`). The eight beta screen layouts appear in the [Iteration 5 wireframes](Requirements-and-Specifications#711-iteration-5-wireframes).

**Rules.**

1. Screens and widgets use only theme names. No raw `Color(0x…)`, `fontSize:`, or bare padding and radius numbers.
2. A text style may change only its color and weight.
3. A new color or size goes into the theme first, in its own pull request.
4. The design-token unit test reads the screen and widget files on its list and fails on a raw value.

**Colors (palette B, "highlighter" (형광펜)).** The app is light only. Text is always ink; color only fills.

| Name | Hex | Meaning |
|---|---|---|
| `background` · `card` · `cardHigh` | `#E6E9F0` · `#FFFFFF` · `#F3F5F9` | Page ground, cards, tiles inside cards |
| `textPrimary` / `ink` · `textSecondary` · `textMuted` | `#141A26` · `#4A5366` · `#586073` | Text, edges, icons |
| `accent` (lime) | `#C6FF3D` | The player, the main action, a counted rep |
| `opponent` (pink) | `#FF4F81` | The opponent; never errors |
| `warning` (amber) | `#FFB547` | Rejected rep, form problems, the mission sticker |
| `fever` (cyan) | `#3DE8FF` | Fever time |
| `danger` (red) | `#FF3B30` | Danger edge, setup to fix, a rep that earned nothing |
| `statusGood` (green) | `#1FC95B` | Only on the battle camera: setup right, rep counted |
| `arcadeBand`, `bossRole`, `arcadeTag`, `starOff`, `wip*` | various | Arcade map, boss cards, stars, the 공사중 floor |

**Fonts.**

| Name | Font | Use |
|---|---|---|
| `AppFonts.display` | Do Hyeon | Titles, menu items, stage bands, setup cues |
| `AppFonts.number` | Oxanium | Numbers and English (scores, GYMMOUSE logo) |
| `AppFonts.headline` | Black Han Sans | Korean headings |
| `AppFonts.body` | IBM Plex Sans KR | Everything else, and the fallback for Korean |

**Spacing and radius.** `AppSpacing` has 4, 8, 12, 16, 20, 24, 32, 48. `AppRadius` has `small` 12 (tiles, inputs), `card` 18 (cards, buttons), and `sheet` 24 (dialogs, bottom sheets). Tap targets are at least 48 × 48.

**Main components.**

* **Game-style pages** (Home, Play (게임 시작), Settings (환경설정), and Character (캐릭터)): `LobbyPage` with a header tag such as `01 / PLAY` and a slanted title.
* **Mode cards** (게임 시작): `ArcadePlayCard` for 온라인 대결 and 아케이드, `FriendBattleCard` for 친구와의 대전.
* **Battle stage:** `BattleArena` with the stage (HUD, health bar, characters, effect bands) on the upper half and the camera on the lower half; the setup cue board above the camera while setting up.
* **Arcade:** `ArcadeMap` (building cross-section), `ArcadeStageSheet`, `ArcadeResultFrame`, and `GymOwnerFigure` (owners in goggles).
* **Character's talk:** `CoachStage` with a dialog box, page dots, graphic cards, and mission buttons.
* **Highlighter:** `AppHighlight` puts color behind ink text (WIN on lime, LOSE on pink).

## 3. Document revision history<a name="12-document-revision-history"></a><a name="document-revision-history"></a><a name="1-document-revision-history"></a>

| Version | Date | Description |
| --- | --- | --- |
| Rev.3.5 | 2026-12-13 | Add the source layout, English UI labels, Google token verification and the post-beta HTTP configuration change. |
| Rev.3.4 | 2026-12-13 | Trace an online rep from camera to saved result and organize implementation references by development question. |
| Rev.3.3 | 2026-12-04 | 2.3.11: name the sole worker for P12, matching PR #86 and the corrected schedule. |
| Rev.3.2 | 2026-12-04 | Correct the online setup deadlines against the server code at 320f578 (60 s ready deadline until both setups open; 30 s per player while not green; cancel 90 s after both setups open); note that the app always sends `accept_virtual` in the main queue; correct the P12 owners in 2.3.11. |
| Rev.3.1 | 2026-12-04 | Clarify the report score weights, coach navigation, setup deadlines, data handling and release ownership against the implementation and meeting decisions. |
| **Rev.3.0** | **2026-12-04** | **Full rewrite for the Iteration 5 release (`main` at 320f578).** AI 1v1 replaced by the 24-stage arcade with hold stages; friend battles, Google sign-in, weekly rankings with the rank ladder, simulated opponents, telemetry, and the redesigned report and 운동일지 added. All figures redrawn from the current code: architecture, screen flow, three client class diagrams, backend, ER diagram, and battle sequence. Implementation details shortened; design patterns written in full (2.4). |
| Rev.2.11–2.13 | 2026-11-27 | Iteration 5 drafts: exercise journal, simulated opponents and the 10-second queue |
| Rev.2.6–2.10 | 2026-11-16 – 11-19 | Iteration 4: light theme, drawn characters, battle stage, game report, character's talk and missions, statistics, tutorial; figures redrawn |
| Rev.2.3–2.5 | 2026-11-03 – 11-09 | Iteration 3: shared game layer, squats, bot levels, battle game rules; readability fixes; project renamed from GymRats to GymMouse |
| Rev.2.1–2.2 | 2026-10-23 – 10-30 | Shared phone tilt monitor for setup and battle; safety warning before a match |
| Rev.2.0 | 2026-10-22 | Iteration 2: phones, Dart battle server, Django REST API and SQLite on AWS Lightsail; online battle protocol, rep judging, REST API, database |
| Rev.1.2 | 2026-10-10 | UI design system (colors, fonts, spacing, components) |
| Rev.1.1 | 2026-10-09 | UML class diagram of the Flutter client |
| Rev.1.0 | 2026-09-28 | Initial version |
