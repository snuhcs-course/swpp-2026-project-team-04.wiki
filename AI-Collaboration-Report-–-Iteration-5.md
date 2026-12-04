# AI Collaboration Report: Iteration 5 (2026-11-21 ~ 2026-12-04)

Evidence reviewed through 2026-12-04 KST. Compiled for the team by Sangwoo Hahn (Sangwoo-Hahn). The four member records and their input-only prompt logs below are the source for this synthesis. The PM's log is a selection of 21 Codex inputs; the other three logs are Claude Code inputs exported with the course Session Exporter (153, 203 and 257 inputs; see the Prompt Log header table).

**Full input prompts:** [Prompt Log](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log).

## 1. Where AI was used

| GitHub handle | Name | Iteration 5 role |
| --- | --- | --- |
| Sangwoo-Hahn | Sangwoo Hahn | PM |
| ishlove77 | Jinyoung Park | Member |
| hyun-1210 | Hyunwoo Song | Member |
| g1fted13 | Woohyun Song | Member |

| Owner | Tools and examples | Member evidence |
| --- | --- | --- |
| Sangwoo Hahn (Sangwoo-Hahn) | Codex for pose scoring, SQLite contention, ranking follow-ups, closed WebSocket handling, pose replay and P19 verification. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/Sangwoo-Hahn.md) · [input prompts](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) |
| Jinyoung Park (ishlove77) | Claude Code (Opus 5.5) for Google sign-in, friends, simulated matching, rankings, load tests and failover. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/ishlove77.md) · [input prompts](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) |
| Hyunwoo Song (hyun-1210) | Claude Code (Opus 5.5) and a read-only reviewer for setup timeout, telemetry, the account-scoped exercise archive and reports. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/hyun-1210.md) · [input prompts](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) |
| Woohyun Song (g1fted13) | Claude Code (Opus 5.5), its read-only reviewer, and Claude Design for arcade stages and artwork, tutorial and result UI. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/g1fted13.md) · [input prompts](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) |

People selected scoring and design rules, approved shared-file exceptions, performed observed device checks, and made merge decisions. GitHub Codex reviews supplied SHA-specific feedback.

## 2. Prompt history

One representative input from each member’s log. The wording follows the input log.

**[Sangwoo Hahn](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#sangwoo-hahn-pm) · 11-28**

> P20에서 내 후속으로 남긴 대전 서버의 닫힌 소켓 예외도 지금 고쳐줘. 한 명의 연결이 끊겨도 다른 경기는 계속되는지 테스트하고, PR 올려서 Codex 리뷰랑 CI 통과하면 머지해줘.

Tests fault isolation by requiring an unrelated match to continue after a disconnect.

- AI proposal: not recorded; the input names the fix as a follow-up the PM had left in P20.
- Member's decision: a test that another match keeps running after one disconnect, and merging only after Codex review and CI.
- Result: Codex added a send guard and a regression test in which one disconnect leaves the other match running. A failed first run exposed a wrong result-payload assertion, which was corrected. Codex review reported no issues and CI passed. Merged as [#112](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/112) (`161fb19`).

**[Woohyun Song](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#woohyun-song) · 11-28 14:12**

> t=1150으로 바꿔. 디자이너가 11/28에 SPEC 4절(v1.2)과 디자인 원본(TutShotOnline 기본값)도 1150으로 고쳤어. 그러니 progress.md와 PR 본문에는 '원본에서 벗어남'이 아니라 '11/28 SPEC 수정: 960은 바닥 순간 10ms 뒤라 GOOD이 거의 안 보이던 원본 오류'로 적어. 나머지 절차(새 커밋 하나, push, push 후 검증, @codex review 재요청)는 네가 제안한 대로 진행해.

Ties a concrete animation frame to the visual defect, the revised design specification, and post-change verification.

- AI proposal: the input states that the agent had proposed the follow-up steps (one new commit, push, post-push check, Codex re-review). The agent's own text is not in the input log.
- Member's decision: t changed from 960 to 1150, following the designer's 11/28 SPEC v1.2 revision, and the record calls it a SPEC correction, not a deviation.
- Result: tutorial redesign A12, [#110](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/110), final commit `eda5256` (team schedule). At 14:45 he asked to resolve the earlier Codex review and check a new Codex comment.

**[Hyunwoo Song](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#hyunwoo-song) · 11-23 13:20**

> 그럼 p6오기전에 못하네. 텔레멘트리는. 다른 것들부터 해야하는 방식으로? 그럼 너가 인지하고 있는 작업순서가 지금 어떻게 되지? 그리고 p13이나 p15는 바로 고치지말고 시안을 artifact로 후보 나눠서 보여줘

Surfaces the telemetry dependency and asks for design alternatives before changing the archive or report flow.

- AI proposal: the agent's work order is not recorded. Later inputs show it presented design candidates; he kept the first version for comparison (15:24).
- Member's decision: he relayed that D-2 was preferred (17:05). On 11-24 00:23 he asked for D-2's layout with D-2+'s pose-analysis styling.
- Result (team schedule): P6 telemetry plan ended 11-24; P17 telemetry `9af9717` (11-25), P14 report redesign [#100](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/100) `38726e8`, P13 archive redesign [#106](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/106) `7bc473c`, P15 report access [#119](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/119) and [#125](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/125) `fa0c4fb`.

**[Jinyoung Park](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#jinyoung-park) · 11-27 00:11**

> 유져의 실력 추정치는 최근 5개의 경긱 각가을 평균을 구하고 그것의 median으로 해서 평가를 좀 해줘. 그리고 그 user의 닉네임이 배틀시에 떠야함. 내 생각에는 그렇게 구한 실력추정치를 저장해 놓은 자료구조를 만들고 실제 어떤 유저가 배틀 시에는 실력추정치에 가장 가까운 실력추정치의 유저의 가상 플레어가 뜨도록. 또한 현 플레이어의 실력 추정치도 최근 5개의경기 median 이용.

Specifies a recent-match median, a reusable skill index, and nearest-skill selection for a simulated opponent.

- AI proposal: the agent's options are not in the input log; he picked from numbered and lettered choices ("1번", 00:16; "A", 00:22), and the PM approved the `/internal/skills` exception (02:17).
- Member's decision: real players first (00:14) and a 15 s wait for a real player (00:15). He then had it changed to 10 s (02:25); the app ships 10 s (`battleVirtualWait` in `battle_protocol.dart` at `320f578`). He also asked how a KO win should count toward the estimate and proposed scaling it by time (02:22–02:23).
- Result: P10 [#102](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/102), final commit `5d7bc6e` (team schedule). The simulated opponent showed the copied user's nickname. On 12-03 he started A21, which gives simulated opponents generated nicknames ([#139](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/139), merged as `4d9866b`).

## 3. What worked

- Codex connected recorded landmarks, the runtime judge, and the scorer in [P18 #116](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/116). The artifacts expose the gap between regression pass and judgement accuracy across 48 recordings.
- The shared battle-server change in [#112](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/112) combined a narrow send guard with a test that keeps the unaffected match running. [P19 #140](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/140) consolidated CI, device observations, local match results, and a separately labelled dummy-input run.
- In [P20 #111](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/111), separate load and skill-index benchmarks made queue delay and data-processing cost independently measurable.

## 4. Errors and detection

The P20 notes record that Claude inferred an early server exit from a process-name filter. A subsequent port collision identified the existing server process, invalidating two runs. A reviewer also caught lifetime-average CPU being presented as a five-second sample. The report was recomputed from timed samples. In the PM's WebSocket follow-up, Codex first asserted the wrong result payload; a failed test exposed the assumption and the assertion was corrected to use the actual fields.

## 5. Revisions

The PM changed the original knee-rep policy from +5 to 0. The subsequent change covered the scorer, tutorial expectation and online score reconciliation. For P12, the PM's review required the existing global deadline before both cameras opened and the setup deadline afterwards. The revised implementation applied the same rule to periodic checks and requests and added boundary regressions. [Knee scoring](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/94) · [P12 #86](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/86)

## 6. Manual changes and next iteration

The cited P12/P14/P17 edits and several arcade steps explicitly record no manual code edits. The PM and load-test logs also distinguish human decisions and checks from agent edits. This report attributes no code edits without a member's record. Next iteration, record the intended invariant before prompting, verify run environment and review SHA, and keep real-device acceptance evidence separate from simulated inputs.
