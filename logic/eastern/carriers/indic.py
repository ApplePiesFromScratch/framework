"""carriers.indic — 中觀 Madhyamaka / 量論 Pramana / अनेकान्त Jain carriers.

Same schema as carriers.chinese: each record carries its source
passage (IAST), the reified Western reading refused, and the
in-context reading actually formalized. The formalization is a
stipulated mapping — syat — and the verifier says so on every run."""

CARRIERS = [
 dict(id=13, key="CATUSKOTI", name="catuṣkoṭi — the Four-Corners Carrier",
  source=dict(
   text="sarvaṃ tathyaṃ na vā tathyaṃ tathyaṃ cātathyam eva ca | "
        "naivātathyaṃ naiva tathyam etad buddhānuśāsanam ||",
   work="Mūlamadhyamakakārikā 18.8 (Nāgārjuna)",
   reified="proof that Buddhist thought is 'irrational' or 'embraces "
           "contradiction' — or, the modern over-correction, that it "
           "simply IS Belnap's four-valued logic",
   reading="four exhaustive, mutually exclusive assertion-stances "
           "toward one proposition: is / is not / both / neither — a "
           "partition of support-states, deployed pedagogically "
           "(etad buddhānuśāsanam: stages of teaching)"),
  V="support-states over one proposition: subsets of {P, ¬P}",
  G="term negation (paryudāsa) acting on contents",
  theta="which support-state the speaker occupies",
  insight=("The four koṭis enumerate exactly the four subsets of "
           "{P, ¬P}: distinct, exhaustive. Term-negation swaps K1/K2 "
           "and fixes K3/K4 — the corners pair off under the "
           "involution. As a partition fact this is bookkeeping; the "
           "philosophy arrives with the NEGATIVE tetralemma (next "
           "carrier), where all four are rejected at once."),
  forces=[
   dict(claim="the four koṭis = the four subsets of {P, ¬P}: pairwise "
              "distinct, jointly exhaustive; paryudāsa swaps K1/K2, "
              "fixes K3/K4", check="catuskoti_four_corners_partition")],
  breaks=[
   dict(claim="the catuṣkoṭi as a fifth truth-value or as licensed "
              "contradiction: the positive tetralemma is a partition, "
              "not a glut", cite="MMK 18.8; the enumeration")],
  useful_for=["exhaustive case analysis", "survey design (both/neither "
              "options)", "state-space completeness audits"]),

 dict(id=14, key="PRASAJYA_NEG", name="prasajya — the Designation-Level Negation Carrier",
  source=dict(
   text="śūnyam iti na vaktavyam aśūnyam iti vā bhavet | ubhayaṃ "
        "nobhayaṃ ceti prajñaptyarthaṃ tu kathyate || (MMK 22.11)  "
        "yadi kācana pratijñā syān me tata eṣa me bhaved doṣaḥ | "
        "nāsti ca mama pratijñā tasmān naivāsti me doṣaḥ || (VV 29)",
   work="Mūlamadhyamakakārikā 22.11; Vigrahavyāvartanī 29",
   reified="mysticism, or self-refuting skepticism ('the claim that "
           "there are no claims')",
   reading="the Sanskrit grammarians' two negations: paryudāsa "
           "(nominally-bound — denying P COMMITS to the complement, "
           "mints ¬P) vs prasajya-pratiṣedha (verbally-bound — pure "
           "denial of the assertion act, no counter-commitment). "
           "Candrakīrti reads the tetralemma's rejections as prasajya: "
           "'na vaktavyam' — not to be asserted"),
  V="the four corners plus the WITHDRAWN stance",
  G="two negations: value-level (paryudāsa) and designation-level "
    "(prasajya)",
  theta="what remains assertible",
  insight=("Decided by enumeration: rejecting all four corners is "
           "UNSATISFIABLE under paryudāsa (the corners exhaust the "
           "space — a real contradiction) and SATISFIABLE under "
           "prasajya, with exactly one model: the WITHDRAWN stance — "
           "the refusal to mint. 'nāsti ca mama pratijñā' (I have no "
           "thesis) is that model's exact content. Candrakīrti "
           "vindicated computationally — and the distinction is "
           "θ-level vs G-level negation: an operation on designation "
           "status, not on values."),
  forces=[
   dict(claim="fourfold rejection: UNSAT under paryudāsa, SAT with "
              "unique model WITHDRAWN under prasajya",
        check="catuskoti_negative_prasajya")],
  breaks=[
   dict(claim="'Nāgārjuna asserts a contradiction' — under the "
              "tradition's own negation-reading, no contradiction "
              "exists to assert",
        cite="Candrakīrti, Prasannapadā on MMK 1.1 (prasajya reading); "
             "PRESUMED as commentarial attribution, FORCED as model "
             "fact")],
  useful_for=["refusal vs denial in APIs (null vs false)",
              "abstention semantics in voting/consensus",
              "the difference between rejecting a claim and claiming "
              "its negation"]),

 dict(id=15, key="SUNYATA", name="śūnyatā — the Relational-Identity Carrier",
  source=dict(
   text="yaḥ pratītyasamutpādaḥ śūnyatāṃ tāṃ pracakṣmahe | sā "
        "prajñaptir upādāya pratipat saiva madhyamā ||",
   work="Mūlamadhyamakakārikā 24.18",
   reified="śūnyatā as Nothingness/the Void — nihilism about "
           "existence",
   reading="emptiness = absence of svabhāva (intrinsic own-being), "
           "IDENTIFIED with dependent co-arising: things exist, "
           "relationally; the verse equates four terms — dependent "
           "arising = emptiness = dependent designation (prajñapti "
           "upādāya) = the middle path"),
  V="pure relational structures (graphs, no unary labels)",
  G="automorphisms; node deletion (context surgery)",
  theta="orbit membership — the only 'identity' available",
  insight=("In a pure relational signature, a node's identity is its "
           "automorphism orbit: in C6 every node is one orbit — "
           "nothing distinguishes any node intrinsically; in P4 the "
           "only identities are relational roles. Delete a node and "
           "its neighbors' properties change: properties are borrowed "
           "from relations. This model reads śūnyatā, as 24.18 states "
           "it, as relationality, not absence."),
  forces=[
   dict(claim="C6 vertex-transitive (one orbit); P4 orbits = "
              "relational roles; deletion changes neighbors' "
              "properties", check="sunyata_relational_identity")],
  breaks=[
   dict(claim="nihilist readings: the relational structure is fully "
              "real; what is absent is only the intrinsic layer",
        cite="MMK 24.18's equation chain is the refutation")],
  useful_for=["structural typing", "graph identity/anonymization "
              "limits", "why 'the same node' needs an isomorphism"]),

 dict(id=16, key="SVABHAVA", name="svabhāva — the Intrinsic-Property Audit Carrier",
  source=dict(
   text="na sambhavaḥ svabhāvasya yuktaḥ pratyayahetubhiḥ | "
        "hetupratyayasambhūtaḥ svabhāvaḥ kṛtako bhavet || (15.1)  "
        "astīti śāśvatagrāho nāstīty ucchedadarśanam || (15.10ab)",
   work="Mūlamadhyamakakārikā 15.1, 15.10",
   reified="an obscure scholastic dispute about essences",
   reading="a definitional audit: svabhāva means intrinsic, unmade, "
           "non-relational; whatever arises from conditions is made "
           "(kṛtaka); 'intrinsic and conditioned' is a contradiction "
           "in terms. 15.10: 'it is' reifies (eternalism), 'it is "
           "not' annihilates — BOTH are the same mistake about "
           "intrinsic being"),
  V="candidate node-properties over relational contexts",
  G="graph surgeries around a node",
  theta="survival under every surgery (= intrinsic)",
  insight=("One node, four surgeries hitting every degree, all 16 "
           "candidate conditioned-properties enumerated: the ones "
           "that also survive every surgery are exactly the two "
           "constants, and no informative property survives — "
           "conditioned own-being is either empty of content or not "
           "own-being. MMK 15.1 as arithmetic."),
  forces=[
   dict(claim="caused ∧ intrinsic ⇒ constant: 2 trivial survivors of "
              "16, zero informative ones",
        check="svabhava_caused_is_contradictory")],
  breaks=[
   dict(claim="'truth' as an intrinsic property of detached tokens — "
              "the presumption the whole PL stack audits; Nāgārjuna's "
              "target exactly",
        cite="MMK 15.10: śāśvata-grāha vs uccheda-darśana — the two "
             "reifications")],
  useful_for=["config values that claim context-independence",
              "cache-safety analysis", "invariant design"]),

 dict(id=17, key="TWO_TRUTHS", name="satyadvaya — the Two-Regimes Carrier",
  source=dict(
   text="dve satye samupāśritya buddhānāṃ dharmadeśanā | "
        "lokasaṃvṛtisatyaṃ ca satyaṃ ca paramārthataḥ || (24.8)  "
        "vyavahāram anāśritya paramārtho na deśyate || (24.10ab)",
   work="Mūlamadhyamakakārikā 24.8, 24.10",
   reified="two-worlds metaphysics: a 'lower' illusory realm and a "
           "'higher' real one",
   reading="two DESIGNATION REGIMES over one domain: saṃvṛti/"
           "vyavahāra (the labeled, transactional presentation) and "
           "paramārtha (the label-invariant stratum) — with 24.10's "
           "dependency: the invariant level is reached only THROUGH "
           "labeled presentations"),
  V="labeled graphs and their orbit-quotients",
  G="relabelings (conventions); the quotient map",
  theta="label-invariance",
  insight=("Two different labelings of one structure: the edge lists "
           "differ token-by-token while the orbit profile is "
           "identical — many conventions, one structure. And the "
           "orbit computation takes a LABELED graph as input: "
           "vyavahāram anāśritya paramārtho na deśyate is a fact "
           "about the algorithm's signature."),
  forces=[
   dict(claim="orbit profile invariant across relabelings; the "
              "quotient computed only FROM a labeled presentation",
        check="two_truths_quotient")],
  breaks=[
   dict(claim="two-worlds readings: one domain, two regimes; the "
              "'ultimate' adds no second inventory",
        cite="MMK 24.8-10; the model")],
  useful_for=["implementation vs interface", "gauge choices",
              "why specs need a reference implementation to teach"]),

 dict(id=18, key="TRAIRUPYA", name="trairūpya — the Detector-Fitness Carrier",
  source=dict(
   text="hetus triḷakṣaṇaḥ: pakṣadharmatvaṃ, sapakṣe sattvam, "
        "vipakṣe cāsattvam eva. (the three marks; wheel of nine "
        "positions in the Hetucakraḍamaru)",
   work="Dignāga, Hetucakraḍamaru / Nyāyamukha tradition",
   reified="a quaint pre-modern 'Indian syllogism' inferior to "
           "Aristotle's",
   reading="a fitness specification for an inferential SIGN (hetu): "
           "(1) it holds of the subject; (2) it occurs among similar "
           "cases; (3) it is TOTALLY ABSENT from dissimilar cases — "
           "and the hetucakra exhaustively enumerates all nine "
           "sapakṣa×vipakṣa configurations"),
  V="the 3×3 wheel: sign-presence in {all,none,some} × {all,none,some}",
  G="the three marks applied as filters",
  theta="validity of the sign",
  insight=("All nine positions decided: valid = {2, 8} (present in "
           "sapakṣa, absent from ALL vipakṣa), viruddha = {4, 6} "
           "(the sign proves the opposite), the rest inconclusive — "
           "grounded on the classical instance kṛtakatvāt ('because "
           "produced'). vipakṣe asattvam is trigger PRECISION from "
           "the modus inverter battery: the sign must never fire on "
           "the counter-class. Dignāga wrote a detector-fitness spec "
           "and ran the whole configuration space, ~5th c. CE."),
  forces=[
   dict(claim="the nine positions decided by the three marks: valid "
              "exactly {2,8}, viruddha exactly {4,6}, grounded "
              "semantically", check="hetucakra_nine_positions")],
  breaks=[
   dict(claim="schema-only accounts of inference: mark 3 is about the "
              "sign's TRIGGER semantics, not the schema — validity "
              "and meaning audited separately",
        cite="Hetucakraḍamaru; the modus POST4 finding draws a "
             "distinction whose verdicts agree, from its own primitives")],
  useful_for=["feature selection (never fires on negatives)",
              "alert design", "diagnostic test evaluation"]),

 dict(id=19, key="SAPTABHANGI", name="saptabhaṅgī — the Sevenfold-Predication Carrier",
  source=dict(
   text="syād asty eva, syān nāsty eva, syād asty eva nāsty eva, "
        "syād avaktavyam eva, syād asty avaktavyam, syān nāsty "
        "avaktavyam, syād asti nāsti avaktavyam. (canonical listing; "
        "polarity: svadravya-kṣetra-kāla-bhāvaiḥ asti, para° nāsti)",
   work="Jain canon (Bhagavatī-sūtra usage; Samantabhadra, "
        "Āptamīmāṃsā tradition; Tattvārthasūtra commentaries)",
   reified="'Jain seven-valued logic' as seven truth-values, with "
           "syāt as 'maybe' (a probability hedge)",
   reading="syāt = kathañcit, 'in a certain respect' — a STANDPOINT "
           "INDEX, not uncertainty. The seven bhaṅgas are the "
           "complete combinatorics of three primitive answer-modes: "
           "assert-at-a-standpoint, deny-at-a-standpoint, and demand "
           "one fused unparameterized token (which fails: avaktavya)"),
  V="standpoint-indexed valuations (the sva/para naya structure)",
  G="the three answer-modes; combination",
  theta="realizability of a predication on a family",
  insight=("Seven = 2³−1, the nonempty subsets of {assert, deny, "
           "fuse} — all seven realizable on the canonical sva/para "
           "valuation, pairwise distinct; and on a degenerate "
           "constant family only ONE survives: the sevenfold "
           "structure is the signature of genuine standpoint-"
           "dependence, present exactly when it should be."),
  forces=[
   dict(claim="the seven bhaṅgas = the 7 nonempty mode-subsets, all "
              "realizable on the sva/para structure, only {assert} "
              "surviving on a constant family",
        check="saptabhangi_seven_exact")],
  breaks=[
   dict(claim="probabilistic readings of syāt: nothing in the model "
              "is graded — the index is a parameter, not a weight",
        cite="kathañcit gloss; the model")],
  useful_for=["multi-stakeholder requirements", "API responses that "
              "carry their evaluation context", "review aggregation"]),

 dict(id=20, key="AVAKTAVYA", name="avaktavya — the Fusion-Failure Carrier",
  source=dict(
   text="(bhaṅga 3 vs 4:) kramārpita-ubhaya vs sahārpita-ubhaya — "
        "successively both vs simultaneously both; the simultaneous "
        "demand is avaktavyam, inexpressible.",
   work="standard saptabhaṅgī doctrine (Samantabhadra; Akalaṅka)",
   reified="mystical ineffability — 'reality transcends language'",
   reading="a PRECISE failure mode: the demand for one simultaneous "
           "unparameterized token where only standpoint-indexed "
           "values exist. Successive-both (bhaṅga 3) succeeds; "
           "simultaneous-both (bhaṅga 4) returns the failure AS the "
           "answer"),
  V="the seven predication-profiles vs any 4-valued collapse",
  G="the fusion operator; single-valuation collapses",
  theta="what a semantics can distinguish",
  insight=("Bhaṅga 3 and bhaṅga 4 have IDENTICAL standpoint-"
           "extensional content and differ only in mode — a "
           "distinction no single-valuation semantics carries, and 7 "
           "profiles admit no injection into 4 values: avaktavya is "
           "NOT Belnap's B. The Jains separated gap-style fusion-"
           "failure from the glut and refused to mint the glut — "
           "eleven centuries before the distinction had algebra."),
  forces=[
   dict(claim="bhaṅga 3 ≠ bhaṅga 4 with identical extensional "
              "content; no injection of 7 into 4",
        check="saptabhangi_successive_vs_simultaneous")],
  breaks=[
   dict(claim="the identification saptabhaṅgī = FOUR (or any 4-valued "
              "logic): it provably loses the kramā/sahā distinction",
        cite="pigeonhole + the mode analysis")],
  useful_for=["aggregation-failure semantics (when a summary field "
              "must be null)", "CRDT merge conflicts",
              "roll-up dashboards that lie"]),

 dict(id=21, key="SYAT_RIDER", name="syādvāda — the Rider-Conservation Carrier",
  source=dict(
   text="syāt = kathañcit: sarvam asti svarūpeṇa, parārūpeṇa nāsti — "
        "everything is, in its own form; is not, in another's.",
   work="Jain naya doctrine (Tattvārthasūtra tradition)",
   reified="wishy-washy relativism — 'everything is sort of true'",
   reading="a GRAMMATICAL OBLIGATION: no assertion detaches from its "
           "standpoint index. syādvāda is mandatory rider "
           "conservation, and it is what makes the co-assertion of "
           "asti and nāsti consistent rather than explosive"),
  V="rider-indexed assertion tokens",
  G="assertion; the (refused) fusion into unindexed tokens",
  theta="clash = same claim, same standpoint, opposite values",
  insight=("Mechanized: without the rider, asti+nāsti is a direct "
           "contradiction; with syāt carried, the two are DIFFERENT "
           "tokens and no clash exists at any standpoint; the fusion "
           "into one unparameterized token is impossible on a non-"
           "constant family — avaktavya IS the refusal of that "
           "detachment. Jain logic anticipates the engine's rider "
           "algebra: explosion blocked by conserved stipulations, "
           "not by designated gluts."),
  forces=[
   dict(claim="unindexed pair explodes; indexed pair has no clash; "
              "fusion refused on the non-constant family",
        check="syat_rider_blocks_explosion")],
  breaks=[
   dict(claim="paraconsistency-via-glut readings of the Jains: the "
              "mechanism is parameterization, not glut-designation",
        cite="the model separates them cleanly")],
  useful_for=["feature flags per environment", "config that must "
              "carry its scope", "multi-tenant truth"]),
]
