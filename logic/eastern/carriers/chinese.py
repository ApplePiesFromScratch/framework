"""carriers.chinese — 道家 / 易·五行 / 名家·墨家 carriers.

Record schema adds a `source` block to the western library's schema:
the passage in its original language, the work, the REIFIED (common
Western) reading being refused, and the in-context reading actually
formalized. The formalization itself is a stipulated mapping — the
verifier prints that rider on every run (syat)."""

CARRIERS = [
 dict(id=1, key="DAO_NAMING", name="道可道 — the Naming-Limit Carrier",
  source=dict(
   text="道可道，非常道。名可名，非常名。無名天地之始；有名萬物之母。",
   work="道德經 1 (received Wang Bi text)",
   reified="'The Tao' as an ineffable metaphysical substance — a "
           "hidden entity that language mysteriously cannot reach",
   reading="道 is verb and noun in one graph (to-tread/to-guide/"
           "way); 常 is invariance-under-the-process; 名 is the ACT "
           "of naming — boundary-minting. The line is a naming-limit "
           "theorem stated self-referentially: no fixed marking of "
           "the way survives the way's own motion"),
  V="a state ring with its dynamics; namings = finite labeled partitions",
  G="the process (rotation); the naming operator 名",
  theta="常 — invariance of a naming under the process",
  insight=("Formalized as dynamics: a naming is 常 iff it is a "
           "partition the motion respects. Generic (coprime) motion "
           "admits ONLY the trivial naming — every orbit visits "
           "everything — while degenerate motion admits stable names. "
           "The claim is not mysticism about an entity; it is that "
           "nameability marks the non-generic case."),
  forces=[
   dict(claim="under generic motion the only invariant naming is "
              "trivial; degenerate motion admits stable names; the "
              "generic motion smears exactly those names",
        check="ddj1_no_invariant_naming")],
  breaks=[
   dict(claim="any reading of 道 as a static nameable object — the "
              "text's own first sentence prices that token as non-常",
        cite="DDJ 1; the check exhibits the mechanism"),
   dict(claim="textual variants (Guodian, Mawangdui 恆 for 常) do not "
              "change the invariance reading",
        cite="Mawangdui A/B read 恆道; PRESUMED — philology, not "
             "enumeration")],
  useful_for=["cache-invalidation intuition", "ontology drift",
              "why taxonomies rot under living processes"]),

 dict(id=2, key="COARISING", name="有無相生 — the Co-Arising Carrier",
  source=dict(
   text="天下皆知美之為美，斯惡已。…故有無相生，難易相成，長短相形，"
        "高下相傾，音聲相和，前後相隨。",
   work="道德經 2",
   reified="a moral relativism slogan ('good and evil are the same')",
   reading="斯惡已 — 'ugliness is ALREADY there': minting one pole of "
           "a distinction mints the other in the same act. Six pairs, "
           "six verbs of mutual arising (相生/相成/相形/相傾/相和/相隨)"),
  V="a domain with candidate cuts",
  G="the distinction-minting operator (a cut)",
  theta="which side is designated 美",
  insight=("A cut IS shared: the boundary of S and the boundary of "
           "its complement are the same edge set, so the second pole "
           "arrives at zero additional cost, simultaneously — the "
           "Boundary Law's bill is per-distinction, not per-pole."),
  forces=[
   dict(claim="for ALL 62 nontrivial cuts of C6, boundary(S) = "
              "boundary(complement), identically",
        check="ddj2_copaired_minting")],
  breaks=[
   dict(claim="the idea of minting 美 first and 惡 later — the "
              "temporal reading 斯…已 explicitly denies",
        cite="DDJ 2, the perfective 已")],
  useful_for=["classifier design (defining the positive class defines "
              "the negative)", "policy: every inclusion criterion is "
              "an exclusion criterion"]),

 dict(id=3, key="WU_FUNCTION", name="無之以為用 — the Functional-Absence Carrier",
  source=dict(
   text="三十輻共一轂，當其無，有車之用。埏埴以為器，當其無，有器之用。"
        "鑿戶牖以為室，當其無，有室之用。故有之以為利，無之以為用。",
   work="道德經 11",
   reified="無 as metaphysical Nothingness / the Void — an ontological "
           "realm opposed to Being",
   reading="無 here is functional absence: the hub's hole, the "
           "vessel's hollow, the room's cut-out doors. 利 (asset) vs "
           "用 (function): presence supplies material, absence "
           "supplies use"),
  V="chain complexes of the artifacts",
  G="boundary maps",
  theta="a hole = a cycle that bounds nothing",
  insight=("The chapter's three examples are three homology classes: "
           "the hub is a 1-cycle (b1=1), the vessel a 2-cycle cavity "
           "(b2=1), the room an enclosed void. Fill the hole and 用 "
           "vanishes while 利 grows — the function is literally IN "
           "the homology, the material in the chains."),
  forces=[
   dict(claim="hub-circle b1=1; hollow-vessel b2=1; the filled disk "
              "kills b1 — computed over GF(2)",
        check="ddj11_use_lives_in_holes")],
  breaks=[
   dict(claim="無 as privation-with-no-structure: holes are countable, "
              "locatable, load-bearing",
        cite="the computation above is the refutation")],
  useful_for=["API design (the interface is the hole)",
              "architecture", "why deleting code can add capability"]),

 dict(id=4, key="FAN_REVERSAL", name="反者道之動 — the Reversal Carrier",
  source=dict(
   text="反者道之動；弱者道之用。天下萬物生於有，有生於無。",
   work="道德經 40",
   reified="fatalism / 'everything decays' pessimism",
   reading="反 = return/reversal as the CHARACTERISTIC MOTION: at a "
           "pole, the movement is already back toward the "
           "complement. A dynamics claim about extremes"),
  V="phase space of a conserved pair (陰,陽)",
  G="the conserved cycle",
  theta="the extremes",
  insight=("The taijitu read as a phase portrait: at every yang "
           "maximum the momentum crosses zero and turns — the seed of "
           "yin sits exactly at yang's pole. Not decay: conservation "
           "expressing itself as oscillation."),
  forces=[
   dict(claim="exact discrete oscillator: at all 6 yang extrema in "
              "400 steps, the turn happens AT the pole and the "
              "complement sits at its zero",
        check="ddj40_reversal_at_extremes")],
  breaks=[
   dict(claim="monotone readings of fortune (pure growth or pure "
              "decline) — the conserved cycle has neither",
        cite="DDJ 40 with 物極必反 (the received idiom)")],
  useful_for=["control near saturation", "mean reversion intuition",
              "burnout dynamics"]),

 dict(id=5, key="SHENG_GENERATION", name="三生萬物 — the Generative Carrier",
  source=dict(
   text="道生一，一生二，二生三，三生萬物。萬物負陰而抱陽，沖氣以為和。",
   work="道德經 42",
   reified="a creation-myth cosmogony read literally as physics",
   reading="a generative GRAMMAR: from undifferentiated to unity to "
           "the complementary pair to the pair-plus-blending (沖氣以"
           "為和 — the mixing that makes 和), from which unbounded "
           "structure follows"),
  V="terms over the pair {陰,陽}",
  G="one blending operation 和",
  theta="closure",
  insight=("二 is the pair; 三 is the pair plus the blender; 萬物 is "
           "the free closure — and the count of distinct blends is "
           "the Catalan sequence: unbounded generation from three "
           "moves. 繫辭's ladder 太極→兩儀→四象→八卦 enumerates as "
           "2, 4, 8 beside it."),
  forces=[
   dict(claim="free blending over a pair yields Catalan growth "
              "1,1,2,5,14,42,132; the 繫辭 ladder is 2,4,8 exactly",
        check="ddj42_three_births_myriad")],
  breaks=[
   dict(claim="finite ontologies: with a pair and a combinator the "
              "inventory is already infinite",
        cite="the enumeration is the demonstration")],
  useful_for=["minimal-generator design", "why two primitives and one "
              "combinator out-produce large vocabularies"]),

 dict(id=6, key="WUWEI", name="為無為 — the With-the-Grain Carrier",
  source=dict(
   text="為無為，則無不治。(3) …弱者道之用。(40) 天下之至柔，馳騁天下之至堅。(43)",
   work="道德經 3 / 40 / 43",
   reified="無為 as passivity, quietism, doing nothing",
   reading="non-FORCING action: act along the system's own dynamics "
           "rather than against them — an efficiency claim, hence a "
           "measurable one"),
  V="a driven damped oscillator",
  G="forcing with the grain (resonant) vs against it",
  theta="target amplitude per unit force",
  insight=("為無為 quantified: the same hand driving at the system's "
           "own frequency achieves ~50x the amplitude of the same "
           "hand forcing off-grain — softness (弱) as phase-alignment, "
           "not absence of action."),
  forces=[
   dict(claim="measured: with-grain forcing yields >40x amplitude of "
              "against-grain at equal force (exact steady-state ratio "
              "~80x at damping 0.1)", check="wuwei_with_grain_control")],
  breaks=[
   dict(claim="無為 as inaction — the text says 為 (act) 無為: the "
              "verb is retained", cite="DDJ 3 為無為; grammar")],
  useful_for=["change management", "resonant control",
              "why timing beats magnitude"]),

 dict(id=7, key="DAOSHU_PIVOT", name="道樞 — the Pivot Carrier",
  source=dict(
   text="彼是莫得其偶，謂之道樞。樞始得其環中，以應無窮。",
   work="莊子·齊物論",
   reified="mystical detachment — floating above all positions",
   reading="the PIVOT of the ring: the one point with no angular "
           "address (莫得其偶 — no pairing), from which every rim "
           "position is answered (應無窮)"),
  V="a ring of positions plus its hub",
  G="the rotation group of the ring",
  theta="fixedness under every rotation",
  insight=("The hub is the unique common fixed point of ALL rotations "
           "— it has no position among the positions — and sits one "
           "spoke from each of them while rim points lie up to n/2 "
           "apart. Symmetry-group theory as a stance."),
  forces=[
   dict(claim="rings n=5,8,12: the hub is the unique common fixed "
              "point and uniformly adjacent to every rim position",
        check="zhuangzi_pivot_center")],
  breaks=[
   dict(claim="the pivot as one more position among the disputants — "
              "占 a rim point and 應無窮 is lost",
        cite="齊物論, the 偶/樞 contrast")],
  useful_for=["mediator design", "why the referee is off the field",
              "coordinate-free formulations"]),

 dict(id=8, key="MONKEYS", name="朝三暮四 — the Framing Carrier",
  source=dict(
   text="狙公賦芧，曰：「朝三而暮四。」眾狙皆怒。曰：「然則朝四而暮三。」"
        "眾狙皆悅。名實未虧而喜怒為用。",
   work="莊子·齊物論",
   reified="a fable about foolish monkeys (mere stupidity)",
   reading="名實未虧 — 'neither name nor substance was diminished, "
           "yet joy and anger were deployed': the multiset is "
           "invariant, the SEQUENCE is not; the keeper prices the "
           "monkeys' time preference"),
  V="payoff sequences vs payoff multisets",
  G="temporal reordering; discounting",
  theta="the discount factor",
  insight=("With discount d, morning-4 beats morning-3 by exactly "
           "(1-d): the entire content of the joke is temporal "
           "discounting, isolated ~3rd century BCE — and the keeper's "
           "move is arbitrage over a framing-variant preference."),
  forces=[
   dict(claim="the multiset invariant (sum exactly 7) and the "
              "sequence preference gap exactly (1-d), symbolically",
        check="zhuangzi_monkeys_discounting")],
  breaks=[
   dict(claim="preference invariance under reordering — false for any "
              "d<1, which is the joke", cite="the algebra above")],
  useful_for=["behavioral economics", "sequencing of identical news",
              "vesting-schedule design"]),

 dict(id=9, key="YIJING", name="易 — the State-Algebra Carrier",
  source=dict(
   text="易有太極，是生兩儀，兩儀生四象，四象生八卦。",
   work="繫辭上 (Great Commentary)",
   reified="a fortune-telling table of omens",
   reading="a 6-bit state space (64 hexagrams) with named involutions "
           "錯 (all lines flipped) and 綜 (figure inverted), and a "
           "received ordering that obeys a checkable law"),
  V="{陰,陽}^6 — 64 states",
  G="錯, 綜, line transformations",
  theta="the received sequence's pairing law 非覆即變",
  insight=("錯 and 綜 are commuting involutions generating the Klein "
           "four-group; exactly 8 hexagrams are self-inverted; and "
           "the King Wen sequence pairs every consecutive couple by "
           "綜 except exactly the four self-inverted pairs, which "
           "pair by 錯 — a structural law OF THE RECEIVED TEXT, "
           "verified with the text as data."),
  forces=[
   dict(claim="錯/綜 Klein four-group; 8 self-inverted hexagrams; "
              "doubling ladder 2,4,8", check="yijing_cuo_zong_klein"),
   dict(claim="the 非覆即變 pairing law holds for all 32 consecutive "
              "pairs of the received King Wen sequence (one wrong "
              "line anywhere turns this red)",
        check="yijing_kingwen_pairing")],
  breaks=[
   dict(claim="the sequence as random or purely numerological — the "
              "pairing law is exact",
        cite="received text, 卦序; the check is the demonstration"),
   dict(claim="explanations of the ORDER of the 32 pairs themselves",
        cite="open in sinology; PRESUMED — not claimed here")],
  useful_for=["state-machine design", "involution symmetries",
              "error-detecting structure in sequences"]),

 dict(id=10, key="WUXING", name="五行 — the Phase-Cycle Carrier",
  source=dict(
   text="木生火，火生土，土生金，金生水，水生木；木剋土，土剋水，"
        "水剋火，火剋金，金剋木。",
   work="五行 doctrine (canonical cycle orders; 白虎通/董仲舒 tradition)",
   reified="'Five Elements' — Aristotelian substances",
   reading="five PHASES (行 = goings) with two relations on one "
           "cycle: 相生 generating and 相剋 overcoming"),
  V="Z5 — the five phases",
  G="生 (+1) and 剋 (+2)",
  theta="cycle closure",
  insight=("The overcoming relation is the generating relation "
           "composed with itself: 剋 = 生∘生 at every phase (+2 = "
           "+1+1 in Z5) — conflict as second-order generation, the "
           "pentagram inscribed in the pentagon. Two relations, one "
           "generator."),
  forces=[
   dict(claim="剋 = 生² at all five phases; both are full 5-cycles",
        check="wuxing_ke_equals_sheng_squared")],
  breaks=[
   dict(claim="element-substance readings: the structure is pure "
              "cyclic order, indifferent to the phase names",
        cite="the Z5 isomorphism is the argument")],
  useful_for=["dependency cycles", "rock-paper-scissors-like "
              "non-transitive dynamics", "feedback typology"]),

 dict(id=11, key="WHITE_HORSE", name="白馬非馬 — the Provenance-Identity Carrier",
  source=dict(
   text="馬者，所以命形也；白者，所以命色也。命色者非命形也。故曰：白馬非馬。",
   work="公孫龍子·白馬論",
   reified="an absurd sophism, or proof Chinese thought lacked logic",
   reading="the text argues from NAMING FUNCTIONS: 命形 (naming-by-"
           "shape) vs 命色 (naming-by-color) — the minting processes "
           "differ, so the name-tokens differ. 非 quoted at the "
           "provenance level, traded on at the extension level"),
  V="names as (minting-process, extension) pairs",
  G="compounding of naming functions; 非 at two levels",
  theta="which level of identity is in force",
  insight=("白馬非馬 is TRUE as pair-non-identity (the provenance "
           "differs — Gongsun Long's own stated ground) and FALSE as "
           "extension-non-subsumption. The sophism is a deliberate "
           "equivocation exploit on 非 — a Rider-1 violation "
           "monetized, and dissolved by carrying the rider."),
  forces=[
   dict(claim="pair-level non-identity and extension-level subsumption "
              "verified together; the sentence's value flips with the "
              "level", check="gongsun_white_horse")],
  breaks=[
   dict(claim="single-level readings (pure sophistry OR pure "
              "profundity): the text needs both levels to work",
        cite="白馬論; A.C. Graham's mereological reading PRESUMED as "
             "one further alternative")],
  useful_for=["type vs token bugs", "nominal vs structural typing",
              "why 'same' needs a level annotation"]),

 dict(id=12, key="MOHIST_BIAN", name="辯 — the Disputation Carrier",
  source=dict(
   text="辯也者，或謂之是，或謂之非，當者勝也。…謂辯無勝，必不當。",
   work="墨經 (Mohist Canons, 經下/經說)",
   reified="naive pre-logic",
   reading="disputation over a FIXED subject with complementary "
           "predicates (牛/非牛) has a winner: the Mohist proto-LEM — "
           "against which Zhuangzi's 是/彼 indexical dissolution plays "
           "as the rider-restoration, not the refutation"),
  V="a fixed domain with a complementary predicate pair",
  G="assertion by each side; the indexicals 是/彼",
  theta="fit (當) on the fixed subject",
  insight=("Both texts verified in one model: on a fixed domain the "
           "partition is exhaustive and exclusive (辯 has a winner); "
           "and 是/彼 are indexicals — each side's 此是也 is true in "
           "context while the de-contextualized tokens clash. The "
           "Mohists are right about the fixed-subject case; Zhuangzi "
           "is right that most disputes silently vary the subject."),
  forces=[
   dict(claim="LEM on the fixed domain AND the indexical clash after "
              "rider-stripping, in one enumeration",
        check="bian_lem_vs_indexical")],
  breaks=[
   dict(claim="reading the two schools as flatly contradictory: they "
              "diverge on whether the context rider is held fixed",
        cite="齊物論 是亦彼也 vs 墨經 當者勝也")],
  useful_for=["disagreement diagnosis", "argument mapping",
              "schema-fixing before debate"]),
]
