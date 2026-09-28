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
(Upcoming)

## 5. Functional Requirements
(Upcoming)

## 6. Non-Functional Requirements
(Upcoming)

## 7. User Interface Requirements
(Upcoming)
