# PLAY.md — what fell out when we actually played

*The instruction was: explore, test, and genuinely play. These are
the things that emerged during the building that were not in the
plan. Each one is priced: the model facts are FORCED (the check is
named), the mappings are STIPULATED (syāt), the history is PRESUMED
with its source quoted.*

## 1. 道德經 11 is a homology chapter

The play started with a hunch and ended with Betti numbers. The
chapter's three examples — hub, vessel, room — are three hole types,
and its closing line draws the exact chain/cycle distinction:
有之以為利 (presence supplies the material — the chains), 無之以為用
(absence supplies the function — the homology). Computed over GF(2):
hub-circle b₁=1, hollow vessel b₂=1, and filling the circle kills the
function while growing the material (`ddj11_use_lives_in_holes`).
The text picked three artifacts whose usefulness is literally their
nontrivial homology class. That is either a coincidence or the best
pre-mathematical statement of "function lives in the quotient" on
record; the mapping is ours (syāt), the aptness is uncanny.

## 2. syāt is the rider operator — Jain logic is the engine's algebra

This was the biggest shock of the build. syāt does not mean "maybe";
it means *kathañcit*, "in a certain respect" — a mandatory standpoint
index on every assertion. Formalized here, it reads as the modus
engine's rider (syādvāda modelled as **mandatory rider conservation**),
and the model blocks the same explosion: unindexed asti+nāsti explodes; rider-indexed, no clash
exists at any standpoint (`syat_rider_blocks_explosion`). The Jains
block explosion by *parameterization, not glut-designation* — they
found the third road between classical explosion and paraconsistent
gluts, and it is the road the engine takes. Further: the saptabhaṅgī
is exactly 2³−1 — the complete algebra of the three primitive
answer-modes (assert-at, deny-at, fuse) — and *avaktavya* is not
mystical fog but the precise value of a REFUSED FUSION: the demand
for one unparameterized token over a non-constant family. Bhaṅga 3
(both, successively) and bhaṅga 4 (both, simultaneously) have
identical extensional content and differ only in mode — so avaktavya
is provably NOT Belnap's B; no injection of 7 into 4 exists
(`saptabhangi_successive_vs_simultaneous`). The Jains separated
gap-style fusion-failure from the glut and declined the glut,
eleven centuries before the distinction had algebra.

## 3. The negative tetralemma is consistent — Candrakīrti by enumeration

The Sanskrit grammarians kept two negations: paryudāsa (term
negation — denying P mints the complement) and prasajya (illocutionary
denial — declines the minting, commits to nothing). Formalize both
and the famous "contradiction" of MMK 22.11 (all four corners
rejected) resolves by SAT check: **UNSAT under paryudāsa, SAT under
prasajya with exactly one model — the WITHDRAWN stance**
(`catuskoti_negative_prasajya`). *nāsti ca mama pratijñā* — "I have
no thesis" — is that model's literal content. The commentarial
tradition's reading survives a decision procedure. And the deep
mapping: paryudāsa is value-level negation (G), prasajya is
designation-level (θ) — Madhyamaka runs on the θ-vs-G distinction
the whole PL stack is built on.

## 4. Dignāga wrote the inverter battery in the 5th century

trairūpya's third mark — *vipakṣe asattvam*, the sign's total absence
from dissimilar cases — is **trigger precision** from the modus
inverter battery: the detector must never fire on the counter-class.
And the hetucakra is the battery RUN: all nine sapakṣa×vipakṣa
configurations enumerated, valid = exactly {2, 8}, reversed = {4, 6}
(`hetucakra_nine_positions`). Dignāga separated a rule's validity
from its trigger's meaning — the POST4 distinction — and swept the
configuration space, on palm leaves.

## 5. The Atlas's standing cap is the middle path (the crown)

MMK 15.10: *astīti śāśvatagrāho, nāstīty ucchedadarśanam* — "'it is'
is the grasp of eternalism; 'it is not' is the view of annihilation."
Those are the two reifications the whole stack refuses: the badge
(verdict as intrinsic, detachable property — eternalism about truth
tokens) and the refusal of all verdicts (nihilism). The middle path
is *prajñaptir upādāya* — designation-in-dependence: tokens exist,
as conventions, carrying their conditions. That is a Token with
riders. And the Atlas of Rigor's standing cap — PASS/STIPULATED,
forever, structurally, because a probe set is a stipulation — is
madhyamā pratipat implemented for verdicts: never intrinsic, never
nothing, always dependent designation. We built the middle way into
a CI gate before noticing whose road it was.

## 6. 朝三暮四 is a temporal-discounting paper from ~300 BCE

名實未虧而喜怒為用 — "neither name nor substance was diminished, yet
joy and anger were deployed." The multiset {3,4} is invariant (sum
exactly 7); the preference gap is exactly (1−δ) for discount δ
(`zhuangzi_monkeys_discounting`). Zhuangzi isolated framing-variance
over sequences, and the keeper monetized it. Behavioral economics'
core move, as a monkey joke.

## 7. The received Yijing passed an audit it never sat for

The King Wen sequence obeys 非覆即變 — every consecutive pair related
by 綜 (inversion) except exactly the four self-inverted pairs, which
pair by 錯 (complement). We encoded all 64 hexagrams from the
received text and enumerated: the law holds at all 32 pairs, the
palindromes are exactly 8, the exceptional pairs exactly 4
(`yijing_kingwen_pairing`). One wrong line anywhere among 384 turns
the gate red — so the check also audits our transcription of the
source, which is what going-to-the-source should mean. Bonus from the
五行 play: the overcoming cycle is the generating cycle squared,
剋 = 生∘生 in Z₅ (`wuxing_ke_equals_sheng_squared`) — conflict as
second-order generation.

## 8. 道樞 is a fixed-point theorem; 是/彼 is a rider analysis

Zhuangzi's pivot: the hub is the unique common fixed point of every
rotation of the ring — it has no position among the positions and is
uniformly adjacent to all of them (`zhuangzi_pivot_center`). And his
dissolution of disputes is not relativism: 是/彼 are indexicals; each
side's 此是也 is true in context, and stripping the context rider is
what manufactures the contradiction (`bian_lem_vs_indexical`) — while
the Mohists are simultaneously right that a FIXED-subject dispute has
a winner. The two schools differ on whether the rider is held
constant. Rider-1 (token identity), argued out c. 300 BCE.

## 9. Gongsun Long ran an equivocation exploit — and said so

白馬非馬 stands on the text's own ground: 命色者非命形也 — the naming
FUNCTIONS differ. Model names as (minting-process, extension) pairs:
白馬非馬 is TRUE at provenance level, FALSE as non-subsumption
(`gongsun_white_horse`). The sophism is one 非 quoted at two levels —
a deliberate EquivocationError exploit, dissolved (as the engine
dissolves it) by carrying the rider. Provenance-sensitive identity,
stated by its inventor.

## 10. 無為 is measurable

為無為 read as an efficiency claim survives the lab: driving an
oscillator at its own frequency yields >40× the amplitude of the same
hand forcing off-grain (exact steady-state ratio ~80× at damping 0.1,
`wuwei_with_grain_control`). Softness (弱者道之用) as phase alignment.
The one EMPIRICAL tier in the library, and the text earned it.

---

*Standing rider on all ten: syāt. These mappings are choices, priced
STIPULATED; what the checks FORCE is the models; what the texts do is
quoted, in their own tongue, above each carrier in CATALOG.md.*
