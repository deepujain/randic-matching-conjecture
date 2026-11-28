# A slack outer interface gives a fixed polylogarithmic correction

Written 2026-11-28. **Candidate complete quantitative continuation, requiring independent exact-source audit.** There are fixed absolute constants C and P such that every finite simple graph satisfies

    R>=K_*F^(2/3)-C F^(1/3)[log(2+F)]^P,
    K_*=3/2^(1/3).                                  (1)

The constants below are finite but deliberately extremely large. This is not a one-third `O(F^(1/3))` remainder, an optimal logarithmic power, historical novelty or external human peer review. The argument proves explicit constant and threshold bounds before choosing a finite number of outer rounds depending on F. No limit is taken in uncontrolled constants.

## Dependencies and changed boundary

The accepted reciprocal certificate is exact source `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`, with independent audit `8b9ebc27e4a3161030e65fdeebbabd910ea4bc3a38231cb29f14f2a33453c8af`. The accepted reserved cross-index bound is exact source `ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d`, with independent audit `2d706334aa8608d5d0a8266f4261729883534e27080d3503c1f44baf7b58223b`. The accepted four-ninths schedule is `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`.

The finite outer framework is `overnight-randic-repeated-hub-improvement.md`, SHA-256 `dcdd21484a71d04bb85c956bb7cd7c978dd55a5ed8fe40f9f60d11d01bb1284d`, independently audited at `d2f5349b3343210d3619b38c3ad1a1650cd29bc2805bbb9232e7e9d27410dc15`. The local preliminary improvement in `overnight-randic-endpoint-next-obstruction.md`, SHA-256 `c6e7a221f44aadf68f4cfeb790484a3083b659642395132c7c9d3b39f32eaaf8`, is proved again here rather than assumed accepted. Frozen quantitative source `acc00534841a76054250b9d26b07f70d3c4fe6ec15bc7a9e68108771f7629768` is not edited or used as a premise for the stronger rate.

The new choice is `delta_new=3delta_old/4`, leaving a strictly positive exponent margin in the old-surplus hub count. That margin absorbs the old hub, surplus and threshold coefficients into explicit mass gates. The new hub multiplier is fixed at 64 instead of inheriting those coefficients. This prevents their power feedback in the new core constants. The original finite two-thirds-power late schedule, including `A=G^4`, is retained.

All degrees and graph indices remain original. Every outer step starts a fresh restriction of one original optimum, retaining all losses from that optimum inside the step. An old witness supplies graph information only.

## 1. Interface and one-step graph gates

Work first in `F>=1`, `R<=K_*F^(2/3)<3F^(2/3)`, so `m<=18F^(4/3)`. Assume an old interface with `0<delta<=1/9` and fixed positive constants `t_o,d_o,c_o,k_o,z_o,h_o`, valid above a fixed threshold:

    D_o=d_oF^(1/3), B_o=t_oF^(1/3+2delta),
    c_old>=c_oF^(4/3), K_old<=k_oF^(1+delta),
    Z_old<=z_oF^(1/3+delta),
    h_old<=h_oF^(1/3+delta).                       (2)

The old matching is feasible, supported at D_o; K_old is its exact unloaded defect and Z_old the exact original surplus vertex sum. Normalize `t_o,d_o,k_o,z_o,h_o>=1` and `0<c_o<=1`, weakening no bound. The accepted four-ninths terminal state plus the reserved all-hub lemma supplies this interface at `delta=1/9`, with `c_o=1/24`, for all sufficiently large F. Its lambda gate follows from its preexisting `h=O(F^(5/9))` and positive c before invoking the all-hub improvement.

Put

    d=3delta/4, e=1/3+d, b=1/3+2d,
    a_0=2/3-d, m_loss=2/3+d,
    B_low=64F^b.

Thus `0<d<=1/12`, `delta=4d/3`, and `4d<=e`. Impose the explicit finite gates

    F^(2d/3)>=64/t_o,
    F^(2d)>=2d_o,
    F^(2d/3)>=h_o,
    F^(d/3)>=4z_o sqrt(t_o).                      (3)

They give `D_o<B_low<=B_o`. The third gate gives `h_old<=F^b`, since the old-hub exponent is `b-2d/3`; hence `B_low>=64h_old`. Every newly admitted old nonhub has more than half its original degree inside the old nonhub side, so its own old surplus summand exceeds `sqrt(B_low)/(32sqrt(B_o))`. Counting all old and new hubs yields

    h(B_low)<=h_old+32Z_old sqrt(B_o/B_low)
      <=h_oF^(b-2d/3)+4z_o sqrt(t_o)F^(b-d/3)
      <=2F^b<=B_low/2.                            (4)

This is the strict exponent slack being used. No coefficient depending on old h, z, t or support remains in the new bound, and none has disappeared without a corresponding gate in (3).

For all current cutoffs `F^(1/3)<=D<=F^a_0`, use

    B(D)=max{64D,B_low}, B_max=128F^a_0.

Here `a_0-b=1/3-3d>0`. Hub monotonicity gives `h(B(D))<=2F^b<=B(D)/2`. Every old loaded vertex remains a new nonhub because `D_o<B_low`. If the current threshold exceeds B_o, lost old loaded cross incidences belong only to removed old hub rows, each of degree at most B_max; lowering the threshold loses none. Thus

    c(B(D))>=c_old-K_old-h_old B_max
              >=c'F^(4/3), c'=c_o/2,             (5)

provided

    F^(1/3-delta)>=4k_o/c_o,
    F^(1/3-delta+d)>=512h_o/c_o.                 (6)

The subtractions have exponents `1+delta` and `1+delta-d=1+d/3`, both below 4/3. This handles adaptive thresholds above the old threshold, not just downward monotonicity. The new positive c is proved before its certificate.

The original paired hub allowance then has the uniform bound

    P_hub=(e(H)/sqrt(c)-R_HH)_+
      <=h(B_low)^2/(2sqrt(c))
      <=2(c')^(-1/2)F^(4d)
      <=2(c')^(-1/2)F^e.                          (7)

The old surplus in (4) only constrains graph parameters; it is not added as a second positive credit to the new ledger.

## 2. Current matching, exact paid debts and costs

Take a fresh original optimum, always restricted by original endpoint degree. Let its current retained mass be f and all original mass already removed be `ell=F-f`. Before a current invocation assume `f>=F/2`. Set the reciprocal lemma's `Q=4`, `eta=sqrt(D/B)`, `a=1-4eta`, `tau=T_m/f`, `r=tau^2/(8D)`, `rho=8/r+1/4`, `beta=1-rho`. Throughout the current cutoff range,

    eta<=1/8, a>=1/2,
    tau>=f/R>=F^(1/3)/6,
    r>=F^(2/3)/(288D)>=F^d/288.

The gate `F^d>=9216` gives `r>=32`, `rho<=1/2`, `beta>=1/2`. Equation (5) already supplies c positive independently. The accepted current certificate is therefore valid:

    epsilon_0=R_X/(2r)+4f/[sqrt(B)r^(3/2)],
    E=R+epsilon_0+P_hub+2sqrt(DB)/beta-K_*f^(2/3),
    E>=a g+2f^2(J+K)/Y^2
                         +lambda_H g_sp/(2sqrt(c))>=0. (8)

It spends only the declared fraction rho of the same current surplus and uses R_HH once through P_hub. Its retained scalar leading coefficient is one.

Let the following constants be defined exactly:

    C_D=464+288^(3/2)/2,
    C_E=C_D+32+2/sqrt(c'),
    J_*=279936C_E, G=10^6(1+C_E), A=G^4.

As `B>=64D`, the exact same elementary calculations as in the finite framework give

    epsilon_0<=[432+288^(3/2)/2]D,
    2sqrt(DB)/beta<=32D+32F^e sqrt(s),
    s=D/F^(1/3).

Together with (7), and writing `C_L=32+2/sqrt(c')`, this proves

    0<=E<=3ell F^(-1/3)+C_DD+C_LF^e sqrt(s).    (9)

For `D<=F^b`, equivalently `s<=F^(2d)`, the cost D is at most `F^e sqrt(s)`, so

    E<=3ell F^(-1/3)+C_EF^e sqrt(s).            (10)

The finite moment tail proof applies to (8) with `a>=1/2`; since `Y<=54F^(4/3)`, its coefficient is at most `279936F^(2/3)` before division by the next cutoff. Also `tau<=36F^(1/3)`. Hence every next cutoff at least `288F^(1/3)` satisfies `M>=8tau`. Changing partitions between current invocations does not change original degrees, the optimum being restricted, or any previous mass loss.

## 3. Half-drop preliminary ladder with no exponential-in-step-count loss

Choose

    N=ceil(2(a_0-b)/d),
    a_i=max{b,a_0-i d/2}, 0<=i<=N,
    D_i=F^a_i.

The fresh seed restriction at `D_0=F^a_0` loses at most `36F^m_loss`. At preliminary current exponent a_i at least b, (9) has cost at most `C_EF^a_i`, since `(a_i+b)/2<=a_i`. For normalized **total original loss** `L=ell/F^m_loss`, the tail to the next cutoff gives

    L_next<=(1+u)L+J_*F^(-d/2),
    u=839808F^(-2d).                            (11)

The forcing has this slack because each exponent drop is at most d/2, including the clipped last step. Impose

    F^(d/2)>=N,
    F^(2d)>=839808N.                            (12)

Then `Nu<=1`, `NF^(-d/2)<=1`, amplification is at most e<3, and total unamplified forcing at most J_*. Every valid preliminary prefix therefore satisfies

    L<L_pre:=3(36+J_*).                         (13)

There is no `2^N` constant. The second gate in (12) also ensures every next multiplier is above 288, since its exponent above 1/3 is at least 2d. Every earlier removal is included in L; no mass is recovered or reinitialized along these restrictions.

## 4. Original finite late schedule and all-prefix mass induction

At the end of the preliminary ladder the cutoff is exactly `F^b`, so the late starting multiplier is `s_N=F^(2d)`. For later D at most `F^b`, the graph partition is the same fixed B_low. Equation (10) gives

    L_next<=(1+G/s_next)L+Gsqrt(s)/s_next.        (14)

The forcing is normalized correctly because `e+1/3=m_loss`. Require `F^d>=A`, so `s_N>=A^2`. Use the original finite schedule `s -> s^(2/3)` while `s>A^(3/2)`, then append A. Its explicit reverse geometric sums give

    sum 1/s_next<3/A,
    G sum sqrt(s)/s_next<3,
    amplification<exp(3G/A)<3.

Every valid late prefix has

    L<L_final:=3(L_pre+3).                      (15)

The finite gate

    F^(1/3-d)>=2L_final                         (16)

closes the actual-state induction. It ensures seed mass at least F/2. A valid preliminary prefix licenses (11), which gives the next prefix bound (13), still below F/2 lost mass. After all N such steps, (14)-(15) validate each late prefix and the terminal invocation in sequence. No future retained mass is used to justify a previous certificate. All eta, rho, support and cross gates were independently established over the full range first.

At terminal support `D=A F^(1/3)`, rearrange the exact E definition and retain `-E` until E is proved nonnegative. The component costs underlying (10) yield

    K_*F^(2/3)-R<=C_newF^e,
    E_terminal<=C_newF^e,
    C_new=3L_final+C_Esqrt(A).                   (17)

These are large-F **core** coefficients. No optional bounded-mass extension is propagated into the next interface.

The old-surplus square and unloaded debt give

    Z_new<=[4C_new+128sqrt(A)]F^e,
    K_new<=5832C_newF^(1+d).                    (18)

The graph count is still `h<=2F^b`; to license the general reserved-index lemma impose

    F^(2/3-4d)>=4/c'.                           (19)

Then `h^2<=c`, so `lambda_H>=1/sqrt(2)`. Its general constant satisfies

    C_rest<=1+11664/sqrt(c')+4sqrt(2),
    h_new<=[A+2C_rest C_new]F^e.                (20)

Thus the interface regenerates with new delta d, threshold multiplier exactly 64, support multiplier A, cross coefficient exactly c', and the explicit K/Z/h coefficients in (18)-(20). No fixed numerical h constant with an incompatible c lower bound is reused.

## 5. All regenerated core constants depend only polynomially on `1/c'`

Set fixed absolute constants

    U=C_D+34,
    g_0=10^6(1+U), J_0=279936U,
    L_0=3(36+J_0), L_1=3(L_0+3),
    C_alg=3L_1+Ug_0^2, R_0=12000.

Since `0<c'<=1`, equations above imply

    C_E<=U(c')^(-1/2), G<=g_0(c')^(-1/2),
    A<=g_0^4(c')^(-2),
    L_pre<=L_0(c')^(-1/2),
    L_final<=L_1(c')^(-1/2),
    C_new<=C_alg(c')^(-3/2),
    C_rest<=R_0(c')^(-1/2).

In particular the new support, threshold, K/Z/h coefficients, core error coefficient, and `1/c'` are all at most `M(c')^(-2)` for one fixed absolute M. For definiteness choose M to exceed the sum of

    1,64,U,g_0,J_0,L_0,L_1,C_alg,R_0,
    g_0^4,5832C_alg,4C_alg+128g_0^2,
    g_0^4+2R_0C_alg.

It may be chosen once, before any outer rounds. Crucially none of these new core coefficients depends on old t_o,d_o,k_o,z_o,h_o; those old constants occur instead in the finite gates (3), (6), and inherited threshold. The preliminary step count appears only in (12), not in L_pre.

## 6. Uniform coefficient and threshold envelope in the number of rounds

Start from the accepted four-ninths interface. Let

    delta_j=(3/4)^j/9,
    c_j=c_0/2^j, c_0=1/24.

Let S_j be a threshold for its large-F interface and core deficit proof, including all its prior gates. Choose a fixed absolute Q at least

    10^6, 8, M/c_0^2,
    every initial normalized interface/core coefficient and 1/c_0,
    exp(delta_0 log S_0).

Enlarge Q if needed; `log Q>=1`. The preceding explicit bounds show by induction that every interface/core coefficient at round j is at most

    Q^(j+1).                                    (21)

Indeed after one step each is at most `M c_(j+1)^(-2)=(M/c_0^2)4^(j+1)<=Q^(j+2)`. The same estimate covers the new intermediate C_E,G,A,J_*,L_pre,L_final and C_rest. Initial coefficients are covered by construction. There is no unspecified constant depending on j in (21).

We also prove

    delta_j log S_j<=10(j+1)log Q.              (22)

For the step from j to j+1, write `d=delta_(j+1)` and normalize each new gate by multiplying its logarithmic F threshold by d. The following table bounds them using (21); all fixed factors are at most Q.

| Finite gate | Upper bound after multiplication by d |
| --- | --- |
| old S_j | `(3/4)delta_j log S_j` |
| `F^(2d/3)>=64/t_j` | `1.5 log Q` |
| `F^(2d)>=2d_j` | `0.5(j+2)log Q` |
| `F^(2d/3)>=h_j` | `1.5(j+1)log Q` |
| `F^(d/3)>=4z_j sqrt(t_j)` | `5(j+2)log Q` |
| first gate (6) | `(j+2)log Q` |
| second gate (6) | `(j+2)log Q` |
| `F^d>=9216` | `log Q` |
| `F^(d/2)>=N` | `2(j+1)log Q` |
| `F^(2d)>=839808N` | `0.5(j+2)log Q` |
| `F^d>=A` | `(j+2)log Q` |
| mass gate (16) | `(j+2)log Q` |
| lambda gate (19) | `(j+2)log Q` |

Here `N=ceil(2/(3d)-6)<=2/(3d)=8(4/3)^j<=Q^(j+1)`. For the cross and final gates use the uniform ratios

    d/(1/3-delta)<=3/8,
    d/(1/3-delta+d)<=3/11,
    d/(1/3-d)<=1/3,
    d/(2/3-4d)<=1/4.

All denominators are positive since `delta<=1/9`, `d=3delta/4<=1/12`. These establish the table without inserting a qualitative rate. The largest new entry is at most `5(j+2)log Q`. Combining it with the old normalized threshold, contracted by 3/4, gives at most `10(j+2)log Q`, proving (22). The base case follows from the choice of Q.

No finite requirement is omitted: the table includes the old interface, threshold order, old support, both old count coefficients, adaptive cross loss above the old threshold, new r/rho, preliminary N and its amplification, late starting multiplier, all-prefix matching mass, and the terminal lambda condition. Current support and positive new gap follow directly from `B(D)>=64D`; every tail cutoff is licensed by (12) and the late A. Each stage's threshold is the maximum of these actual finite requirements.

Consequently, uniformly in the integer j,

    C_j<=Q^(j+1),
    log S_j<=D(j+1)(4/3)^j,
    D=90log Q.                                  (23)

The first inequality concerns the actual large-F component-cost coefficient. Bounded masses have not been folded back into the interface.

## 7. Finite choice of rounds gives the polylogarithmic theorem

Let `F>=exp(D)`, `L=log F`. Choose the largest integer k>=0 with

    D(k+1)(4/3)^k<=L.

This k exists, is finite, and licenses the k-th proof by (23), including every inherited earlier threshold. Maximality gives

    L<D(k+2)(4/3)^(k+1).

Therefore

    log C_k+delta_k L
      <=(k+1)log Q+(4D/27)(k+2)
       <=15(log Q)(k+2).                        (24)

Also `(4/3)^k<=L/D<=L`, so `k<=log L/log(4/3)`. Since `log(4/3)>=1/4` and `log L>=1` in this range, `k+2<=6log L`. Thus (24) is at most `90(log Q)log L`.

Choose the fixed absolute logarithmic power

    P=100log Q.

The actual finite k-th deficit certificate is bounded by `F^(1/3)(log F)^P`. Only after the uniform estimates (21)-(23) have been proved is k allowed to depend on F.

For all remaining positive masses use `R>=0`. With

    C=3Q^30 2^P,

one has `C[log(2+F)]^P>=3Q^30` because `log 2>=1/2`. If `F<exp(D)`, then `K_*F^(1/3)<=3exp(D/3)=3Q^30`, so (1) follows there. For larger F, C is at least one and `log(2+F)>=log F`, preserving the proved inequality. Above-leading graphs and F=0 are immediate. This completes the claimed all-graph candidate with fixed absolute C and P.

## Meaning, limitations and receipt

The strict exponent slack pays inherited count/support coefficients through explicit mass thresholds, while the half-drop preliminary ladder prevents an exponential-in-N coefficient. Their combination changes the old feedback: new core constants depend only polynomially on the carried `1/c_j`, which itself doubles each round. Normalized threshold logarithms grow only linearly in j. That is the concrete reason a polylogarithmic correction, rather than only a subpolynomial one, follows if this finite proof is independently accepted.

The power P is extremely large and not optimized. The multiplier is unbounded; a universal `O(F^(1/3))` remainder, optimal logarithmic loss, necessity of a log loss, historical novelty and external peer review remain unproved. The literal constant-growth obstruction in the earlier note no longer applies because its premise `H_*>=h_old` is explicitly removed by gates (3). No graph lower bound is contradicted. The prior quantitative source remains frozen unchanged.

Only this assigned file was written. Symbolic proof and self-check only: zero numerical processes or numerical/search diagnostics, literature queries, seeds, mathematical computation scripts, delegates, shared/source/manuscript edits, compilation, contacts, commits or publication. Exact source hashes were checked. Explicit UTC clock sample during this task: 14:47:41; final observed sample recorded at handoff. Work began before that sample, so no total elapsed duration or full-budget use is claimed. Independent exact-source audits are required before promotion.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "strict-slack outer interface and fixed polylogarithmic correction",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Explicit strict-slack graph count, adaptive cross gate, half-drop preliminary proof, all-prefix mass induction, regenerated polynomial-in-cross-coefficient interface, uniform threshold table and finite round selection supplied."],"limits":["Self-reviewed candidate; independent full-chain exact-source audits pending."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned symbolic exploration note written; frozen quantitative source untouched."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Fixed absolute Q, coefficient and normalized-threshold inequalities proved before graph-dependent finite k; no O_j extrapolation."],"limits":["No endpoint, optimality or priority investigation."]},
    "policy_compliance": {"status":"pass","evidence":["No queries, numerics, delegates, shared edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Single owned output; parent and two independent reviewers informed of stable delivery boundary."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Complete finite candidate, explicit C/P choices, dependencies and limitations delivered."],"limits":["Independent acceptance and manuscript integration belong to lead."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed proof or repair operation arose."]},
    "learning_quality": {"status":"pass","evidence":["Use strict exponent slack to move inherited coefficients into mass gates and prevent raw hub-constant power feedback."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and artifact identifiers only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Polylogarithmic candidate separated from true one-third endpoint, practical constants, novelty and external review."],"limits":[]}
  },
  "decision": "ready"
}
```
