# Project: GymMouse — Real-Time 1v1 Exercise Battles

## Table of contents
* [1. Document Revision History](#1-document-revision-history)

* [2. System Design](#2-system-design)
> * [2.1 System Architecture](#21-system-architecture)
> * [2.2 Class Diagrams](#22-class-diagrams)
>> * [2.2.1 Frontend](#221-frontend)
>> * [2.2.2 Backend](#222-backend)
> * [2.3 Implementation Details](#23-implementation-details)
>> * [2.3.1 Online battle](#231-online-battle)
>> * [2.3.2 Rep judging (on-device AI module)](#232-rep-judging-on-device-ai-module)
>> * [2.3.3 Pose setup and phone placement](#233-pose-setup-and-phone-placement)
>> * [2.3.4 Battle against the AI](#234-battle-against-the-ai)
>> * [2.3.4a Battle game rules](#234a-battle-game-rules)
>> * [2.3.5 Form feedback](#235-form-feedback)
>> * [2.3.6 REST API](#236-rest-api)
>> * [2.3.7 Database](#237-database)
>> * [2.3.8 Characters](#238-characters)
>> * [2.3.8a Sound](#238a-sound)
>> * [2.3.8b Tutorial](#238b-tutorial)
>> * [2.3.9 Privacy, security, and latency](#239-privacy-security-and-latency)
>> * [2.3.10 Implementation decisions](#2310-implementation-decisions)
>> * [2.3.11 Who owns what](#2311-who-owns-what)
> * [2.4 Design Patterns](#24-design-patterns) (details in Iteration 5)
> * [2.5 UI Design System](#25-ui-design-system)

# 1. Document Revision History

|Version|Date|Description|
|-------|----|-----------|
|Rev.1.0|2026-09-28|Initial version|
|Rev.1.1|2026-10-09|Replaced the class diagram with a UML diagram of the Flutter client|
|Rev.1.2|2026-10-10|Added 2.5 UI Design System: colors, fonts, text sizes, spacing, corner radius, components, and the pose setup screen changes|
|Rev.2.0|2026-10-22|Iteration 2: new system architecture (phones, Dart battle server, Django REST API and SQLite on AWS Lightsail) with architectural decisions and external libraries; three class diagrams (client battle, client accounts and history, backend); rewrote 2.3 for the online battle protocol, rep judging, setup and phone placement, form feedback, REST API, database, avatars, security and ownership; listed the design patterns in use (2.4); marked what of 2.5 is in the code and what is still planned|
|Rev.2.1|2026-10-23|Setup and battle share one phone tilt monitor (PR #10), so a lean during the round is rejected (2.2.1, 2.3.3)|
|Rev.2.2|2026-10-30|Safety warning when a match is found (PR #15): `SafeWarningDialog` on `VersusScreen` and the `assets/images/` folder (2.2.1, 2.5.7, 2.5.9)|
|Rev.2.3|2026-11-03|Iteration 3 as merged: architecture figure and class diagrams updated; game layer shared by phone and server, squats and matching per exercise, bot levels, battle game rules, the three SOMA avatars and the 45° view, API and score columns, Iteration 3 owners, strategy and adapter patterns, fever and danger colors; the four push-up judge changes from the AI evaluation; revision rows in order, iteration wording taken out|
|Rev.2.4|2026-11-04|Readability (TA feedback): file paths, branch names, commit hashes and pull-request numbers taken out of the body; components named by class or role instead|
|Rev.2.5|2026-11-09|Project renamed from GymRats to GymMouse (code identifiers such as `GymRatsApp` unchanged)|
|Rev.2.6|2026-11-16|Iteration 4 as merged: architecture and libraries (2.1), frontend classes and screen flow (2.2.1), statistics view (2.2.2), character id in the protocol (2.3.1), push-up judge changes (2.3.2), silhouette setup with auto start (2.3.3), bot battle (2.3.4), squat feedback, game report and statistics (2.3.5), statistics endpoint and issue codes (2.3.6, 2.3.7), characters replace the avatars (2.3.8), sound (2.3.8a) and tutorial (2.3.8b) added, decisions and owners (2.3.10, 2.3.11), patterns (2.4), and the light palette B, fonts, radii, components and pose setup of the UI design system (2.5)|
|Rev.2.7|2026-11-18|As merged on 2026-11-17/18: short setup cue and status frame (`SetupHintShort`, 2.2.1, 2.3.3, 2.5.8), person-continuity check behind the build flag `S2_PERSON_GUARD`, off by default (2.2.1, 2.3.3), the character's talk after a battle with goals (`CoachScreen`, `CoachViewModel`, `CoachScript`, `GoalStore`, `FeedbackGoal`, the `coach_*` widgets) and the new `lib/utils/` folder (`korean_josa.dart`) in 2.2.1 and 2.3.5, screen flow ResultScreen → CoachScreen, decisions, owners and patterns (2.3.10, 2.3.11, 2.4), `statusGood`, `CoachText` and the token test list (2.5)|
|Rev.2.8|2026-11-18|As merged on 2026-11-18: the goal shown as a mission before, during and after the next battle (`goal_progress` with `GoalProgress`, `GoalTracker`, `readGoals`; `GoalSticker`, `GoalsOnce`, `BattleGoalChip`, `BattleFxGoalBand`, `CoachGoalResultCard`; 2.2.1, 2.3.5, 2.5), `FormReport.characterId` and `BattleViewModel(characterId:)` (2.2.1, 2.3.5), the setup cue board above the camera and no joint dots or skeleton on the battle camera (2.2.1, 2.3.3, 2.3.8, 2.5.4, 2.5.7, 2.5.8), the unified push-up knee evidence (`KneeFrameClassifier`, `KneeAttemptEvidence`) behind the build flag `PUSHUP_FRAME_KNEE`, off by default (2.2.1, 2.3.2), decisions, owners and the MVVM exception (2.3.10, 2.3.11, 2.4), `GoalText` (2.5.4)|
|Rev.2.9|2026-11-19|Consistency fixes before the Iteration 4 submission: owners (2.3.11: no avatar widgets, the PM of each iteration), the reason for SQLite (2.1), `danger` in the tutorial instead of the rules screen (2.5.2), and the redraw TODOs replaced by notes (Figures 1–3 and the architecture figure are from Iteration 3; their redraw and that of the wireframe screens 4-1 to 4-4 are planned in Iteration 5)|
|Rev.2.10|2026-11-19|Architecture and class diagrams (Figures 1 and 2) redrawn for Iteration 4 as on `main`: the architecture's phone tilt, game report and character's talk, statistics endpoint and Phone B's drawn character (2.1); Figure 1 with the setup on the battle stage, the current push-up and squat judges, the stage, setup guide and sound classes, goal tracking, `SetupHintShort` and the squat silhouette; Figure 2 with the home lobby, characters, game report, character's talk and missions, archive and statistics, settings and the on-device stores (2.2.1); `danger` uses in the battle, the character's talk and the mission chip (2.5.2); every figure linked to its full-size image|
|Rev.2.11|2026-11-27|Iteration 5 P13 approved design for the exercise journal, its in-tab summaries and on-device hold records (2.2.1, 2.3.5, 2.5.7).|
|Rev.2.12|2026-11-27|Approved P10 queue policy, simulated opponent selection and internal skills API (2.3.1, 2.3.6). Implementation tracked in PR #102.|
|Rev.2.13|2026-11-27|Updated the P10 design for a server-managed match, the 10-second queue wait and the internal result payload. Tracked in PR #102.|

# 2. System Design

## 2.1 System Architecture

GymMouse is a client–server system. Everything that touches the camera runs on the phone; the server only pairs players, relays small messages between them, scores the game, and stores accounts and results.

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/architecture/system-architecture.png"><img width="1000" alt="System architecture" src="images/architecture/system-architecture.png" /></a>
</p>

*Click a figure to open it at full size.*

Phone B sees A's drawn character, which attacks on A's judged reps; the pose keypoints are still relayed but not drawn (2.3.8).

| Part | Runs on | Does |
|---|---|---|
| App (Phone A and Phone B) | Android phone · Flutter · MVVM | Camera, ML Kit pose estimation, push-up and squat rep judging with the motion sensors, the pose setup on the battle screen, the game score of a bot battle, the AI rival at three levels, the drawn characters, music and hit sounds, the game report and form feedback after every match, the statistics, the tutorial |
| Battle server | AWS Lightsail · Dart | First-come-first-served matching per exercise, ready and start sync, relays rep events and pose keypoints between the two phones, keeps the clock, grades the reps into game points with the app's own game code, ends a KO, decides the result |
| REST API | AWS Lightsail · Django REST Framework | Sign-up and log-in (JWT), profile with the best per exercise, match history with game points, every battle of a period for the statistics, saved form feedback |
| Database | SQLite on the same server | Users, matches, form feedback, online battle status |

The phone talks to the server over two channels. Both go through nginx with HTTPS on one Lightsail instance in Seoul.

* **REST (HTTPS, `/api/`)** is request and response. The app sends its JWT in the `Authorization` header.
* **WebSocket (WSS, `/ws/v1/battle`)** is one connection that stays open from the lobby to the result. It carries rep events with their grade, the server's answer with combo, points and game score, and pose keypoints (at most 10 frames per second, up to 33 joints), never camera video or audio. The full message list is in the online battle protocol document in the repository (its last section for the score and fever fields).

The battle server also calls Django directly on the same machine (`127.0.0.1`). It checks each player's JWT with the `users/me` endpoint, and it saves the final result through the `internal/` endpoints, which only accept loopback requests with a shared secret. nginx does not forward `/api/internal/` from outside.

### Architectural decisions

| Decision | Why |
|---|---|
| Pose estimation and rep judging on the phone, not on the server | Camera video never leaves the phone, a rep is judged without waiting for the network, and the server needs no GPU. |
| WebSocket for the battle, REST for everything else | During a battle both phones push small messages to each other at any time. Accounts and history are plain request and response. |
| A separate Dart battle server next to Django | The battle server keeps sockets, timers and match state in memory, while Django stays a stateless REST API. Writing it in Dart lets it import the same message definitions as the app. |
| The server owns the clock and the score | Both phones start at the same server time and see the same final score, and a rep that arrives after the end does not count. The phone still decides whether a rep is valid, so this version does not protect against a modified app. |
| One game-scoring code for the phone and the server | The game layer (`BattleGame`, `GameRepScore`, `PlayerGameScore`) and `BattleRules` are pure Dart (no Flutter import). `BattleViewModel` scores a bot battle with them on the phone, and the battle server imports the same code, so both sides grade, combo, fever and KO the same way. The server build therefore packs the game layer and the rules with the server sources. Deploy order: Django (migrations) → battle server → app. |
| One judge interface for every exercise | `ExerciseRepJudge` (`update`, `reset`, `abandon`, `minLikelihood`, `passDepth`) with `judgeFor(exercise)`: the push-up judge through `PushUpJudgeAdapter`, the squat judge `SquatRepJudge`. The counter, the game layer and the bot read only the interface, so a third exercise needs a judge and a setup rule, nothing else. |
| SQLite | The team's tests and the in-class UAT have only a few players at once on one server (the server still uses SQLite in Iteration 4), and SQLite needs no separate database process. The database URL is a setting (`dj-database-url`), so it can move to PostgreSQL later. |
| MVVM with interfaces at the edges | Screens get their state from view models. Services sit behind interfaces (`UserRepository`, `AuthRepository`, `Matchmaker`, `OpponentSource` and the stores), so tests and offline versions swap the implementation without touching the screens. The online battle screen uses `OnlineBattleSession` directly, because the server owns that battle's clock and score. |

### External libraries

| Library | Used for |
|---|---|
| `camera` | Camera preview and the frame stream |
| `google_mlkit_pose_detection` | On-device pose estimation (33 landmarks) |
| `provider` | Handing repositories to screens and redrawing on view-model changes |
| `http` | REST calls (`ApiClient`) |
| `dart:io` `WebSocket` | Battle connection on the phone and on the battle server (no extra package) |
| `flutter_secure_storage` | Login token, the character choice, whether the rules were seen, and the 환경설정 switches, encrypted on the phone |
| `permission_handler` | Camera permission and the shortcut to Android settings |
| `flutter_tts` | The device's Korean text-to-speech for the voice guidance (behind `SpeechEngine`) |
| `just_audio` | Background music and the battle's sound effects (behind `MusicPlayer`) |
| `fl_chart` | Charts on the form feedback screen |
| `webview_flutter` | Still declared in the app manifest, but no code uses it since the drawn characters replaced the 3D avatars (the bundled three.js page and the models are gone); it is still to be removed from the manifest |
| (no other package) | The app manifest adds the audio and images asset folders; CI runs Flutter 3.47.5 / Dart 3.13.4 and Python 3.12 |
| Django, Django REST Framework, SimpleJWT, bcrypt, gunicorn, dj-database-url | REST API, JWT log-in, password hashing, app server, database URL setting |

---

## 2.2 Class Diagrams

The three figures show the main classes and the interfaces between them, so that two people can work on different boxes without breaking each other. Each figure lists key members only; the code is the full reference. Figures 1 and 2 as of 2026-11-19 and Figure 3 as of 2026-11-03; the draw.io sources are next to the images. The bullets under Figure 3 describe the code as of 2026-11-18 where the figure is older.

### 2.2.1 Frontend

**Figure 1. Battle, rep judging, and opponents**

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/client-battle.png"><img width="1150" alt="Class diagram: client battle" src="images/class-diagram/client-battle.png" /></a>
</p>

*Click a figure to open it at full size.*

The battle screens hold the pose setup and the round on one stage with one camera. Left out: `SetupScreen`, `MatchSetupScreen` and `SetupViewModel` (routes no screen opens; the pose setup demo uses `SetupScreen`) and `SquatDemoJudge` (no battle uses it). The game report, the character's talk and the form feedback screens are in Figure 2.

* During a battle, `RepCounterViewModel` owns the camera, ML Kit (`PoseEstimator`) and the judge, and both battle modes reuse it from the pose setup on: `BattleViewModel` (bot) and `OnlineBattleScreen` (online) run `SetupChecker` on the counter's own frames before the round, so the setup and the round share one camera and one `PhoneTiltMonitor` (`PhoneTiltMonitor.platform()`, because Android delivers the gravity stream to only one listener). `SetupScreen` and `MatchSetupScreen` with `SetupViewModel` are still registered as routes, but no screen of the app opens them; the pose setup demo uses `SetupScreen`.
* AI battle: `BattleScreen` creates `BattleViewModel`, which runs the setup (`BattlePhase.setup`, then `playing`), gets the other side's reps from `OpponentSource` (`BotOpponent`) and scores both sides.
* Online battle: `OnlineBattleScreen` drives `RepCounterViewModel` and `OnlineBattleSession` directly, because the server owns the clock and the score. Once the server's result is in, `onlineBattleResult()` turns the session into a `BattleResult` for `ResultScreen`.
* Battle stage: both battle screens draw one `BattleArena`: the fighting stage (`BattleStage`) on the upper half and the camera area (`BattleCameraArea` over `BattleCameraView`) on the lower half (2.3.8). The stage decides nothing; `BattleStageEvents` (bot) and `OnlineStageEvents` (online) turn the battle's state into its events, and `BattleStageController` keeps its clock.
* Changes to the judging rules stay inside `RepJudge` (and `SetupChecker` for setup). Screens only read `RepEvent` and `RejectReason`.
* Push-up knee evidence: `RepJudge` reads every frame with `KneeFrameClassifier` (in the pose metrics service; a `KneeFrameReading` of `KneeFrameState` touching, lifted or occluded) and follows each attempt with `KneeAttemptEvidence`; the reading is also in the judge's snapshot (`JudgeSnapshot.knee`, shown by the rep judge demo). It changes a verdict only with `RepJudge(useFrameKnee:)`, whose default is the build flag `PUSHUP_FRAME_KNEE` (false) (2.3.2).
* Game layer: `BattleGame` turns each `RepEvent` into a `GameRepScore` (`GameGrade` average / good / excellent, combo bonus, fever multiplier) and keeps a `PlayerGameScore` per side; `BattleRules` holds the numbers (2.3.4a). `BattleViewModel` runs it for a bot battle and ends the round on a KO through `RepCounterViewModel.finish()`; online, `OnlineBattleSession` only mirrors the server's `combo`, `points` and `game_score` and reads `fever_start_ms`, `ko_lead` and `average_points` from `match.found`. `RepCounterViewModel(exercise:, exerciseJudge:)` exposes `passDepth`, which the game and the bot use for the Excellent depth.
* Exercises: `ExerciseType.pushUp | squat` runs through the whole flow (`SetupChecker(exercise:)`, `RepCounterViewModel(exercise:)`, `BattleViewModel`, `OnlineLobbyScreen(exercise:)`, `FormReport.exercise`, `ResultScreen`, `FeedbackScreen`). Both battle modes take `judgeFor(exercise)`, so a squat battle, bot or online, is judged by `SquatRepJudge` (`passDepth` 0.75, 2.3.2).
* Bot levels: `BotDifficulty` (beginner / intermediate / expert, 2.3.4) is chosen on the AI 1v1 page (`AiSetupScreen`, kept in `HomeViewModel`) and travels as `BotMatchRequest(exercise, difficulty)` into `MatchingViewModel`, `Opponent.difficulty` and `BotOpponent.forMatchup(matchup, passDepth:)`; `ResultScreen.rematchOf` keeps both for 다시 대결.
* Tutorial: `HelpScreen` with `TutorialViewModel` (2.3.8b) is shown by `GymRatsApp` once after sign-up through `HelpViewModel` / `HelpGate` (`checking → rules → home`) backed by `RulesSeenStore` (`SecureRulesSeenStore` per account, `MemoryRulesSeenStore` in tests), and from '?' on home, 규칙 보기 and 게임 규칙 다시 보기 through the `/help` route.
* Safety warning: `VersusScreen` opens `SafeWarningDialog` before the pose setup of every match while 환경설정's 매 경기 안전 안내 is on, and only until it has been seen once while it is off (`SettingsViewModel.safetyNotice`); the setup button works once it has closed. Online, `OnlineLobbyScreen` passes `warningAutoClose` (5 s), so the warning never uses up the 60 s ready deadline (2.3.1). Back on the warning asks whether to leave, as back on the screen does.
* Sound: each battle screen keeps a `BattleSounds` fed by the stage (`onCue`) and its state (2.3.8a).
* Setup cue: `SetupHintShort` (model, with `SetupCueIcon` and `SetupCueState`) maps the `SetupStatus` of `SetupChecker` to two short lines, an icon and a state (right, fix, notice), plus three online-only cues. It decides nothing itself. Both battle screens pass it as `BattleArena.setupCue` / `BattleCameraArea.setupCue`; during the round the camera's status frame comes from `BattleFxFrame.cameraFrame` (`BattleFxCameraFrame`: good, average, rejected) (2.3.3). While setting up, `BattleArena` puts the cue's board above the camera, over the stage (`BattleArenaLayout.boardOrigin`, moved down by `setupShift` under a status bar; `BattleCameraArea.boardOffset`, `boardScale`), with the two `BattleFxReadyChip`s under it; `BattleStageHud.topOpacity` hides the names, the clock, the scores and the time bar until the countdown. `BattleCameraView` draws no joint dots or skeleton.
* Mission in the battle: both battle screens read the account's goal of the exercise once from `GoalStore` (read only) and follow it with `GoalTracker`. `BattleStageState.withGoal(GoalProgress)` shows `BattleGoalChip` under the valid counts, and the rep that first reaches the goal is sent as `BattleStageEvent.reachingGoal()` (`reachesGoal`), which brings `BattleFxGoalBand` ("미션 성공!") once. The game layer never reads the goal.
* Person-continuity check (off by default): `PersonContinuityGuard` in the pose estimator service watches the pose locked at the end of the setup. `RepCounterViewModel(enablePersonGuard:)` turns it on; its default is the build flag `S2_PERSON_GUARD` (false). While it asks for a check, the counter's state has `trackingPaused`, scoring and (online) the outgoing pose stop, and both battle screens show `PersonTrackingPauseNotice`, whose 확인 후 계속 calls `confirmTrackedPerson()` (2.3.3).

**Figure 2. Accounts, home, game report, character talk, and archive**

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/client-account.png"><img width="1150" alt="Class diagram: client accounts and history" src="images/class-diagram/client-account.png" /></a>
</p>

*Click a figure to open it at full size.*

The home lobby replaced the 홈 | 기록 tabs and the profile screen, and the characters replaced the avatar store. The four on-device stores (`RulesSeenStore`, `CharacterStore`, `SettingsStore`, `GoalStore`) share one box.

* `main()` creates the repositories and stores once and passes them to `GymRatsApp`, which hands `UserRepository`, `Matchmaker` and the form report store down with Provider and keeps four app-wide view models above the navigator: `AuthViewModel`, `HelpViewModel`, `SettingsViewModel` (the 환경설정 switches, kept in `SettingsStore`) and `CharacterViewModel` (the account's character, kept in `CharacterStore`). It also provides one `GoalStore` (`SecureGoalStore`) for the goals picked after a battle. Home opens only once the account's character has been read. Screens do not create repositories.
* **Home lobby.** `HomeShellScreen` now holds only `HomeScreen` (no tabs): the account's character exercising (`LobbyCharacter`) over four `LobbyMenuItem`s, 게임 시작, 캐릭터, 운동일지 and 환경설정 (journal name in the Iteration 5 design). The profile chip opens 환경설정 and '?' the tutorial. `HomeViewModel` keeps the profile, the AI 1v1 choice (push-ups against 중수 at first) and the latest battle's `BattleSetup` (from the saved match mode, older rows from the opponent's name) to play it again.
* **Screen flow.** `LoginScreen` → (sign-up) the tutorial once → home lobby. 게임 시작 (`PlayScreen`) shows two `BattleModeCard`s and the latest setup to play again in one tap.
  * 온라인 1v1 → `ExerciseSheet` → `/online-battle` (`OnlineLobbyScreen` searches at once) → `VersusScreen` → `SafeWarningDialog` (closes after 5 s) → `OnlineBattleScreen` (setup and battle on the stage) → 결과 보기 → `/result` → `/coach` or `/feedback`.
  * AI 1v1 → `AiSetupScreen` (exercise and RepBot's level, 대결 시작) → `/matching` → `/versus` → `SafeWarningDialog` → 자세 세팅 시작 → `/battle` (`BattleScreen`: setup and battle on the stage) → 결과 보기 → `/result` (`ResultScreen`, the game report; 다시 대결 starts a new search with the same level) → `/coach` (이야기 듣기 or 건너뛰기 on the character card) or `/feedback` (자세 기록 표로 보기).
  * Character's talk: `ResultScreen` builds a `CoachViewModel` for the report and passes it as the `/coach` route's argument; `CoachScreen` draws it with `CoachStage`, the parts in `coach_parts` (`CoachNameTag`, `CoachMarkedText`, `CoachPageDots`, `CoachChoiceButton`, `CoachFlagIcon`) and the cards in `coach_graphics` (`CoachGraphicCard`: score, pace, form, combo and goal cards, and `CoachGoalResultCard` for the last goal's result). 리포트로 or Back returns to the report. The report's `ResultCoachCard` and `ResultFeedbackLink` replace the earlier tip card.
  * Mission before the battle: `AiSetupScreen`, the online `ExerciseSheet` and `VersusScreen` read the account's goals once through the `GoalsOnce` mixin (`readGoals`, at most 300 ms; a slower read shows the screen without them) and never write them. The exercise card of a goal wears `GoalSticker` ("미션!", in `GoalStickerFrame`); AI 1v1 also shows the mission row, and `VersusScreen` the mission card in the rules card's place.
  * 캐릭터 (or the character itself) → `/character` (`CharacterSelectScreen`). 운동일지 → `/history` (`HistoryScreen`, Iteration 5 design). 전체 contains the period and exercise summary. 경기 lists records and opens the selected report. 환경설정 → `SettingsScreen` (닉네임, 캐릭터, 매 경기 안전 안내, 게임 규칙 다시 보기, 효과음, 음성 안내, 로그아웃). Back returns to home; closing a sheet stays on its page.
* Every REST call goes through `ApiClient` (the battle WebSocket is opened by `OnlineBattleSession`). `ServerAuthRepository` and `ServerUserRepository` turn JSON into models, so view models never see JSON. `ServerUserRepository` is also the statistics' `FeedbackStatsSource` (`GET /matches/stats`).
* A 401 from any request clears the saved token and returns the app to the log-in screen.
* **Coach classes.** Service: `CoachScript.build(CoachInput)` (a pure function; `CoachFacts`, `CoachVoice`, the steps `CoachSteps.lastGoal`, `summary`, `pace`, `form`, `praise` run as a list of `CoachTalkStep`s, `CoachGoals.suggest` giving two `GoalSuggestion`s, or `CoachGoals.afterCheck` after a last goal was checked, and the `CoachLine`s with their `CoachGraphic`s, among them `CoachGoalResultGraphic`), `GoalStore` (`SecureGoalStore`, `MemoryGoalStore` for tests) and `goal_progress` (`GoalProgress`: a battle's progress on a goal from its `RepRecord`s and the chip's words; `GoalTracker`; `readGoals`), all in the feedback services. Model: `FeedbackGoal` (exercise, `GoalKind` reps / later-half reps / at most N rejected / combo, target, baseline, title, when it was set, the character id and the form report it was set after). View model: `CoachViewModel` (`CoachPhase`, `CoachState`; `load`, `tap`, `skip`, `choose`). It reads the earlier battles through `FeedbackStatsSource` and their form reports through `UserRepository`, and the last goal from `GoalStore` (at most 2 s).
* **The record's character.** `FormReport.characterId` (optional; its JSON key is written only when set, and the server stores the report JSON as it is) is the user's character in that battle: `BattleViewModel(characterId:)` (also on `.bot`) puts it in the AI battle's report, and `OnlineBattleScreen` in the online one. `ResultScreen` and `CoachViewModel` use it, and the character chosen now for a report without it.
* **Utilities (new folder `lib/utils/`).** `korean_josa.dart` (`Josa`, `hasFinalConsonant`) picks the Korean particle (이/가, 은/는, 을/를, 과/와, 이었/였, 이야/야) by the last syllable; the coach script and its cards use it. It is pure Dart with no Flutter import.

### 2.2.2 Backend

**Figure 3. Django REST API, database, and battle server**

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/backend.png"><img width="1150" alt="Class diagram: backend" src="images/class-diagram/backend.png" /></a>
</p>

*Click a figure to open it at full size.*

* `Match` gained `my_score` and `opponent_score` (nullable, added by a migration), `exercise` may be `squat`, `reason` may be `ko`; `MeView` computes `bests` per exercise with `Max`. The battle server posts `exercise` and each player's `game_score` with the result.
* `Match` and `MatchFeedback` both belong to a `User` and are joined on `(user, client_id)`. For an online battle, the battle server writes one `Match` row per player with `client_id = result_id`, and the phone uploads the form report under the same id.
* `OnlineBattle` is written when a battle starts, so after a battle-server restart the lost battles are marked void instead of getting a guessed result.
* The battle server keeps matches in memory (`_Match`, `_Player`). It reaches Django only through `ApiAuthenticator` (JWT check) and `HttpResultStore` (results).
* `MatchStatsView` answers `GET /api/matches/stats` with every battle of a period as a compact point and its issue codes, for the statistics; `MatchSerializer` adds `is_online` (true when an `OnlineBattle` has the match's `client_id` as its `result_id`). No model changed. (Figure 3 is from Iteration 3 and has no `MatchStatsView`; Iteration 4 redraw planned in Iteration 5.)
* The battle server keeps the `avatar_id` a player sent (now a character id, optional) and passes it on as it came (2.3.1).

---

## 2.3 Implementation Details

### 2.3.1 Online battle

Two phones and the battle server follow the message sequence below. The full contract (fields, error codes, edge cases) is the online battle protocol document in the repository; change it there first, then in the code on both sides.

**Main queue (Iteration 5 P10 design).** Real players in the same exercise queue match immediately in arrival order. If an opted-in player is still waiting after 10 seconds, the server creates an online match with a simulated player and sends the usual `match.found`. Omitting `accept_virtual` or setting it to false keeps the player waiting for a real opponent. Friend searches wait for the specified friend. A valid `friend_id` combined with `accept_virtual: true` returns `INVALID_PAYLOAD`.

* **Choosing the opponent.** The battle server builds a `SkillIndex` in `server/lib/skill_matchmaker.dart` on startup and refreshes it every five minutes. Per account and exercise, it takes the median of up to five recent eligible battles. Time-limit finishes use the actual valid rep count. KO finishes with a known duration of at least 10 seconds use the count scaled to 30 seconds. Shorter KOs, KOs of unknown duration, and forfeits are excluded. A player with no history uses the exercise average, or 9 if there are no estimates. `SimulatedPlayer` in `server/lib/simulated_player.dart` selects the nearest other account, with the smaller numeric account ID breaking ties. With no candidate it uses RepBot. The rounded target is limited to 1–60 reps.
* **Online match and history.** The server controls the simulated player through setup, reps and the regular end-of-match rules. The app uses the standard online flow, displays the nickname without a label, and handles the result, archive and next search in that flow. Django saves the result for the real participant only. For telemetry, `battle_finished.kind` is `main`. A `sim-` player ID in `scores` identifies a simulated match. A pre-start cancellation with empty scores has no such identifier.
* **Delivery.** [Implementation #102](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/102) and [wire contract #103](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/103). Release the Django skills route and result serializer first (no database migration), then the battle server, then the app. Older battle servers reject the new join field.

<p align="center">
<a href="https://raw.githubusercontent.com/wiki/snuhcs-course/swpp-2026-project-team-04/images/class-diagram/online-battle-sequence.png"><img width="1150" alt="Online battle message sequence" src="images/class-diagram/online-battle-sequence.png" /></a>
</p>

*Click a figure to open it at full size.*

| Item | Value | Set in |
|---|---|---|
| Battle length | 30 s, timed by the server: 20 s base, then fever ×2 to the end | `BattleServer.durationMs`, `BattleRules.feverStart` |
| Start countdown | 3 s after both players are ready | `countdownMs` |
| Ready deadline | 60 s after `match.found`; otherwise `match.cancelled` (`ready_timeout`) | `readyTimeoutMs` |
| Reconnect grace | 10 s; the battle clock keeps running | `reconnectMs` |
| Heartbeat | The phone sends `session.ping` every 5 s; 15 s without any message from a player means disconnected | `heartbeatTimeoutMs` (15 s) |
| Phone reconnect | after 1 s, 2 s, then every 3 s, at most 10 tries | `OnlineBattleSession` |
| Pose frames | at most one per 100 ms per player (phone and server), up to 33 joints | both |
| Message size | at most 16 KiB | `BattleServer` |
| Control messages | at most 15 per second per player, else `RATE_LIMITED` | `BattleServer` |

Rules both sides rely on:

* **Identity:** the server takes the player id and nickname from the JWT, which it checks with Django's `users/me` endpoint on the same machine, never from a message. A second connection with the same account closes the first, so a player cannot match against himself.
* **Rep numbers:** `rep_seq` starts at 1 for each player in each match and counts valid and rejected reps. The server accepts only the next number. A repeated number with the same content gets the stored answer again (different content gets `REP_CONFLICT`). A gap gets `REP_OUT_OF_ORDER`, and the phone resends its unanswered reps in order. Scores are counted by the server; the phone never sends a score.
* **Exercise and grade:** `queue.join` carries `exercise` (`push_up` | `squat`) and players are paired only within the same exercise, first come first served; `match.found` and `match.snapshot` carry `exercise`, `fever_start_ms` (20000), `ko_lead` (100) and `average_points` (5), and the app turns the game UI on only when `fever_start_ms` is present. `rep.submit` may carry `grade` (`average` | `good` | `excellent`; `average` only with `valid: false` and `reason: insufficient_depth`, else `INVALID_PAYLOAD`; no grade on a valid rep means `good`). `rep.accepted` and `rep.updated` answer with `combo`, `points` and `game_score`. `avatar_id` in `queue.join` is optional and may be any short id (`^[a-z0-9_]{1,32}$`, else `INVALID_AVATAR`): it carries the player's character id (2.3.8), which the server passes on to the opponent without reading it; `battleReasons` adds `shallow_squat` and `stand_up_fully`.
* **Time:** the phone estimates the server clock with three `clock.sync` round trips and uses the fastest one. A rep counts only if the server receives it before `end_at_ms`.
* **Results:** the server ends the battle with `ko` as soon as one player leads by `ko_lead` points (a later `rep.submit` gets `INVALID_STATE`); at `time_up` the higher game score wins, then the higher valid-rep count, else a draw (`PlayerGameScore.compareTo`). Leaving after the start is a `forfeit` loss. Not coming back within 10 s is a `disconnect_timeout` loss. Both players gone, or a server restart, makes the battle `void`: no score is saved, and the battle is marked void in `OnlineBattle`. `match.finished.players[]` carries `game_score`, and the result posted to Django carries `exercise` and both `game_score`s.
* **Pose frames:** joint coordinates are divided by the camera image size (0 to 1 inside the frame; the server accepts −2 to 3), with depth and a likelihood per joint. The server checks them and relays them to the opponent only; it does not store them.

### 2.3.2 Rep judging (on-device AI module)

The pose model is Google ML Kit Pose Detection, used as it is (`accurate` model, stream mode, no retraining; the `base` model read a straight plank's hip at 127–139° where `accurate` reads 157–170°, at 23–25 instead of 27 fps). Our work is deciding which movement counts as one push-up or one squat.

**Pipeline:** `CameraService` frame → `PoseEstimator` (ML Kit; a frame that arrives while the previous one is still being processed is dropped) → `PoseFrame` with 33 landmarks → `RepJudge.update()` → `RepEvent` → `rejectIfPhoneMoved()` → `RepCounterViewModel.reps`.

**Measuring depth from the front.** The phone lies in front of the head, so the elbow angle barely changes and the hands often leave the frame at the bottom. Depth is therefore how far the nose drops below the top pose, measured in shoulder widths. A full push-up measured about 1.4 to 1.9 on test recordings. Depth, elbow angle and shoulder tilt are smoothed with an exponential moving average whose weight depends on the time between frames (time constant 65 ms), so the result does not depend on the frame rate. Landmarks with likelihood below 0.6 are ignored, and a body part that is not seen never rejects a rep.

**State machine** (`RepPhase`, thresholds in `RepJudgeConfig`):

| From | Condition | To |
|---|---|---|
| idle / lost | Elbows (average of both arms, or the one seen) at 155° or more for 0.25 s; the top pose is stored | up |
| up | Depth 0.35 or more | descending |
| descending | Depth 1.1 or more and the shoulders at least 0.68 shoulder widths below the top pose (`minShoulderDrop`: a head nod alone is not a bottom); or, since the AI evaluation, the elbows at 100° or less with the head at least 0.8 down (`deepElbowAngle`: one tester's normal reps bent the elbows to 68–89° while the head went down only 1.03–1.34; head-nod half reps read 103° or more) | bottom |
| descending | Back to depth 0.25 or less | up (rep closed, see below) |
| bottom | Back to depth 0.25 or less with straight arms: the arm average at 155° or more and, since the AI evaluation, the less extended arm at 172° or more in that frame (`lockoutArmAngle`; the average let one bent arm hide behind the other). Coming up short and going down again is `incompleteExtension` | up (rep closed) |
| any | No frame with the nose for more than 0.5 s, or an attempt longer than 12 s | lost or idle (attempt dropped) |

**How a rep is judged.** It depends on how the attempt ends. An attempt shorter than 100 ms is tracking noise and is dropped in every case.

* **Back to the top before the bottom:** dropped with no message if it never reached depth 0.8 (a nod, standing up), unless it was a small push-up ("Small dips" below); otherwise `insufficientDepth`, or `shouldersNotLevel` when the shoulder line stayed steeper than 15° with the elbows bent to 140° or less.
* **Down again after the bottom without straightening the arms** (rose above depth 0.6, then went down by 0.4): `incompleteExtension`, or `kneesDown` if the knees are down (rule below).
* **Back to the top with straight arms after the bottom:** the first matching row of the table below; with no match the rep is valid.

| Result | Rule | Message (online / AI battle) |
|---|---|---|
| `armsStraight` | Hips folded (the first or third `kneesDown` rule) and the elbows never went below 160° during the rep (cat pose) | Bend your arms / 팔을 굽혀서 내려요 |
| `kneesDown` | Knees next to the hands (−0.22 to 1.0 shoulder widths) in 3 frames in a row; or a kneeling bow (hips far behind the hands, `bowHipHandGap` −0.6, with the torso dropped at most 0.3 and the hips risen, `bowHipRise`); or shins lifted off the floor at the top (`maxShinLiftGap` −0.2); or, at the top, hips folded 20° more than the user's own plank (the median of the first three straight-arm plank frames; 25° until three are seen). The check before any plank is seen (155°, `defaultKneeHip`) is off since the AI evaluation: one frame latched normal reps whose planks read 160–162°. The bow line is −0.9 since the AI evaluation (`bowHipHandGap`; with the phone at 79–85° normal reps read −0.74). The old "hip angle below 110°" rule was removed | Knees up / 무릎을 바닥에서 떼요 |
| `notFloorPushUp` | At least 3 frames with the hips seen, and in all of them the torso upright (torso drop above 1.2), as in a wall push-up | Floor push-up / 바닥에서 푸시업해요 |
| `bellyDown` | At least 3 bottom frames with the hips seen, the lowest hip position at hand height (−0.05 to 0.45 shoulder widths), and the torso sagged at least 1.1 (`minBellyTorsoDrop`) | Hips up / 배를 바닥에서 떼요 |
| `shouldersNotLevel` | Shoulder line steeper than 15° (smoothed, so a one-frame spike is ignored) | Keep shoulders level / 어깨를 수평으로 맞춰요 |
| `phoneMoved` | Otherwise valid, but the rep closed while the phone was flagged as moved (2.3.3) | Hold the phone still / 폰을 고정해 주세요 |
| Valid | None of the above | +1 and a beep |

The messages for the first two cases are Go lower / 가슴을 더 내려요 (`insufficientDepth`) and Lock out your arms / 팔을 끝까지 펴요 (`incompleteExtension`).

A fast descent is not a reason to reject a rep; it appears in the form feedback instead (2.3.5). `RepJudge` no longer produces `tooFast`; it stays in `RejectReason` so that older records still parse.

`RepJudge` and `SetupChecker` are pure Dart with an injected clock, so the unit tests feed them synthetic frames.

**Changes to the default judge since the AI evaluation.** They name the reason of a rejected rep better or reject more cheats; only the calibrated verdict can also count a rep that the head-based path rejected.

* **Higher viewpoint:** when at least two straight-arm top frames with the hands below the shoulders show a torso drop of 0.60 or less on average (the phone looks down from higher, so the head travels less in the picture), every depth threshold of the state machine is multiplied by 0.64. A rep that reaches only this reduced bottom must also show both arms bend (the straighter one at 150° or less) and straighten again (the less extended one at 155° or more and at least 14° straighter than at the bottom); otherwise it closes as `armsStraight` (the arms never bent) or `insufficientDepth`.
* **Small dips:** a dip from the top that stays above depth 0.8 is no longer always silent. When the head went down at least 0.30 and the elbows bent at least 14° with the shoulders down and opened again by 14°, it is rejected (never counted) as `kneesDown` (knees on the floor with the hips folded, 3 frames in a row), `shouldersNotLevel` or `insufficientDepth`. A nod still says nothing.
* **Reason of a partial rep:** a small decision tree fitted on the development recordings may change a partial rep's `insufficientDepth` or `shouldersNotLevel` to `armsStraight`, `kneesDown` or `shouldersNotLevel`. It only renames the reason.
* **Joint-span check** (`PushupSpanDetector`, `PushupSpanArbiter`): both arms' shoulder–elbow–wrist chains, measured against the arms' own length, find a descent and recovery in the picture that the head-based path missed (a tilted view). Such a cycle becomes an extra rejected rep with a classified reason; it never adds a counted rep, and an overlapping head-based attempt has priority.
* **Phone angle:** `PushUpJudgeAdapter` gives the judge the phone's tilt from the gravity sensor with each frame (only a reading less than 1 s old, and none while the phone is flagged as moving). The span check weighs the arms' vertical travel against their reach by the phone's band, about 60° or about 80° (split at 70°, with hysteresis).
* **Calibrated verdict** (`calibratePushupPrimary`): when the head-based path closes a rep, statistics of the joint signals over that attempt go through a decision tree reduced from the development recordings. A rep rejected as `insufficientDepth`, `incompleteExtension` or `shouldersNotLevel` becomes valid only when the tree agrees and the whole return was seen: the elbows bent to 140° or less on average and opened by at least 20°, the weaker arm at 157° or more and locked out (172°) at the finish, the hands travelling, a plank-like torso, hips and knees at 140° or more, and the shoulder line at 13° or less. A valid rep is rejected only when the tree says so and a visible fault is seen (shoulders tilted 15° or more, knees down, the weaker arm under 160°, or a short travel with the elbows at 125° or more). The knee, belly, wall and phone-moved verdicts never go through it.

**Experimental paths (off by default).** Two build flags replace the push-up verdict with models trained on the development recordings: `PUSHUP_MLP` (a binary MLP with a knee MLP over wide rep proposals) and `PUSHUP_KNEE_FOREST` (the same MLP with a five-phase knee forest). The normal build uses neither.

**Unified knee evidence (build flag `PUSHUP_FRAME_KNEE`, off by default).** The knee decisions above each look at the knees in their own way. `KneeFrameClassifier` reads every frame once as touching, lifted or occluded: it needs all twelve shoulder-to-ankle joints, abstains on a frontal view with bent arms, and checks an ambiguous score of the existing knee forest (weights unchanged) with the image geometry of both sides. `KneeAttemptEvidence` confirms touching or lifted after three consecutive frames; one or two opposite frames and occluded frames keep the confirmed state, and a reset, an abandoned attempt, a change of image size or a camera gap clears it. With the flag on, the head-based path, the short-cycle and calibrated verdicts, the joint-span check and the optional MLP share this evidence: a rep is `kneesDown` only when the knees were confirmed touching before the descent and at the completion, and the older hip, shin and bow latches no longer reject on their own. With the flag off (the default) the judge is the one above; both modes return the frame's reading. On the frozen set the rule raised M1 and M3 but lowered M2 below 90% ([Testing Documentation 5.2](Testing-Documentation#52-results)), so it stays off until the supplemental set's labels are confirmed.

**Recorded cases.** The rep judge demo records a set as a `gymrats-pushup-case` v1 file (landmarks, phone tilt and gyroscope per frame, the live verdicts; never an image). The test fixtures hold 12 labelled sets replayed by the push-up error-case test (its 8 known errors are listed there and in the push-up error-case note in the repository), and the AI evaluation test set holds the frozen evaluation set of 32 cases with the metrics M1–M3 ([Testing Documentation 5](Testing-Documentation#5-ai-module-testing)).

**Exercise interface and the squat judge.** `ExerciseRepJudge` has `update(frame)`, `reset()`, `abandon()`, `minLikelihood` and `passDepth`; `judgeFor(ExerciseType)` returns `PushUpJudgeAdapter` (over `RepJudge`, `passDepth` = `bottomDepth` 1.1) or `SquatRepJudge`. The squat is judged from the front: depth = 1 − (thigh length now ÷ thigh length standing), so 0 is standing and 1.0 has the hips at knee height; `passDepth` 0.75, smoothing 65 ms and a 500 ms standing baseline as for push-ups; the reasons are `shallowSquat` (Sit lower / 엉덩이를 무릎 높이까지 내려요) and `standUpFully` (Stand up tall / 끝까지 일어나요). A squat `RepEvent` has no elbow angle, so a squat never earns Average points, and Excellent is `maxDepth ≥ 1.6 × 0.75 = 1.2`. Both battle modes now judge squats with `SquatRepJudge` (`SquatDemoJudge` is no longer used by the app), and its snapshot also gives the hip and knee heights it measured, which the battle draws as the squat height guide. The squat judge design note in the repository has the figures.

### 2.3.3 Pose setup and phone placement

`SetupChecker` decides when a player may start. Checks run in this order, and the first failure is the message on screen. The messages use the same words as the setup's voice lines (2.3.8a).

| Check | Rule (`SetupConfig`, `PhoneTiltMonitor`) | Message |
|---|---|---|
| Phone angle | Phone at 60° or more from flat, held for 0.4 s (gravity sensor) | 폰을 더 세워 주세요. |
| Phone still | Gyroscope under 0.4 rad/s, held for 0.4 s | 폰이 흔들리지 않게 두세요. |
| Someone in view | Any landmark with likelihood 0.6 or more, 3% inside the frame edge | 카메라 앞에 서 주세요. |
| Distance | Body box between 35% and 90% of the frame | 조금 뒤로 물러나 주세요. / 카메라에 조금 더 가까이 와 주세요. |
| Facing | Nose and both eyes seen, the eyes on opposite sides of the nose, and the nose within a quarter shoulder width of the shoulder midpoint | 카메라를 정면으로 봐 주세요. |
| Body parts | Head, both shoulders, elbows and hands visible | One or two parts named, e.g. 손이 화면에 안 보여요. / 손, 발목이 화면에 안 보여요.; three or more: 몸 전체가 화면에 보이게 해 주세요. |
| Push-up position | Both elbows at 155° or more; with hips seen, not upright (torso drop at most 1.5) | 팔을 펴고 푸시업 자세를 잡아 주세요. |
| Squat position | Head, shoulders, hips, knees and feet visible, standing upright (`SetupReason.notStanding`); the phone upright 2–3 m in front | 정면을 보고 똑바로 서 주세요. |

While the checks pass the line reads 그대로 잠시 유지하세요., and 준비 완료! once ready. All checks passing for 1.5 s makes the player ready; failing for 0.5 s clears it. There is no Start or ready button. In the AI battle the round starts by itself 3 s after ready (`SetupConfig.autoStartDelay`), with the stage counting 3, 2, 1, GO!; losing the pose stops the count. In the online battle the phone sends `match.ready` by itself after the same 3 s and takes it back if the pose is lost before the server has set the start; the server starts the battle when both players are ready.

**Silhouette guide.** The setup runs on the battle screen (2.5.8), with a guide over the camera and the picture outside it dimmed (`BattleGuideOverlay`).

* Push-up: `PoseSilhouetteGuide`, the outline of a push-up seen from the front (head, shoulders, straight arms with the hands near the lower edge). It shows `SetupChecker`'s ready state and does not measure alignment; the push-up setup is ready by the checks above.
* Squat: `StandingSilhouetteGuide`, a standing figure over the whole picture. `StandingSilhouetteAlignment` must also find the nose, both shoulders, hips, knees and ankles inside their regions of the figure (likelihood 0.6 or more) before the squat setup counts as ready; the outline then turns green. A squat setup that gets no new frame for 750 ms starts over.
* `SetupSilhouetteAlignment`, the push-up counterpart that checks the head, shoulders and hands against the outline, is used only by the stand-alone setup screen of the pose setup demo.
* A UAT build (build flag `UAT_PHONE_ANGLE`) also shows the phone's angle from the gravity sensor beside the guide (폰 각도: …°); the normal build does not.

**Short cue and status frame.** The setup's sentence above is not shown as text any more: `SetupHintShort` turns it into two short lines with an icon, large enough to read at about 2.5 m (squat) and 1 m (push-up). The sentence stays as the cue's screen-reader label and the voice line. Checks and judging are unchanged. The cue sits on a board above the camera, in the stage's top area (2.5.8), so it covers nothing of the user; the camera shows only the silhouette, the status frame, the progress bar and the two buttons, and no joint dots or skeleton.

| State | Cues (examples) | Frame |
|---|---|---|
| Right | 그대로 / 멈춰요 (with the hold bar), then 준비 / 완료! | green (`statusGood`) |
| Fix | 폰을 더 / 세워요, 폰을 / 고정해요, 카메라 / 앞으로, 한 걸음 / 뒤로, 조금 더 / 가까이, 정면을 / 봐요, 푸시업 / 자세로, 똑바로 / 서요; missing parts: 손이 / 안 보여요, 팔꿈치·손이 / 안 보여요, three or more or none named 몸 전체가 / 보이게; a squat outside the silhouette 실루엣에 / 맞춰요 | red (`danger`) |
| Online only | 상대를 / 기다려요 (green), the auto-ready count 그대로 / 멈춰요, reconnecting 연결 / 확인 중 (amber, no frame) | as given |

A different cue waits until the one shown has been up for 600 ms; a change to a right cue shows at once. From the countdown on, the frame is green during the countdown and for 700 ms after the user's counted rep, and amber (Average) or red (no points) while that rep's sign is up; the opponent's reps do not change it. While the person check below asks for a tap, no cue and no frame are shown.

**Person-continuity check (build flag `S2_PERSON_GUARD`, off by default).** ML Kit returns one pose with no identity, so when someone walks behind the player it can switch to that person. With the flag on, `PersonContinuityGuard` locks the pose at the end of the setup and compares each frame with it: a sudden jump of the shoulder position, a camera restart, or no pose for more than 750 ms drops the unfinished rep, pauses scoring and, online, stops sending the pose, until the player taps 확인 후 계속 with a fresh pose; the match clock keeps running and counted reps stay. A single-frame change of shoulder width with the shoulders in place is only withheld; one that lasts 200 ms also asks for the check. It is geometry, not identification: a similar person or a slow change can pass, and blurred video can trigger a pause. Replayed on nine real videos (2,751 frames), it withheld all 256 frames of the one clip where ML Kit switched to the person behind, and kept the three valid squats of the multi-person squat clip. It stays off by default until a two-person test on the phones.

When the round starts, `PhoneTiltMonitor.lock()` stores the angle; reopening the camera during the round keeps that lock. A lean of 10° or more from that angle, or a gyroscope reading of 1.2 rad/s or more, held for 0.4 s, flags the phone as moved, and a valid rep that closes while it is flagged becomes `phoneMoved`. The angle comes from the gravity sensor and the shaking from the gyroscope, because a gyroscope alone only reports how fast the phone turns. Both sensors are read by the app's Android activity (Kotlin) and sent over the `gymrats/gravity` event channel.

### 2.3.4 Battle against the AI

The AI battle runs entirely on the phone. `BotMatchmaker` "finds" the bot after 3 s. `BotOpponent.planRound()` plans the whole round at the start by the chosen level (`BotDifficulty`): gaps that widen towards the end (the bot tires), no rep in the first 2 s or the last 1.5 s, and a depth drawn from `passDepth` of the chosen exercise.

| Level | Valid reps | Rejected | Excellent share | Combo chance | Mean score (20 000 rounds) |
|---|---|---|---|---|---|
| 초보 (beginner) | 5–7 | 1–3 | 0 % | 0 | 76 |
| 중수 (intermediate) | 8–10 | 0–2 | 10 % | 0.08 | 123 |
| 고수 (expert) | 10–14 | 0–2 | 20 % | – | 174 (the Iteration 2 RepBot) |

The bot is RepBot; a match against it is saved under "AI 봇 · 초보" (중수, 고수), from which the report and the archive read its level. The setup and the 30-second round run on one `RepCounterViewModel`; `BattleViewModel` starts the round when the setup is ready, ends it 30 s later, and scores it with `BattleGame` (2.3.4a); a KO ends the round through `counter.finish()`. At the end `BattleViewModel` saves the match with `UserRepository.saveMatch()` (`POST /api/matches` with `my_score`, `opponent_score`, `outcome` and `reason`, a random `client_id` made on the phone, and the form report attached, for push-ups and squats alike) and keeps the report on the phone (`FormReportStore`).

### 2.3.4a Battle game rules

Defined in the battle rules note in the repository (Woohyun, decided 2026-10-28, Average added 2026-11-01) and coded in `BattleRules`; the same rules apply to the bot battle (scored on the phone) and the online battle (scored by the server).

| Item | Value | `BattleRules` |
|---|---|---|
| Round | 30 s = 20 s base + 10 s fever | `battleDuration`, `feverStart` 20 s |
| Good | a counted rep, 10 points | `goodPoints` |
| Excellent | a counted rep with `maxDepth ≥ 1.6 × passDepth` (push-up 1.76, squat 1.2), 15 points | `excellentPoints`, `excellentDepthRatio` |
| Average | a push-up rejected for depth whose elbows bent to 120° or less, 5 points, not a counted rep | `averagePoints`, `averageMaxElbowAngle` |
| Combo | +5 for a counted rep within 1.5 s of the previous counted rep; a rejected or Average rep breaks it | `comboBonus`, `comboWindow` |
| Fever | every point ×2 from 20 s to the end | `feverMultiplier` |
| Health bar | starts at 50:50, moves 0.5 percentage points per point of difference | `barShare()` |
| Danger | the screen edge flashes red while 60 or more points behind | `dangerLead` |
| KO | the round ends as soon as one player leads by 100 | `koLead` |
| Winner at time-up | game score, then counted reps, then draw | `PlayerGameScore.compareTo` |

Rep times are round elapsed times (`RepRecord.at`, `elapsed_ms`), not `RepEvent.at`. Rep points: (grade + combo) × fever, so Good 10 / 20, Good with combo 15 / 30, Excellent 15 / 30, Excellent with combo 20 / 40, Average 5 / 10. On screen the battle stage shows them (2.3.8): the health bar is the bar the two characters stand on, with "KO" under each end; fever is a cyan wash and the FEVER ×2 chip; danger is the red edge; a rep's grade is an EXCELLENT, GOOD or AVERAGE band (MISS for a rep that earns nothing), a combo the "N HIT" mark; a KO is the K.O. band.

### 2.3.5 Form feedback

While the battle runs, `RepCounterViewModel` records a `FormSample` every 100 ms (depth, both elbow angles, shoulder tilt, torso drop, hip angle, shoulder drop, elbow spread, hand span), up to 40 stick-figure poses of the reps, and up to 4 example poses for the findings. At the end `BattleViewModel` (AI battle) or `OnlineBattleScreen` (online battle, when it ends by `time_up` or `ko`) builds a `FormReport` with one `RepRecord` per judged rep, for push-ups and squats alike; the report names its `exercise` (a report saved before reads as a push-up), and a squat's depth is the share of the standing thigh; it also keeps the user's character in that battle (`characterId`). A KO shortens the report's round length to the whole seconds played. No image is ever stored.

`FormAnalyzer.analyze()` turns the report into findings by the rules of its exercise. A rule without enough data says nothing instead of guessing. For a push-up:

| Finding | Rule (`FormRules`) |
|---|---|
| Rejected reps | One finding per reject reason, with its count and a fix |
| Left–right imbalance | Mean difference between the two elbow angles above 15°, while the head is down (depth 0.6 or more), over at least 10 samples |
| Loss of depth late in the round | The second half of the valid reps 0.25 shoulder widths shallower than the first half, with at least 4 reps |
| Fast descent | At least 4 timed reps, and at least half of them reached the bottom in under 0.3 s (the reps still count) |
| Elbows flared | Mean elbow distance outside the shoulder above 0.85 shoulder widths, while the head is down |
| Hands wide | Mean wrist-to-wrist distance above 2.2 shoulder widths |
| Head leads the chest | While the shoulders drop at least 0.3 shoulder widths, the head drops on average 0.5 shoulder widths more than the shoulders, and by more than half the shoulder drop |
| Elbow angle (note) | The lowest and mean elbow angle seen, with at least 10 samples; it explains that depth is judged by the head |
| Good points | Accuracy of 90% or more (with at least 5 valid reps), even arms, or no issue at all |

A **squat** is judged on its rejected reps (`shallowSquat` 얕은 스쿼트, `standUpFully` 덜 일어남, `phoneMoved`) and on depth lost late in the round (the second half of the counted reps at least 0.15 of the standing thigh shallower than the first, `squatMaxDepthLoss`); the push-up rules on arms, hands and head stay quiet, since the arms do not carry a squat. Every issue has a stable code (`reject.<reason>`, `depth_loss`, `imbalance`, `fast_descent`, `elbow_flare`, `hand_width`, `head_lead`) and a count, which the report's summary carries as `issues` for the statistics.

**Game report.** After every battle `ResultScreen` (`ResultViewModel`) shows the report: how it ended (KO 승리, 판정승, 기권승, a loss or a draw), both scores and the user's reps, a personal-best card when the battle beat the earlier best of its exercise, this battle among the latest (at most 8) of the same exercise, and, when the battle has a form report, the character card (`ResultCoachCard`: the character, "이번 판 이야기해 줄게! 할 말이 N개 있어.", 이야기 듣기 and 건너뛰기) right under the score row with 자세 기록 표로 보기 (`ResultFeedbackLink`) under it. The victory scene (2.3.8) plays over it once. A battle opened from 기록보관소 (`ResultScreen.record`) shows the same report without the scene, with its form report from the server.

**The character's talk.** `CoachScreen` shows one line at a time in a dialog box (typed at 32 ms a letter; a tap shows the whole line, the next tap goes on), with a graphic card above the user's character. `CoachScript` builds every line by rules from the battle's numbers, never with a language model: (1) summary: counted reps, against the newest 5 earlier battles of the exercise played before this one (from the server; a failed load counts as a first battle); (2) pace, from 4 counted reps: faster or slower than usual, a later part 30% or more slower than its own start, or an even pace; (3) form: the biggest rejection with its short word, whether it came mostly in the later half, then its fix; (4) praise: a new longest combo, else the first good point; then the goal question. The goals are a record goal (two above this battle or the recent average) and a weak-point goal (later-half reps, at most N rejected, or a longer combo), plus 사양할래. `GoalStore` keeps one `FeedbackGoal` per account and exercise on the phone (secure storage key `gymrats.goal.<account>.<exercise>`) with the character id; 사양할래 clears it and Back saves nothing. The character's name and line ending come from the character id (RepBot or an unknown id talks as GYM마우스); a past report talks as the character played in it (`FormReport.characterId`), or the one chosen now for a report without it.

**Missions.** On screen a goal is called a mission (미션; the word 목표 was replaced after the UAT feedback; class names and stored keys keep "goal"). The saved goal is shown before and during the next battle of its exercise: a "미션!" sticker on the exercise's card (orange, shaking once every 2.5 s, still with reduced motion; AI 1v1 and the online sheet), on AI 1v1 the mission row and " · 미션 20회" in the summary line, on the match-found board "이번 판 미션!" with the character that gave it, and in the battle a chip under the valid counts from the countdown ("미션 12/20", "후반 미션 8" until half time; a rejection limit white, then red once over) with "미션 성공!" once on the rep that first reaches it. `GoalProgress` counts it from the battle's `RepRecord`s, the same records the report keeps, so the chip and the check after agree; the game's points never read it. In the next talk about that exercise, when its goal was set before the battle ended, the talk starts with `CoachSteps.lastGoal`: it recalls the mission, shows the result card (the mission's number beside this battle's, "성공!" or how many were missing), and the question then offers the same mission again, a step up or an easier one, and 사양할래 (`CoachGoals.afterCheck`). A goal set after the battle, or a read over 2 s, leaves the talk as before.

**Feedback screen.** `FeedbackScreen` shows what `FeedbackViewModel` made of the report (`FormFeedback`): the counts (인정, 무효, 평균 깊이), the findings with a short side-view clip of each fault (`FormFaultClip`), the depth over the round, a joint angle (the elbows for a push-up, the hip for a squat), the pace in six slices, and every judged rep. The chart sentences use the analyzer's own verdicts (`depthTrend`, `armBalance`), so the cards and the sentences never disagree.

**Statistics (Iteration 5 P13 design).** From Home, open 운동일지 and use the 전체 tab to view the summary by period and filter by 전체, 푸쉬업, 스쿼트 or 버티기. The summary appears in the journal itself. The 경기 tab opens individual records, and 성장 includes hold history. High-plank and chair-pose records, including hold time and warnings, stay on the phone. Completing an arcade hold does not create a server match record. `FeedbackStatsScreen` remains in the code for now, without a journal entry point.

**Where it is kept.** `FileFormReportStore` keeps the newest 20 reports as files on the phone. The report is also uploaded: with the match for an AI battle (`POST /api/matches`), or under the battle server's `result_id` for an online battle (`PUT /api/matches/feedback/{result_id}`). The server stores the report as JSON next to a short summary with the issue codes. Opening a past match loads the report from the server, with the phone's copy as the fallback.

If the server cannot be reached, `ServerUserRepository` keeps the unsent match or report in memory and retries before the next profile load, first history page, or save. Home shows how many matches are waiting. An entry the server rejects (4xx) is dropped, and the queue is lost if the app is closed.

### 2.3.6 REST API

Base URL `https://52.78.38.225/api`. Every request except sign-up, log-in and `/health` needs `Authorization: Bearer <JWT>`; a token is valid for 30 days. Errors come back as `{"detail": ...}`: 401 `invalid_token` for a missing or expired token, 422 with the field errors for invalid input.

| Method | Path | Body / query | Response |
|---|---|---|---|
| POST | `/auth/signup` | `nickname` (1–12), `login_id` (`^[a-z0-9_]{4,20}$`), `password` (8–64) | 201 `{token, user}`; 409 `login_id_taken` |
| POST | `/auth/login` | `login_id`, `password` | 200 `{token, user}`; 401 `invalid_credentials` (same answer for a wrong id or password) |
| GET | `/users/me` | – | `{id, login_id, nickname, best_reps, bests, last_match}`; `bests` is `{"push_up": {"score": 150, "reps": 20}, "squat": {...}}` with one entry per exercise played (score and reps may come from different battles); `best_reps` stays for older apps |
| GET | `/matches` | `limit` (1–50, default 20), `before` (cursor) | `{items: [match + has_feedback + feedback_summary], next_before}`, newest first; each match carries `my_score` and `opponent_score` (null for rows saved before the score columns existed) and `is_online`; 400 `invalid_cursor` for an unknown cursor |
| GET | `/matches/stats` | optional `exercise` (`push_up` or `squat`), optional `since` (a time with its time zone) | `{items: [{id, exercise, played_at, my_reps, my_score, outcome, reason, is_online, has_feedback, issues}]}`: every battle of the period, oldest first, not paged; `issues` is the stored summary's issue codes, or null |
| POST | `/matches` | `client_id`, `exercise` (`push_up` or `squat`), `opponent_name` (up to 40, e.g. "AI 봇 · 초보"), `my_reps`, `opponent_reps`, `played_at`, optional `my_score` and `opponent_score` (both or neither, 0–100000), optional `outcome` (`win`/`loss`/`draw`) and `reason` (`time_up`/`ko`), optional `feedback` | 201 created, 200 if the same `client_id` was already saved (safe to retry); 409 `online_result` for an online battle's id; 422 `both scores or neither`. Without `outcome` the server derives it from the reps |
| PUT | `/matches/feedback/{client_id}` | `summary` (optionally with `issues`: at most 30 issue codes, each a lowercase rule name or `reject.` and a reject reason, with a count 1–1000), `report` (at most 512 KB) | 201 or 200; 404 for a malformed `client_id` |
| GET | `/matches/{id}/feedback` | – | `{match_id, summary, report}`; 404 `not_found` |
| POST | `/internal/battles/start`, `/internal/results`, `/internal/battles/void`, `/internal/battles/recover` | battle server only, not under `/api`; `/internal/results` carries `exercise`, `reason` (may be `ko`) and each player's optional `game_score` (saved only when both players have it) | P10: `players[].simulated` defaults to false. Simulated players require a `sim-` hex ID and `true`; each result needs at least one real player. Only real participants receive individual history records. Called on `127.0.0.1:8000` with the shared secret in `X-Results-Secret` (no JWT); nginx returns 404 for `/api/internal/` |
| POST | `/internal/skills` (P10) | Battle server only, loopback and `X-Results-Secret`. Optional integer `limit` 1–10 (default 5). | `players[]` contains `player_id`, `display_name` and `recent` valid rep counts by exercise, newest first. The server uses these estimates to select and run the simulated player. The WebSocket client receives the usual match roster. |

### 2.3.7 Database

SQLite through the Django ORM, with the models in the Django accounts and matches apps; Figure 3 shows the tables.

* **User:** `login_id` is unique; the password is stored as a bcrypt hash (`BCryptSHA256PasswordHasher`).
* **Match:** one row per player per battle. `(user, client_id)` is unique, which makes saving idempotent. History reads by `(user, -played_at, -id)`, which has an index. A migration of 2026-11-02 adds `my_score` and `opponent_score` (`PositiveIntegerField`, null for rows saved before), `exercise` may be `squat`, and `reason` gains `ko`; nothing is backfilled.
* **MatchFeedback:** keyed like `Match` by `(user, client_id)` and joined on read, so the report may arrive before or after the match row.
* **OnlineBattle:** written as `active` at `match.start`. When the battle server restarts, it asks `/internal/battles/recover`, and the battles it lost become `void` instead of getting a guessed result.
* No table or migration changed since the score columns: `is_online` is worked out on reading from `OnlineBattle`, and the issue codes are kept inside the feedback summary's JSON.

### 2.3.8 Characters

The opponent is never shown from video. Each player picks one of five drawn characters, and RepBot is the bot's; the battle stage, home, the match-found board, the tutorial and the victory scene draw them. They replaced the 3D avatars, whose models and WebView renderer are gone, with the Profile screen.

* Six characters were drawn for this app by the team, with no third-party art: GYM마우스 (`mouse`, the default), 그루 (`kangaroo`), 곰탱이 (`bear`), 펭뚱이 (`penguin`), 물렁범 (`seal`) and RepBot (`bot`), which nobody picks. `CharacterRig` reads their shapes and five poses (idle, atk, hit, ko, win) from a bundled JSON rig, and `CharacterFigure` paints a character in a pose in its team color (lime for the user, pink for the opponent). Home's exercise motions and the victory scene are rigs of the same kind.
* 캐릭터 선택 (`CharacterSelectScreen`, `CharacterSelectViewModel`) saves the pick per account on the phone (`CharacterStore`); `CharacterViewModel` gives it to every screen.
* Online, the character id goes in `queue.join`'s `avatar_id` and comes back as the opponent's in `match.found`; an id nobody may pick, an older app's avatar id or none draws `mouse`. When an older server refuses the id (`INVALID_AVATAR`), the phone joins again as `avatar_01`.
* On the stage the characters do not follow anyone's joints: each judged rep is an attack. A rep that scores lands and the other character is hit; a rep that earns nothing is a swing that misses (MISS). A KO knocks the loser off the stage, and a player who left leaves a puff of smoke. The phones still send `pose.frame` and the server still relays it, but the battle screen does not draw it. The battle camera does not draw the user's own joint dots or skeleton either, in the setup or the round; it keeps the setup silhouettes and the squat height and push-up shoulder lines.
* **Victory scene.** When the report opens after a battle, `VictoryOverlay` plays once over it: a win (KO 승리, 판정승, 기권승) gets a cut-in with the user's character celebrating, a band and confetti, ending with the character on its seat beside the headline; a loss or a draw shows the character's frustration. A tap skips it; with reduced motion, and on a past battle's report, only the end look shows.

### 2.3.8a Sound

* `SoundServices` is the app's one set of sound: `SoundSettings` (the switches), `BackgroundMusic`, `SoundEffects` and `VoiceGuidance`, each behind an interface over its plugin (`MusicPlayer` on `just_audio`, `SpeechEngine` on `flutter_tts`), and silent under tests. A screen asks for its music through `SoundCues`; each battle screen keeps a `BattleSounds` fed by the stage. A failing player or voice is ignored.
* **Music** (`MusicCue`, CC0 tracks): the menu theme on home, its pages and the tutorial; a laid-back track while setting up and waiting for the opponent; the battle track from the round's start, played 1.25 times faster in fever; a win or lose jingle at the end. Tracks fade into each other, and the battle music plays at half volume so the hits stand out.
* **Hit sounds** (`SoundEffect`): each of the user's reps sounds by its result (Good one punch, Excellent a one-two punch, Average a light hit, a rep that earns nothing a low buzz), a gong marks a KO, and an alarm loops while the user is 60 or more points behind. The opponent's reps make no sound, and the old rep beep stays quiet in the battle.
* **Voice guidance** (`VoiceGuidanceService`, `VoiceCue`, `VoiceCueTable`): Korean lines for the setup hints (the words of 2.3.3), the 셋 / 둘 / 하나 countdown and the battle's moments (시작!, 피버 타임!, 케이오!, 승리!, …), each said once per change and never in the background. In the merged app no screen passes a voice line: the battle has no voice, and the setup's spoken hints were dropped after testing on the phones.
* 환경설정's 효과음 switch turns the music and the effects on or off, and 음성 안내 the voice guidance. Both are saved on the phone (`SettingsStore`), and the sound stays silent until they have been read.

### 2.3.8b Tutorial

`HelpScreen` with `TutorialViewModel` replaces the three-page rules screen. It opens once after sign-up (through `HelpViewModel`, `HelpGate` and `RulesSeenStore`; 건너뛰기 or 완료 ends it) and from '?' on home, 규칙 보기 on 게임 시작 and 게임 규칙 다시 보기 in 환경설정. One page is about the game; then come every push-up page and every squat page in the order a battle goes (`TutorialStep`: intro, setup, battle, excellent, good, average for push-ups only, fail, combo, fever, ko, report), turned by swiping, 이전 / 다음 or the 푸시업 | 스쿼트 tabs. Each page has one picture (RepBot doing the exercise, or a small copy of the battle screen with the characters) and one or two lines whose numbers come from `BattleRules`. It plays the menu music.

### 2.3.9 Privacy, security, and latency

* **Privacy:** camera frames, images and audio never leave the phone. The network carries joint coordinates, rep events, scores and the form report (numbers and stick-figure points).
* **Transport:** the app uses only HTTPS and WSS with an IP-address certificate; Android blocks plain HTTP for the app. nginx still answers `/api/` on plain HTTP (port 80) for older test builds. A systemd timer runs `certbot renew` every 6 hours, and the certificate is renewed when it is due.
* **Accounts:** passwords are bcrypt hashes on the server and are never stored on the phone. The JWT is stored with `flutter_secure_storage` (Android Keystore). A 401 clears it and returns to the log-in screen.
* **Server secrets:** live in an environment file in the server's deploy folder, never in Git or the APK. Django's `/internal/*` endpoints need a loopback request, no forwarding header, and the shared secret; nginx returns 404 for `/api/internal/` from outside.
* **Trust:** the phone judges its own reps, and the server trusts that judgment. A modified app could send false reps; preventing that is not in scope for this version.
* **Latency:** a rep is judged on the phone, so the player's own count does not wait for the network. Only small JSON messages cross the network, and the receiving phone keeps only the newest pose frame, so a slow link drops frames instead of building up delay.

### 2.3.10 Implementation decisions

| Decision | Choice | Reason |
|---|---|---|
| Pose model | Google ML Kit Pose Detection (not our own model) | Runs on the phone in real time and gives 33 landmarks; the team's effort goes into the judging rules. |
| Characters | Flat drawings from a JSON rig, painted by Flutter (no 3D models, no WebView) | One drawing serves the stage, home, the selection screen, the tutorial and the victory scene; nothing is loaded at run time, and a character travels as a short id. |
| Battle socket | `dart:io` WebSocket on both sides (no extra package) | The server and the app share the same protocol definitions. |
| Phone sensors | Own Kotlin event channel in the Android activity | Only gravity and gyroscope values are needed, at the rate the judge reads them. |
| Saving results | Idempotent `client_id` / `result_id` | A retried request after a timeout never saves a battle twice. |
| History paging | Cursor (`before` = last id), not page numbers | A new battle saved while scrolling does not shift the pages. |
| Online scores | Counted by the server | Both phones end with the same result. |
| Pose model | ML Kit `accurate` instead of `base` | The base model misread a straight plank's hip angle (127–139°) and rejected normal reps as knees down; `accurate` costs about 2–4 fps and stays above the 15 fps requirement. |
| Game scoring code | One pure-Dart library used by the phone and the battle server | A bot battle and an online battle must give the same points for the same reps; copying the rules into the server would drift. |
| Bot plan | The whole round is planned at the start from the chosen level | The bot's pace, mistakes and combos are reproducible for a seed, which keeps the three levels testable and fair. |
| Matching per exercise | One queue per exercise, first come first served | A push-up player must never be paired with a squat player; a shared queue with a filter would starve the rarer exercise. |
| Personal best | Computed by the server from the saved matches (`bests`) | No extra table to keep in sync; old rows without points fall back to reps. |
| Pose setup | On the battle screen, on the round's own camera, starting by itself | The setup and the round share one camera and one tilt monitor, so nothing is reopened when the round starts; no button to press (team decision 2026-11-15). |
| Sound | Device TTS and `just_audio`, each behind an interface | Tests and screens never reach the plugins, and a missing voice or effect never stops the battle. |
| Statistics | Computed on the phone from one compact list per period (`GET /matches/stats`) | Switching the period or the exercise needs no request, and the server keeps no extra table. |
| Character's talk | Lines built by a rule function from the battle's numbers, no language model | The same battle always gives the same lines, every line is testable, and nothing leaves the phone for it. |
| Goal storage | On the phone per account and exercise (`GoalStore`), earlier battles from the server | A shared phone keeps each account's goal apart; the server needs no new table. |
| Person check | Behind a build flag, off by default | It cannot identify people and can pause on blurred video; it is turned on only after a two-person test on the phones. |
| Mission display | The screens read the saved goal once (read only) and count it from the battle's rep records | The mission only shows progress; it can never change a battle's points, and a slow read never holds up a screen. |
| Unified knee rule | Behind a build flag, off by default | On the frozen set it raised M1 and M3 but lowered M2 below 90%, and the new set has no confirmed labels yet. |

### 2.3.11 Who owns what

The owner reviews changes to their area, and a change across areas goes through the interface between them (the protocol document, the REST API above, or the interfaces in Figures 1 and 2).

| Area | Main components | Owner (as planned) |
|---|---|---|
| Rep judging, setup, phone placement, form feedback, 30-second rounds | Pose services (`CameraService`, `PoseEstimator`, `RepJudge`, `SetupChecker`), `PhoneTiltMonitor`, `FormAnalyzer` and the form report store, `RepCounterViewModel` | Hyunwoo Song |
| Accounts, match history, saved feedback (app and Django) | `AuthRepository`, `UserRepository`, `ApiClient`; the Django accounts and matches apps; the API service and its nginx site configuration | Jinyoung Park |
| Matching, battle server, online battle UI, avatars (until Iteration 4), HTTPS | `OnlineBattleSession`, `Matchmaker`, the shared battle protocol definitions, the battle server, the avatar widgets (removed in Iteration 4, when the drawn characters of 2.3.8 replaced the avatars), the battle service deployment (nginx HTTPS, certificate renewal) | Sangwoo Hahn |
| AWS server, wiki documents, wireframe, test plan | The Lightsail instance, the wiki | Woohyun Song (PM in Iteration 2); the PMs of Iterations 3 and 4 (Jinyoung Park, Hyunwoo Song) kept the wiki documents |

Owners of the work merged by 2026-11-03: Woohyun Song — battle rules, safety warning, battle game, Average, rules screen, bot levels, score history, Home; Sangwoo Hahn — squat design and judge, squat battles and matching per exercise, SOMA avatars, opponent view; Hyunwoo Song — push-up recordings and judge accuracy; Jinyoung Park (PM) — CI, the AI evaluation plan and set, merges, server deploys and these documents. Cross-owner edits were agreed in the pull requests (e.g. the battle game change touched the Django matches app, and the score history change the accounts views).

Owners of the work merged by 2026-11-16: Woohyun Song — home lobby, battle stage, characters, the report, archive and form feedback screens, victory scene; Jinyoung Park — voice guidance, BGM and hit sounds, statistics, squat form feedback, tutorial, Codex review setup; Sangwoo Hahn — silhouette setup, push-up judge, squat judge, UAT phone angle (a person-behind prototype was not merged); Hyunwoo Song (PM) — plan, merges, UAT.

Owners of the work merged by 2026-11-18: Sangwoo Hahn — person-continuity check and unified knee evidence (both off by default), the supplemental evaluation set; Woohyun Song — setup and battle cues readable from a distance, the character's talk and goals after a battle, the mission before, during and after the next battle, the setup cue board above the camera; Hyunwoo Song (PM) — merges.

---

## 2.4 Design Patterns

The full write-up, with code and the reasons for each choice, comes in Iteration 5. Patterns already in the code:

* **MVVM:** screens show state and forward taps; view models (`ChangeNotifier`) hold the state; services and models do the work. The exceptions are `OnlineBattleScreen`, which also builds and uploads its form report, and the AI 1v1, online exercise sheet, match-found and both battle screens, which read `GoalStore` themselves (read only, once per screen; a candidate to move into a view model).
* **Repository:** `AuthRepository` and `UserRepository` hide where data lives (server or memory) from the view models.
* **Strategy through interfaces:** `OpponentSource`, `Matchmaker`, `FormReportStore`, `TokenStore`, `CharacterStore`, `RulesSeenStore`, `SettingsStore`, `GoalStore`, `FeedbackStatsSource`, the sound interfaces (`SpeechEngine`, `MusicPlayer`, `VoiceGuidance`, `BackgroundMusic`, `SoundEffects`) and, on the server, `BattleResultStore` each have a production implementation and a test or offline one. `ExerciseRepJudge` with `judgeFor(exercise)` chooses the judge per exercise, `BotDifficulty` chooses the bot's plan, and `CoachScript.build` takes its talk as a list of steps (`CoachTalkStep`).
* **Adapter:** `PushUpJudgeAdapter` wraps the existing `RepJudge` behind `ExerciseRepJudge` without changing it (candidate for the Iteration 5 write-up, with the strategy above).
* **Observer:** view models notify screens through `ChangeNotifier` and Provider; reps flow as a `Stream<RepEvent>`.
* **State machine:** `RepJudge` (`RepPhase`) and the battle server's match status (`preparing → scheduled → playing → finished | cancelled | void`).

---

## 2.5 UI Design System

Every screen uses one set of colors, fonts, text sizes, spacing, and corner radius. The source of truth in code is the app theme (`AppTheme` with `AppColors`, `AppFonts`, `AppSpacing` and `AppRadius`). The wireframe in [Requirements 7](Requirements-and-Specifications#7-user-interface-requirements) shows where things go on each screen; this section says which color, font, size, and spacing to use. When the two disagree, this section wins and the wireframe is updated.

**Status (2026-11-16).** In the code: the light palette B (2.5.2), the fonts (2.5.3), `AppSpacing`, `AppRadius`, the card, input and switch themes, named text styles for the redesigned screens (2.5.4), and the pose setup on the battle screen (2.5.8); the token test covers the redesigned screens and widgets (2.5.9). Not yet in the code: the text size scale (2.5.4), and the token test for the battle, online battle, match-found, matching and online lobby screens (2.5.9).

### 2.5.1 Rules

1. In screens and widgets, use only the names from the app theme: `AppColors`, `AppFonts`, the text styles of `Theme.of(context).textTheme`, `AppSpacing`, and `AppRadius`.
2. Do not write raw values there: no `Color(0x…)`, no `Colors.*` except `Colors.transparent`, no `fontSize:`, and no bare numbers for padding, gaps, or corner radius.
3. A text style may change only its color and weight, e.g. `text.bodyLarge?.copyWith(color: AppColors.textSecondary)`. A big number may also add its glow shadow.
4. Transparency comes from a color name: `AppColors.background.withValues(alpha: 0.6)`.
5. Need something new, such as another color or size? Add it to the app theme in its own pull request with the PM as reviewer, then use it.
6. The demo entry points are for manual testing and are exempt.

### 2.5.2 Colors

The app is light only (`AppTheme.light`, whatever the system setting; `AppTheme.dark` is the same theme under its old name) and uses palette B ("형광펜"): text is ink, and color only fills.

| Name | Hex | Use |
|------|-----|-----|
| `AppColors.background` | `#E6E9F0` | The light gray ground of every screen |
| `AppColors.card` | `#FFFFFF` | White cards, sheets, dialogs, buttons and input fields |
| `AppColors.cardHigh` | `#F3F5F9` | A step off `card`: tiles and fields inside a white card or sheet |
| `AppColors.border` | `#D5DAE3` | Card borders, dividers, empty tracks, the switch's off track |
| `AppColors.textPrimary` | `#141A26` | Main text (ink) |
| `AppColors.textSecondary` | `#4A5366` | Supporting text |
| `AppColors.textMuted` | `#586073` | Tags, hints, placeholders |
| `AppColors.ink` | `#141A26` | Edges and icons on a color fill, drawings on a band, dark fills such as the 대결 시작 button |
| `AppColors.onInk` | `#FFFFFF` | Text on an `ink` fill: the one exception to ink text |
| `AppColors.line` | `#586073` | Lines, icons, rings and outlines that are not text |
| `AppColors.accent` | `#C6FF3D` | Lime fill. The player ("me"), the main action, a counted rep, the ready state |
| `AppColors.accentDeep` | `#B4EC2C` | The slanted half of a lime band |
| `AppColors.opponent` | `#FF4F81` | Pink fill. The opponent and the AI |
| `AppColors.opponentDeep` | `#F23E72` | The slanted half of a pink band |
| `AppColors.selectedFill` | `#F6FFE6` | Behind a chosen option, with an `ink` edge |
| `AppColors.warning` | `#FFB547` | Amber fill. A rejected rep, "needs improvement", the last 5 seconds of a battle, form errors, camera and permission problems, and the mission's sticker and tags |
| `AppColors.fever` | `#3DE8FF` | Cyan fill. The clock and the time bar during fever (until the last 5 seconds), the fever chip, the stage's fever wash |
| `AppColors.danger` | `#FF3B30` | Red fill. The battle's danger edge; on the battle screen also the sign of a rep that earned nothing, the camera's frame for a setup to fix or a rejected rep, and the setup cue's box when the setup is wrong; the mission chip once a rejects limit is passed; the reject word and the rejected reps' marks on the form card of the character's talk; the FAIL label and mark in the tutorial; and the matching radar's blips |
| `AppColors.facetLight`, `facetDark` | `#EEF0F5`, `#DCE0E8` | The lobby's two slanted backdrop facets; `facetDark` is also a page's faint name behind it |
| `AppColors.inactive` | `#A9B0BE` | Quiet marks that only fill: the report's bars of earlier battles, a chart's days still to come |
| `AppColors.chartBar` | `#8A93A5` | A chart's past values beside the one in ink |
| `AppColors.pictogramFloor` | `#B9C0CC` | The floor line in the battle's reject pictograms |
| `AppColors.setupGuideScrim` | black at 45% | The picture outside the setup's silhouette guide |
| `AppColors.statusGood` | `#1FC95B` | Status green on the battle's camera: the status frame, the setup cue's icon box and hold bar when the setup is right or a rep counted, the hip and shoulder lines at the bottom of a rep, and both setup silhouettes once the pose fits. A fill or a line, never text. It replaces `squatGuideReady` |

`RepBotColors` are RepBot's own grays for its drawing, the same in any theme.

* Text is always ink (`textPrimary`, or `textSecondary` / `textMuted`), also on a color. Lime, pink, amber, cyan and red only fill, with ink text on them (`AppHighlight`, 2.5.7), and a mark told apart by its color is a colored fill with an ink edge.
* Lime always means the player or the next action. Pink always means the opponent (a LOSE band too) and is never used for errors.
* Green (`statusGood`) is used only on the battle's camera (the status frame, the setup cue's box and bar, the lines at the bottom of a rep, a fitted silhouette). Form and connection problems in the rest of the app are amber; on the battle's camera a setup to fix and a rep that earned nothing get a red frame. Otherwise red is reserved for the danger edge of the game (being 60 points behind), a failed mission, the rejected reps in the character's talk and the tutorial, and the radar's blips, never for buttons.
* Over the camera, the setup guide dims the picture around it with `setupGuideScrim`, and buttons are white circles with an ink edge and an ink icon.

### 2.5.3 Fonts

| Name | Font | Weights | Use |
|------|------|---------|-----|
| `AppFonts.headline` | Black Han Sans | Regular only | Korean headings (`headline*` styles) |
| `AppFonts.number` | Oxanium | Bold (700), ExtraBold (800) | Numbers and English (`display*`, `titleLarge`); 800 for the GYMMOUSE logo on home |
| `AppFonts.display` | Do Hyeon | Regular only | Home's big menu titles and the Korean bands of the battle stage |
| `AppFonts.body` | IBM Plex Sans KR | 400, 500, 600, 700 | Everything else, and the fallback for the other fonts |

Oxanium has no Korean glyphs and Black Han Sans has no "·", so the theme sets IBM Plex Sans KR as the fallback for both.

### 2.5.4 Text sizes

**In the code now.** The text theme keeps the Material 3 sizes and only changes the font: `display*` and `titleLarge` use Oxanium bold, `headline*` use Black Han Sans, and the rest use IBM Plex Sans KR. The redesigned screens take their sizes from named styles in the app theme built on those (`LobbyText`, `StageText`, `VersusText`, `BattleCameraText`, `CharacterText`, `ArchiveText`, `StatsText`, `ReportText`, `FeedbackText`, `CoachText`, `GoalText`), so a screen still changes only color and weight. The setup cue is `BattleCameraText.cameraSetupCue` in Do Hyeon, drawn on its board at 58 and shrunk to fit its room (`BattleCameraArea.cueMaxSize`, `cueMinSize` 44; only the cue naming two missing parts goes to about 43.7), and the reject sign's label `stageSignLabel` (66). Screens written before the tokens still set some sizes directly.

**Planned scale (not yet in the code).** Pick a style by role. The last column lists the sizes in the older screens that move to that style. When a size appears in two rows, the font decides: Oxanium goes to a `display*` or `titleLarge` style, Black Han Sans to a `headline*` style, and IBM Plex Sans KR to a `title*` or `body*` style.

| Style | Font | Size | Weight | Use | Replaces |
|-------|------|------|--------|-----|----------|
| `displayLarge` | Oxanium | 96 | 700 | The main score and the WIN / LOSE word (5-1, 7-1) | 108, 92 |
| `displayMedium` | Oxanium | 64 | 700 | Big numbers on the match found (3-1) and time-up (6-1) screens | 76, 60 |
| `displaySmall` | Oxanium | 40 | 700 | Timers, other large numbers, the ":" between two scores | 48, 44, 34, 32, 30 |
| `titleLarge` | Oxanium | 24 | 700 | Small numbers such as match history scores, English nicknames | 28, 22, 20 |
| `headlineLarge` | Black Han Sans | 32 | – | A screen's main line, e.g. the home greeting | 36 |
| `headlineMedium` | Black Han Sans | 26 | – | The verdict line, e.g. "5개 차이로 이겼어요!" | 24 |
| `headlineSmall` | Black Han Sans | 22 | – | Button labels, card titles, one-line guidance | 22 |
| `titleMedium` | IBM Plex Sans KR | 18 | 700 | Titles inside cards, names | 20, 18 |
| `bodyLarge` | IBM Plex Sans KR | 16 | 400 | Body text, instructions | 16, 15 |
| `bodyMedium` | IBM Plex Sans KR | 14 | 400 | Supporting text | 13 |
| `bodySmall` | IBM Plex Sans KR | 12 | 500 | Captions and small labels ("나", "상대") | 12, 11, 10 |
| `labelLarge` | Oxanium | 14 | 700, letter spacing 1.4 | English badges: WIN, LOSE, TIME UP | 13 (badges) |

* The `display*` styles use a line height of 1.0, so big numbers sit tight in their boxes.
* Body text may switch to weight 500 or 700 for emphasis; nothing else.

### 2.5.5 Spacing

`AppSpacing` has eight steps: `s4`, `s8`, `s12`, `s16`, `s20`, `s24`, `s32`, `s48` (4 to 48 px). Padding and gaps use only these.

| Where | Value |
|-------|-------|
| Left and right edge of a screen | 20 |
| Above the first content, and below the main button | 24 |
| Inside a card or panel | 16 |
| Inside a dialog | 24 |
| Between cards or list items | 12 |
| Between sections | 24 |
| Between a title and its content, or an icon and its label | 8 |
| Between tightly paired items, e.g. a label above a number; badge padding (vertical) | 4 |
| Around an empty, loading, or error message | 32 |

Values in the older screens that are not steps (1, 2, 3, 5, 6, 7, 10, 14, 18, 28) move to the nearest step. Border widths (1 and 2 px) are not spacing.

### 2.5.6 Corner radius

| Name | Radius | Use |
|------|--------|-----|
| `AppRadius.small` | 12 | Small boxes inside a card: tiles, tags, input fields |
| `AppRadius.card` | 18 | Cards, panels, and all buttons. `AppTheme.cardRadius` points to it. |
| `AppRadius.sheet` | 24 | Dialogs, bottom sheets, the top corners of a bottom panel |
| `AppRadius.bar` | 6 | The top of a chart's bar, a small icon box inside a card |
| `AppRadius.mark` | 3 | Tiny color marks (`AppHighlight.swatch`) |
| Pill (`StadiumBorder`) | full | Badges, chips, progress bars |

### 2.5.7 Components

* **Main action:** `AccentButton` (lime with a 2 px ink edge, radius 18, ink label, optional hint, an arrow, a soft lime glow). At most one per screen, at the bottom. Examples: 로그인, 가입하기, 자세 세팅 시작 on the match-found board, 이 캐릭터로 하기, 다음 / 완료 in the tutorial. The game-style pages have none: home's main action is its menu, 게임 시작's the two mode cards, AI 1v1's the dark 대결 시작 button (`ink` fill, `onInk` text), and the battle's 결과 보기 (`BattleResultButton`, lime with an ink edge).
* **Game-style pages** (home, 게임 시작, AI 1v1, 환경설정, 캐릭터 선택): `LobbyPage` frames the page over its backdrop (`LobbyBackdrop`'s facets, or a faint `LobbyWatermark` word such as PLAY); `LobbyPageHeader` gives the back button, a tag such as "01 / PLAY" and a slanted title. Home's entries are `LobbyMenuItem`s: a gray tag over a huge slanted Do Hyeon title, with a line above and a chevron. Their texts are the `LobbyText` styles.
* **Exercise journal (운동일지, Iteration 5 P13 design).** A white report-style top bar carries the journal title. The overview, match and growth tabs keep summaries and individual reports in the same journal.
* **Battle mode cards (게임 시작):** `BattleModeCard` with a lime (온라인 1v1) or pink (AI 1v1) band showing the two players facing off, then the tag, the name, one line, what it offers and an arrow chip. A tap anywhere on the card acts.
* **Bottom sheet:** `showExerciseSheet` (`showModalBottomSheet`, `card` fill, drag handle, radius `AppRadius.sheet`, a title with a subtitle), one card per exercise (drawing, name, best, and `GoalSticker` "미션!" on the card of an exercise with a mission); the choice closes the sheet, closing without a choice returns null. The bot level sheet is gone: AI 1v1 is its own page, whose options are cards with a thick edge, ink on `selectedFill` when chosen.
* **Battle stage:** `BattleStage` in its own 360 × 390 design points: the HUD (nicknames, the clock with its chip, both scores, the valid rep counts with the mission chip `BattleGoalChip` under them, the time bar), the health bar the characters stand on, the characters, and the effects (the impact star, slanted bands such as EXCELLENT, GOOD, AVERAGE, MISS, GO!, 미션 성공! and K.O. in Oxanium or Do Hyeon). While setting up, the top holds only the setup cue board (icon box, two lines, hold bar) and the two ready chips under it. Under it `BattleCameraArea` holds the leave button, the 12-wide status frame, the camera switch (bottom right), the setup progress and the "N HIT" combo marks, and `BattleRejectSign` (a 216 × 250 pictogram tile over a short label) sits across the line between the two. Their texts are the `StageText` and `BattleCameraText` styles.
* **Character's talk:** `CoachStage` with the character on a lime disc, a dialog box at the bottom with a blinking next mark, `CoachNameTag`, `CoachPageDots`, the graphic cards above the character and, at the question, two `CoachChoiceButton`s and 사양할래 beside it; 건너뛰기 at the top, 처음부터 다시 and 리포트로 at the end. Its texts are the `CoachText` styles, capped at 1.5× text size.
* **Highlighter:** `AppHighlight` puts color behind ink text: a flat band (WIN on lime, LOSE on pink), a soft chip, a swatch beside a label ("나", "상대"), a marked word, and the slants of WIN / LOSE and of the stage's bands.
* **Other buttons:** Material `FilledButton` with theme colors for actions in dialogs and error states, such as 다시 시도 and 확인 on the safety warning; `OutlinedButton` for a second choice; `TextButton` (ink) for links, such as 처음이신가요? 회원가입, 건너뛰기 and 규칙 보기.
* **Cards:** the theme's `Card` (white fill, no shadow, radius 18) with 16 padding. Archive rows are `ArchiveMatchRow`: the exercise's icon, "푸쉬업 · KO 승", when and against whom, the user's score, and a lime "↑55" chip for a new best. The report's and the feedback's cards (`ResultBestCard`, `ResultRecentCard`, `FeedbackPanel`) follow the same look. `MatchRecordCard` is still in the code but no screen uses it.
* **Input fields:** the theme's input decoration: filled with `card`, radius 12, `border` outline, a 2 px `ink` outline when focused, and the error text in ink on an amber band.
* **Switches (환경설정):** an ink track with a lime knob when on, a gray track with a white knob when off.
* **Messages:** `CenteredMessage` for loading errors and empty lists (title, detail, optional 다시 시도); `FormErrorMessage` (amber icon and text) for a form-wide error.
* **Dialogs:** `card` fill, radius 24 (`AppRadius.sheet`), at most 360 wide, over an ink barrier at 0.54. Examples: `ExitDialog` (게임에서 나갈까요?, 로그아웃할까요?; a lime 계속하기 and an ink leave button) and `SafeWarningDialog` (무리하지 마세요), whose picture is a bundled image (1x, 2.0x, 3.0x; drawn for this app).
* **Images:** bitmap pictures go in one images asset folder, with 2.0x and 3.0x variants next to the 1x file. The characters, RepBot, the pictograms and the tutorial's pictures are drawn in code.
* **Icons:** 24 px (28 px inside `AccentButton`). Every tap target is at least 48 × 48.

### 2.5.8 Pose setup on the battle screen (4-1 to 4-4)

The pose setup screens of the wireframe (4-1 to 4-4) are now the setup phase of the battle screen, for the bot and the online battle alike, on the light palette and in Korean (`SetupChecker`, `BattleViewModel`, `OnlineBattleScreen`, `BattleArena`, `BattleCameraArea`, `BattleCameraView`).

| Element | In the code |
|---------|-------------|
| Camera | While setting up it starts under the cue board and the ready chips (196 of a 360 × 780 screen without a status bar; lower by as much as a status bar reaches over the stage); from the countdown on it moves down to the lower half (`BattleArenaLayout`) |
| Guide | The push-up or the standing silhouette over the camera, the picture around it at `setupGuideScrim`; outlines twice as wide over ink, `statusGood` once the pose fits (2.3.3) |
| Progress | A bar along the camera area's top while the pose holds, then the count to the start |
| Guidance | The short cue of 2.3.3 on a board above the camera, over the stage: 336 × 140 design points (scaled with the stage), 12 from its sides, white with a 3 ink edge and corner 22; an icon box 72, two lines in Do Hyeon 58 (shrunk to fit) and a hold bar along its bottom; the sentence is its screen-reader label, in a live region |
| Status frame | 12 wide around the camera area: green when the setup is right, red when something must be fixed, none while reconnecting |
| Ready | Two chips under the board: "나 · 세팅 중" on white, "나 · 준비 완료" on lime on the left, the opponent's (or the bot's) in pink on the right. The names, the clock, the scores and the time bar are hidden until the countdown, and there is no status band. No Start or ready button |
| Joints | No joint dots or skeleton, setting up or in the battle; the silhouettes and the height lines stay |
| Countdown | 3, 2, 1, GO! on the stage, then the characters appear |
| Buttons | White circles with an ink edge and an ink icon: leave (bottom left) and camera switch |
| Camera problems (bot battle) | 카메라를 켜지 못했어요, 자세 인식이 멈췄어요, 카메라 권한이 필요해요, 카메라 권한이 꺼져 있어요, with 다시 시도 or 설정 열기 |
| UAT build | The phone angle chip beside the guide |

The stand-alone `SetupScreen` is kept for the pose setup demo and still has its English camera permission and error texts. The wireframe screens 4-1 to 4-4 still show the separate setup screen; redrawing them as the setup phase of the battle screen is planned in Iteration 5.

### 2.5.9 Keeping to the standard

* **Test:** the design-token unit test reads the screen and widget files on its list and fails when it finds a raw color, `fontSize:`, or a bare number in padding, gaps, or radius. It runs with the other unit tests. The list covers the log-in, sign-up, home lobby, 게임 시작, AI 1v1, 환경설정, 캐릭터 선택, tutorial, 기록보관소, statistics, saved-feedback, report and form feedback screens, and the character's talk screen, and the widgets of the battle stage and camera area, the character's talk (`coach_graphics`, `coach_parts`, `coach_stage`), the characters, the victory scene, the archive, the statistics, the report, the feedback, the tutorial, the lobby, the squat silhouette, the safety warning, the battle mode card, the exercise sheet, the history row and the auth form. Not on it yet: the battle, online battle, match-found, matching, online lobby and stand-alone setup screens, and widgets such as `AccentButton`, `ExitDialog`, the push-up silhouette guide and the phone angle chip.
* **Pull requests:** the reviewer compares the changed screens with the wireframe and this section.
* **Coding agents (planned):** an instruction file for coding agents at the repository root that points to this section, so generated code uses the same names. It is not in the repository yet.

# Iteration 5 release design update

| Area | Implementation and evidence |
| --- | --- |
| Authentication and report ownership | Django validates Google sign-in. Optional body settings and client report comparison use the signed-in account. [PR 93](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/93), [PR 121](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/121), [PR 123](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/123). |
| Matching and ranking | The Dart server pairs live searches FIFO and chooses fallback opponents from a cached per-exercise skill index. The API provides recent valid repetitions and stores the real player's result. Django calculates KST-week results and exposes global and friend views. [Matching design](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/iteration-5/matchmaking.md), [PR 139](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/139), [PR 108](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/108). |
| Setup and transport | The server owns per-player clocks and a shared upper bound. A failed write to a closed WebSocket does not interrupt unrelated matches. [PR 126](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/126), [PR 112](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/112). |
| Arcade and reports | Arcade stage rules and progression are independent of presentation. The two hold exercises share the hold flow. Report and archive retain exercise, result, and account context. [PR 91](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/91), [PR 106](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/106). |
| Telemetry and recovery | The P17 dictionary defines start/end events, outcome codes and durations. Health checks and off-host backups support isolated restore. Actual production IP cut-over remains unverified. [Telemetry events](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/iteration-5/telemetry-events.md), [Recovery rehearsal](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/iteration-5/server-failover.md). |
