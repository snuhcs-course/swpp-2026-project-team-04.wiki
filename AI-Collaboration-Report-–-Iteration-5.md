# AI Collaboration Report: Iteration 5 (2026-11-21 ~ 2026-12-04)

Evidence through 2026-12-04 KST, compiled by PM Sangwoo Hahn (Sangwoo-Hahn) from the four member records and input-only logs: 21 selected Codex inputs (PM) and 153, 203 and 257 Claude Code inputs exported with the course Session Exporter. **Full input prompts:** [Prompt Log](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log).

## 1. Where AI was used

| Owner | Tools and examples | Record |
| --- | --- | --- |
| Sangwoo Hahn (Sangwoo-Hahn), PM | Codex: pose scoring, SQLite contention, ranking follow-ups, closed WebSocket handling, pose replay, P19 verification. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/Sangwoo-Hahn.md) |
| Jinyoung Park (ishlove77) | Claude Code (Opus 5.5): Google sign-in, friends, simulated matching, rankings, load tests, failover. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/ishlove77.md) |
| Hyunwoo Song (hyun-1210) | Claude Code (Opus 5.5) and a read-only reviewer: setup timeout, telemetry, account-scoped exercise archive, reports. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/hyun-1210.md) |
| Woohyun Song (g1fted13) | Claude Code (Opus 5.5), its read-only reviewer, and Claude Design: arcade stages and artwork, tutorial and result UI. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/g1fted13.md) |

People chose scoring and design rules, approved shared-file exceptions, ran device checks and made merge decisions; GitHub Codex reviews gave SHA-specific feedback.

## 2. Prompt history

One representative input per member, verbatim.

**[Sangwoo Hahn](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#sangwoo-hahn-pm) · 11-28**

> P20에서 내 후속으로 남긴 대전 서버의 닫힌 소켓 예외도 지금 고쳐줘. 한 명의 연결이 끊겨도 다른 경기는 계속되는지 테스트하고, PR 올려서 Codex 리뷰랑 CI 통과하면 머지해줘.

- Decision (no AI proposal recorded): require that another match keeps running after a disconnect; merge only after Codex review and CI.
- Result: send guard plus regression test; a failed first run exposed a wrong result-payload assertion, then corrected. Merged as [#112](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/112) (`161fb19`).

**[Woohyun Song](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#woohyun-song) · 11-28 14:12**

> t=1150으로 바꿔. 디자이너가 11/28에 SPEC 4절(v1.2)과 디자인 원본(TutShotOnline 기본값)도 1150으로 고쳤어. 그러니 progress.md와 PR 본문에는 '원본에서 벗어남'이 아니라 '11/28 SPEC 수정: 960은 바닥 순간 10ms 뒤라 GOOD이 거의 안 보이던 원본 오류'로 적어. 나머지 절차(새 커밋 하나, push, push 후 검증, @codex review 재요청)는 네가 제안한 대로 진행해.

- Decision: t 960 → 1150 per the designer's SPEC v1.2, recorded as a SPEC correction, not a deviation; the agent's proposed follow-up steps were kept.
- Result: A12 tutorial redesign [#110](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/110), final `eda5256`; at 14:45 he asked to resolve the earlier review and check a new Codex comment.

**[Hyunwoo Song](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#hyunwoo-song) · 11-23 13:20**

> 그럼 p6오기전에 못하네. 텔레멘트리는. 다른 것들부터 해야하는 방식으로? 그럼 너가 인지하고 있는 작업순서가 지금 어떻게 되지? 그리고 p13이나 p15는 바로 고치지말고 시안을 artifact로 후보 나눠서 보여줘

- Decision: from the agent's candidates he kept the first for comparison (15:24), relayed D-2 as preferred (17:05), then asked for D-2's layout with D-2+'s pose-analysis styling (11-24 00:23).
- Result: P6 plan ended 11-24; P17 telemetry `9af9717`, P14 [#100](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/100) `38726e8`, P13 [#106](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/106) `7bc473c`, P15 [#119](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/119)/[#125](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/125) `fa0c4fb`.

**[Jinyoung Park](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#jinyoung-park) · 11-27 00:11**

> 유져의 실력 추정치는 최근 5개의 경긱 각가을 평균을 구하고 그것의 median으로 해서 평가를 좀 해줘. 그리고 그 user의 닉네임이 배틀시에 떠야함. 내 생각에는 그렇게 구한 실력추정치를 저장해 놓은 자료구조를 만들고 실제 어떤 유저가 배틀 시에는 실력추정치에 가장 가까운 실력추정치의 유저의 가상 플레어가 뜨도록. 또한 현 플레이어의 실력 추정치도 최근 5개의경기 median 이용.

- Decision: picked agent options ("1번" 00:16, "A" 00:22); real players first (00:14), 15 s wait (00:15) cut to 10 s (02:25; `battleVirtualWait` in `battle_protocol.dart` at `320f578`); asked how KO wins count and proposed time scaling (02:22–02:23); PM approved `/internal/skills` (02:17).
- Result: P10 [#102](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/102), `5d7bc6e`, showed the copied user's nickname; A21 (from 12-03) switched to generated nicknames ([#139](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/139), `4d9866b`).

## 3. What worked

- Codex connected recorded landmarks, runtime judge and scorer in [P18 #116](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/116), exposing the gap between regression pass and judgement accuracy across 48 recordings.
- [#112](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/112) paired a narrow send guard with a test keeping the unaffected match running. [P19 #140](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/140) consolidated CI, device observations, local match results and a separately labelled dummy-input run.
- [P20 #111](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/111) separated load and skill-index benchmarks, measuring queue delay and data-processing cost independently.

## 4. Errors and detection

In P20, Claude inferred an early server exit from a process-name filter; a later port collision revealed the still-running server, invalidating two runs. A reviewer caught lifetime-average CPU presented as a five-second sample; the report was recomputed from timed samples. In #112, Codex's wrong result-payload assertion was exposed by a failing test and corrected to the actual fields.

## 5. Revisions

The PM changed the knee-rep policy from +5 to 0 across scorer, tutorial expectation and online score reconciliation ([Knee scoring](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/94)). In [P12 #86](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/86), review required the global deadline before both cameras opened and the setup deadline afterwards; the revision applied this to periodic checks and requests, with boundary regressions.

## 6. Manual changes and next iteration

The cited P12/P14/P17 edits and several arcade steps record no manual code edits; PM and load-test logs separate human decisions and checks from agent edits. No code edit is attributed without a member's record. Next: record the intended invariant before prompting, verify run environment and review SHA, and keep real-device evidence separate from simulated inputs.
