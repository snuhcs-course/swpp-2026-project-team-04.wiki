# Project: GymRats — Real-Time 1v1 Exercise Battles

## Table of contents
* [1. Document Revision History](#1-document-revision-history)
* [2. Overview](#2-overview)
* [3. Test Responsibility & Schedule](#3-test-responsibility--schedule)
> * [3.1 Who](#31-who)
> * [3.2 When](#32-when)
* [4. Unit & Integration Testing](#4-unit--integration-testing)
> * [4.1 Plan](#41-plan)
> * [4.2 Results](#42-results)
* [5. AI Module Testing](#5-ai-module-testing) (Iteration 3)
* [6. Acceptance Testing](#6-acceptance-testing) (Iteration 3 plan, Iteration 4 results)
* [7. Alpha & Beta Testing](#7-alpha--beta-testing) (Iteration 5)

# 1. Document Revision History

|Version|Date|Description|
|-------|----|-----------|
|Rev.1.0|2026-10-22|Initial version: test responsibility and schedule; unit and integration test plan and the first results (Iteration 2)|
|Rev.1.1|2026-10-23|Added the PR #10 results (phone tilt fix) to 4.2|
|Rev.1.2|2026-10-23|App tests re-run on the final Iteration 2 `main` (`9e9a911`); second app coverage attempt on Windows; PR #11 (coverage script)|
|Rev.1.3|2026-10-23|App coverage measured on the final Iteration 2 `main` (`62f6a9d`) with the report as evidence; PR #12 (demo README and video)|

# 2. Overview

This page says who tests what, when the tests run, and what they measured, so that anyone on the team can run the same commands and get the same numbers. Each section has a **Plan** and **Results**. Plans are commitments: if a goal changes, the original stays next to the revised one, and the reason is given in that iteration's Results.

| Iteration | Newly required | Keep updated |
|---|---|---|
| 2 | Test Responsibility & Schedule; Unit & Integration Testing (plan and first results) | – |
| 3 | AI Module Testing (thresholds and first results); Acceptance Testing (plan) | Unit & Integration |
| 4 | Acceptance Testing (results) | Unit & Integration, AI Module |
| 5 | Alpha & Beta Testing (plan, execution, results) | All of the above |

# 3. Test Responsibility & Schedule

## 3.1 Who

Each component has one owner who writes and maintains its tests. The areas match the ownership in [Design Documentation 2.3.11](Design-Documentation#2311-who-owns-what).

| Component | Code | Tests | Owner |
|---|---|---|---|
| Rep judging, pose setup, phone placement (on-device AI module) | `lib/services/pose/`, `lib/services/device/`, `rep_counter_viewmodel.dart`, `setup_viewmodel.dart`, `setup_screen.dart`, `match_setup_screen.dart` | `test/services/pose/`, `test/services/device/`, `test/viewmodels/rep_counter_*`, `setup_viewmodel_*`, `test/screens/setup_*`, `match_setup_*` | Hyunwoo Song |
| AI battle and form feedback | `lib/services/opponent/`, `lib/services/feedback/` (analysis and phone store), `battle_viewmodel.dart`, `battle_screen.dart`, `result_screen.dart`, `feedback_screen.dart` | `test/services/opponent/`, `form_analyzer_test`, `form_report_store_test`, `battle_viewmodel_test`, `battle_screen_test`, `result_screen_test`, `feedback_screen_test` | Hyunwoo Song |
| Accounts, history, saved feedback (app) | `lib/services/auth/`, `lib/services/user/`, `lib/services/api/`, `lib/services/feedback/form_summary.dart`, the auth, login, sign-up, home, history and feedback view models, the login, sign-up, home shell, history and match feedback screens, `match_record_card.dart` | `test/services/auth/`, `test/services/user/`, `test/services/api/`, `form_summary_test`, the tests of those view models and screens, `auth_flow_test`, `test/models/` (auth session, match record, feedback summary) | Jinyoung Park |
| REST API (Django) | `server/accounts/`, `server/matches/`, `server/gymrats/` | `server/tests/` | Jinyoung Park |
| Battle result saving (battle server ↔ Django) | `server/lib/result_store.dart`, `server/matches/internal.py` | `test/services/online/battle_result_store_test.dart`, `server/tests/test_results.py` | Jinyoung Park |
| Online battle and avatars (app and battle server) | `lib/services/online/`, `lib/shared/battle_protocol.dart`, `server/lib/battle_server.dart`, `api_authenticator.dart`, the online lobby, online battle and profile screens, avatar widgets | `online_battle_integration_test`, `api_authenticator_test`, `public_wss_smoke_test`, `online_*` and `profile` screen tests, avatar model, store and widget tests | Sangwoo Hahn |
| Home, AI matching and versus screens, shared widgets, theme | `lib/services/matching/`, `home_screen.dart`, `matching_screen.dart`, `versus_screen.dart`, `lib/widgets/` (others), `lib/theme/` | `home_*`, `matching_*`, `versus_*` tests, `test/widgets/` (others), `test/theme/`, `design_tokens_test`, `main_test` | Woohyun Song (PM) |

**Policy for new code**
* The author of a feature or a fix writes its tests and submits them in the same pull request. A bug fix starts with a test that fails before the fix.
* Whoever changes a file updates its tests in the same pull request, even in another owner's area.
* Tests never use the real network, the team server, the camera, ML Kit, or secure storage. They use the fakes in `gymrats_app/test/support/`.
* The PM runs the full suite with coverage on the submitted commit at the end of each iteration and updates 4.2.

## 3.2 When

| When | What runs | Who | Must pass to merge |
|---|---|---|---|
| Before opening a pull request, and again after the last change | `flutter analyze`, `flutter test` in `gymrats_app/`; `pytest` in `server/` when `server/` changed | PR author | Yes. The PR description lists the commands, the commit, and the pass/fail counts. |
| Pull request review | Reviewer checks the reported results and that new code has tests | AI review (Claude Code, Codex), then the PM | The PM approves only with passing results. |
| After a battle server deploy (opt-in) | `public_wss_smoke_test.dart` against the team server (see 4.1) | Sangwoo Hahn | – |
| End of each iteration | Full suite with coverage on the submitted commit; results recorded in 4.2 | PM | – |

There is no CI (GitHub Actions) yet; all tests run on the developers' machines.

# 4. Unit & Integration Testing

## 4.1 Plan

### Frameworks

| Component | Test framework | Mocking / isolation | Coverage tool |
|---|---|---|---|
| Model, ViewModel, Service (app) | `flutter_test` | Hand-written fakes in `test/support/` (camera, pose estimator, repositories, matchmaker, opponent, rep sound); `MockClient` from `package:http/testing.dart` for `ApiClient` | `flutter test --coverage` (lcov) + `tools/coverage_by_layer.py` |
| View (screens, widgets) | `flutter_test` widget tests | Fake repositories, fake camera and pose estimator, in-memory stores | Same |
| Battle server (Dart, `server/lib/`) | `flutter_test`, real `BattleServer` on loopback sockets | Fake result store, local `HttpServer` standing in for Django | Not measured (outside the Flutter package) |
| REST API (Django) | `pytest`, `pytest-django` | Django test client, in-memory SQLite, fixed test secrets (`gymrats/test_settings.py`) | `pytest-cov` |

### Unit and integration tests

Most tests are unit tests of one class with fakes around it. These tests check several parts working together:

| Integration test | Parts together |
|---|---|
| `test/services/online/online_battle_integration_test.dart` | `OnlineBattleSession` clients and the real `BattleServer` over loopback WebSockets: login check, FIFO matching, ready timeout, rep deduplication and conflicts, pose relay, reconnect grace, forfeit and void, the server-decided result |
| `test/services/online/battle_result_store_test.dart` | `BattleServer` → `HttpResultStore` → a local HTTP server: start, result and void saved once, retries, restart recovery |
| `test/auth_flow_test.dart`, `test/main_test.dart` | `GymRatsApp` with in-memory repositories: log-in and sign-up to home, home → matching → versus → setup → battle → result → home |
| `test/demo/*_test.dart` | The demo apps (pose setup, rep judging, AI battle, accounts and history) driven through their view models and screens with the fake camera and pose fixtures |
| `server/tests/` | URL routing, serializers, views, JWT authentication and the database together, through the Django test client |
| `test/services/online/public_wss_smoke_test.dart` (opt-in) | The app's session against the deployed server over WSS. Skipped by default. |

### Coverage goals by layer (line coverage)

| Layer | Code | Target | Why |
|---|---|---|---|
| Model | `lib/models/` | 90% | Plain data and JSON parsing; cheap to test fully |
| ViewModel | `lib/viewmodels/` | 90% | Holds the app's logic and state transitions |
| Service | `lib/services/` | 85% | Rep judging, networking and storage; a few platform calls need a real device |
| View | `lib/screens/`, `lib/widgets/` | 75% | Some widgets wrap platform views (camera preview, WebView) that widget tests cannot drive |
| REST API (Django) | `server/accounts/`, `server/matches/`, `server/gymrats/` | 90% | Business rules, authentication, and data integrity |
| Battle server (Dart) | `server/lib/` | – (no number yet) | Behavior-tested through the integration tests above; line coverage once it has its own Dart package |

### Scope & exclusions

* **Excluded from the numbers:** `lib/demo/` (manual entry points). `lib/main.dart`, `lib/config/`, `lib/shared/` and `lib/theme/` are counted in "Other", not in a layer. Files that no test loads (interfaces, constants) do not appear in lcov.
* **Covered only by manual checks on a phone:** the device parts of `camera_service.dart`, `pose_estimator.dart` and `pose_camera_view.dart` (real camera, ML Kit), the gravity and gyroscope channel in `MainActivity.kt`, and the three.js avatar page in the WebView. Their logic is tested through fakes.
* **Server:** tests use an in-memory SQLite database and a fast password hasher (`MD5PasswordHasher` in `test_settings.py`); production uses bcrypt. `wsgi.py` is only loaded by gunicorn.

### Reproducible commands

Environment: Flutter stable with Dart `^3.13.4` (`gymrats_app/pubspec.yaml`), Python 3.12. No environment variables are needed: the server tests set their own throwaway secrets.

```sh
# App (from the repository root)
cd gymrats_app
flutter pub get
flutter analyze
flutter test --coverage                     # all tests; writes coverage/lcov.info
python3 ../tools/coverage_by_layer.py coverage/lcov.info --html coverage/by-layer.html

# If a single coverage run crashes (macOS: flutter_tester segfault) or stops after
# "getSourceReport: Service has disappeared" (Windows), run each file and merge:
mkdir -p coverage/parts
for f in $(find test -name '*_test.dart'); do
  flutter test --coverage --coverage-path "coverage/parts/$(echo "$f" | tr / _).info" "$f"
done
python3 ../tools/coverage_by_layer.py 'coverage/parts/*.info' --html coverage/by-layer.html

# Opt-in live check against the team server (signs up two throwaway test_ accounts)
flutter test test/services/online/public_wss_smoke_test.dart --dart-define=RUN_PUBLIC_BATTLE_SMOKE=true

# REST API (from the repository root)
cd server
python3.12 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m pytest --cov=accounts --cov=matches --cov=gymrats --cov-report=term-missing
```

`tools/coverage_by_layer.py` merges one or more lcov files and prints the per-layer table used in 4.2 (a line counts as covered when any test hit it).

## 4.2 Results

### Iteration 2

**Summary**

| Component | Frameworks | Target | Actual | Date | Commit | Command / Report |
|---|---|---|---|---|---|---|
| Model | flutter_test | 90% | 98.1% (210 / 214 lines) | 10/23 | `62f6a9d` | per-file `flutter test --coverage`, merged with `tools/coverage_by_layer.py` |
| ViewModel | flutter_test, fakes | 90% | 94.4% (837 / 887) | 10/23 | `62f6a9d` | same |
| Service | flutter_test, MockClient, fakes | 85% | 92.0% (1592 / 1731) | 10/23 | `62f6a9d` | same |
| View | flutter_test (widget) | 75% | 91.6% (3169 / 3460) | 10/23 | `62f6a9d` | same |
| App, other (`main.dart`, `shared/`, `theme/`) | flutter_test | – | 91.2% (146 / 160) | 10/23 | `62f6a9d` | same |
| App, total | | – | 92.3% (5954 / 6452) | 10/23 | `62f6a9d` | same |
| REST API (Django) | pytest, pytest-django, pytest-cov | 90% | **96%** (484 statements, 20 missed) | 10/22 | `bf141af` | `.venv/bin/python -m pytest --cov=…` |
| Battle server (Dart) | flutter_test, loopback sockets | – | not measured | 10/21 | `706694f` | 34 tests in three files in `test/services/online/` |

`62f6a9d` is `main` at the end of Iteration 2 and the head of `iteration-2-demo`. It adds only the demo README and video (PR #12) to `9e9a911`, so the app tests run on `9e9a911` cover the same code. Since `bf141af` (`main` after PR #9), only the app's phone-tilt code and its tests (PR #10), `tools/coverage_by_layer.py` (PR #11) and the demo README and video (PR #12) changed; the server did not, so the REST API results on `bf141af` also hold for `62f6a9d`.

App coverage on `62f6a9d` was measured by Jinyoung Park one test file at a time, with the commands in 4.1: 73 lcov files, one for each test file except the opt-in live check (`public_wss_smoke_test.dart`, skipped by default), merged with `tools/coverage_by_layer.py`. The report is under **Evidence** below. On Windows the same measurement stopped in coverage collection (`getSourceReport: Service has disappeared`) on `bf141af` (10/22) and `9e9a911` (10/23), even one file at a time and with `--concurrency=1`. The first results, reported in PR #9 on `706694f` (10/21), were Model 95.8%, ViewModel 94.4%, Service 91.3% and View 91.7%.

**Tests**

* App coverage, `62f6a9d` (10/23, Jinyoung Park): each of the 73 test files run on its own with `flutter test --coverage`, then merged: 5,954 of 6,452 lines in `lib/` (92.3%; `lib/demo/` excluded).
* App, `9e9a911` (10/23, Windows, after `flutter clean`): `flutter test` 675 passed, 0 failed, 1 skipped.
* App, `bf141af` (10/22, Flutter 3.47.5, Dart 3.13.4, Windows): `flutter test` 673 passed, 0 failed, 1 skipped (`public_wss_smoke_test`, the opt-in live check). `flutter analyze`: no issues.
* App, `706694f` (10/21, Flutter 3.47.5, macOS): 663 passed, 0 failed, 1 skipped; `flutter analyze`: no issues. Coverage was measured one test file at a time, because a single `flutter test --coverage` run crashed (flutter_tester segfault).
* REST API, `bf141af`: `pytest` 76 passed, 0 failed, 0 skipped (Python 3.12.3, Django 5.2.7).
* Every layer meets its target. Gaps: the least-covered app files are the camera preview (`widgets/pose_camera_view.dart`, 8.8%) and the 3D avatar WebView (`widgets/pose_avatar_view.dart`, 30.3%), which widget tests cannot drive, and the debug-only synthetic battle for testing the network with one phone (`screens/online_synthetic_battle_screen.dart`, `services/online/synthetic_battle_pose.dart`, both 0%); none of them pulls its layer below the target. The battle server has no line coverage number yet (it sits outside the Flutter package; plan: give it its own `pubspec.yaml` and measure it with `dart test --coverage`), and the REST API misses `wsgi.py` and the branches for two uploads of the same battle racing each other (`IntegrityError` in `matches/views.py` and `matches/internal.py`).

**Results reported in pull requests** (each PR states its own run before merge)

| PR | Branch | Commit | `flutter analyze` | `flutter test` | `pytest` |
|---|---|---|---|---|---|
| #6 | `feat/auth_history` | `982afcc` | no issues | 444 passed | 39 passed |
| #7 | `feat/round_30s` | `3103a30` | did not finish (analyzer crash on that machine) | 506 passed | not re-run (server unchanged) |
| #8 | `feat/online-battle` | – | passed | 571 passed, 1 skipped | – |
| #9 | `feat/history_feedback` | `706694f` | no issues | 663 passed, 1 skipped | 74 passed; 76 passed after merging `main` |
| #10 | `fix/phone-tilt-during-round` | `e7b0ab0` | not run on the author's machine; no issues on the PM's re-run (10/23) | 128 passed in the 5 related test files; 675 passed, 1 skipped on the PM's re-run (10/23) | not re-run (server unchanged) |
| #11 | `docs/coverage-script` | `2b33aea` | – | – (adds `tools/coverage_by_layer.py` only) | – |
| #12 | `docs/iteration-2-demo` | `a37a2c6` | – | – (adds the demo README and video only) | – |

**Evidence**

App line coverage by layer on `62f6a9d` (`tools/coverage_by_layer.py` HTML report: input files and layer totals, then every file):

<p align="center">
<img width="700" alt="App coverage by layer: input files and layer totals" src="images/testing/iter2-app-coverage-summary.png" />
</p>

<p align="center">
<img width="480" alt="App coverage per file, part 1" src="images/testing/iter2-app-coverage-files-1.png" />
<img width="480" alt="App coverage per file, part 2" src="images/testing/iter2-app-coverage-files-2.png" />
</p>

REST API coverage and test output on `bf141af`:

<p align="center">
<img width="700" alt="REST API coverage report" src="images/testing/iter2-server-coverage.png" />
</p>

<p align="center">
<img width="900" alt="REST API pytest output" src="images/testing/iter2-server-pytest.png" />
</p>

# 5. AI Module Testing

To be completed in Iteration 3. The module under test is the on-device rep judging ([Design Documentation 2.3.2](Design-Documentation#232-rep-judging-on-device-ai-module)).

# 6. Acceptance Testing

To be completed in Iteration 3 (plan) and Iteration 4 (results).

# 7. Alpha & Beta Testing

To be completed in Iteration 5.
