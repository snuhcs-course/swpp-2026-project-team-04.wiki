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

# 2. System Design

## 2.1 System Architecture

The system follows a **client-server architecture**.
The client is an **Android app built with Flutter**, following the **MVVM** pattern with three layers: **View (Screens)**, **ViewModel**, and **Model / Repository**.
Pose estimation and rep judging run entirely on the device, and the backend server handles matchmaking, real-time match relay, results, tiers, and form feedback.

```
[ Android App (Flutter, MVVM) ]
gymrats_app/
├── lib/
│   ├── main.dart                        # App entry, routes, providers
│   │
│   ├── models/                          # Data models
│   │   ├── pose_frame.dart              # Keypoints of one camera frame
│   │   ├── rep_event.dart               # Valid / invalid rep + reject reason
│   │   ├── match.dart                   # Match summary & result
│   │   └── user_profile.dart            # User, tier, tier points
│   │
│   ├── services/
│   │   ├── pose/
│   │   │   ├── pose_estimator.dart      # ML Kit pose detection on camera frames
│   │   │   └── rep_judge.dart           # Rule-based rep counting per exercise
│   │   ├── api_client.dart              # REST API
│   │   └── match_socket.dart            # WebSocket for matchmaking & battle
│   │
│   ├── viewmodels/
│   │   ├── battle_viewmodel.dart        # Matchmaking, battle state, scores
│   │   └── history_viewmodel.dart       # Match history & feedback
│   │
│   └── screens/
│       ├── login_screen.dart            # Login / sign up
│       ├── home_screen.dart             # Tier, exercise selection
│       ├── setup_screen.dart            # Phone placement & full-body check
│       ├── battle_screen.dart           # Live 1v1 battle with opponent avatar
│       ├── result_screen.dart           # Win / loss, reps, tier change
│       ├── history_screen.dart          # Past matches
│       └── feedback_screen.dart         # Form feedback & progress
└── ...

[ Backend Server ]
|-- REST API (auth, profile, history, feedback)
|-- WebSocket (matchmaking, rep events, avatar keypoints, match result)
|-- Database (users, matches, rep events, feedback)

|-- External Libraries
|-- Google ML Kit Pose Detection (on-device body keypoint detection)
|-- camera (Flutter camera preview & frame stream)
|-- web_socket_channel (real-time match communication)
```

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
  - Camera video never leaves the device. Only rep events and keypoints are sent to the server.

- **External Libraries**
  - **Google ML Kit Pose Detection**: On-device body keypoint detection.
  - **camera**: Camera preview and frame stream for pose estimation.
  - **web_socket_channel**: Real-time rep and avatar updates during a match.

- **Future Database (Optional)**
  - `User(id, username, email, password, tier, tierPoints)`
  - `Match(id, exercise, durationSec, startedAt, endedAt)`
  - `MatchParticipant(id, matchId, userId, validReps, invalidReps, result, tierPointDelta)`
  - `FormFeedback(id, participantId, accuracy, issues, summary)`

---

## 2.4 Design Patterns

(Upcoming)
