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
|Rev.1.2|2026-10-08|Architecture figure added; implementation details restored, with privacy and latency|
|Rev.1.3|2026-10-08|UI flow matched to the wireframe; architecture figure labels Client and Backend|
|Rev.1.4|2026-10-08|UI flow redrawn as a class diagram|

# 2. System Design

## 2.1 System Architecture

The running app is an on-device Android client. A match server is a later step, behind the same opponent interface the bot uses now.

* **Client:** Flutter, MVVM (`screens/` → `viewmodels/` → `services/`, `models/`). One match is Home → matching → versus → pose setup → a 60-second battle → result.
* **On-device vision:** the camera preview stays on the phone. Google ML Kit Pose Detection reads keypoints, and a rule-based judge turns them into a rep.
  * **Placement:** `SetupChecker` requires the head, both shoulders, elbows, and hands, held still before the round starts.
  * **Reps:** `RepJudge` counts a push-up from how far the head drops, then checks the lockout and the shoulder line. A rejected rep carries a reason.
* **Opponent, this version:** `BotOpponent` plays the other side on the same phone. `BattleScreen` shows that side as a mannequin, not as a camera image. `OpponentSource` is the seam a real opponent will plug into.
* **Backend (Upcoming):** FastAPI with WebSocket relay and a database for accounts, match history, tiers, and form feedback. The socket carries rep events and an avatar, not video.

![System architecture](system-architecture-v3.jpg)

Today both sides of that path are still one phone: the user plus `BotOpponent`. The backend box is upcoming.

---

## 2.2 Class Diagrams

### UI Flow & Classes

```
            +----------------------+
            |      HomeScreen      |
            +----------------------+
            | - showTier()         |
            | - startBattle()      |
            +----------------------+
                      |
                      v
            +----------------------+
            |    MatchingScreen    |
            +----------------------+
            | - search()           |
            | - cancel()           |
            +----------------------+
                      |
                      v
            +----------------------+
            |     VersusScreen     |
            +----------------------+
            | - startSetup()       |
            | - leaveGame()        |
            +----------------------+
                      |
                      v
            +----------------------+
            |   MatchSetupScreen   |
            +----------------------+
            | - guidePlacement()   |
            | - becomeReady()      |
            +----------------------+
                      |
                      v
            +----------------------+
            |     BattleScreen     |
            +----------------------+
            | - countRep()         |
            | - rejectRep()        |
            | - timeUp()           |
            +----------------------+
                      |
                      v
            +----------------------+
            |     ResultScreen     |
            +----------------------+
            | - showOutcome()      |
            | - goHome()           |
            | - matchAgain()       |
            +----------------------+

* HomeScreen       : Tier, last match, and the battle button. A failed
                     profile load stays on this screen.
* MatchingScreen   : Opponent search. Cancel returns home. A failed search
                     stays here and can be tried again.
* VersusScreen     : The opponent just found. Leaving returns home and
                     does not save a match.
* MatchSetupScreen : SetupScreen for this match. Ready after the body stays
                     in view, then Start or a 3 s countdown opens the battle.
                     A denied camera or a camera error stays on this screen.
* BattleScreen     : Both scores, the opponent avatar, and the reject reason.
                     Time up is an overlay on this screen, then the result.
                     Leaving returns home and does not save the match.
                     A camera failure can restart the match from here.
* ResultScreen     : Win, loss, or draw, both scores, and accuracy.
                     Home, or another match.
```

---

## 2.3 Implementation Details

- **View Layer**
  - Flutter screens render UI state and forward user input to ViewModels.
  - `BattleScreen` shows the camera preview, both players' rep counts, the opponent's pose-based avatar, and the reason when a rep is rejected.

- **ViewModel Layer**
  - `BattleViewModel` manages matchmaking, the battle state, and events from both the local rep judge and the opponent.
  - `HistoryViewModel` loads match history and form feedback.

- **Model Layer**
  - `PoseFrame`, `RepEvent`, `Match`, and `UserProfile` define data objects.

- **On-Device Rep Judging**
  - `PoseEstimator` extracts body keypoints from camera frames.
  - `RepJudge` computes joint angles (e.g., elbow angle for push-ups) and counts a rep only when the full motion is completed with enough depth and extension. Otherwise it reports the reason, such as insufficient depth or incomplete extension.
  - Camera video never leaves the device.

- **Privacy**
  - Camera frames stay on the phone and are never sent. The other player is drawn as an avatar, not from a video.
  - **(Upcoming)** A real match sends that avatar (keypoints) and rep events only.

- **Latency**
  - The user's rep is judged on the device, and the opponent avatar starts moving as soon as the rep event arrives.
  - **(Upcoming)** The live channel stays that small event, not a video stream, so the other phone does not wait on encoded frames.

- **External Libraries**
  - **Google ML Kit Pose Detection**: On-device body keypoint detection.
  - **camera**: Camera preview and frame stream for pose estimation.
  - **web_socket_channel** (Upcoming): Real-time rep and avatar updates during a match.

- **Future Database (Optional)**
  - `User(id, username, email, password, tier, tierPoints)`
  - `Match(id, exercise, durationSec, startedAt, endedAt)`
  - `MatchParticipant(id, matchId, userId, validReps, invalidReps, result, tierPointDelta)`
  - `FormFeedback(id, participantId, accuracy, issues, summary)`

---

## 2.4 Design Patterns

(Upcoming)
