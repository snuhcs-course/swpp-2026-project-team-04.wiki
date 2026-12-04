from cd import Figure

f = Figure(
    "er-diagram",
    "Figure 7 · Database schema (SQLite through the Django ORM)",
    "All ids are BigAutoField. PK primary key, FK foreign key, UQ unique. As on main 320f578 (2026-12-04), migrations accounts 0006, matches 0005, telemetry 0001.",
)
L = f.layer("accounts · telemetry", "#F4FBE6")
c = L.column(gap=40)
c.box("fr", "accounts_friendrequest", attrs=["PK id", "FK from_user_id → user", "FK to_user_id → user", "created_at", "accepted_at (null = request still open)"],
      note="UQ (least(from,to), greatest(from,to)); CHECK from ≠ to")
c.box("fi", "accounts_friendbattleinvite", attrs=["PK id", "FK from_user_id → user", "FK to_user_id → user", "exercise (push_up | squat)", "status (pending | accepted | declined | cancelled)", "created_at · accepted_at", "character (inviter's character id)"],
      note="UQ from_user_id WHERE status = pending")
c = L.column()
c.box("u", "accounts_user", attrs=["PK id", "UQ login_id (4–20, [a-z0-9_])", "nickname (1–12)", "password (bcrypt-SHA256 hash)", "UQ google_sub (null for id/password)", "height_cm · weight_kg · body_consent_at", "created_at · last_login"])
c.box("te", "telemetry_telemetryevent", attrs=["PK id", "UQ event_id (uuid)", "event", "FK user_id → user (null, SET_NULL)", "session_id · attempt_id", "UQ match_id (battle_finished only)", "ts · app_version · data (JSON)", "received_at"])
M = f.layer("matches", "service")
c = M.column(gap=40)
c.box("m", "matches_match", attrs=["PK id", "FK user_id → user", "client_id (phone uuid or result_id)", "exercise · opponent_name", "my_reps · opponent_reps", "my_score · opponent_score (null before 11-02)", "played_at · outcome · reason"],
      note="UQ (user_id, client_id); INDEX (user_id, -played_at, -id); INDEX played_at")
c.box("mf", "matches_matchfeedback", attrs=["PK id", "FK user_id → user", "client_id", "summary (JSON, with issues)", "report (JSON FormReport)", "updated_at"], note="UQ (user_id, client_id); joined to Match on read")
c = M.column()
c.box("ob", "matches_onlinebattle", attrs=["PK id", "UQ match_id", "UQ result_id (= Match.client_id)", "status (active | finished | void)", "kind (main | friend | legacy)", "reason · player_ids (JSON)", "started_at · ended_at"], note="No FK: written by the battle server")
f.show_legend = False
f.css = '.cols{gap:120px}.row{gap:120px}'
E = f.edge
E("fr", "u", "uses", "N : 1 (from, to)")
E("fi", "u", "uses", "N : 1 (from, to)")
E("m", "u", "uses", "N : 1")
E("mf", "u", "uses", "N : 1")
E("mf", "m", "plain", "(user, client_id) 0..1 : 1")
E("ob", "m", "plain", "result_id = client_id")
E("te", "u", "uses", "N : 0..1")
if __name__ == "__main__":
    from pathlib import Path; print(f.render(Path(__file__).parent / "out"))
