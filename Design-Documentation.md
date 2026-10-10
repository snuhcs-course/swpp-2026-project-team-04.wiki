# Project: GymRats — Real-Time 1v1 Exercise Battles

## Table of contents
* [1. Document Revision History](#1-document-revision-history)

* [2. System Design](#2-system-design)
> * [2.1 System Architecture](#21-system-architecture)
> * [2.2 Class Diagrams](#22-class-diagrams)
>> * [2.2.1 Frontend](#221-frontend)
>> * [2.2.2 Backend](#222-backend) (Upcoming)
> * [2.3 Implementation Details](#23-implementation-details)
> * [2.4 Design Patterns](#24-design-patterns) (Upcoming)
> * [2.5 UI Design System](#25-ui-design-system)

# 1. Document Revision History

|Version|Date|Description|
|-------|----|-----------|
|Rev.1.0|2026-09-28|Initial version|
|Rev.1.1|2026-10-09|Replaced the class diagram with a UML diagram of the Flutter client|
|Rev.1.2|2026-10-10|Added 2.5 UI Design System: colors, fonts, text sizes, spacing, corner radius, components, and the pose setup screen changes|

# 2. System Design

## 2.1 System Architecture

The running app is an on-device Android client. A match server is a later step, behind the same opponent interface the bot uses now.

* **Client:** Flutter, MVVM (`screens/` → `viewmodels/` → `services/`, `models/`). One match is Home → matching → versus → pose setup → a 60-second battle → result.
* **On-device vision:** the camera preview stays on the phone. Google ML Kit Pose Detection reads keypoints, and a rule-based judge turns them into a rep.
  * **Placement:** `SetupChecker` requires the head, both shoulders, elbows, and hands, held still before the round starts.
  * **Reps:** `RepJudge` counts a push-up from how far the head drops, then checks the lockout and the shoulder line. A rejected rep carries a reason.
* **Opponent, this version:** `BotOpponent` plays the other side on the same phone. `BattleScreen` shows that side as a mannequin, not as a camera image. `OpponentSource` is the seam a real opponent will plug into.
* **Backend (Upcoming):** FastAPI with WebSocket relay and a database for accounts, match history, tiers, and form feedback. The socket carries rep events and an avatar, not video.

![System architecture](system-architecture-v4.jpg)

Today both sides of that path are still one phone: the user plus `BotOpponent`. The backend box is upcoming.

---

## 2.2 Class Diagrams

### 2.2.1 Frontend

The screen classes of the Flutter client, in the order the user meets them. The
arrows are the transitions of
[Requirements and Specifications &#167;7](Requirements-and-Specifications#7-user-interface-requirements):
solid for moving forward, dashed for going back.

<p align="center">
<img width="1150" alt="Class Diagram (Frontend)" src="images/class-diagram/ui-flow.png" />
</p>

### 2.2.2 Backend

(Upcoming)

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

---

## 2.5 UI Design System

Every screen uses one set of colors, fonts, text sizes, spacing, and corner radius. The source of truth in code is `gymrats_app/lib/theme/app_theme.dart`. The wireframe in [Requirements 7](Requirements-and-Specifications#7-user-interface-requirements) shows where things go on each screen; this section says which color, font, size, and spacing to use. When the two disagree, this section wins and the wireframe is updated.

Colors and fonts are in the code today. The text sizes, spacing and radius names, and the pose setup changes (2.5.8) are added in Iteration 2.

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
| `AppColors.card` | `#141821` | Cards, panels, dialogs |
| `AppColors.cardHigh` | `#1C212D` | A selected or pressed card; one step above `card` |
| `AppColors.border` | `#262D3C` | Card borders, dividers, empty progress tracks |
| `AppColors.textPrimary` | `#EEF1F6` | Main text and icons |
| `AppColors.textSecondary` | `#A0A9BA` | Supporting text |
| `AppColors.textMuted` | `#5B6478` | Hints, placeholders, disabled text |
| `AppColors.accent` | `#C6FF3D` | Lime. The player ("me"), the main action, a counted rep, the ready state |
| `AppColors.opponent` | `#FF4F81` | Pink. The opponent only |
| `AppColors.warning` | `#FFB547` | Amber. A rejected rep, "needs improvement", the last 10 seconds, camera and permission problems |

* Lime always means the player or the next action. Pink always means the opponent and is never used for buttons or errors.
* There is no green and no red. Success is lime, and every problem is amber.
* Over the camera preview, use `background` at 0.6 alpha behind buttons and at 0.85 alpha behind panels.

### 2.5.3 Fonts

| Name | Font | Weights | Use |
|------|------|---------|-----|
| `AppFonts.headline` | Black Han Sans | Regular only | Korean headings (`headline*` styles) |
| `AppFonts.number` | Oxanium | Bold (700) only | Numbers and English (`display*`, `titleLarge`, `labelLarge`). It has no Korean glyphs, so Korean falls back to the body font. |
| `AppFonts.body` | IBM Plex Sans KR | 400, 500, 700 | Everything else, and the fallback for the other two |

### 2.5.4 Text sizes

Pick a style by role. The last column lists the sizes now in the code that move to that style. When a size appears in two rows, the font decides: Oxanium goes to a `display*` or `titleLarge` style, Black Han Sans to a `headline*` style, and IBM Plex Sans KR to a `title*` or `body*` style.

| Style | Font | Size | Weight | Use | Replaces |
|-------|------|------|--------|-----|----------|
| `displayLarge` | Oxanium | 96 | 700 | The main score and the WIN / LOSE word (5-1, 7-1) | 108, 92 |
| `displayMedium` | Oxanium | 64 | 700 | Big numbers on the match found (3-1) and time-up (6-1) screens | 76, 60 |
| `displaySmall` | Oxanium | 40 | 700 | Timers, other large numbers, the ":" between two scores | 48, 44, 34, 32, 30 |
| `titleLarge` | Oxanium | 24 | 700 | Small numbers such as match history scores, English nicknames | 28, 26, 22, 20 |
| `headlineLarge` | Black Han Sans | 32 | – | A screen's main line, e.g. the home greeting | 36 |
| `headlineMedium` | Black Han Sans | 26 | – | The verdict line, e.g. "5개 차이로 이겼어요!" | 24 |
| `headlineSmall` | Black Han Sans | 22 | – | Button labels, card titles, one-line guidance | 22 |
| `titleMedium` | IBM Plex Sans KR | 18 | 700 | Titles inside cards, names | 20, 18 |
| `bodyLarge` | IBM Plex Sans KR | 16 | 400 | Body text, instructions | 16, 15 |
| `bodyMedium` | IBM Plex Sans KR | 14 | 400 | Supporting text | 14, 13 |
| `bodySmall` | IBM Plex Sans KR | 12 | 500 | Captions and small labels ("나", "상대") | 12, 11 |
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

Values now in the code that are not steps (2, 3, 5, 6, 7, 10, 14, 18, 22, 28) move to the nearest step. Border widths (1 and 2 px) are not spacing.

### 2.5.6 Corner radius

| Name | Radius | Use | Replaces |
|------|--------|-----|----------|
| `AppRadius.small` | 12 | Small boxes inside a card: tiles, tags, input fields | 12 |
| `AppRadius.card` | 18 | Cards, panels, and all buttons. `AppTheme.cardRadius` points to it. | 14, 16, 20 |
| `AppRadius.sheet` | 24 | Dialogs, bottom sheets, the top corners of a bottom panel | 24 |
| Pill (`StadiumBorder`) | full | Badges, chips, progress bars | 5 |

### 2.5.7 Components

* **Main action:** `AccentButton` (lime, radius 18, `headlineSmall` label, optional `bodyMedium` hint). At most one per screen, at the bottom.
* **Other buttons:** `FilledButton` with the theme colors (lime fill, `background` text) for actions in dialogs and error states, such as "다시 시도". Minimum height 48, radius 18, `titleMedium` label. `OutlinedButton` with an `AppColors.border` outline for the second choice, such as "계속하기".
* **Cards:** the theme's `Card` (`card` fill, 1 px `border`, radius 18) with 16 padding.
* **Badges:** pill shape, `labelLarge` for English or `bodySmall` for Korean, padding 12 × 4.
* **Progress bars:** pill shape, height 8, `border` track, filled with the owner's color (lime for the player, pink for the opponent).
* **Icons:** 24 px (28 px inside `AccentButton`). Every tap target is at least 48 × 48.

### 2.5.8 Pose setup screens (4-1 to 4-4)

These screens are the only ones that still use their own green and white, and their text is in English. Iteration 2 moves them onto the standard above (`setup_screen.dart`, `pose_camera_view.dart`, `setup_checker.dart`, `setup_viewmodel.dart`, `camera_service.dart`).

**Colors and sizes**

| Element | Now | New |
|---------|-----|-----|
| Screen and camera placeholder background | `Colors.black` | `AppColors.background` |
| Ready color (frame, message, progress, Start) | `Colors.greenAccent` (`#69F0AE`) | `AppColors.accent` |
| Frame when not ready | `Colors.white24`, 2 px | `AppColors.border`, 2 px (ready: `accent`, 8 px) |
| Back and camera switch buttons | white icon on `black45` | `textPrimary` icon on `background` at 0.6 alpha |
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

The wireframe images 4-1 to 4-4 follow the `main` branch, so they are redrawn after this change is merged.

### 2.5.9 Keeping to the standard

* **Test (Iteration 2):** `test/design_tokens_test.dart` reads the files in `lib/screens/` and `lib/widgets/` and fails when it finds a raw color, `fontSize:`, or a bare number in padding, gaps, or radius. It runs with the other unit tests.
* **Pull requests:** the reviewer compares the changed screens with the wireframe and this section.
* **Coding agents (Iteration 2):** an instruction file at the repository root (`CLAUDE.md` or `AGENTS.md`) points to this section, so generated code uses the same names.
