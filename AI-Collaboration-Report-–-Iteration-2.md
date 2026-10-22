# AI Collaboration Report: Iteration 2 (2026-10-09 ~ 2026-10-23)

- **Written by:** Woohyun Song (PM)
- **Contributors:** Jinyoung Park, Hyunwoo Song, Sangwoo Hahn, Woohyun Song
- **Tools used:** Claude Code (Opus 5.5), Cursor coding agent, Codex, Claude app and Claude Design (PM)
- **Full input prompts:** [Prompt Log](AI-Collaboration-Report-–-Iteration-2-–-Prompt-Log)

## 1. Where AI Was Used
- **Accounts, match history, saved feedback** (Jinyoung, Claude Code): Django API (`server/accounts/`, `server/matches/`), sign-up, login and history in the app; `ef56e43`, `30874e2`, `982afcc` (PR #6) and `98e3c3b`, `706694f` (PR #9).
- **Form feedback, phone placement, 30 s rounds** (Hyunwoo, Cursor): `FormAnalyzer`, `PhoneTiltMonitor`, `battleDuration`; `0554756`, `932c46b`, `a09839e` (PR #7).
- **Matching, battle server, online battle, avatars, HTTPS** (Sangwoo, Codex): `cfe7a1e`, `52292c6`, `8adbc60`, `db13f4e`, `a89889d` (PR #8).
- **PM design work** (Woohyun, Claude app and Claude Design): wireframes and flow charts, the UI design system, architecture and class diagrams, slide graphics; first review of PRs #6–#9.
- **Not used, or limited on purpose:**
  - Approving and merging PRs, and pushing to the wiki: only the PM does these, so a person signs off on every change.
  - Commits: agents commit only when the author asks (Sangwoo: "내가 커밋한다고 하면 그 때에만 커밋하도록 해줘").
  - Testing on a real phone (camera, phone tilt) was done by people.

## 2. Prompt History (one per member; all in the Prompt Log)
- [Jinyoung, 10-21] "android studio로 한번 해보자"
- [Hyunwoo, 10-11] "지금은 코드를 쓰기 전에 계획을 줘. 계획은 질문으로 끝난다." (P-01)
- [Sangwoo, 10-15] "실제 관절 좌표 동기화는 확실히 좌표와 관절값만 보내고, 추가로 상대가 고른 상대 아바타도 무엇인지 전송해야해."
- [Woohyun, 10-22] "… System Architecture 그림을 우리 midterm presentation 슬라이드에 있는 것과 같은 그림으로 수정하고, Class Diagram도 수정하자."

## 3. What AI Did Well
- **Client–server check:** a local run of the Dart result store against Django exposed a chunked body Django read as empty, which unit tests missed; fixed with a test (`result_store.dart` L136–138).
- **Reviewer subagent:** before PR #6 it caught a password length counted in UTF-16 units and a weak JWT secret being accepted (`5fbec5d`, `982afcc`); before PR #9, an app pre-posting a row under a `result_id` (`test_results.py` L238).
- **Server in 20 minutes:** Codex deployed the FIFO battle server with HTTPS/WSS and a self-renewing certificate (10-17 19:16–19:36; `cfe7a1e`).
- **PR reviews:** found what tests missed: lost offline battles (PR #6), a sensor channel shared by setup and battle (PR #7; fix in PR #10), a ping sent only in a 100 ms window (PR #8, open).
- **Wireframes from code:** Claude Design screens drawn from `lib/screens` with the real text and colors; the flow charts reuse them, so one edit updates every flow (`aace711`).

## 4. Hallucinations / Errors
- **APK that broke login:** Codex reported "테스트 462개 통과" after reinstalling, but sign-up on the phone failed. Its own build lacked Android plugin registration, which unit tests cannot see. Sangwoo caught it on the phone (~11 min, one orphaned account); a check now runs before installs (`tools/diagnose/`).
- **Design Documentation draft:** two independent agents checked it against the code and found about 30 wrong or imprecise claims (e.g. "all traffic is HTTPS" while port 80 still serves `/api/`); fixed before upload.
- **Review comment off the diff:** a PR #7 comment pointed at unchanged code (L618), where GitHub allows no comment; the PM noticed and it moved to L525.
- **Knee rule:** the knee check misread a toe plank as a knee push-up in a test recording; Hyunwoo caught it by re-watching the video (P-06).
- **Wrong framework:** Claude Code followed the wiki's old FastAPI note although the team had chosen Django; the server was rewritten and redeployed (PR #6).

## 5. Prompt Revisions
- Sangwoo: "이제 카메라로 내 자세를 인식해서 아바타가 실제 움직임을 따라 하도록 연결해줘." (Codex built a PC webcam tracker) → "… 이미 만들어둔 관절 감지 프로그램과 연동하여 … 버튼 하나만 추가해서 제작해줘." Naming the input and the exact UI gave the toggle view.
- Jinyoung: "지금 연결 해놨는데 한번 test 해봐" → "android studio로 한번 해보자". The emulator has no lock screen, so the agent could drive and record the flow itself.
- Woohyun: "일단 iter1 기준 wireframe을 만들어주고, …" → "… in-app 화면은 그대로 두고 화살표에 있는 텍스트만 영어로 수정해줘." Naming what must stay kept the edit to the arrow labels.

## 6. Manual Fixes and Why
- No hand edits to app or server code this iteration.
- The PM resolved the one-line PR #9 conflict in `server/.gitignore` in the GitHub editor (`a6f9554`); Claude does not push for him.
- For PR #9, Jinyoung ran the production deploy himself because the agent's permission check blocked it.
- Sangwoo chose the avatars and the joint-coordinate sync himself.

## 7. Takeaway for Iteration 3
- Have a separate agent check every AI-written document against the code before publishing.
- A build is done when it works on a phone, not when the unit tests pass.
