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

## 2. Project Abstract

GymRats is an Android application that turns bodyweight exercises such as push-ups, pull-ups, and sit-ups into short, real-time 1v1 battles.
Two users of a similar tier are matched, and each phone's camera runs an on-device pose estimation model that counts only valid repetitions using rule-based checks on joint angles.
When a rep is rejected, the app immediately explains why (e.g., insufficient depth or incomplete extension) so users can correct their form during the match.
Instead of streaming camera video, each player's rep count and a keypoint-based avatar are synced to the opponent over a persistent WebSocket connection, creating a shared workout experience while protecting privacy.
The player with more valid reps wins, and match results update tier points on a ladder from Bronze to Master so that every user keeps facing opponents at their own level.
After each match, the app analyzes the recorded pose data to show valid and invalid reps, accuracy, a pace comparison against the opponent, and concrete form feedback such as reduced depth in the late phase or left-right imbalance.
A match history tracks how the user's technique improves over time, helping users improve beyond simply increasing their rep count.

## 3. Customer

**General audience**
* Anyone who wants to do simple bodyweight exercises at home but finds working out alone boring and hard to sustain.

**Specific customer types**
* **Fitness beginners:** People who want to start working out but feel self-conscious at the gym. They look for a fun, low-pressure way to exercise at home, want to learn correct form, and prefer to compete against opponents at their own level.
* **Gym rats and competitive exercisers:** People who already work out regularly and are driven by competition. They want real opponents to push them harder, a tier ladder to climb, and detailed feedback to keep improving their technique.

## 4. Competitive Landscape

We compare GymRats with **Push Up Arena**, a push-up 1v1 battle, and **Kemtai**, an AI form-correction fitness app.
Push Up Arena offers 1v1 push-up matches but does not teach form, while Kemtai corrects form but has no competition.
GymRats combines both and shows the opponent as a pose-based avatar.

| | Push Up Arena | Kemtai | Ours |
|---|:---:|:---:|:---:|
| Real-time 1v1 match | O | X | O |
| Opponent shown as a pose-based avatar | X | X | O |
| Immediate reason for rejected reps | X | O | O |
| Post-match form feedback | X | O | O |
| Pace comparison against the opponent | O | X | O |

## 5. Functional Requirements

### 5.1 Setting Up the Camera Before a Push-Up Round

**User Story:**

As a user exercising at home, I want the app to tell me how to position myself in front of the phone and confirm that my body is fully visible, so that my push-ups are counted correctly once the round starts.

**Acceptance Criteria:**

1. **Positioning Guide**
   - Given the setup screen is open and the camera is running
   - When the user is not positioned correctly
   - Then GymRats shows what to do next, such as "Step into the camera view", "Move back a little", "Move closer to the camera", "Face the camera", or which body parts are not visible

2. **Becoming Ready and Starting**
   - Given the user is facing the camera with all required body parts visible
   - When the user holds the position for a short moment
   - Then GymRats marks the user as "Ready" and starts the round when the user taps "Start" or, without a tap, after a 3-second countdown ("Starting in 3...")

3. **Camera Permission Denied**
   - Given the user has not allowed camera access
   - When the setup screen opens
   - Then GymRats explains that the camera is needed and that the video never leaves the phone, and offers "Try again" or "Open settings"

---

### 5.2 Counting Push-Ups with Immediate Feedback on Rejected Reps

**User Story:**

As a fitness beginner, I want the app to count only correctly performed push-ups and tell me right away why a rep was not counted, so that I can fix my form during the round.

**Acceptance Criteria:**

1. **Counting a Valid Rep**
   - Given a round is in progress and the user starts from extended arms
   - When the user lowers their body deep enough and pushes back up to full extension with level shoulders
   - Then GymRats increases the valid rep count by one

2. **Rejecting an Incorrect Rep**
   - Given a round is in progress
   - When the user performs a rep without enough depth, without full arm extension, with tilted shoulders, or too fast
   - Then GymRats does not count the rep, increases the invalid rep count, and immediately shows the reason ("Go lower", "Lock out your arms", "Keep shoulders level", or "Slow down")

3. **User Not Detected**
   - Given a round is in progress
   - When the user's head leaves the camera view in the middle of a rep
   - Then GymRats discards that attempt without counting it as valid or invalid, and waits for extended arms before counting again

---

### 5.3 Finishing a Battle and Checking the Result

**User Story:**

As a user in a 1v1 push-up battle, I want the battle to end after a fixed time and see who won and how many of my reps counted, so that I know how well I did against my opponent.

**Acceptance Criteria:**

1. **Time Up**
   - Given a battle is in progress with a 60-second timer
   - When the timer reaches zero
   - Then GymRats stops counting, turns off the camera, saves the battle, and shows "TIME UP" with the final score and the result ("You win!", "So close! You lost", or "Draw")

2. **Leaving Early**
   - Given a battle is in progress
   - When the user presses Back and taps "Leave game" in the "Leave the game?" dialog
   - Then GymRats ends the battle and goes back to Home without saving it

3. **Result Summary**
   - Given "TIME UP" is shown
   - When the user taps "See result"
   - Then GymRats shows WIN, LOSE, or DRAW with the margin, both players' scores, and the user's counted reps, rejected reps, and accuracy

## 6. Non-Functional Requirements

| Category | Requirement |
|---|---|
| Performance | On-device pose estimation must run at 15 FPS or higher during setup and a round on the Samsung Galaxy S22 and Galaxy S23. |
| Response Latency | The result of a rep (count increase or rejection reason) must appear on the screen within 300 ms after the rep is completed. |
| Accuracy | For correctly performed push-ups, the valid rep count must match a manual count with at least 90% accuracy, and at least 90% of intentionally incorrect reps (e.g., half reps) must be rejected. |
| Privacy | Camera video and images must never leave the device. Pose estimation and rep judging run entirely on the phone. |

## 7. User Interface Requirements

The wireframe follows the screens implemented on the `main` branch and shows the app's Korean on-screen text as it appears in the app.
Each screen has an ID (e.g., **4-2**) that is used in 7.2, where button names are given in English.

* **Blue arrow:** user input (tap or Back)
* **Gray dashed arrow:** automatic transition
* **Red dashed arrow:** failure case
* **Blue tag:** a screen shown in the other flow image

#### Flow 1. Starting a match
![Flow 1: Starting a match](images/wireframe/flow-1-start-match.png)

#### Flow 2. Battle and result
![Flow 2: Battle and result](images/wireframe/flow-2-battle-result.png)
