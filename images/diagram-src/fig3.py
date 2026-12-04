from cd import Figure

f = Figure(
    "client-arcade",
    "Figure 4 · Client: arcade, stages and hold judging",
    "Flutter app (gymrats_app/lib). The arcade replaced the AI 1v1 mode in Iteration 5. As on main 320f578 (2026-12-04).",
)

V = f.layer("VIEW · screens/, widgets/", "view")
c = V.column()
c.box("map", "ArcadeScreen", attrs=["route /arcade", "header: stars got / 72", "building map: 4 floors + 5F 공사중"],
      methods=["opens ArcadeStageSheet (fight)", "or HoldStageScreen / ArcadeBossScreen"],
      note="Reads the account's progress from ArcadeViewModel.")
c.box("sheet", "ArcadeStageSheet", stereo="widget", attrs=["opponent, AI LV, exercise, floor rule", "three star goals"], methods=["도전 → ArcadeFlow.openFight()"])
c.box("flow", "ArcadeFlow", stereo="abstract", tag="screens/arcade_flow.dart",
      methods=["+openFight(stage) → VersusScreen → BattleScreen", "+openBoss(stage) / openHold(stage)", "+afterBattle(result, passDepth)",
               "+next(number) / replay(number) / leave()"],
      note="The arcade's navigation: every way out returns to the map, never home.")
c.box("boss", "ArcadeBossScreen", attrs=["+stage: ArcadeBossStage", "+first: BattleResult? (null = intro)"],
      methods=["intro: owner in goggles, R1 · R2, stars", "break after R1 won: 자세 잡기 → R2"])
c.box("holdS", "HoldStageScreen", attrs=["+stage: int · myCharacter", "parts: HoldStageBrief, hold_stage_play,", "  ArcadeResultFrame"],
      methods=["pops HoldStageExit (map, next, left)"])
c.box("result", "ArcadeResultScreen", attrs=["+stage · rounds · stars"], methods=["다음 스테이지 / 다시 도전 / 리포트 보기"])

VM = f.layer("VIEWMODEL · viewmodels/", "viewmodel")
c = VM.column()
c.box("avm", "ArcadeViewModel", stereo="ChangeNotifier",
      attrs=["-_store: ArcadeProgressStore", "+accountId: int?", "+progress: ArcadeProgress?", "+bossRun: ArcadeBossRun?", "+saving: bool"],
      methods=["+load(accountId) / refresh() / clear()", "+record(number, stars)", "+finishBattle(result, passDepth):", "    ArcadeBattleOutcome",
               "+request(number) / takeOpenRequest()", "+holdStore: ArcadeProgressStore"],
      note="One per app, above the navigator; the map and every stage share it.")
c.box("outcome", "ArcadeBattleOutcome", stereo="sealed",
      attrs=["ArcadeStageEnded(stage, rounds, stars)", "ArcadeBossBreak(stage, first)", "ArcadeBattleLeft"])
c.box("arcm", "ArcadeMatchups", stereo="abstract", methods=["+fight(stage) / boss(stage, round): Matchup", "+rulesOf(matchup) / botOf(matchup)"],
      note="Figure 3: the arcade battle is an ordinary BattleViewModel.")
c.box("hvm", "HoldStageViewModel", stereo="ChangeNotifier",
      attrs=["+stage: ArcadeHoldStage · floor", "+definition: HoldPoseDefinition", "-_setup: SetupViewModel", "-_judge: HoldJudge",
             "+store: ArcadeProgressStore? · records: HoldRecordStore?", "+state: HoldStageState", "+cues: Stream<HoldStageCue>"],
      methods=["+startPose() / pause() / resume()", "+leave() / playAgain()"],
      note="brief → setup → countdown → holding → result; saves stars and a HoldRecord.")
c.box("svm", "SetupViewModel", stereo="ChangeNotifier", attrs=["camera + SetupChecker of the pose's setup exercise"],
      methods=["+start() / pause() / resume()"])

S = f.layer("SERVICE · services/", "service")
c = S.column()
c.box("starj", "ArcadeStarJudge", stereo="abstract", tag="services/arcade/",
      methods=["+fight(stage, round): ArcadeStars", "+boss(stage, first, second?): ArcadeStars", "+hold(stage, held): ArcadeStars"],
      note="Pure functions; never judges or scores a rep again.")
c.box("round", "ArcadeRound", attrs=["+won · wonByKo", "+rejects · longestCombo · excellent"], methods=["ArcadeRound.fromBattle(result, passDepth, rules)"])
c.box("aps", "ArcadeProgressStore", stereo="interface", methods=["+read(accountId): ArcadeProgress", "+write(accountId, progress)", "+recordStage(accountId, number, stars)"])
c.box("saps", "SecureArcadeProgressStore", attrs=["key gymrats.arcade.<account>", 'value {"v":1,"best":[24 ints]}'], note="On the phone only; the server keeps no arcade progress.")
c.box("hrs", "HoldRecordStore", stereo="interface", methods=["+save(HoldRecord)", "+list(): newest first"], note="FileHoldRecordStore: newest 100 holds as JSON files.")
c = S.column()
c.box("hj", "HoldJudge", tag="services/pose/", attrs=["+definition: HoldPoseDefinition", "-_reader: HoldPoseReader", "-_timeline: HoldTimeline"],
      methods=["+countdown(frame, at) / go(at)", "+frame(frame, at): HoldProgress", "+missing(at): HoldProgress"])
c.box("tl", "HoldTimeline", attrs=["+endsAt: Duration (third star)", "+entry: bool"],
      methods=["+start(at)", "+update(reading, at): HoldProgress"],
      note="Same for every pose: time runs only while held; 0.5 s broken = warning + pause; 2 warnings end.")
c.box("def", "HoldPoseDefinition", attrs=["+pose · setupExercise · entry", "+createReader(): HoldPoseReader", "+checks · faults · silhouette · guide"],
      note="Everything that differs by pose, in one bundle.")
c.box("poses", "HoldPoses", stereo="abstract", methods=["+of(HoldPose): HoldPoseDefinition"], note="plank → highPlankHold, chair → chairHold")
c.box("reader", "HoldPoseReader", stereo="interface", methods=["+read(frame, at, counting): HoldReading"])
c.box("plank", "HighPlankReader", attrs=["faults: armBent · kneeDown · headDown"], note="Reuses the push-up judge's metrics and knee classifier.")
c.box("chair", "ChairHoldReader", stereo="HoldGuideReader", attrs=["faults: low · kneesIn", "+guide: JudgeSnapshot"], note="Reuses the squat judge's thigh/shin rule.")

M = f.layer("MODEL · models/", "model")
c = M.column()
c.box("cat", "ArcadeCatalog", stereo="abstract", attrs=["version arcade-1", "+floors: 4 ArcadeFloor", "+stages: 24 ArcadeStage"],
      methods=["+floor(n) / stage(n) / stagesOn(floor)"], note="Const data; a test checks it against arcade_data.json.")
c.box("floor", "ArcadeFloor", attrs=["+number · name · owner · ownerName", "+rule: ArcadeFloorRule?"], methods=["+rules: BattleRules"])
c.box("rule", "ArcadeFloorRule", attrs=["kind: feverFrom | comboBonusTimes |", "  excellentTimes", "+value · label"], methods=["+applyTo(BattleRules): BattleRules"])
c.box("stage", "ArcadeStage", stereo="sealed", attrs=["+number 1–24 · floor 1–4 · slot 1–6", "+character: String", "+stars: List<ArcadeStar> (3)"])
c.box("fight", "ArcadeFightStage", attrs=["+exercise · aiLevel: ArcadeAiLevel"])
c.box("holdst", "ArcadeHoldStage", attrs=["+pose: HoldPose (plank | chair)", "+starSeconds: [s1, s2, s3]"])
c.box("bossst", "ArcadeBossStage", attrs=["+rounds: [pushUp, squat]", "+aiLevel: ArcadeAiLevel"])
c = M.column()
c.box("prog", "ArcadeProgress", attrs=["+best: List<int> (0–3 per stage)"],
      methods=["+isOpen(n) · currentStage · totalStars", "+withStars(n, stars): keeps the max"])
c.box("stars", "ArcadeStar · ArcadeStars", attrs=["ArcadeStar: kind · label · n?", "ArcadeStars: first · second · third", "  +count · cleared"])
c.box("hp", "HoldProgress · HoldReading", attrs=["HoldProgress: state · held · warnings", "  fault? · end?", "HoldReading: kind (held | broken | unknown)", "  fault: HoldFault?"])
c.box("hr", "HoldRecord", attrs=["+endedAt · pose · stage · held", "+stars · starSeconds", "+warnings · pauses · heldSpans", "+accountId"])

E = f.edge
E("map", "sheet", "creates")
E("sheet", "flow", "uses")
E("map", "flow", "uses")
E("flow", "boss", "creates")
E("flow", "holdS", "creates")
E("flow", "result", "creates")
E("map", "avm", "uses")
E("flow", "avm", "uses", "finishBattle")
E("flow", "arcm", "uses")
E("holdS", "hvm", "owns")
E("hvm", "svm", "owns")
E("avm", "outcome", "creates")
E("avm", "starj", "uses")
E("avm", "aps", "uses")
E("saps", "aps", "implements")
E("starj", "round", "uses")
E("hvm", "hj", "owns")
E("hvm", "hrs", "uses")
E("hvm", "starj", "uses")
E("hj", "tl", "owns")
E("hj", "def", "uses")
E("poses", "def", "creates")
E("def", "reader", "creates")
E("plank", "reader", "implements")
E("chair", "reader", "implements")
E("hj", "hp", "creates")
E("avm", "prog", "uses")
E("cat", "floor", "owns")
E("cat", "stage", "owns")
E("floor", "rule", "owns")
E("fight", "stage", "implements")
E("holdst", "stage", "implements")
E("bossst", "stage", "implements")
E("stage", "stars", "uses")
E("hrs", "hr", "uses")

if __name__ == "__main__":
    from pathlib import Path; print(f.render(Path(__file__).parent / "out"))
