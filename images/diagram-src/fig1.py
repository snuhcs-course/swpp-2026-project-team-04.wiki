from cd import Figure

f = Figure(
    "system-architecture",
    "Figure 1 · System architecture",
    "Client–server. Everything that touches the camera stays on the phone; the server pairs players, keeps the battle clock and score, and stores accounts and results.",
)
f.show_legend = False
f.css = ".cols{gap:70px}.row{gap:90px}.box{max-width:420px}"

P = f.layer("PHONE A · PHONE B (Android, Flutter, MVVM)", "#F4FBE6")
c = P.column(gap=26)
c.box("ui", "Screens + view models", attrs=["home, 게임 시작 (online · arcade · friend battle)", "battle stage, game report, character's talk,", "  운동일지 (archive), weekly rankings, tutorial"])
c.box("ai", "On-device AI module", stereo="pose → rep",
      attrs=["CameraService → ML Kit pose (33 landmarks)", "SetupChecker (pose setup + phone angle)", "push-up RepJudge (+ validity MLP, knee evidence)", "SquatRepJudge · HoldJudge (plank, chair)", "PhoneTiltMonitor (gravity + gyroscope)"])
c.box("game", "Game layer (pure Dart)", attrs=["BattleRules · BattleGame · PlayerGameScore", "BotOpponent at ArcadeAiLevel 1–16 (arcade)", "ArcadeStarJudge · ArcadeProgress"])
c.box("local", "On-phone storage", attrs=["secure storage: JWT, character, settings,", "  missions, arcade progress, tutorial seen", "files: newest 20 form reports, 100 hold records"])

S = f.layer("AWS LIGHTSAIL · SEOUL · one instance (52.78.38.225)", "service")
c = S.column(gap=26)
c.box("nginx", "nginx", attrs=["HTTPS / WSS, IP-address certificate", "/api/ → gunicorn 127.0.0.1:8000", "/ws/v1/battle → battle server :8080", "/api/internal/ → 404"])
c = S.column(gap=26)
c.box("bs", "Dart battle server", stereo="WebSocket, in memory",
      attrs=["FIFO queue per exercise, friend pairing", "simulated opponent after 10 s (skill index)", "setup clocks, ready sync, 30 s round clock", "scores reps with the app's game layer, KO, result"])
c.box("dj", "Django REST API", stereo="gunicorn · DRF",
      attrs=["accounts: sign-up, log-in, Google, body info", "friends and battle invites", "matches, feedback, stats, weekly rankings", "telemetry events · internal endpoints"])
c.box("db", "SQLite", stereo="database", attrs=["users, friends, invites, matches, feedback,", "online battles, telemetry (Figure 7)"])
c.box("timers", "systemd timers", attrs=["health check every 30 s (restart after 3 fails)", "SQLite backup off the host every 12 h", "certificate renewal every 6 h"])

X = f.layer("OUTSIDE", "#F1F3F7")
c = X.column(gap=26)
c.box("google", "Google Sign-In", attrs=["the phone gets an ID token (google_sign_in)", "Django checks it against Google's keys"])
c.box("store", "One Store", attrs=["alpha 1.0.1 (11/30), beta (12/03)"])
c.box("backup", "Off-host backup (rclone remote)", attrs=["compressed SQLite copies"])

E = f.edge
E("ui", "ai", "uses")
E("ai", "game", "creates", "RepEvent")
E("ui", "nginx", "uses", "REST over HTTPS (JWT)")
E("ai", "nginx", "creates", "WSS: rep events + grade, pose keypoints ≤10 fps")
E("nginx", "bs", "uses", "WSS")
E("nginx", "dj", "uses", "HTTP")
E("bs", "dj", "creates", "loopback + shared secret: JWT check, results, skills, telemetry")
E("dj", "db", "uses", "ORM")
E("timers", "backup", "creates", "rclone")
E("dj", "google", "uses", "verify token")

if __name__ == "__main__":
    from pathlib import Path; print(f.render(Path(__file__).parent / "out"))
