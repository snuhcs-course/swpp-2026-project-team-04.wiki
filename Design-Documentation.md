# Project: GymRats — Real-Time 1v1 Exercise Battles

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
>> * [2.3.5 Form feedback](#235-form-feedback)
>> * [2.3.6 REST API](#236-rest-api)
>> * [2.3.7 Database](#237-database)
>> * [2.3.8 Avatars](#238-avatars)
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

# 2. System Design

## 2.1 System Architecture

GymRats is a client–server system. Everything that touches the camera runs on the phone; the server only pairs players, relays small messages between them, and stores accounts and results.

<p align="center">
<img width="1000" alt="System architecture" src="images/architecture/system-architecture.png" />
</p>

| Part | Runs on | Does | Code |
|---|---|---|---|
| App (Phone A and Phone B) | Android phone · Flutter · MVVM | Camera, ML Kit pose estimation, rep judging with the motion sensors, form feedback after the match, AI battle against RepBot | `gymrats_app/lib` |
| Battle server | AWS Lightsail · Dart | First-come-first-served matching, ready and start sync, relays rep events and pose keypoints between the two phones, keeps the clock and the score, decides the result | `server/lib`, `server/bin` |
| REST API | AWS Lightsail · Django REST Framework | Sign-up and log-in (JWT), profile, match history, saved form feedback | `server/accounts`, `server/matches` |
| Database | SQLite on the same server | Users, matches, form feedback, online battle status | `server/*/models.py` |

The phone talks to the server over two channels. Both go through nginx with HTTPS on one Lightsail instance in Seoul.

* **REST (HTTPS, `/api/`)** is request and response. The app sends its JWT in the `Authorization` header.
* **WebSocket (WSS, `/ws/v1/battle`)** is one connection that stays open from the lobby to the result. It carries rep events and pose keypoints (at most 10 frames per second, up to 33 joints), never camera video or audio. The full message list is in `docs/iteration-2-protocol.md`.

The battle server also calls Django directly on the same machine (`127.0.0.1`). It checks each player's JWT with the `users/me` endpoint, and it saves the final result through the `internal/` endpoints, which only accept loopback requests with a shared secret. nginx does not forward `/api/internal/` from outside.

### Architectural decisions

| Decision | Why |
|---|---|
| Pose estimation and rep judging on the phone, not on the server | Camera video never leaves the phone, a rep is judged without waiting for the network, and the server needs no GPU. |
| WebSocket for the battle, REST for everything else | During a battle both phones push small messages to each other at any time. Accounts and history are plain request and response. |
| A separate Dart battle server next to Django | The battle server keeps sockets, timers and match state in memory, while Django stays a stateless REST API. Writing it in Dart lets it import the same message definitions as the app (`gymrats_app/lib/shared/battle_protocol.dart`). |
| The server owns the clock and the score | Both phones start at the same server time and see the same final score, and a rep that arrives after the end does not count. The phone still decides whether a rep is valid, so this version does not protect against a modified app. |
| SQLite | Iteration 2 testing expects fewer than five players at once on one server, and SQLite needs no separate database process. The database URL is a setting (`dj-database-url`), so it can move to PostgreSQL later. |
| MVVM with interfaces at the edges | Screens get their state from view models. Services sit behind interfaces (`UserRepository`, `AuthRepository`, `Matchmaker`, `OpponentSource` and the stores), so tests and offline versions swap the implementation without touching the screens. The online battle screen uses `OnlineBattleSession` directly, because the server owns that battle's clock and score. |

### External libraries

| Library | Used for |
|---|---|
| `camera` | Camera preview and the frame stream |
| `google_mlkit_pose_detection` | On-device pose estimation (33 landmarks) |
| `provider` | Handing repositories to screens and redrawing on view-model changes |
| `http` | REST calls (`ApiClient`) |
| `dart:io` `WebSocket` | Battle connection on the phone and on the battle server (no extra package) |
| `flutter_secure_storage` | Login token and avatar choice, encrypted on the phone |
| `permission_handler` | Camera permission and the shortcut to Android settings |
| `webview_flutter` + bundled three.js | 3D avatars (opponent in battle, preview in Profile) |
| `fl_chart` | Charts on the form feedback screen |
| Django, Django REST Framework, SimpleJWT, bcrypt, gunicorn, dj-database-url | REST API, JWT log-in, password hashing, app server, database URL setting |

---

## 2.2 Class Diagrams

The three figures show the main classes and the interfaces between them, so that two people can work on different boxes without breaking each other. Each figure lists key members only; the code is the full reference.

### 2.2.1 Frontend

**Figure 1. Battle, rep judging, and opponents**

<p align="center">
<img width="1150" alt="Class diagram: client battle" src="images/class-diagram/client-battle.png" />
</p>

* During a battle, `RepCounterViewModel` owns the camera, ML Kit (`PoseEstimator`) and `RepJudge`, and both battle modes reuse it. The setup screen's `SetupViewModel` has its own camera and estimator. Both use one shared `PhoneTiltMonitor` (`PhoneTiltMonitor.platform()`), because Android delivers the gravity stream to only one listener.
* AI battle: `BattleScreen` creates `BattleViewModel`, which gets the other side's reps from `OpponentSource` (`BotOpponent`).
* Online battle: `OnlineBattleScreen` drives `RepCounterViewModel` and `OnlineBattleSession` directly, because the server owns the clock and the score.
* Changes to the judging rules stay inside `RepJudge` (and `SetupChecker` for setup). Screens only read `RepEvent` and `RejectReason`.
* Safety warning: for every match, bot or online, `VersusScreen` opens `SafeWarningDialog` (`widgets/safe_warning_dialog.dart`, pushed with `safeWarningRoute` / `showSafeWarning`) before the pose setup, and the setup starts only after it closes. Online, `OnlineLobbyScreen` passes `warningAutoClose` (5 s), so the warning never uses up the 60 s ready deadline (2.3.1). Back on the warning asks whether to leave, as back on the screen does.

**Figure 2. Accounts, home, history, and profile**

<p align="center">
<img width="1150" alt="Class diagram: client accounts and history" src="images/class-diagram/client-account.png" />
</p>

* `main()` creates the repositories once and passes them to `GymRatsApp`, which hands `UserRepository`, `Matchmaker` and the form report store down with Provider. Screens do not create repositories.
* Every REST call goes through `ApiClient` (the battle WebSocket is opened by `OnlineBattleSession`). `ServerAuthRepository` and `ServerUserRepository` turn JSON into models, so view models never see JSON.
* A 401 from any request clears the saved token and returns the app to the log-in screen.

### 2.2.2 Backend

**Figure 3. Django REST API, database, and battle server**

<p align="center">
<img width="1150" alt="Class diagram: backend" src="images/class-diagram/backend.png" />
</p>

* `Match` and `MatchFeedback` both belong to a `User` and are joined on `(user, client_id)`. For an online battle, the battle server writes one `Match` row per player with `client_id = result_id`, and the phone uploads the form report under the same id.
* `OnlineBattle` is written when a battle starts, so after a battle-server restart the lost battles are marked void instead of getting a guessed result.
* The battle server keeps matches in memory (`_Match`, `_Player`). It reaches Django only through `ApiAuthenticator` (JWT check) and `HttpResultStore` (results).

---

## 2.3 Implementation Details

### 2.3.1 Online battle

Two phones and the battle server follow the message sequence below. The full contract (fields, error codes, edge cases) is `docs/iteration-2-protocol.md`; change it there first, then in the code on both sides.

<p align="center">
<img width="1150" alt="Online battle message sequence" src="images/class-diagram/online-battle-sequence.png" />
</p>

| Item | Value | Set in |
|---|---|---|
| Battle length | 30 s, timed by the server | `BattleServer.durationMs` |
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
* **Time:** the phone estimates the server clock with three `clock.sync` round trips and uses the fastest one. A rep counts only if the server receives it before `end_at_ms`.
* **Results:** `time_up` gives the win to more valid reps, or a draw. Leaving after the start is a `forfeit` loss. Not coming back within 10 s is a `disconnect_timeout` loss. Both players gone, or a server restart, makes the battle `void`: no score is saved, and the battle is marked void in `OnlineBattle`.
* **Pose frames:** joint coordinates are divided by the camera image size (0 to 1 inside the frame; the server accepts −2 to 3), with depth and a likelihood per joint. The server checks them and relays them to the opponent only; it does not store them.

### 2.3.2 Rep judging (on-device AI module)

The pose model is Google ML Kit Pose Detection, used as it is (base model, stream mode, no retraining). Our work is deciding which movement counts as one push-up.

**Pipeline:** `CameraService` frame → `PoseEstimator` (ML Kit; a frame that arrives while the previous one is still being processed is dropped) → `PoseFrame` with 33 landmarks → `RepJudge.update()` → `RepEvent` → `rejectIfPhoneMoved()` → `RepCounterViewModel.reps`.

**Measuring depth from the front.** The phone lies in front of the head, so the elbow angle barely changes and the hands often leave the frame at the bottom. Depth is therefore how far the nose drops below the top pose, measured in shoulder widths. A full push-up measured about 1.4 to 1.9 on test recordings. Depth, elbow angle and shoulder tilt are smoothed with an exponential moving average whose weight depends on the time between frames (time constant 65 ms), so the result does not depend on the frame rate. Landmarks with likelihood below 0.6 are ignored, and a body part that is not seen never rejects a rep.

**State machine** (`RepPhase`, thresholds in `RepJudgeConfig`):

| From | Condition | To |
|---|---|---|
| idle / lost | Elbows (average of both arms, or the one seen) at 155° or more for 0.3 s; the top pose is stored | up |
| up | Depth 0.35 or more | descending |
| descending | Depth 1.1 or more | bottom |
| descending | Back to depth 0.25 or less | up (rep closed, see below) |
| bottom | Back to depth 0.25 or less with straight arms | up (rep closed) |
| any | No frame with the nose for more than 0.5 s, or an attempt longer than 12 s | lost or idle (attempt dropped) |

**How a rep is judged.** It depends on how the attempt ends. An attempt shorter than 100 ms is tracking noise and is dropped in every case.

* **Back to the top before the bottom:** dropped with no message if it never reached depth 0.8 (a nod, standing up); otherwise `insufficientDepth`.
* **Down again after the bottom without straightening the arms** (rose above depth 0.6, then went down by 0.4): `incompleteExtension`, or `kneesDown` if the knees are down (rule below).
* **Back to the top with straight arms after the bottom:** the first matching row of the table below; with no match the rep is valid.

| Result | Rule | Message (online / AI battle) |
|---|---|---|
| `armsStraight` | Hips folded (the first or third `kneesDown` rule) and the elbows never went below 160° during the rep (cat pose) | Bend your arms / 팔을 굽혀서 내려요 |
| `kneesDown` | Hip angle below 110° in 3 frames in a row; or knees next to the hands (−0.22 to 1.0 shoulder widths) in 3 frames in a row; or, at the top, hips folded 20° more than the user's own plank (the median of the first three straight-arm plank frames; 25° until three are seen; with none seen yet, below 155°) | Knees up / 무릎을 바닥에서 떼요 |
| `notFloorPushUp` | At least 3 frames with the hips seen, and in all of them the torso upright (torso drop above 1.2), as in a wall push-up | Floor push-up / 바닥에서 푸시업해요 |
| `bellyDown` | At least 3 bottom frames with the hips seen, and the lowest hip position at hand height (−0.05 to 0.45 shoulder widths) | Hips up / 배를 바닥에서 떼요 |
| `shouldersNotLevel` | Shoulder line steeper than 15° (smoothed, so a one-frame spike is ignored) | Keep shoulders level / 어깨를 수평으로 맞춰요 |
| `phoneMoved` | Otherwise valid, but the rep closed while the phone was flagged as moved (2.3.3) | Hold the phone still / 폰을 고정해 주세요 |
| Valid | None of the above | +1 and a beep |

The messages for the first two cases are Go lower / 가슴을 더 내려요 (`insufficientDepth`) and Lock out your arms / 팔을 끝까지 펴요 (`incompleteExtension`).

A fast descent is not a reason to reject a rep; it appears in the form feedback instead (2.3.5). `RepJudge` no longer produces `tooFast`; it stays in `RejectReason` so that older records still parse.

`RepJudge` and `SetupChecker` are pure Dart with an injected clock, so the unit tests feed them synthetic frames.

### 2.3.3 Pose setup and phone placement

`SetupChecker` decides when a player may start. Checks run in this order, and the first failure is the message on screen.

| Check | Rule (`SetupConfig`, `phone_tilt.dart`) | Message |
|---|---|---|
| Phone angle | Phone at 60° or more from flat, held for 0.4 s (gravity sensor) | 폰을 더 세워 주세요. |
| Phone still | Gyroscope under 0.4 rad/s, held for 0.4 s | 폰이 흔들리지 않게 두세요. |
| Someone in view | Any landmark with likelihood 0.6 or more, 3% inside the frame edge | No one detected. Step into the camera view. |
| Distance | Body box between 35% and 90% of the frame | Move back a little. / Move closer to the camera. |
| Facing | Nose and both eyes seen, the eyes on opposite sides of the nose, and the nose within a quarter shoulder width of the shoulder midpoint | Face the camera. |
| Body parts | Head, both shoulders, elbows and hands visible | e.g. Hands not visible. / Elbows and hands not visible. |
| Push-up position | Both elbows at 155° or more; with hips seen, not upright | Get into a push-up with straight arms. |

All checks passing for 1.5 s makes the player ready; failing for 0.5 s clears it. In the AI battle the round starts by itself 3 s after ready (or on Start). In the online battle the phone sends `match.ready` by itself after 3 s, and the server starts the battle when both players are ready.

When the round starts, `PhoneTiltMonitor.lock()` stores the angle; reopening the camera during the round keeps that lock. A lean of 10° or more from that angle, or a gyroscope reading of 1.2 rad/s or more, held for 0.4 s, flags the phone as moved, and a valid rep that closes while it is flagged becomes `phoneMoved`. The angle comes from the gravity sensor and the shaking from the gyroscope, because a gyroscope alone only reports how fast the phone turns. Both sensors are read in `MainActivity.kt` and sent over the `gymrats/gravity` event channel.

### 2.3.4 Battle against the AI

The AI battle runs entirely on the phone. `BotMatchmaker` "finds" RepBot after 3 s. `BotOpponent.planRound()` plans the whole round at the start: 10 to 14 valid reps in 30 s, 0 to 2 rejected ones, gaps that widen towards the end (the bot tires), and no rep in the first 2 s or the last 1.5 s. The 30-second round is timed on the phone by `RepCounterViewModel`. At time up `BattleViewModel` saves the match with `UserRepository.saveMatch()` (`POST /api/matches`, a random `client_id` made on the phone, the form report attached).

### 2.3.5 Form feedback

While the battle runs, `RepCounterViewModel` records a `FormSample` every 100 ms (depth, both elbow angles, shoulder tilt, torso drop, hip angle, shoulder drop, elbow spread, hand span), up to 40 stick-figure poses of the reps, and up to 4 example poses for the findings. At the end `BattleViewModel` (AI battle) or `OnlineBattleScreen` (online battle, only when it ends by `time_up`) builds a `FormReport` with one `RepRecord` per judged rep. No image is ever stored.

`FormAnalyzer.analyze()` turns the report into findings. A rule without enough data says nothing instead of guessing.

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

**Where it is kept.** `FileFormReportStore` keeps the newest 20 reports as files on the phone. The report is also uploaded: with the match for an AI battle (`POST /api/matches`), or under the battle server's `result_id` for an online battle (`PUT /api/matches/feedback/{result_id}`). The server stores the report as JSON next to a one-line summary, which Home and History show. Opening a past match loads the report from the server, with the phone's copy as the fallback.

If the server cannot be reached, `ServerUserRepository` keeps the unsent match or report in memory and retries before the next profile load, first history page, or save. Home shows how many matches are waiting. An entry the server rejects (4xx) is dropped, and the queue is lost if the app is closed.

### 2.3.6 REST API

Base URL `https://52.78.38.225/api`. Every request except sign-up, log-in and `/health` needs `Authorization: Bearer <JWT>`; a token is valid for 30 days. Errors come back as `{"detail": ...}`: 401 `invalid_token` for a missing or expired token, 422 with the field errors for invalid input.

| Method | Path | Body / query | Response |
|---|---|---|---|
| POST | `/auth/signup` | `nickname` (1–12), `login_id` (`^[a-z0-9_]{4,20}$`), `password` (8–64) | 201 `{token, user}`; 409 `login_id_taken` |
| POST | `/auth/login` | `login_id`, `password` | 200 `{token, user}`; 401 `invalid_credentials` (same answer for a wrong id or password) |
| GET | `/users/me` | – | `{id, login_id, nickname, best_reps, last_match}` |
| GET | `/matches` | `limit` (1–50, default 20), `before` (cursor) | `{items: [match + has_feedback + feedback_summary], next_before}`, newest first; 400 `invalid_cursor` for an unknown cursor |
| POST | `/matches` | `client_id`, `exercise` (`push_up`), `opponent_name`, `my_reps`, `opponent_reps`, `played_at`, optional `feedback` | 201 created, 200 if the same `client_id` was already saved (safe to retry); 409 `online_result` for an online battle's id |
| PUT | `/matches/feedback/{client_id}` | `summary`, `report` (at most 512 KB) | 201 or 200; 404 for a malformed `client_id` |
| GET | `/matches/{id}/feedback` | – | `{match_id, summary, report}`; 404 `not_found` |
| POST | `/internal/battles/start`, `/internal/results`, `/internal/battles/void`, `/internal/battles/recover` | battle server only, not under `/api` | Called on `127.0.0.1:8000` with the shared secret in `X-Results-Secret` (no JWT); nginx returns 404 for `/api/internal/` |

### 2.3.7 Database

SQLite through the Django ORM (`server/accounts/models.py`, `server/matches/models.py`); Figure 3 shows the tables.

* **User:** `login_id` is unique; the password is stored as a bcrypt hash (`BCryptSHA256PasswordHasher`).
* **Match:** one row per player per battle. `(user, client_id)` is unique, which makes saving idempotent. History reads by `(user, -played_at, -id)`, which has an index.
* **MatchFeedback:** keyed like `Match` by `(user, client_id)` and joined on read, so the report may arrive before or after the match row.
* **OnlineBattle:** written as `active` at `match.start`. When the battle server restarts, it asks `/internal/battles/recover`, and the battles it lost become `void` instead of getting a guessed result.

### 2.3.8 Avatars

The opponent is never shown from video. Each phone sends its joint coordinates (`pose.frame`), and the other phone draws the opponent's chosen avatar in that pose.

* 25 avatars (`AvatarModel`, protocol ids `avatar_01` to `avatar_25`): free models by third-party authors (CC0 and CC BY 4.0, including Kenney packs), credited in `assets/avatar/ATTRIBUTION.txt`. The choice is saved per account on the phone and sent with `queue.join`; the server accepts only known ids.
* `PoseAvatarView` renders the GLB model with a bundled three.js page inside a WebView. Nothing is loaded from the network.
* When no new frame arrives for 500 ms, the avatar stops following and the panel shows the waiting state.

### 2.3.9 Privacy, security, and latency

* **Privacy:** camera frames, images and audio never leave the phone. The network carries joint coordinates, rep events, scores and the form report (numbers and stick-figure points).
* **Transport:** the app uses only HTTPS and WSS with an IP-address certificate; Android blocks plain HTTP for the app. nginx still answers `/api/` on plain HTTP (port 80) for older test builds. A systemd timer runs `certbot renew` every 6 hours, and the certificate is renewed when it is due.
* **Accounts:** passwords are bcrypt hashes on the server and are never stored on the phone. The JWT is stored with `flutter_secure_storage` (Android Keystore). A 401 clears it and returns to the log-in screen.
* **Server secrets:** live in `/srv/gymrats/.env` on the server, never in Git or the APK. Django's `/internal/*` endpoints need a loopback request, no forwarding header, and the shared secret; nginx returns 404 for `/api/internal/` from outside.
* **Trust:** the phone judges its own reps, and the server trusts that judgment. A modified app could send false reps; preventing that is not in scope for this version.
* **Latency:** a rep is judged on the phone, so the player's own count does not wait for the network. Only small JSON messages cross the network, and the receiving phone keeps only the newest pose frame, so a slow link drops frames instead of building up delay.

### 2.3.10 Implementation decisions

| Decision | Choice | Reason |
|---|---|---|
| Pose model | Google ML Kit Pose Detection (not our own model) | Runs on the phone in real time and gives 33 landmarks; the team's effort goes into the judging rules. |
| 3D avatars | three.js in a WebView (not a native 3D engine) | Loads standard GLB models with their rigs; the same renderer serves the battle and the profile preview. |
| Battle socket | `dart:io` WebSocket on both sides (no extra package) | The server and the app share `battle_protocol.dart`. |
| Phone sensors | Own Kotlin event channel (`MainActivity.kt`) | Only gravity and gyroscope values are needed, at the rate the judge reads them. |
| Saving results | Idempotent `client_id` / `result_id` | A retried request after a timeout never saves a battle twice. |
| History paging | Cursor (`before` = last id), not page numbers | A new battle saved while scrolling does not shift the pages. |
| Online scores | Counted by the server | Both phones end with the same result. |

### 2.3.11 Who owns what

The owner reviews changes to their area, and a change across areas goes through the interface between them (the protocol document, the REST API above, or the interfaces in Figures 1 and 2).

| Area | Main files | Owner (Iteration 2) |
|---|---|---|
| Rep judging, setup, phone placement, form feedback, 30-second rounds | `services/pose/`, `services/device/`, `services/feedback/`, `viewmodels/rep_counter_viewmodel.dart` | Hyunwoo Song |
| Accounts, match history, saved feedback (app and Django) | `services/auth/`, `services/user/`, `services/api/`, `server/accounts/`, `server/matches/`, `server/deploy/gymrats-api.service`, `nginx-gymrats-api.conf` | Jinyoung Park |
| Matching, battle server, online battle UI, avatars, HTTPS | `services/online/`, `shared/battle_protocol.dart`, `server/lib/`, `server/bin/`, avatar widgets, `server/deploy/` (battle service, nginx HTTPS, certificate renewal) | Sangwoo Hahn |
| AWS server, wiki documents, wireframe, test plan | The Lightsail instance, the wiki | Woohyun Song (PM) |

---

## 2.4 Design Patterns

The full write-up, with code and the reasons for each choice, comes in Iteration 5. Patterns already in the code:

* **MVVM:** screens (`screens/`) show state and forward taps; view models (`viewmodels/`, `ChangeNotifier`) hold the state; services and models do the work. The exception is `OnlineBattleScreen`, which also builds and uploads its form report.
* **Repository:** `AuthRepository` and `UserRepository` hide where data lives (server or memory) from the view models.
* **Strategy through interfaces:** `OpponentSource`, `Matchmaker`, `FormReportStore`, `TokenStore`, `AvatarStore` and, on the server, `BattleResultStore` each have a production implementation and a test or offline one.
* **Observer:** view models notify screens through `ChangeNotifier` and Provider; reps flow as a `Stream<RepEvent>`.
* **State machine:** `RepJudge` (`RepPhase`) and the battle server's match status (`preparing → scheduled → playing → finished | cancelled | void`).

---

## 2.5 UI Design System

Every screen uses one set of colors, fonts, text sizes, spacing, and corner radius. The source of truth in code is `gymrats_app/lib/theme/app_theme.dart`. The wireframe in [Requirements 7](Requirements-and-Specifications#7-user-interface-requirements) shows where things go on each screen; this section says which color, font, size, and spacing to use. When the two disagree, this section wins and the wireframe is updated.

**Status (2026-10-22).** In the code: the colors, fonts, `AppSpacing`, `AppRadius`, the card and input themes, and a token test for the newer screens (2.5.9). Not yet in the code: the text size scale (2.5.4), the pose setup screen changes (2.5.8), and the move of most older screens and widgets onto the tokens (2.5.9). Until then, some screens break the rules below, e.g. the online battle timer does not turn amber in the last 5 seconds.

### 2.5.1 Rules

1. In `lib/screens/` and `lib/widgets/`, use only the names from `app_theme.dart`: `AppColors`, `AppFonts`, the text styles of `Theme.of(context).textTheme`, `AppSpacing`, and `AppRadius`.
2. Do not write raw values there: no `Color(0x…)`, no `Colors.*` except `Colors.transparent`, no `fontSize:`, and no bare numbers for padding, gaps, or corner radius.
3. A text style may change only its color and weight, e.g. `text.bodyLarge?.copyWith(color: AppColors.textSecondary)`. A big number may also add its glow shadow.
4. Transparency comes from a color name: `AppColors.background.withValues(alpha: 0.6)`.
5. Need something new, such as another color or size? Add it to `app_theme.dart` in its own pull request with the PM as reviewer, then use it.
6. `lib/demo/` is for manual testing and is exempt.

### 2.5.2 Colors

| Name | Hex | Use |
|------|-----|-----|
| `AppColors.background` | `#0A0C11` | Screen background; text and icons on lime |
| `AppColors.card` | `#141821` | Cards, panels, dialogs, input fields, the bottom tab bar |
| `AppColors.cardHigh` | `#1C212D` | A selected or pressed card; one step above `card` |
| `AppColors.border` | `#262D3C` | Card borders, dividers, empty progress tracks |
| `AppColors.textPrimary` | `#EEF1F6` | Main text and icons |
| `AppColors.textSecondary` | `#A0A9BA` | Supporting text |
| `AppColors.textMuted` | `#5B6478` | Hints, placeholders, disabled text |
| `AppColors.accent` | `#C6FF3D` | Lime. The player ("me"), the main action, a counted rep, the ready state |
| `AppColors.opponent` | `#FF4F81` | Pink. The opponent only |
| `AppColors.warning` | `#FFB547` | Amber. A rejected rep, "needs improvement", the last 5 seconds of a battle, form errors, camera and permission problems |

* Lime always means the player or the next action. Pink always means the opponent (a LOSE badge in history is pink too) and is never used for buttons or errors.
* There is no green and no red. Success is lime, and every problem is amber.
* Over the camera preview, use `background` at 0.6 alpha behind buttons and at 0.85 alpha behind panels.

### 2.5.3 Fonts

| Name | Font | Weights | Use |
|------|------|---------|-----|
| `AppFonts.headline` | Black Han Sans | Regular only | Korean headings (`headline*` styles) |
| `AppFonts.number` | Oxanium | Bold (700) only | Numbers and English (`display*`, `titleLarge`) |
| `AppFonts.body` | IBM Plex Sans KR | 400, 500, 700 | Everything else, and the fallback for the other two |

Oxanium has no Korean glyphs and Black Han Sans has no "·", so the theme sets IBM Plex Sans KR as the fallback for both.

### 2.5.4 Text sizes

**In the code now.** The text theme keeps the Material 3 sizes and only changes the font: `display*` and `titleLarge` use Oxanium bold, `headline*` use Black Han Sans, and the rest use IBM Plex Sans KR. Screens written before the tokens still set some sizes directly.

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
| `AppRadius.small` | 12 | Small boxes inside a card: tiles, tags, input fields, the result badge in history rows |
| `AppRadius.card` | 18 | Cards, panels, and the main button. `AppTheme.cardRadius` points to it. |
| `AppRadius.sheet` | 24 | Dialogs, bottom sheets, the top corners of a bottom panel |
| Pill (`StadiumBorder`) | full | Badges, chips, progress bars |

### 2.5.7 Components

* **Main action:** `AccentButton` (lime, radius 18, `headlineSmall` label, optional `bodyMedium` hint, 28 px arrow). At most one per screen, at the bottom. Examples: 온라인 1v1 대결, 로그인, 가입하기.
* **Other buttons:** Material `FilledButton` (lime fill, `background` text) for actions in dialogs and error states, such as 다시 시도; `OutlinedButton` for a second choice, such as AI와 1v1 대결; `TextButton` for links, such as 처음이신가요? 회원가입.
* **Cards:** the theme's `Card` (`card` fill, 1 px `border`, radius 18) with 16 padding. History rows use `MatchRecordCard`.
* **Input fields:** the theme's input decoration: filled with `card`, radius 12, `border` outline, `accent` when focused, `warning` with the error text below.
* **Messages:** `CenteredMessage` for loading errors and empty lists (title, detail, optional 다시 시도); `FormErrorMessage` (amber icon and text) for a form-wide error.
* **Dialogs:** `card` fill, 1 px `border`, radius 24 (`AppRadius.sheet`), at most 360 wide, a `FilledButton` for the main answer (and a `TextButton` for the other, if any). Examples: `ExitDialog` (게임에서 나갈까요?) and `SafeWarningDialog` (무리하지 마세요), whose picture is `assets/images/safe_warning.png` (1x, 2.0x, 3.0x; drawn for this app).
* **Images:** app pictures other than avatars go in `assets/images/`, with `2.0x/` and `3.0x/` variants next to the 1x file.
* **Icons:** 24 px (28 px inside `AccentButton`). Every tap target is at least 48 × 48.

### 2.5.8 Pose setup screens (4-1 to 4-4) — planned, not yet in the code

These screens still use their own green (`#69F0AE`) and white, and most of their text is in English. The plan is to move them onto the standard above (`setup_screen.dart`, `pose_camera_view.dart`, `pose_avatar_toggle_view.dart`, `setup_checker.dart`, `setup_viewmodel.dart`, `camera_service.dart`). The online battle setup (`online_battle_screen.dart`) shows the same panel and moves with them.

**Colors and sizes**

| Element | Now | New |
|---------|-----|-----|
| Screen and camera placeholder background | `Colors.black` | `AppColors.background` |
| Ready color (frame, message, progress, Start) | `Colors.greenAccent` (`#69F0AE`) | `AppColors.accent` |
| Frame when not ready | `Colors.white24`, 2 px | `AppColors.border`, 2 px (ready: `accent`, 8 px) |
| Back and camera switch buttons | white icon on `black45` | `textPrimary` icon on `background` at 0.6 alpha |
| Camera / avatar toggle (카메라 보기, 아바타 보기) | white on `black` at 0.7 alpha | `textPrimary` on `background` at 0.6 alpha |
| Bottom panel | `black54` | `background` at 0.85 alpha, 16 padding, top corners `AppRadius.sheet` |
| Guidance message | white or green, 20, w600 | `headlineSmall`; `textPrimary`, or `accent` when ready |
| Progress bar | green on `white24` | `accent` on `border`, height 8, pill |
| Start button | green `FilledButton`, black text | `FilledButton` with theme colors, minimum height 56, radius 18, `headlineSmall` label |
| Error and permission screens | white 22 title, `white70` 16 body | `headlineSmall` / `textPrimary` title, `bodyLarge` / `textSecondary` body |
| Debug landmark dots | `greenAccent` / `redAccent` | `accent` (visible) / `warning` (hidden) |

**On-screen text.** The wording follows the battle screen (5-3), which already shows the same camera problems in Korean.

| Where | Now | New |
|-------|-----|-----|
| No one in view | No one detected. Step into the camera view. | 몸이 보이지 않아요. 화면 안으로 들어와요 |
| Too close | Move back a little. | 조금 뒤로 물러나요 |
| Too far | Move closer to the camera. | 카메라에 조금 더 가까이 와요 |
| Not facing the camera | Face the camera. | 카메라를 정면으로 바라봐요 |
| Body parts out of view | Head and hands not visible. | 안 보이는 부위: 머리 · 손 |
| Body part names | head, shoulders, elbows, hands | 머리, 어깨, 팔꿈치, 손 |
| Not in a push-up | Get into a push-up with straight arms. | 팔을 펴고 푸시업 자세를 잡아요 |
| Holding still | Hold still... | 그대로 잠깐 멈춰요 |
| Ready | Ready! Press Start. | 준비됐어요! 시작을 눌러요 |
| Auto start countdown | Ready! Starting in 3... | 준비됐어요! 3초 뒤 시작해요 |
| Start button | Start | 시작 |
| Button tooltips | Back / Switch camera | 뒤로 / 카메라 전환 |
| 4-3 title | Camera access needed | 카메라 권한이 필요해요 |
| 4-3 body | GymRats uses the camera to check… | 자세를 확인하려면 카메라가 필요해요. 영상은 휴대폰 밖으로 나가지 않아요. |
| 4-3, turned off in Settings | Camera access is turned off. Allow it in Settings. | Title 카메라 권한이 꺼져 있어요, body 설정에서 카메라를 허용해 주세요. |
| 4-3 buttons | Open settings / Try again | 설정 열기 / 다시 시도 |
| 4-4 camera error title | Could not start the camera. | 카메라를 켜지 못했어요 |
| 4-4 pose detection error title | Pose detection stopped working. | 자세 인식이 멈췄어요 |
| 4-4 body | Tap Retry to restart the camera. (or the system's error text) | 다시 시도를 누르면 카메라를 다시 켜요. The system's error text goes to the debug log only. |
| No camera on the phone | No camera found. | 카메라를 찾지 못했어요. |
| 4-4 button | Retry | 다시 시도 |

The phone placement messages (폰을 더 세워 주세요., 폰이 흔들리지 않게 두세요.) are already in Korean. The wireframe screens 4-1 to 4-4 are redrawn after this change is merged.

### 2.5.9 Keeping to the standard

* **Test:** `test/design_tokens_test.dart` reads the screen and widget files on its list and fails when it finds a raw color, `fontSize:`, or a bare number in padding, gaps, or radius. It runs with the other unit tests. The list now covers the log-in, sign-up, history, home shell and saved-feedback screens and the auth form and history row widgets and the safety warning dialog; the older screens join it as they move onto the tokens. Most other screens and widgets (home, matching, battle, result, feedback, online battle and lobby, pose setup, the score panel, even `AccentButton`'s padding) still have raw values.
* **Pull requests:** the reviewer compares the changed screens with the wireframe and this section.
* **Coding agents (planned):** an instruction file at the repository root (`CLAUDE.md` or `AGENTS.md`) that points to this section, so generated code uses the same names. It is not in the repository yet.
