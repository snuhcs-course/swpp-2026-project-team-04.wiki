# Project: GymRats — Real-Time 1v1 Exercise Battles

## Table of contents
* [1. Document Revision History](#1-document-revision-history)

* [2. System Design](#2-system-design)
> * [2.1 System Architecture](#21-system-architecture)
> * [2.2 Class Diagrams](#22-class-diagrams)
> * [2.3 Implementation Details](#23-implementation-details)
> * [2.4 Design Patterns](#24-design-patterns) (Upcoming)

# 1. Document Revision History

|Version|Date|Description|
|-------|----|-----------|
|Rev.1.0|2026-09-28|Initial version|
|Rev.1.1|2026-10-08|Architecture and implementation details matched to main|

# 2. System Design

## 2.1 System Architecture

The running app is an on-device Android client. A match server is a later step, behind the same opponent interface the bot uses now.

* **Client:** Flutter, MVVM (`screens/` → `viewmodels/` → `services/`, `models/`). One match is Home → matching → versus → pose setup → a 60-second battle → result.
* **On-device vision:** the camera preview stays on the phone. Google ML Kit Pose Detection reads keypoints, and a rule-based judge turns them into a rep.
  * **Placement:** `SetupChecker` requires the head, both shoulders, elbows, and hands, held still before the round starts.
  * **Reps:** `RepJudge` counts a push-up from how far the head drops, then checks the lockout and the shoulder line. A rejected rep carries a reason.
* **Opponent, this version:** `BotOpponent` plays the other side on the same phone. `BattleScreen` shows that side as a mannequin, not as a camera image. `OpponentSource` is the seam a real opponent will plug into.
* **Backend (Upcoming):** FastAPI with WebSocket relay and a database for accounts, match history, tiers, and form feedback. The socket carries rep events and an avatar, not video.

```
[ Phone A ]                         [ Phone B ]  (Upcoming)
camera frames stay here             camera frames stay here
ML Kit -> RepJudge                  ML Kit -> RepJudge
local preview                       local preview
        \                               /
         \---- rep event + avatar ----/
              (no video on this path)
```

Today both sides of that path are still one phone: the user plus `BotOpponent`.

---

## 2.2 Class Diagrams

### UI Flow & Classes

```
            +-------------------+
            |    LoginScreen    |
            +-------------------+
                      |
                      v
            +-------------------+
            |    HomeScreen     |
            +-------------------+
            | - selectExercise()|
            | - showTier()      |
            +-------------------+
                      |
          ------------------------------
          |                            |
          v                            v
+-------------------+        +-------------------+
|    QueueScreen    |        |   HistoryScreen   |
+-------------------+        +-------------------+
          |                            |
          v                            v
+-------------------+        +-------------------+
|    SetupScreen    |        |  FeedbackScreen   |
+-------------------+        +-------------------+
          |
          v
+-------------------+
|   BattleScreen    |
+-------------------+
          |
          v
+-------------------+
|   ResultScreen    |
+-------------------+

* QueueScreen    : Matchmaking queue, opponent search, waiting status
* SetupScreen    : Camera preview, placement guide, full-body detection check
* BattleScreen   : PoseEstimator + RepJudge, opponent avatar & live score (BattleViewModel)
* ResultScreen   : Winner, valid / invalid reps, tier point change
* HistoryScreen  : Match list, pace comparison chart (HistoryViewModel)
* FeedbackScreen : Form issues, suggested fixes, progress over matches
```

---

## 2.3 Implementation Details

- **View.** Screens draw state and pass input up. `BattleScreen` shows the user's camera, both scores, the reject reason, and the opponent mannequin.
- **ViewModel.** `RepCounterViewModel` owns the camera and the judge for the 60-second round. `BattleViewModel` adds the opponent's reps and ends on the same clock. `HomeViewModel` and `MatchingViewModel` cover the lobby and the bot queue.
- **Model.** `PoseFrame`, `RepEvent`, `Matchup`, `BattleResult`, and `UserProfile` are the data objects. Profile and match history sit in memory for now.
- **On-device judging.** `PoseEstimator` reads ML Kit keypoints. `RepJudge` counts a push-up when the head drops far enough and the arms lock out again. If not, the rep is rejected with a reason such as "Go lower" or "Lock out your arms".
- **Privacy.** Camera frames are used for the local preview and for ML Kit, then discarded. They are not stored and not sent. The other side of a battle is drawn as a mannequin. **(Upcoming)** A real match will send that avatar (keypoints) and rep events only. The video still will not leave the phone.
- **Latency.** The user's own count is decided on the device, so it does not wait on a server. The mannequin starts its dip in the same turn the opponent's rep event arrives. **(Upcoming)** The live channel stays that small event, not a video stream, so the other phone can move the avatar without encoding or playing back frames.
- **External libraries.** Google ML Kit Pose Detection, `camera`, `permission_handler`, `provider`.
- **Backend (Upcoming).** Auth, matchmaking against a person, the WebSocket relay, tiers, history, and saved form feedback. `web_socket_channel` is not a dependency yet.

---

## 2.4 Design Patterns

(Upcoming)
