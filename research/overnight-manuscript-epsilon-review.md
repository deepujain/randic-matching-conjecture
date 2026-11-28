# Independent review of the integrated epsilon Randić manuscript

Written 2026-11-28. **PASS for the new Randić integration, no required correction found**, at exact `manuscript.tex` SHA-256

    fb5d9a9a97ccef2415c96837085989aa5823a565436b3bf2f3258dcd9ba0f937

The integrated Lemma `allhubR` and Theorem `epsilonR` are mathematically consistent with their relevant predecessors. The new proof is self-contained within the paper's stated classical inputs and earlier proved inequalities; it does not require a research note as an unproved premise. Its general constants, cumulative original loss and fixed-positive-epsilon quantifier survive integration. The abstract accurately limits the new remainder claim to each fixed epsilon>0 and leaves the uniform one-third endpoint open.

This is an exact-source audit of the newly integrated Randić material and its required predecessors, not a new audit of every unrelated theorem in the manuscript. Compilation and PDF export were reported by the lead and were not used as evidence of mathematical correctness. This reviewer did not compile, edit or render the source.

## Scope and completed review plan

Owned output is this review only. No manuscript, note, core or other source was edited. Numerical/search diagnostic time **0 seconds**, literature queries **0**, seed none. No numerics, search, delegates, compilation, commits, publication or contact.

Completed plan: hash the specified manuscript; read the abstract and original parameter definitions; reread the paid-edge comparison, actual surplus, exact debts and moment tail; read the complete four-ninths proof as the seed interface; read every line of the new lemma and theorem; reconstruct the general finite constants and every mass gate; inspect small masses and endpoint limitations; recheck source hash and validate this review receipt.

Independence boundary: this reviewer authored the separate special-case eleven-twenty-sevenths note but did not author the integrated all-hub lemma, integrated epsilon theorem, general repeated-round source or all-hub base source. This review checks the integrated proof directly from paper definitions, without treating that authored special case or its acceptance as a premise. Independent review of the authored special case remains separate.

## 1. Existing paper definitions provide the required inputs

The paper defines original degrees, the ordinary edge index R, maximum fractional matching mass F and the original matching loads. It explicitly disposes of F=0 and records that a nonempty finite simple graph has F>=1. Its classical spectral estimate gives `m<=2R^2`, so the restriction `R<=K_*F^(2/3)<3F^(2/3)` indeed implies `m<=18F^(4/3)` for each later proof.

The relevant paid-edge and surplus material is actually in the paper. The preceding proof defines

    S_0=sum_v ell_v q_v, W=sum_v ell_v d_v,
    Y=c+S_0, L_0=sqrt(DB),
    J=W-2T, Q_0=c-sum_v ell_v c_v,
    2T=Y-(J+Q_0)>0.

Thus Q_0 is precisely the unloaded defect called K in some research notes; the manuscript does not confuse it with the exception splitting parameter Q=4. Its Cauchy argument proves `S_0^2<=8L_0ZY`, including actual partial loads, and its earlier tail proof derives the finite threshold `M>=8T/f` and coefficient `12EY^2/(a f^2M)` after the appropriate gap coefficient a is substituted. These are not merely references to outside notes.

The four-ninths proof explicitly derives the exact unused endpoint identity, additive exception `epsilon_*`, spent surplus fraction omega, beta=1-omega, paired allowance P and full-leading E. Its denominator and zero cases are handled at c_v=0, isolates and zero loads. It preserves coefficient one on retained `K_*f^(2/3)`, and states that the same surplus and hub-internal contribution are paid once.

The seed four-ninths proof includes a fresh original optimum, a cumulative-loss recurrence and finite all-prefix retained-mass bootstrap. Its terminal state gives f>=F/2, E and sqrt(DB) of order F^(4/9), c>=F^(4/3)/24 and h<=B/2. The old graph witness's mass is not substituted into that fresh matching. Its positive old c derivation uses `S_0^2=O(F^(7/3))`, whose square-root order is strictly below F^(4/3); this provides the needed eventual lower bound.

## 2. Lemma allhubR is proved internally and with compatible notation

The added spectral debt is proved from the actual cross matrix, rather than asserted from the weaker preceding slack. With c>0 the largest singular value sigma is positive and `g_sp=c-sigma^2` lies in `[0,c)`. The degree-vector and reciprocal-Cauchy argument gives `X_tilde>=lambda_H c/sigma`; expanding `(1-t)^(-1/2)` at `t=g_sp/c` retains the stated debt `lambda_Hg_sp/(2sqrt(c))`. Original R_HH is paired through P once. Inserting it into the explicit precompletion ledger proves the stronger simultaneous E bound and the Q_0/spectral allowances.

The top-k step is self-contained: positive-load columns have an internal matching neighbor and therefore c_v<=floor(D)-1. On those columns, the positive vector sqrt(ell_v) gives row sums of `V_ell^T V_ell` at most the sum of the selected k largest C_u. Diagonal similarity bounds its spectral radius; the complementary positive semidefinite matrix has trace exactly Q_0. This proves the loaded outside-row bound with all partial and zero loads included. No separate weighted-row note is required.

The selective reciprocal payment uses original d_u and the exact loaded cross sum. Its norm denominator is at most `c sqrt(c+2e_H)`. The expansion `(C_I/c)^2>=(1-2mathcal Q_I/c)` gives exactly the factor two. When C_I=0 the quotient is omitted and nonnegativity proves the final lower bound, so there is no zero denominator. X_rest contains all full rows outside I, plus unloaded fractions on I. Its bound

    X_rest<=E+2(Q_0+g_sp)/sqrt(c)<=C_rest E

has the correct coefficients `Y^2/(f^2sqrt(c))` and `4/lambda_H`. The paper explicitly distinguishes simultaneous allowances for the same E from fresh positive credit. Neither R_HH nor the already spent omega Z is used twice.

The all-hub conversion is licensed only after the stated h<=B/2 hypothesis. That gate and simplicity imply every original threshold hub has cross degree above B/2, original degree at most twice its cross degree, and full modified cross row at least `(1/2)sqrt(B/h)`. Since all h-k outside rows are reserved, the displayed `sqrt(2) C_rest E` constant follows. The proof does not attempt to establish its own h/B gate. c>0 gives h>0 before division.

The actual Z upper bound uses the same precompletion paired ledger. The earlier identity `2T<=Y` justifies `f^2/T+sqrt(Y)>=K_*f^(2/3)`; combined with the actual S_0 bound it yields the displayed nonnegative square. Here S_0 and L_0 have the same earlier definitions, and L_0 is also restated. The result bounds actual Z rather than restoring a spent surplus fraction.

## 3. Theorem epsilonR carries every graph and matching gate

For fixed `0<delta<=1/9`, the paper sets d=2delta/3. The old/new identities are correct:

    b_o-b=d, b-(1/3+delta)=delta/3>0,
    1/3+delta+(b_o-b)/2=b,
    a_0-b=1/3-3d>0,
    M_ell-1/3=e, 1-M_ell=1/3-d>0.

The base interface is supplied by the preceding four-ninths terminal state plus the new lemma. Before using the improved hub count, the proof obtains lambda_H>=1/sqrt(2) from the already available h=O(F^(5/9)) and c>=F^(4/3)/24. Thus there is no hub-count bootstrap at the seed.

At each outer step, B_low>=4h_o is proved using the OLD h_o. This makes every newly admitted vertex eligible for the actual old surplus count and proves the new h/B gate without assuming it. All new and old hubs are included. The adaptive partitions use B=max{64D,B_low}; the cross-count proof explicitly handles raising B above B_o by subtracting at most h_oB_max old loaded incidences. The two subtractions have exponents below 4/3, and their finite gates leave current c'=c_*/2. Positivity is established before a new E invocation.

The paired allowance has order F^(4d) with coefficient depending on CURRENT c'. Since 4d<=e, it fits the current E cost. Original support and f>=F/2 give r_*>=F^d/288, while B>=64D gives eta<=1/8. F^d>=9216 licenses beta>=1/2 uniformly across every admitted adaptive cutoff. The component costs and E upper bound have the correct powers; the current tail coefficient remains 279936F^(2/3).

The preliminary ladder is finite for fixed d, terminates exactly at F^b, and has every decrement at most d, including its clipped final decrement. Therefore its forcing exponent is at most M_ell=2/3+d. Its multiplicative increment is at most one under F^(2d)>=839808. Starting from fresh loss at most 36F^M_ell gives the stated L_pre bound for all valid prefixes, retaining every removal from the same original optimum.

The later partition is fixed at B_low. Normalization works because e+1/3=M_ell. F^d>=A_1 initializes the finite two-thirds-power schedule above A_1^2; its geometric sums are proved earlier in the paper and may validly be reused. The global positive-power condition `F^(1/3-d)>=2L_fin` licenses the seed and then every preliminary and late invocation by induction. No future mass is presumed to validate an earlier certificate or tail.

## 4. Actual regenerated witness, general constants and final quantifier

The paper separately rearranges the exact slack to prove the original numerical deficit and bounds the actual terminal E by the same C_newF^e. This distinction matters and is preserved in the integration. The actual Z, Q_0 and support bounds then follow from the proved square/debt identities. Regenerating a new witness between outer implications is legitimate because the old witness was used only for graph data and the next fresh sequence proves its own complete original loss.

Before applying the all-hub bound at the new endpoint, the paper imposes `F^(2/3-4d)>=H_*^2/c'`. This gives h^2<=c from the PREEXISTING graph count, hence lambda_H>=1/sqrt(2). It then uses

    C_rest<=1+11664/sqrt(c')+4sqrt(2),

and a safe factor 2 in the hub estimate. The original special constant 120000 is not carried into a smaller-c regime. The lower cross coefficient is regenerated as c_*/2, with finite positive support, Q_0, Z and h constants. All threshold exponents are strictly positive for d in the declared range; their finite maximum with the old threshold is a valid new threshold.

The bounded-F numerical extension follows from R>=0, since `2/3-e=1/3-d>0`; the structural interface is needed only above its own finite threshold. F=0 is immediate, and every nonempty graph has F>=1. For any fixed finite k, repeated implications therefore give a uniform graph bound with delta_k=(2/3)^k/9 and a finite C_k. Choosing a finite k for each fixed epsilon proves exactly the abstract/theorem claim. No hidden limit, k(F) choice or uniform endpoint is used. The paragraph after the theorem accurately explains why growing constants and thresholds prevent that endpoint inference.

## Findings and limit of verdict

No required mathematical or notation correction was found in the new Randić material. Every required nonclassical ingredient is proved in the manuscript itself, and the relevant predecessor formulas use consistent original-degree and matching conventions. The abstract's new fixed-epsilon claim is supported by the integrated theorem. This audit does not newly certify the unrelated harmonic results, historical priority, external refereeing, compilation or PDF appearance.

The canonical live Warp Speed skill, engineering principles, playbook index and quality contract were reread for this invocation. The matching project adapter remains absent; no substitute was created. Applied principles: prove the integrated dependency boundary, inspect actual equations instead of compilation status, carry finite constants, and report the precise reviewed claim. Only this report was written; numerical/search time **0 seconds**, queries **0**.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "independent integrated epsilon manuscript audit fb5d9a9a97ccef2415c96837085989aa5823a565436b3bf2f3258dcd9ba0f937",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Entire new allhubR/epsilonR material and relevant paid, surplus, debt, tail and fourR predecessors read and independently reconstructed."],"limits":["Verdict concerns new Randić integration, not every unrelated manuscript theorem."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned review report written; manuscript and research sources unchanged."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Exact manuscript hash checked; proof dependencies, notation, constants, small masses and fixed-epsilon quantifiers traced within paper."],"limits":["Compilation/export reports were not treated as mathematical evidence; no external expert review."]},
    "policy_compliance": {"status":"pass","evidence":["No source edits, numerics, queries, delegates, compilation, commits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Single owned review path; source authorship and integration ownership preserved."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Exact-source pass verdict, checked integration boundary and explicit audit limits recorded for lead."],"limits":["Lead owns final manuscript promotion and delivery."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed execution or correction cycle was required."]},
    "learning_quality": {"status":"pass","evidence":["General all-hub constants and regenerated actual witnesses survive integration; each fixed epsilon is proved without taking an uncontrolled endpoint limit."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical material and exact artifact identifiers only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Reviewed material, authorship boundary, unreviewed unrelated results and unproved endpoint distinguished."],"limits":[]}
  },
  "decision": "ready"
}
```
