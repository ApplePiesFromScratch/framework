# The Eastern Carrier Catalog

*Every carrier: the source in its own tongue, the reified Western reading it refuses, the in-context reading it takes, the stipulated formal mapping, and the priced claims. The standing rider on everything below: syāt — the mapping is a choice; the checks force the models, not the texts.*

## 道家 Daoist

### 1. 道可道 — the Naming-Limit Carrier

> 道可道，非常道。名可名，非常名。無名天地之始；有名萬物之母。
>
> — *道德經 1 (received Wang Bi text)*

**Reified reading (refused):** 'The Tao' as an ineffable metaphysical substance — a hidden entity that language mysteriously cannot reach

**Source reading (taken):** 道 is verb and noun in one graph (to-tread/to-guide/way); 常 is invariance-under-the-process; 名 is the ACT of naming — boundary-minting. The line is a naming-limit theorem stated self-referentially: no fixed marking of the way survives the way's own motion

**The mapping (stipulated):** V = a state ring with its dynamics; namings = finite labeled partitions; G = the process (rotation); the naming operator 名; θ = 常 — invariance of a naming under the process

Formalized as dynamics: a naming is 常 iff it is a partition the motion respects. Generic (coprime) motion admits ONLY the trivial naming — every orbit visits everything — while degenerate motion admits stable names. The claim is not mysticism about an entity; it is that nameability marks the non-generic case.

- **Forces** [FORCED] ✓ under generic motion the only invariant naming is trivial; degenerate motion admits stable names; the generic motion smears exactly those names — `ddj1_no_invariant_naming`
- **Breaks** [PRESUMED] any reading of 道 as a static nameable object — the text's own first sentence prices that token as non-常 (DDJ 1; the check exhibits the mechanism)
- **Breaks** [PRESUMED] textual variants (Guodian, Mawangdui 恆 for 常) do not change the invariance reading (Mawangdui A/B read 恆道; PRESUMED — philology, not enumeration)

*Useful for:* cache-invalidation intuition; ontology drift; why taxonomies rot under living processes

### 2. 有無相生 — the Co-Arising Carrier

> 天下皆知美之為美，斯惡已。…故有無相生，難易相成，長短相形，高下相傾，音聲相和，前後相隨。
>
> — *道德經 2*

**Reified reading (refused):** a moral relativism slogan ('good and evil are the same')

**Source reading (taken):** 斯惡已 — 'ugliness is ALREADY there': minting one pole of a distinction mints the other in the same act. Six pairs, six verbs of mutual arising (相生/相成/相形/相傾/相和/相隨)

**The mapping (stipulated):** V = a domain with candidate cuts; G = the distinction-minting operator (a cut); θ = which side is designated 美

A cut IS shared: the boundary of S and the boundary of its complement are the same edge set, so the second pole arrives at zero additional cost, simultaneously — the Boundary Law's bill is per-distinction, not per-pole.

- **Forces** [FORCED] ✓ for ALL 62 nontrivial cuts of C6, boundary(S) = boundary(complement), identically — `ddj2_copaired_minting`
- **Breaks** [PRESUMED] the idea of minting 美 first and 惡 later — the temporal reading 斯…已 explicitly denies (DDJ 2, the perfective 已)

*Useful for:* classifier design (defining the positive class defines the negative); policy: every inclusion criterion is an exclusion criterion

### 3. 無之以為用 — the Functional-Absence Carrier

> 三十輻共一轂，當其無，有車之用。埏埴以為器，當其無，有器之用。鑿戶牖以為室，當其無，有室之用。故有之以為利，無之以為用。
>
> — *道德經 11*

**Reified reading (refused):** 無 as metaphysical Nothingness / the Void — an ontological realm opposed to Being

**Source reading (taken):** 無 here is functional absence: the hub's hole, the vessel's hollow, the room's cut-out doors. 利 (asset) vs 用 (function): presence supplies material, absence supplies use

**The mapping (stipulated):** V = chain complexes of the artifacts; G = boundary maps; θ = a hole = a cycle that bounds nothing

The chapter's three examples are three homology classes: the hub is a 1-cycle (b1=1), the vessel a 2-cycle cavity (b2=1), the room an enclosed void. Fill the hole and 用 vanishes while 利 grows — the function is literally IN the homology, the material in the chains.

- **Forces** [FORCED] ✓ hub-circle b1=1; hollow-vessel b2=1; the filled disk kills b1 — computed over GF(2) — `ddj11_use_lives_in_holes`
- **Breaks** [PRESUMED] 無 as privation-with-no-structure: holes are countable, locatable, load-bearing (the computation above is the refutation)

*Useful for:* API design (the interface is the hole); architecture; why deleting code can add capability

### 4. 反者道之動 — the Reversal Carrier

> 反者道之動；弱者道之用。天下萬物生於有，有生於無。
>
> — *道德經 40*

**Reified reading (refused):** fatalism / 'everything decays' pessimism

**Source reading (taken):** 反 = return/reversal as the CHARACTERISTIC MOTION: at a pole, the movement is already back toward the complement. A dynamics claim about extremes

**The mapping (stipulated):** V = phase space of a conserved pair (陰,陽); G = the conserved cycle; θ = the extremes

The taijitu read as a phase portrait: at every yang maximum the momentum crosses zero and turns — the seed of yin sits exactly at yang's pole. Not decay: conservation expressing itself as oscillation.

- **Forces** [FORCED] ✓ exact discrete oscillator: at all 6 yang extrema in 400 steps, the turn happens AT the pole and the complement sits at its zero — `ddj40_reversal_at_extremes`
- **Breaks** [PRESUMED] monotone readings of fortune (pure growth or pure decline) — the conserved cycle has neither (DDJ 40 with 物極必反 (the received idiom))

*Useful for:* control near saturation; mean reversion intuition; burnout dynamics

### 5. 三生萬物 — the Generative Carrier

> 道生一，一生二，二生三，三生萬物。萬物負陰而抱陽，沖氣以為和。
>
> — *道德經 42*

**Reified reading (refused):** a creation-myth cosmogony read literally as physics

**Source reading (taken):** a generative GRAMMAR: from undifferentiated to unity to the complementary pair to the pair-plus-blending (沖氣以為和 — the mixing that makes 和), from which unbounded structure follows

**The mapping (stipulated):** V = terms over the pair {陰,陽}; G = one blending operation 和; θ = closure

二 is the pair; 三 is the pair plus the blender; 萬物 is the free closure — and the count of distinct blends is the Catalan sequence: unbounded generation from three moves. 繫辭's ladder 太極→兩儀→四象→八卦 enumerates as 2, 4, 8 beside it.

- **Forces** [FORCED] ✓ free blending over a pair yields Catalan growth 1,1,2,5,14,42,132; the 繫辭 ladder is 2,4,8 exactly — `ddj42_three_births_myriad`
- **Breaks** [PRESUMED] finite ontologies: with a pair and a combinator the inventory is already infinite (the enumeration is the demonstration)

*Useful for:* minimal-generator design; why two primitives and one combinator out-produce large vocabularies

### 6. 為無為 — the With-the-Grain Carrier

> 為無為，則無不治。(3) …弱者道之用。(40) 天下之至柔，馳騁天下之至堅。(43)
>
> — *道德經 3 / 40 / 43*

**Reified reading (refused):** 無為 as passivity, quietism, doing nothing

**Source reading (taken):** non-FORCING action: act along the system's own dynamics rather than against them — an efficiency claim, hence a measurable one

**The mapping (stipulated):** V = a driven damped oscillator; G = forcing with the grain (resonant) vs against it; θ = target amplitude per unit force

為無為 quantified: the same hand driving at the system's own frequency achieves ~50x the amplitude of the same hand forcing off-grain — softness (弱) as phase-alignment, not absence of action.

- **Forces** [EMPIRICAL] ✓ measured: with-grain forcing yields >40x amplitude of against-grain at equal force (exact steady-state ratio ~80x at damping 0.1) — `wuwei_with_grain_control`
- **Breaks** [PRESUMED] 無為 as inaction — the text says 為 (act) 無為: the verb is retained (DDJ 3 為無為; grammar)

*Useful for:* change management; resonant control; why timing beats magnitude

### 7. 道樞 — the Pivot Carrier

> 彼是莫得其偶，謂之道樞。樞始得其環中，以應無窮。
>
> — *莊子·齊物論*

**Reified reading (refused):** mystical detachment — floating above all positions

**Source reading (taken):** the PIVOT of the ring: the one point with no angular address (莫得其偶 — no pairing), from which every rim position is answered (應無窮)

**The mapping (stipulated):** V = a ring of positions plus its hub; G = the rotation group of the ring; θ = fixedness under every rotation

The hub is the unique common fixed point of ALL rotations — it has no position among the positions — and sits one spoke from each of them while rim points lie up to n/2 apart. Symmetry-group theory as a stance.

- **Forces** [FORCED] ✓ rings n=5,8,12: the hub is the unique common fixed point and uniformly adjacent to every rim position — `zhuangzi_pivot_center`
- **Breaks** [PRESUMED] the pivot as one more position among the disputants — 占 a rim point and 應無窮 is lost (齊物論, the 偶/樞 contrast)

*Useful for:* mediator design; why the referee is off the field; coordinate-free formulations

### 8. 朝三暮四 — the Framing Carrier

> 狙公賦芧，曰：「朝三而暮四。」眾狙皆怒。曰：「然則朝四而暮三。」眾狙皆悅。名實未虧而喜怒為用。
>
> — *莊子·齊物論*

**Reified reading (refused):** a fable about foolish monkeys (mere stupidity)

**Source reading (taken):** 名實未虧 — 'neither name nor substance was diminished, yet joy and anger were deployed': the multiset is invariant, the SEQUENCE is not; the keeper prices the monkeys' time preference

**The mapping (stipulated):** V = payoff sequences vs payoff multisets; G = temporal reordering; discounting; θ = the discount factor

With discount d, morning-4 beats morning-3 by exactly (1-d): the entire content of the joke is temporal discounting, isolated ~3rd century BCE — and the keeper's move is arbitrage over a framing-variant preference.

- **Forces** [FORCED] ✓ the multiset invariant (sum exactly 7) and the sequence preference gap exactly (1-d), symbolically — `zhuangzi_monkeys_discounting`
- **Breaks** [PRESUMED] preference invariance under reordering — false for any d<1, which is the joke (the algebra above)

*Useful for:* behavioral economics; sequencing of identical news; vesting-schedule design

## 易·五行 Change & Phase

### 9. 易 — the State-Algebra Carrier

> 易有太極，是生兩儀，兩儀生四象，四象生八卦。
>
> — *繫辭上 (Great Commentary)*

**Reified reading (refused):** a fortune-telling table of omens

**Source reading (taken):** a 6-bit state space (64 hexagrams) with named involutions 錯 (all lines flipped) and 綜 (figure inverted), and a received ordering that obeys a checkable law

**The mapping (stipulated):** V = {陰,陽}^6 — 64 states; G = 錯, 綜, line transformations; θ = the received sequence's pairing law 非覆即變

錯 and 綜 are commuting involutions generating the Klein four-group; exactly 8 hexagrams are self-inverted; and the King Wen sequence pairs every consecutive couple by 綜 except exactly the four self-inverted pairs, which pair by 錯 — a structural law OF THE RECEIVED TEXT, verified with the text as data.

- **Forces** [FORCED] ✓ 錯/綜 Klein four-group; 8 self-inverted hexagrams; doubling ladder 2,4,8 — `yijing_cuo_zong_klein`
- **Forces** [FORCED] ✓ the 非覆即變 pairing law holds for all 32 consecutive pairs of the received King Wen sequence (one wrong line anywhere turns this red) — `yijing_kingwen_pairing`
- **Breaks** [PRESUMED] the sequence as random or purely numerological — the pairing law is exact (received text, 卦序; the check is the demonstration)
- **Breaks** [PRESUMED] explanations of the ORDER of the 32 pairs themselves (open in sinology; PRESUMED — not claimed here)

*Useful for:* state-machine design; involution symmetries; error-detecting structure in sequences

### 10. 五行 — the Phase-Cycle Carrier

> 木生火，火生土，土生金，金生水，水生木；木剋土，土剋水，水剋火，火剋金，金剋木。
>
> — *五行 doctrine (canonical cycle orders; 白虎通/董仲舒 tradition)*

**Reified reading (refused):** 'Five Elements' — Aristotelian substances

**Source reading (taken):** five PHASES (行 = goings) with two relations on one cycle: 相生 generating and 相剋 overcoming

**The mapping (stipulated):** V = Z5 — the five phases; G = 生 (+1) and 剋 (+2); θ = cycle closure

The overcoming relation is the generating relation composed with itself: 剋 = 生∘生 at every phase (+2 = +1+1 in Z5) — conflict as second-order generation, the pentagram inscribed in the pentagon. Two relations, one generator.

- **Forces** [FORCED] ✓ 剋 = 生² at all five phases; both are full 5-cycles — `wuxing_ke_equals_sheng_squared`
- **Breaks** [PRESUMED] element-substance readings: the structure is pure cyclic order, indifferent to the phase names (the Z5 isomorphism is the argument)

*Useful for:* dependency cycles; rock-paper-scissors-like non-transitive dynamics; feedback typology

## 名家·墨家 Names & Mohists

### 11. 白馬非馬 — the Provenance-Identity Carrier

> 馬者，所以命形也；白者，所以命色也。命色者非命形也。故曰：白馬非馬。
>
> — *公孫龍子·白馬論*

**Reified reading (refused):** an absurd sophism, or proof Chinese thought lacked logic

**Source reading (taken):** the text argues from NAMING FUNCTIONS: 命形 (naming-by-shape) vs 命色 (naming-by-color) — the minting processes differ, so the name-tokens differ. 非 quoted at the provenance level, traded on at the extension level

**The mapping (stipulated):** V = names as (minting-process, extension) pairs; G = compounding of naming functions; 非 at two levels; θ = which level of identity is in force

白馬非馬 is TRUE as pair-non-identity (the provenance differs — Gongsun Long's own stated ground) and FALSE as extension-non-subsumption. The sophism is a deliberate equivocation exploit on 非 — a Rider-1 violation monetized, and dissolved by carrying the rider.

- **Forces** [FORCED] ✓ pair-level non-identity and extension-level subsumption verified together; the sentence's value flips with the level — `gongsun_white_horse`
- **Breaks** [PRESUMED] single-level readings (pure sophistry OR pure profundity): the text needs both levels to work (白馬論; A.C. Graham's mereological reading PRESUMED as one further alternative)

*Useful for:* type vs token bugs; nominal vs structural typing; why 'same' needs a level annotation

### 12. 辯 — the Disputation Carrier

> 辯也者，或謂之是，或謂之非，當者勝也。…謂辯無勝，必不當。
>
> — *墨經 (Mohist Canons, 經下/經說)*

**Reified reading (refused):** naive pre-logic

**Source reading (taken):** disputation over a FIXED subject with complementary predicates (牛/非牛) has a winner: the Mohist proto-LEM — against which Zhuangzi's 是/彼 indexical dissolution plays as the rider-restoration, not the refutation

**The mapping (stipulated):** V = a fixed domain with a complementary predicate pair; G = assertion by each side; the indexicals 是/彼; θ = fit (當) on the fixed subject

Both texts verified in one model: on a fixed domain the partition is exhaustive and exclusive (辯 has a winner); and 是/彼 are indexicals — each side's 此是也 is true in context while the de-contextualized tokens clash. The Mohists are right about the fixed-subject case; Zhuangzi is right that most disputes silently vary the subject.

- **Forces** [FORCED] ✓ LEM on the fixed domain AND the indexical clash after rider-stripping, in one enumeration — `bian_lem_vs_indexical`
- **Breaks** [PRESUMED] reading the two schools as flatly contradictory: they diverge on whether the context rider is held fixed (齊物論 是亦彼也 vs 墨經 當者勝也)

*Useful for:* disagreement diagnosis; argument mapping; schema-fixing before debate

## 中觀 Madhyamaka

### 13. catuṣkoṭi — the Four-Corners Carrier

> sarvaṃ tathyaṃ na vā tathyaṃ tathyaṃ cātathyam eva ca | naivātathyaṃ naiva tathyam etad buddhānuśāsanam ||
>
> — *Mūlamadhyamakakārikā 18.8 (Nāgārjuna)*

**Reified reading (refused):** proof that Buddhist thought is 'irrational' or 'embraces contradiction' — or, the modern over-correction, that it simply IS Belnap's four-valued logic

**Source reading (taken):** four exhaustive, mutually exclusive assertion-stances toward one proposition: is / is not / both / neither — a partition of support-states, deployed pedagogically (etad buddhānuśāsanam: stages of teaching)

**The mapping (stipulated):** V = support-states over one proposition: subsets of {P, ¬P}; G = term negation (paryudāsa) acting on contents; θ = which support-state the speaker occupies

The four koṭis enumerate exactly the four subsets of {P, ¬P}: distinct, exhaustive. Term-negation swaps K1/K2 and fixes K3/K4 — the corners pair off under the involution. As a partition fact this is bookkeeping; the philosophy arrives with the NEGATIVE tetralemma (next carrier), where all four are rejected at once.

- **Forces** [FORCED] ✓ the four koṭis = the four subsets of {P, ¬P}: pairwise distinct, jointly exhaustive; paryudāsa swaps K1/K2, fixes K3/K4 — `catuskoti_four_corners_partition`
- **Breaks** [PRESUMED] the catuṣkoṭi as a fifth truth-value or as licensed contradiction: the positive tetralemma is a partition, not a glut (MMK 18.8; the enumeration)

*Useful for:* exhaustive case analysis; survey design (both/neither options); state-space completeness audits

### 14. prasajya — the Designation-Level Negation Carrier

> śūnyam iti na vaktavyam aśūnyam iti vā bhavet | ubhayaṃ nobhayaṃ ceti prajñaptyarthaṃ tu kathyate || (MMK 22.11)  yadi kācana pratijñā syān me tata eṣa me bhaved doṣaḥ | nāsti ca mama pratijñā tasmān naivāsti me doṣaḥ || (VV 29)
>
> — *Mūlamadhyamakakārikā 22.11; Vigrahavyāvartanī 29*

**Reified reading (refused):** mysticism, or self-refuting skepticism ('the claim that there are no claims')

**Source reading (taken):** the Sanskrit grammarians' two negations: paryudāsa (nominally-bound — denying P COMMITS to the complement, mints ¬P) vs prasajya-pratiṣedha (verbally-bound — pure denial of the assertion act, no counter-commitment). Candrakīrti reads the tetralemma's rejections as prasajya: 'na vaktavyam' — not to be asserted

**The mapping (stipulated):** V = the four corners plus the WITHDRAWN stance; G = two negations: value-level (paryudāsa) and designation-level (prasajya); θ = what remains assertible

Decided by enumeration: rejecting all four corners is UNSATISFIABLE under paryudāsa (the corners exhaust the space — a real contradiction) and SATISFIABLE under prasajya, with exactly one model: the WITHDRAWN stance — the refusal to mint. 'nāsti ca mama pratijñā' (I have no thesis) is that model's exact content. Candrakīrti vindicated computationally — and the distinction is θ-level vs G-level negation: an operation on designation status, not on values.

- **Forces** [FORCED] ✓ fourfold rejection: UNSAT under paryudāsa, SAT with unique model WITHDRAWN under prasajya — `catuskoti_negative_prasajya`
- **Breaks** [PRESUMED] 'Nāgārjuna asserts a contradiction' — under the tradition's own negation-reading, no contradiction exists to assert (Candrakīrti, Prasannapadā on MMK 1.1 (prasajya reading); PRESUMED as commentarial attribution, FORCED as model fact)

*Useful for:* refusal vs denial in APIs (null vs false); abstention semantics in voting/consensus; the difference between rejecting a claim and claiming its negation

### 15. śūnyatā — the Relational-Identity Carrier

> yaḥ pratītyasamutpādaḥ śūnyatāṃ tāṃ pracakṣmahe | sā prajñaptir upādāya pratipat saiva madhyamā ||
>
> — *Mūlamadhyamakakārikā 24.18*

**Reified reading (refused):** śūnyatā as Nothingness/the Void — nihilism about existence

**Source reading (taken):** emptiness = absence of svabhāva (intrinsic own-being), IDENTIFIED with dependent co-arising: things exist, relationally; the verse equates four terms — dependent arising = emptiness = dependent designation (prajñapti upādāya) = the middle path

**The mapping (stipulated):** V = pure relational structures (graphs, no unary labels); G = automorphisms; node deletion (context surgery); θ = orbit membership — the only 'identity' available

In a pure relational signature, a node's identity is its automorphism orbit: in C6 every node is one orbit — nothing distinguishes any node intrinsically; in P4 the only identities are relational roles. Delete a node and its neighbors' properties change: properties are borrowed from relations. This model reads śūnyatā, as 24.18 states it, as relationality, not absence.

- **Forces** [FORCED] ✓ C6 vertex-transitive (one orbit); P4 orbits = relational roles; deletion changes neighbors' properties — `sunyata_relational_identity`
- **Breaks** [PRESUMED] nihilist readings: the relational structure is fully real; what is absent is only the intrinsic layer (MMK 24.18's equation chain is the refutation)

*Useful for:* structural typing; graph identity/anonymization limits; why 'the same node' needs an isomorphism

### 16. svabhāva — the Intrinsic-Property Audit Carrier

> na sambhavaḥ svabhāvasya yuktaḥ pratyayahetubhiḥ | hetupratyayasambhūtaḥ svabhāvaḥ kṛtako bhavet || (15.1)  astīti śāśvatagrāho nāstīty ucchedadarśanam || (15.10ab)
>
> — *Mūlamadhyamakakārikā 15.1, 15.10*

**Reified reading (refused):** an obscure scholastic dispute about essences

**Source reading (taken):** a definitional audit: svabhāva means intrinsic, unmade, non-relational; whatever arises from conditions is made (kṛtaka); 'intrinsic and conditioned' is a contradiction in terms. 15.10: 'it is' reifies (eternalism), 'it is not' annihilates — BOTH are the same mistake about intrinsic being

**The mapping (stipulated):** V = candidate node-properties over relational contexts; G = graph surgeries around a node; θ = survival under every surgery (= intrinsic)

One node, four surgeries hitting every degree, all 16 candidate conditioned-properties enumerated: the ones that also survive every surgery are exactly the two constants, and no informative property survives — conditioned own-being is either empty of content or not own-being. MMK 15.1 as arithmetic.

- **Forces** [FORCED] ✓ caused ∧ intrinsic ⇒ constant: 2 trivial survivors of 16, zero informative ones — `svabhava_caused_is_contradictory`
- **Breaks** [PRESUMED] 'truth' as an intrinsic property of detached tokens — the presumption the whole PL stack audits; Nāgārjuna's target exactly (MMK 15.10: śāśvata-grāha vs uccheda-darśana — the two reifications)

*Useful for:* config values that claim context-independence; cache-safety analysis; invariant design

### 17. satyadvaya — the Two-Regimes Carrier

> dve satye samupāśritya buddhānāṃ dharmadeśanā | lokasaṃvṛtisatyaṃ ca satyaṃ ca paramārthataḥ || (24.8)  vyavahāram anāśritya paramārtho na deśyate || (24.10ab)
>
> — *Mūlamadhyamakakārikā 24.8, 24.10*

**Reified reading (refused):** two-worlds metaphysics: a 'lower' illusory realm and a 'higher' real one

**Source reading (taken):** two DESIGNATION REGIMES over one domain: saṃvṛti/vyavahāra (the labeled, transactional presentation) and paramārtha (the label-invariant stratum) — with 24.10's dependency: the invariant level is reached only THROUGH labeled presentations

**The mapping (stipulated):** V = labeled graphs and their orbit-quotients; G = relabelings (conventions); the quotient map; θ = label-invariance

Two different labelings of one structure: the edge lists differ token-by-token while the orbit profile is identical — many conventions, one structure. And the orbit computation takes a LABELED graph as input: vyavahāram anāśritya paramārtho na deśyate is a fact about the algorithm's signature.

- **Forces** [FORCED] ✓ orbit profile invariant across relabelings; the quotient computed only FROM a labeled presentation — `two_truths_quotient`
- **Breaks** [PRESUMED] two-worlds readings: one domain, two regimes; the 'ultimate' adds no second inventory (MMK 24.8-10; the model)

*Useful for:* implementation vs interface; gauge choices; why specs need a reference implementation to teach

## 量論 Pramāṇa

### 18. trairūpya — the Detector-Fitness Carrier

> hetus triḷakṣaṇaḥ: pakṣadharmatvaṃ, sapakṣe sattvam, vipakṣe cāsattvam eva. (the three marks; wheel of nine positions in the Hetucakraḍamaru)
>
> — *Dignāga, Hetucakraḍamaru / Nyāyamukha tradition*

**Reified reading (refused):** a quaint pre-modern 'Indian syllogism' inferior to Aristotle's

**Source reading (taken):** a fitness specification for an inferential SIGN (hetu): (1) it holds of the subject; (2) it occurs among similar cases; (3) it is TOTALLY ABSENT from dissimilar cases — and the hetucakra exhaustively enumerates all nine sapakṣa×vipakṣa configurations

**The mapping (stipulated):** V = the 3×3 wheel: sign-presence in {all,none,some} × {all,none,some}; G = the three marks applied as filters; θ = validity of the sign

All nine positions decided: valid = {2, 8} (present in sapakṣa, absent from ALL vipakṣa), viruddha = {4, 6} (the sign proves the opposite), the rest inconclusive — grounded on the classical instance kṛtakatvāt ('because produced'). vipakṣe asattvam is trigger PRECISION from the modus inverter battery: the sign must never fire on the counter-class. Dignāga wrote a detector-fitness spec and ran the whole configuration space, ~5th c. CE.

- **Forces** [FORCED] ✓ the nine positions decided by the three marks: valid exactly {2,8}, viruddha exactly {4,6}, grounded semantically — `hetucakra_nine_positions`
- **Breaks** [PRESUMED] schema-only accounts of inference: mark 3 is about the sign's TRIGGER semantics, not the schema — validity and meaning audited separately (Hetucakraḍamaru; the modus POST4 finding draws a distinction whose verdicts agree, from its own primitives)

*Useful for:* feature selection (never fires on negatives); alert design; diagnostic test evaluation

## अनेकान्त Jain Anekānta

### 19. saptabhaṅgī — the Sevenfold-Predication Carrier

> syād asty eva, syān nāsty eva, syād asty eva nāsty eva, syād avaktavyam eva, syād asty avaktavyam, syān nāsty avaktavyam, syād asti nāsti avaktavyam. (canonical listing; polarity: svadravya-kṣetra-kāla-bhāvaiḥ asti, para° nāsti)
>
> — *Jain canon (Bhagavatī-sūtra usage; Samantabhadra, Āptamīmāṃsā tradition; Tattvārthasūtra commentaries)*

**Reified reading (refused):** 'Jain seven-valued logic' as seven truth-values, with syāt as 'maybe' (a probability hedge)

**Source reading (taken):** syāt = kathañcit, 'in a certain respect' — a STANDPOINT INDEX, not uncertainty. The seven bhaṅgas are the complete combinatorics of three primitive answer-modes: assert-at-a-standpoint, deny-at-a-standpoint, and demand one fused unparameterized token (which fails: avaktavya)

**The mapping (stipulated):** V = standpoint-indexed valuations (the sva/para naya structure); G = the three answer-modes; combination; θ = realizability of a predication on a family

Seven = 2³−1, the nonempty subsets of {assert, deny, fuse} — all seven realizable on the canonical sva/para valuation, pairwise distinct; and on a degenerate constant family only ONE survives: the sevenfold structure is the signature of genuine standpoint-dependence, present exactly when it should be.

- **Forces** [FORCED] ✓ the seven bhaṅgas = the 7 nonempty mode-subsets, all realizable on the sva/para structure, only {assert} surviving on a constant family — `saptabhangi_seven_exact`
- **Breaks** [PRESUMED] probabilistic readings of syāt: nothing in the model is graded — the index is a parameter, not a weight (kathañcit gloss; the model)

*Useful for:* multi-stakeholder requirements; API responses that carry their evaluation context; review aggregation

### 20. avaktavya — the Fusion-Failure Carrier

> (bhaṅga 3 vs 4:) kramārpita-ubhaya vs sahārpita-ubhaya — successively both vs simultaneously both; the simultaneous demand is avaktavyam, inexpressible.
>
> — *standard saptabhaṅgī doctrine (Samantabhadra; Akalaṅka)*

**Reified reading (refused):** mystical ineffability — 'reality transcends language'

**Source reading (taken):** a PRECISE failure mode: the demand for one simultaneous unparameterized token where only standpoint-indexed values exist. Successive-both (bhaṅga 3) succeeds; simultaneous-both (bhaṅga 4) returns the failure AS the answer

**The mapping (stipulated):** V = the seven predication-profiles vs any 4-valued collapse; G = the fusion operator; single-valuation collapses; θ = what a semantics can distinguish

Bhaṅga 3 and bhaṅga 4 have IDENTICAL standpoint-extensional content and differ only in mode — a distinction no single-valuation semantics carries, and 7 profiles admit no injection into 4 values: avaktavya is NOT Belnap's B. The Jains separated gap-style fusion-failure from the glut and refused to mint the glut — eleven centuries before the distinction had algebra.

- **Forces** [FORCED] ✓ bhaṅga 3 ≠ bhaṅga 4 with identical extensional content; no injection of 7 into 4 — `saptabhangi_successive_vs_simultaneous`
- **Breaks** [PRESUMED] the identification saptabhaṅgī = FOUR (or any 4-valued logic): it provably loses the kramā/sahā distinction (pigeonhole + the mode analysis)

*Useful for:* aggregation-failure semantics (when a summary field must be null); CRDT merge conflicts; roll-up dashboards that lie

### 21. syādvāda — the Rider-Conservation Carrier

> syāt = kathañcit: sarvam asti svarūpeṇa, parārūpeṇa nāsti — everything is, in its own form; is not, in another's.
>
> — *Jain naya doctrine (Tattvārthasūtra tradition)*

**Reified reading (refused):** wishy-washy relativism — 'everything is sort of true'

**Source reading (taken):** a GRAMMATICAL OBLIGATION: no assertion detaches from its standpoint index. syādvāda is mandatory rider conservation, and it is what makes the co-assertion of asti and nāsti consistent rather than explosive

**The mapping (stipulated):** V = rider-indexed assertion tokens; G = assertion; the (refused) fusion into unindexed tokens; θ = clash = same claim, same standpoint, opposite values

Mechanized: without the rider, asti+nāsti is a direct contradiction; with syāt carried, the two are DIFFERENT tokens and no clash exists at any standpoint; the fusion into one unparameterized token is impossible on a non-constant family — avaktavya IS the refusal of that detachment. Jain logic anticipates the engine's rider algebra: explosion blocked by conserved stipulations, not by designated gluts.

- **Forces** [FORCED] ✓ unindexed pair explodes; indexed pair has no clash; fusion refused on the non-constant family — `syat_rider_blocks_explosion`
- **Breaks** [PRESUMED] paraconsistency-via-glut readings of the Jains: the mechanism is parameterization, not glut-designation (the model separates them cleanly)

*Useful for:* feature flags per environment; config that must carry its scope; multi-tenant truth
