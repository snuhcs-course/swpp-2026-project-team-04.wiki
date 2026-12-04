from cd import Figure

f = Figure(
    "backend",
    "Figure 6 · Backend: Dart battle server and Django REST API",
    "server/ on one AWS Lightsail instance. As on main 320f578 (2026-12-04). nginx: /api/ → gunicorn :8000, /ws/v1/battle → battle server; /api/internal/ is not forwarded.",
)

B = f.layer("BATTLE SERVER · server/lib, server/bin (Dart)", "viewmodel")
c = B.column(gap=14)
c.box("bs", "BattleServer", tag="lib/battle_server.dart",
      attrs=["-_players: Map<String, _Player>", "-_queue: ListQueue<_Player> (FIFO)", "-_matches: Map<String, _Match>", "+rules: BattleRules", "-_skills: SkillIndex (refresh 5 min)",
             "durationMs 30 000 · countdownMs 3 000", "readyTimeoutMs 60 000 · setupTimeoutMs 30 000", "setupLimitMs 90 000 · reconnectMs 10 000", "heartbeatTimeoutMs 15 000 · virtualAfterMs 10 000"],
      methods=["+start(address, port) / close()", "handles: session.ping · clock.sync · queue.join", "  queue.cancel · match.setup · match.setup_ok", "  match.ready · rep.submit · match.leave", "  match.resume (+ pose.frame relay)"],
      note="Keeps every socket, timer and match in memory; Django keeps nothing live.")
c.box("match", "_Match · _Player · _Simulation", attrs=["_Match: id · players · roster · status", "  (preparing → scheduled → playing →", "   finished | cancelled | void)", "  setupLeft · setupDeadline · setupLimit", "  games: PlayerGameScore per player", "_Player: identity · socket · exercise ·", "  avatar · friend? · acceptVirtual · queuedAt", "_Simulation: player · planned reps ·", "  setupAt · readyAt"])
c = B.column(gap=14)
c.box("auth", "ApiAuthenticator", attrs=["implements BattleAuthenticator"], methods=["+authenticate(token): BattleIdentity?"], note="Checks the JWT with GET /api/users/me on 127.0.0.1.")
c.box("brs", "BattleResultStore", stereo="interface", methods=["+started(matchId, startAt, players)", "+finished(result) / voided(matchId, reason)", "+recover(bootedAt)"])
c.box("bt", "BattleTelemetry", stereo="interface", methods=["+battleFinished(event)"])
c.box("ss", "SkillSource", stereo="interface", methods=["+loadSkills(): List<SkillRecord>"])
c.box("hrs", "HttpResultStore", attrs=["X-Results-Secret on every call"], methods=["→ /internal/battles/*, /internal/results", "→ /internal/telemetry/battle", "→ /internal/skills"])
c.box("idx", "SkillIndex", tag="lib/skill_matchmaker.dart", attrs=["one list per exercise, sorted by estimate", "defaultSkill = 9"],
      methods=["SkillIndex.build(records)", "+estimateOf(id, exercise)  O(1)", "+nearest(exercise, skill, excludeId)  O(log n)"],
      note="Estimate = median valid reps of the latest 5 countable battles.")
c.box("sim", "SimulatedPlayer · SimulatedNames", attrs=["id sim-<12 hex> · displayName (made up)", "expectedReps 1–60 · copiedId?"],
      methods=["SimulatedPlayer.forPlayer(index, playerId, ...)", "+planReps(): ~15 % excellent, 0–2 shallow"])

SH = f.layer("SHARED · gymrats_app/lib (pure Dart)", "model")
c = SH.column(gap=14)
c.box("proto", "battle_protocol.dart", tag="shared/", attrs=["battleSetupTimeout 30 s", "battleVirtualWait 10 s", "battleReasons · isBattleAvatarId", "isBattleFriendId · checkedPose"])
c.box("rules", "BattleRules · PlayerGameScore", tag="models/, services/game/", attrs=["the same points, combo, fever and KO", "on the phone and on the server"])

D = f.layer("DJANGO REST API · server/ (Python, DRF)", "service")
c = D.column(gap=14)
c.box("accv", "accounts.views", attrs=["SignUpView · LoginView", "GoogleLoginView (verify Google ID token)", "MeView · BodyInfoView"])
c.box("frv", "accounts.friends_views", attrs=["FriendsView · FriendRequestsView", "FriendRequestAnswerView", "FriendInvitesView · FriendInviteView", "FriendInviteActionView"],
      note="INVITE_TTL 1 min · ACCEPT_HOLD 2 min")
c.box("mv", "matches.views · matches.rankings", attrs=["MatchListView (GET page, POST save)", "MatchStatsView · MatchFeedbackView", "FeedbackUploadView", "WeeklyRankingView"])
c.box("iv", "matches.internal", attrs=["ResultSaveView · BattleStartView", "BattleVoidView · BattleRecoverView", "SkillsView"], note="Loopback + X-Results-Secret only")
c.box("tv", "telemetry.views", attrs=["EventBatchView (app)", "BattleFinishedView (internal)"])
c = D.column(gap=14)
c.box("user", "User", stereo="AbstractBaseUser", attrs=["login_id (unique) · nickname", "password (bcrypt) · google_sub?", "height_cm? · weight_kg? · body_consent_at?"])
c.box("freq", "FriendRequest", attrs=["from_user · to_user · accepted_at?", "unique per pair (either way round)"])
c.box("finv", "FriendBattleInvite", attrs=["from_user · to_user · exercise", "status · accepted_at? · character", "one pending invite per inviter"])
c.box("m", "Match", attrs=["user · client_id (unique per user)", "exercise · opponent_name · reps", "my_score? · opponent_score?", "outcome · reason · played_at"])
c.box("mf", "MatchFeedback", attrs=["user · client_id · summary (JSON)", "report (JSON) · updated_at"])
c.box("ob", "OnlineBattle", attrs=["match_id · result_id? · status", "kind (main | friend | legacy)", "reason · player_ids · started/ended_at"])
c.box("te", "TelemetryEvent", attrs=["event_id (unique) · event · user?", "session_id · attempt_id · match_id?", "ts · app_version · data (JSON)"])

E = f.edge
E("bs", "match", "owns")
E("bs", "auth", "uses")
E("bs", "brs", "uses")
E("bs", "bt", "uses")
E("bs", "ss", "uses")
E("bs", "idx", "owns")
E("bs", "sim", "creates")
E("hrs", "brs", "implements")
E("hrs", "bt", "implements")
E("hrs", "ss", "implements")
E("sim", "idx", "uses")
E("bs", "proto", "uses")
E("bs", "rules", "uses")
E("hrs", "iv", "creates", "HTTP loopback")
E("hrs", "tv", "creates", "HTTP loopback")
E("auth", "accv", "creates")
E("accv", "user", "uses")
E("frv", "freq", "uses")
E("frv", "finv", "uses")
E("mv", "m", "uses")
E("mv", "mf", "uses")
E("mv", "ob", "uses")
E("iv", "m", "uses")
E("iv", "ob", "uses")
E("tv", "te", "uses")

if __name__ == "__main__":
    from pathlib import Path; print(f.render(Path(__file__).parent / "out"))
