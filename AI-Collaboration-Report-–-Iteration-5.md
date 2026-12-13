# AI Collaboration Report: Iteration 5 (2026-11-21 ~ 2026-12-04)

- **Written by:** Sangwoo Hahn (PM)
- **Contributors:** Woohyun Song, Jinyoung Park, Hyunwoo Song, Sangwoo Hahn
- **Tools used:** Codex (Sangwoo); Claude Code (Opus 5.5) (Jinyoung, Hyunwoo, Woohyun; Hyunwoo and Woohyun also used its read-only `reviewer` subagent); Claude Design and Claude on claude.ai for specs and mockups (Woohyun); the GitHub Codex PR review bot
- **Full input prompts:** [Prompt Log](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log); member records: `docs/ai-collaboration/iteration-5/`

## 1. Work shared with AI

GymMouse used Codex and Claude Code to implement and test changes to its exercise battles. The PM used Codex for pose evaluation and server reliability. The other three members used Claude Code for matchmaking, reports and the arcade, and Woohyun also used Claude Design. People chose scoring rules, checked movement on phones and decided which changes to merge. The [team prompt log](AI-Collaboration-Report-–-Iteration-5-–-Prompt-Log) links the original inputs. Four examples below show what each person asked and what happened next.

## 2. Four prompts and their outcomes

**[Sangwoo Hahn](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/ai-collaboration/iteration-5/Sangwoo-Hahn.md) · P20 follow-up.** “한 명의 연결이 끊겨도 다른 경기는 계속되는지 테스트하고” specified what the other players should experience. Codex exercised two matches and fixed the send path for a closed connection. Its first assertion expected the wrong fields in the result. Checking the actual message corrected the test before [#112](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/112) merged.

**[Jinyoung Park](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/ai-collaboration/iteration-5/ishlove77.md) · P10.** “현 플레이어의 실력 추정치도 최근 5개의경기 median 이용.” Jinyoung specified the estimate and chose to match live players first. After considering early knockouts and wait times, the team settled on a ten-second wait before assigning a simulated opponent. [#102](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/102) shipped that behaviour. A later decision gave the opponent a generated nickname.

**[Hyunwoo Song](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/ai-collaboration/iteration-5/hyun-1210.md) · P14.** “p13이나 p15는 바로 고치지말고 시안을 artifact로 후보 나눠서 보여줘” asked for alternatives before implementation. Hyunwoo kept one draft for comparison, chose the D-2 layout and took the pose-analysis styling from another candidate. This gave the report in [#100](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/100) a specific layout the team could check on a phone.

**[Woohyun Song](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/ai-collaboration/iteration-5/g1fted13.md) · A12.** “t=1150으로 바꿔.” Woohyun explained that the earlier tutorial frame caught the GOOD label just after impact, when it was barely visible. He specified the revised frame and asked the agent to document why the design changed. The corrected still shipped in [#110](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/110).

## 3. Where AI helped

For [P18](https://github.com/snuhcs-course/swpp-2026-project-team-04/pull/116), Codex replayed 48 recordings through the judge and scorer. The tests passed, yet six incomplete push-ups counted and only eleven of twenty valid squats counted. Reporting both results made the user-facing problem visible. The team recorded agent hours and some estimates. Nobody measured how long the same work would have taken without assistance.

## 4. Errors and their cost

During the load test, Claude inferred from a process-name search that the server had stopped. A port collision exposed the still-running process. Jinyoung discarded two runs, costing about ten minutes. On Hyunwoo’s phone, a chart showed numbers without bars even though its widget test passed. He checked the rendered bars after the fix, at a cost of one rebuild and reinstall.

## 5. A revision that changed the result

In P14, “이레퍼런스들 참조해서 디자인 수정해봐” led Claude to change the layout too. Hyunwoo clarified, “아니아니 구성은 바꾸지말고 디자인 스타일만 좀 참조해서 바꿔봐”. With the content structure fixed, the next draft kept D-2’s sections and changed the visual styling. Both instructions are preserved in his [P14 record](https://github.com/snuhcs-course/swpp-2026-project-team-04/blob/320f578/docs/ai-collaboration/iteration-5/hyun-1210.md#L188-L190).

## 6. Human decisions and manual fixes

Hyunwoo recorded no manual code edits for P14. His phone check led him to drop an endurance index that made a full round look worse than a short knockout. Woohyun chose safety-notice design A after Claude recommended B and tested the release on a Galaxy S26+. Next time, the team would specify the behaviour to preserve before asking for a change, then check it on the device where players encounter it.
