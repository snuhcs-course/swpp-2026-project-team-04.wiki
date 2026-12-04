from cd import Figure

f = Figure(
    "client-battle",
    "Figure 3 · Client: battles, rep judging and opponents",
    "Flutter app (gymrats_app/lib), MVVM. As on main 320f578 (2026-12-04). Key members only; + public, - private.",
)

V = f.layer("VIEW · screens/, widgets/", "view")
c = V.column()
c.box("battleS", "BattleScreen", attrs=["+matchup: Matchup", "+myCharacter: String"],
      methods=["-_viewModel: BattleViewModel", "end → ArcadeFlow.afterBattle()"],
      note="Every arcade fight and boss round; also the legacy AI battle (rematch of an old record).")
c.box("versus", "VersusScreen", attrs=["+matchup: Matchup"],
      methods=["SafeWarningDialog before the setup", "→ BattleScreen (arcade)", "→ OnlineBattleScreen (online, friend)"])
c.box("onlineS", "OnlineBattleScreen", attrs=["+session: OnlineBattleSession", "-_counter: RepCounterViewModel", "-_setup: SetupChecker"],
      methods=["-_publishPose() / -_saveReport()", "end → onlineBattleResult() → /result"],
      note="The server owns the clock and the score.")
c.box("arena", "BattleArena", stereo="widget",
      attrs=["BattleStage: HUD, health bar, characters", "BattleCameraArea: camera, status frame", "BattleRejectSign · setup cue board"],
      note="Draws the state and plays events; decides nothing.")
c.box("sounds", "BattleSounds", stereo="widget", methods=["+show(BattleStageState)", "+cue(BattleStageCue)"],
      tag="widgets/sound_battle.dart")

VM = f.layer("VIEWMODEL · viewmodels/", "viewmodel")
c = VM.column()
c.box("arcm", "ArcadeMatchups", stereo="abstract",
      methods=["+fight(stage) / boss(stage, round): Matchup", "+rulesOf(matchup): BattleRules", "+botOf(matchup): BotOpponent", "+battleOf(matchup, ...): BattleViewModel"],
      note="Turns an arcade stage into the battle's inputs (Figure 4).", tag="viewmodels/arcade_viewmodel.dart")
c.box("bvm", "BattleViewModel", stereo="ChangeNotifier",
      attrs=["+matchup: Matchup", "+counter: RepCounterViewModel", "+rules: BattleRules (floor rule applied)", "+characterId: String?",
             "-_opponent: OpponentSource", "-_game: BattleGame", "-_setup: SetupChecker?", "-_repository: UserRepository",
             "+state: BattleState"],
      methods=["+start() / pause() / resume() / retry() / leave()", "ends on time-up or KO, saves the match",
               "  (MatchRecord + FormReport)"],
      note="BattlePhase: starting → setup → playing → timeUp | failed | left")
c.box("rcvm", "RepCounterViewModel", stereo="ChangeNotifier",
      attrs=["+exercise: ExerciseType", "-_camera: CameraService", "-_estimator: PoseEstimator", "-_phoneTilt: PhoneTiltMonitor",
             "-_judge: ExerciseRepJudge", "+passDepth: double", "+reps: Stream<RepEvent>", "+repRecords · formSamples · formPoses"],
      methods=["+start() / finish() / pause() / resume()", "+switchCamera() / retry()"],
      note="One camera, one judge and one tilt monitor from the setup to the end of the round.")

S = f.layer("SERVICE · services/", "service")
c = S.column()
c.box("sess", "OnlineBattleSession", stereo="ChangeNotifier", tag="services/online/",
      attrs=["+exercise · character · friendId?", "+phase: OnlinePhase", "+opponent: OnlinePlayer?", "+myScore / opponentScore",
             "+rules: BattleRules? (from match.found)"],
      methods=["+connect() / leave()", "+setupOpened() / setupOk(bool) / ready(bool)", "+submitRep(RepEvent) / publishPose(frame)"],
      note="WSS to the battle server (Figure 6). queue.join carries accept_virtual or friend_id.")
c.box("osrc", "OpponentSource", stereo="interface", attrs=["+reps: Stream<RepEvent>"], methods=["+start() / pause() / resume() / stop()"])
c.box("bot", "BotOpponent", attrs=["+difficulty: BotPace", "+passDepth: double"],
      methods=["BotOpponent.forMatchup(matchup)", "+planRound(random, length): List<RepEvent>"],
      note="Plans the whole round at the start from its pace.")
c.box("game", "BattleGame", tag="services/game/", attrs=["+rules: BattleRules", "+me / opponent: PlayerGameScore"],
      methods=["+addMyRep(RepEvent) / addOpponentRep(RepEvent)", "+lead · myBarShare · isKo · inDanger · outcome"],
      note="Pure Dart, no Flutter import: the battle server imports the same code.")
c.box("pgs", "PlayerGameScore", stereo="Comparable", attrs=["+points · validReps · combo"],
      methods=["+addRep(grade, at, kneePushup): GameRepScore?", "+compareTo(other): score → reps → draw"])
c = S.column()
c.box("setup", "SetupChecker", tag="services/pose/", attrs=["+exercise: ExerciseType", "+config: SetupConfig"],
      methods=["+update(frame, propped, still): SetupStatus", "+reset()"])
c.box("cam", "CameraService", methods=["+requestPermission()", "+start(onImage) / stop()", "+selectNextCamera()"])
c.box("est", "PoseEstimator", methods=["+process(CameraImage): PoseFrame?"], note="ML Kit pose detection, accurate model, stream mode.")
c.box("tilt", "PhoneTiltMonitor", tag="services/device/", attrs=["+isPropped · isStill · isDisturbed"],
      methods=["PhoneTiltMonitor.platform()", "+lock() / release()"], note="Gravity and gyroscope from the Kotlin event channel.")
c.box("ej", "ExerciseRepJudge", stereo="interface", attrs=["+minLikelihood: double", "+passDepth: double"],
      methods=["+update(PoseFrame): RepUpdate", "+reset() / abandon()", "judgeFor(ExerciseType) → judge"])
c.box("adapter", "PushUpJudgeAdapter", attrs=["-_judge: RepJudge", "-_phone: PhoneTiltMonitor", "+passDepth = 1.1"])
c.box("repj", "RepJudge", attrs=["+config: RepJudgeConfig", "useMlp · useFrameKnee (on in battles)", "-_kneeClassifier: KneeFrameClassifier"],
      methods=["RepJudge.forBattle()", "+update(PoseFrame): RepUpdate"],
      note="Head-depth state machine + validity MLP + knee evidence (2.3.2).")
c.box("squat", "SquatRepJudge", attrs=["+passDepth = 0.75", "depth = 1 − thigh / standing thigh"], methods=["+update(PoseFrame): RepUpdate"])

M = f.layer("MODEL · models/", "model")
c = M.column()
c.box("mu", "Matchup · Opponent", attrs=["+exercise · playerName · opponent", "Opponent: name · isBot · characterId", "  pace: BotPace? · arcadeStage? · arcadeRound?"],
      methods=["Opponent.arcade(stage, round, characterId, pace)"])
c.box("rules", "BattleRules", attrs=["feverStart 20 s · feverMultiplier 2", "good 10 · excellent 15 · average 5", "comboWindow 1.5 s · comboBonus 5", "koLead 100 · dangerLead 60"],
      methods=["+pointsFor(grade, combo, fever, kneePushup)", "+barShare(lead) / isKo(lead)"])
c.box("pace", "BotPace", stereo="interface", attrs=["fewestValid / mostValid", "fewestRejected / mostRejected", "deepShare · comboChance"])
c.box("level", "ArcadeAiLevel", stereo="enum", attrs=["lv1 … lv16"], note="Arcade fights and bosses.")
c.box("diff", "BotDifficulty", stereo="enum", attrs=["beginner · intermediate · expert"], note="Kept for older AI 1v1 records.")
c = M.column()
c.box("frame", "PoseFrame", attrs=["+keypoints: Map<BodyLandmark, Keypoint>", "+imageWidth / imageHeight"])
c.box("ev", "RepEvent", attrs=["+index · valid · at", "+reason: RejectReason?", "+maxDepth · minElbowAngle"])
c.box("reason", "RejectReason", stereo="enum", attrs=["insufficientDepth · incompleteExtension", "kneesDown · bellyDown · armsStraight", "shouldersNotLevel · notFloorPushUp", "shallowSquat · standUpFully · phoneMoved"])
c.box("res", "BattleResult", attrs=["+matchup · myScore · opponentScore", "+outcome · end (timeUp | ko)", "+form: FormReport?"])

E = f.edge
E("versus", "battleS", "creates")
E("versus", "onlineS", "creates")
E("battleS", "bvm", "owns")
E("battleS", "arena", "uses")
E("onlineS", "arena", "uses")
E("battleS", "arcm", "uses", "arcade stage")
E("onlineS", "rcvm", "owns")
E("onlineS", "sess", "owns")
E("arcm", "bvm", "creates")
E("bvm", "rcvm", "owns")
E("bvm", "osrc", "uses")
E("bvm", "game", "owns")
E("bvm", "setup", "uses")
E("rcvm", "cam", "owns")
E("rcvm", "est", "owns")
E("rcvm", "tilt", "uses")
E("rcvm", "ej", "owns")
E("bot", "osrc", "implements")
E("game", "pgs", "owns")
E("adapter", "ej", "implements")
E("squat", "ej", "implements")
E("adapter", "repj", "owns", "wraps")
E("game", "rules", "uses")
E("bot", "pace", "uses")
E("level", "pace", "implements")
E("diff", "pace", "implements")
E("est", "frame", "creates")
E("ej", "ev", "creates")

if __name__ == "__main__":
    from pathlib import Path; print(f.render(Path(__file__).parent / "out"))
