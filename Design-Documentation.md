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

The flow is the one in [User Interface Requirements](Requirements-and-Specifications#7-user-interface-requirements). Screen IDs (1-1, 2-1, …) are the wireframe IDs. A dashed line is a state of the same screen, not another class. Login, history, and form-feedback screens are not in this flow.

```
HomeScreen                              1-1
|  profile load failed .............. 1-2   Try again
|  tap "1v1 Battle"
v
MatchingScreen                          2-1
|  search failed ..................... 2-2   Try again
|  cancel dialog ..................... 2-3   Continue, or Back to Home
|  opponent found, about 3 s
v
VersusScreen                            3-1   Match found
|  leave dialog ....................... 3-2   Leave -> Home, match not saved
|  tap "Start pose setup"
v
MatchSetupScreen                        4-1 guiding -> 4-2 ready
|  hosts SetupScreen
|  no camera access ................... 4-3   Open settings, or Try again
|  camera or pose error ............... 4-4   Retry
|  tap Start, or auto-start after 3 s of Ready
v
BattleScreen                            5-1 rep counted, 5-2 not counted
|  camera failed ...................... 5-3   Try again restarts the match
|  leave dialog ....................... 3-2   Home, match not saved
|  timer hits 0:00
v
time-up overlay                         6-1   still BattleScreen
|  tap "See result"
v
ResultScreen                            7-1
|  Home ............................... back to 1-1
|  Match again ........................ back to 2-1
```

* `HomeScreen` shows the tier, the last match, and the battle button.
* `MatchingScreen` searches for an opponent. Cancel and a failed search stay on this screen.
* `VersusScreen` shows the found opponent. Leaving here does not save a match.
* `MatchSetupScreen` is `SetupScreen` inside the match, with the leave-game button. Ready needs the body in view for 1.5 s. One bad moment does not drop Ready; about 0.5 s does. Start, or 3 s of Ready, opens the battle.
* `BattleScreen` shows the user's camera, both scores, the opponent avatar, and the reject reason. `BattleViewModel` runs the 60 s clock. Time up is an overlay on this screen, not a separate class.
* `ResultScreen` shows WIN, LOSE, or DRAW, both scores, and the user's counted reps, rejected reps, and accuracy.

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
