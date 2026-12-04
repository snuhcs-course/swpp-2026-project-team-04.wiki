# AI Collaboration Report: Iteration 5 (2026-11-21 ~ 2026-12-04)

Evidence reviewed through 2026-12-04 KST. Compiled for the team by Sangwoo-Hahn. The four member records and their input-only prompt logs below are the source for this synthesis.

**Full input prompts:** [Prompt Log](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log).

## 1. Where AI was used

| Owner | Tools and examples | Member evidence |
| --- | --- | --- |
| Sangwoo-Hahn | Codex for pose scoring, SQLite contention, ranking follow-ups, closed WebSocket handling, pose replay and P19 verification. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/Sangwoo-Hahn.md) · [input prompts](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) |
| ishlove77 | Claude Code (Opus 5.5) for Google sign-in, friends, simulated matching, rankings, load tests and failover. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/ishlove77.md) · [input prompts](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) |
| hyun-1210 | Claude Code (Opus 5.5) and a read-only reviewer for setup timeout, telemetry, the account-scoped exercise archive and reports. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/hyun-1210.md) · [input prompts](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) |
| g1fted13 | Claude Code (Opus 5.5), its read-only reviewer, and Claude Design for arcade stages and artwork, tutorial and result UI. | [Report](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/d4342a2/docs/ai-collaboration/iteration-5/g1fted13.md) · [input prompts](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) |

People selected scoring and design rules, approved shared-file exceptions, performed observed device checks, and made merge decisions. GitHub Codex reviews supplied SHA-specific feedback.

## 2. Prompt history

One representative input from each member’s log. The wording follows the input log.

**[Sangwoo Hahn](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#sangwoo-hahn-pm) · 11-28**

> P20에서 내 후속으로 남긴 대전 서버의 닫힌 소켓 예외도 지금 고쳐줘. 한 명의 연결이 끊겨도 다른 경기는 계속되는지 테스트하고, PR 올려서 Codex 리뷰랑 CI 통과하면 머지해줘.

Tests fault isolation by requiring an unrelated match to continue after a disconnect.

**[Woohyun Song](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#woohyun-song) · 11-28 14:12**

> t=1150으로 바꿔. 디자이너가 11/28에 SPEC 4절(v1.2)과 디자인 원본(TutShotOnline 기본값)도 1150으로 고쳤어. 그러니 progress.md와 PR 본문에는 '원본에서 벗어남'이 아니라 '11/28 SPEC 수정: 960은 바닥 순간 10ms 뒤라 GOOD이 거의 안 보이던 원본 오류'로 적어. 나머지 절차(새 커밋 하나, push, push 후 검증, @codex review 재요청)는 네가 제안한 대로 진행해.

Ties a concrete animation frame to the visual defect, the revised design specification, and post-change verification.

**[Hyunwoo Song](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#hyunwoo-song) · 11-23 13:20**

> 그럼 p6오기전에 못하네. 텔레멘트리는. 다른 것들부터 해야하는 방식으로? 그럼 너가 인지하고 있는 작업순서가 지금 어떻게 되지? 그리고 p13이나 p15는 바로 고치지말고 시안을 artifact로 후보 나눠서 보여줘

Surfaces the telemetry dependency and asks for design alternatives before changing the archive or report flow.

**[Jinyoung Park](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log#jinyoung-park) · 11-27 00:11**

> 유져의 실력 추정치는 최근 5개의 경긱 각가을 평균을 구하고 그것의 median으로 해서 평가를 좀 해줘. 그리고 그 user의 닉네임이 배틀시에 떠야함. 내 생각에는 그렇게 구한 실력추정치를 저장해 놓은 자료구조를 만들고 실제 어떤 유저가 배틀 시에는 실력추정치에 가장 가까운 실력추정치의 유저의 가상 플레어가 뜨도록. 또한 현 플레이어의 실력 추정치도 최근 5개의경기 median 이용.

Specifies a recent-match median, a reusable skill index, and nearest-skill selection for a simulated opponent.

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
