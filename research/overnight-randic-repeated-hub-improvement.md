# Fixed outer iteration gives every positive epsilon above one-third

Written 2026-11-28. **Candidate finite continuation, pending independent exact-source audit.** For every fixed epsilon>0, the accepted finite inputs imply an absolute constant C_epsilon such that every finite simple graph satisfies

    R>=K_*F^(2/3)-C_epsilon F^(1/3+epsilon),
    K_*=3/2^(1/3).

The constant depends on epsilon. This note does **not** establish a uniform one-third remainder. It proves a fixed-round interface improvement, including fresh original-optimum loss, finitely many adaptive preparatory restrictions and the late finite cutoff schedule, then applies that implication only a fixed number of times. No limit is taken in an uncontrolled constant or threshold. Historical priority, optimality and external peer review remain separate.

## Inputs and scope

Exact accepted finite inputs are the reciprocal certificate `overnight-randic-reciprocal-moments.md`, SHA-256 `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`; its separate independent audit `8b9ebc27e4a3161030e65fdeebbabd910ea4bc3a38231cb29f14f2a33453c8af`; the reserved cross-index all-hub input `overnight-randic-next-hub-scale.md`, SHA-256 `ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d`, independently audited at `2d706334aa8608d5d0a8266f4261729883534e27080d3503c1f44baf7b58223b`; and the four-ninths schedule `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`. The first new outer step reproduces the separately audited eleven-twenty-sevenths continuation `98689b0df2d67ef481cc3acc173db1a16d670a456dc730f2bb098c43a8750bd0`, whose audit is `94719e10093f12d37ca1dc02afbfe374b2154dfa2e0b66981ee963ad95278110`; that special case is a comparison, not an additional unproved induction premise.

All graph degrees, indices and matching weights remain original. The argument is restricted first to `F>=1`, `R<=K_*F^(2/3)<3F^(2/3)`, so `m<=18F^(4/3)`. Above-leading graphs are immediate. Only this assigned symbolic note is written; no numerical/search diagnostic time, queries, seeds, delegates, core/manuscript edits, compilation, commits, contacts or publication.

## 1. A finite structural interface with a carried cross coefficient

Fix `0<delta<=1/9`. Write

    e_o=1/3+delta,     b_o=1/3+2delta.

Assume fixed positive constants `t_o,d_o,c_*,k_o,z_o,h_*` and a finite threshold provide an old feasible witness at

    D_o=d_oF^(1/3), B_o=t_oF^b_o,
    c_o>=c_*F^(4/3), K_o<=k_oF^(1+delta),
    Z_o<=z_oF^e_o,   h_o<=h_*F^e_o.                 (1)

The old K is its exact unloaded cross-volume defect and Z its exact original positive surplus. These quantities constrain the graph; they are not credits to be added to another partition's ledger. Each outer step will produce another interface of this form with a smaller delta. The lower-cross coefficient c_* is explicitly carried through the step. It is not reset to 1/24 or silently inserted into the special constant 120000.

The accepted four-ninths terminal schedule, followed by the accepted reserved-index all-hub estimate, supplies (1) at `delta=1/9`. Its original cross count has lower coefficient 1/24; its actual surplus upper bound gives `Z_o=O(F^(4/9))`, its debt gives `K_o=O(F^(10/9))`, and the all-hub estimate gives `h_o=O(F^(4/9))`. Its lambda gate follows for sufficiently large F from the preexisting `h_o=O(F^(5/9))` and `c_o>=F^(4/3)/24`, before that improved count is used.

## 2. One outer graph improvement

Set

    d=2delta/3,       e=1/3+d,       b=1/3+2d,
    a_0=2/3-d,        M_loss=2/3+d.

Here `0<d<=2/27`; in particular `4d<=e`. Choose the fixed multiplier

    T>=max{64,2d_o,4h_*,(128z_o sqrt(t_o))^(2/3)},
    B_low=TF^b,
    H_*=h_*+32z_o sqrt(t_o/T)<=T/2.

For sufficiently large F, `B_low<=B_o`; explicitly it suffices that `F^d>=T/t_o` since `b_o-b=d`. Also `D_o<B_low` because `T>=2d_o`, and `B_low>=4h_o` since `b-e_o=delta/3>0` and `T>=4h_*`.

Every newly admitted old nonhub has more than half of its degree inside the old nonhub side. Its own old surplus summand exceeds `sqrt(B_low)/(32sqrt(B_o))`. Counting all such vertices and the old hubs gives

    h(B_low)<=h_o+32Z_o sqrt(B_o/B_low)
              <=H_*F^b<=B_low/2.                  (2)

The exponent equality is `e_o+(b_o-b)/2=b`. No new hub is omitted, and the desired new ratio was not assumed to perform the charge.

For all current cutoffs `F^(1/3)<=D<=F^a_0`, use

    B(D)=max{64D,B_low},
    B_max=(T+64)F^a_0.

Since `a_0>b`, these thresholds lie between B_low and B_max. Monotonicity of the original threshold hub set gives `h(B(D))<=h(B_low)<=B(D)/2`.

All old loaded vertices remain nonhubs at these partitions since `D_o<B_low`. Raising the threshold above B_o may lose old loaded incidences only in removed old hub rows. There are at most h_o such rows, each of original degree at most B_max. Lowering the threshold loses no old loaded incidence. Uniformly in D, therefore,

    c(B(D))>=c_o-K_o-h_oB_max>=c'F^(4/3),
    c'=c_*/2>0,                                     (3)

provided

    F^(1/3-delta)>=4k_o/c_*,
    F^(1/3-delta+d)>=4h_*(T+64)/c_*.

Both exponents are strictly positive. The two subtractions have exponents `1+delta` and `e_o+a_0=1+delta-d=1+delta/3`. This proves positive cross volume before the new certificate, including adaptive thresholds above the old one.

Consequently the actual paired hub allowance has a uniform graph bound

    P=(e(H)/sqrt(c)-R_HH)_+
      <=h(B_low)^2/(2sqrt(c))
      <=p_*F^(4d),    p_*=H_*^2/(2sqrt(c')).       (4)

It is at most `p_*F^e`, since `d<=1/9`. Neither old Z nor old hub-internal index is spent again in a new ledger.

## 3. Uniform current certificate, costs and tails

Start a fresh original optimum and restrict this same optimum throughout this outer step. Write f for current mass and `ell=F-f` for all mass removed from this new optimum. The old witness provides graph bounds only.

Assume `f>=F/2` before a current invocation. Put `s=D/F^(1/3)`, `Q=4`, `eta=sqrt(D/B)`, `a=1-4eta`, `tau=T_m/f`, `r=tau^2/(8D)`, `rho=8/r+1/4`, `beta=1-rho`. The following bounds hold over the entire current range:

    eta<=1/8, a>=1/2,
    tau>=f/R>=F^(1/3)/6,
    r>=F^(2/3)/(288D)>=F^d/288.

Thus `F^d>=9216` ensures `r>=32`, `rho<=1/2` and `beta>=1/2`. Equation (3) already proves c positive independently of any current slack. All new-certificate hypotheses are therefore established.

The accepted reciprocal lemma, using its exact current graph quantities, gives

    epsilon_0=R_X/(2r)+4f/[sqrt(B)r^(3/2)],
    E=R+epsilon_0+P+2sqrt(DB)/beta-K_*f^(2/3),
    E>=a g+2f^2(J+K)/Y^2
                          +lambda_H g_sp/(2sqrt(c))>=0. (5)

It consumes only its stated rho fraction of the current Z and retains coefficient one on the scalar leading term. Since `B>=64D`,

    epsilon_0<=[432+288^(3/2)/2]D,
    2sqrt(DB)/beta<=32D+4sqrt(T)F^e sqrt(s).

Define fixed constants

    C_D=464+288^(3/2)/2,
    C_L=4sqrt(T)+p_*, C_E=C_D+C_L,
    J_*=279936C_E.

Using (4), `s>=1`, and `4d<=e` yields

    0<=E<=3ell F^(-1/3)+C_DD+C_LF^e sqrt(s).       (6)

For `D<=F^b`, equivalently `s<=F^(2d)`, one has `D<=F^e sqrt(s)`, hence

    E<=3ell F^(-1/3)+C_EF^e sqrt(s).              (7)

The accepted exact moment tail split applies to (5) with `a>=1/2`. As `Y<=54F^(4/3)`, its coefficient is at most `279936F^(2/3)` before dividing by the next degree cutoff M. Also `tau<=m/f<=36F^(1/3)`. Thus each next cutoff at least `288F^(1/3)` is legitimate. Every invocation uses its own current matching, partition and slack; no E or surplus is identified across partitions.

## 4. Finitely many adaptive preliminary restrictions

Let

    N=ceil((a_0-b)/d),
    a_i=max{b,a_0-i d},  0<=i<=N,
    D_i=F^a_i.

Here `a_0-b=1/3-3d>0` in the stated range, so N is a positive finite integer depending only on this fixed outer step. The last cutoff is exactly `F^b`, every decrease is at most d in exponent, and every a_i is at least b. These conditions also imply `a_(i+1)>=a_i/2+1/6`, since `a_i>=1/3+2d`.

The fresh seed at `D_0=F^a_0` loses at most

    ell_0<=2m/D_0<=36F^M_loss.                     (8)

At a preliminary cutoff `D_i=F^a_i`, the second cost in (6) has exponent `(a_i+b)/2<=a_i`. Therefore `E<=3ell F^(-1/3)+C_EF^a_i`. The tail to the next cutoff gives

    ell_next<=[1+839808F^(1/3-a_next)]ell
                   +J_*F^(a_i+2/3-a_next).

Require `F^(2d)>=839808`. Then the multiplicative increment is at most one because `a_next>=b=1/3+2d`; it also ensures every next cutoff exceeds `288F^(1/3)`. Since `a_i-a_next<=d`, the forcing exponent is at most `2/3+d=M_loss`.

Normalize all original loss from this fresh optimum by `L=ell/F^M_loss`. Each valid preliminary step satisfies `L_next<=2L+J_*`. Every preliminary prefix is consequently bounded by

    L<=L_pre:=2^N(36+J_*).                         (9)

This deliberately coarse constant is finite for fixed d. It includes every earlier removal. No preliminary state is reinitialized from an optimum, and no mass from the old witness is restored.

## 5. Finite late schedule and every-prefix bootstrap

After the preliminary steps, `D_N=F^b`. On all later cutoffs `D<=F^b`, `64D<=B_low`, so the partition is fixed at B_low. Start at `s_N=F^(2d)` and use

    G=10^6(1+C_E), A=G^4.

The tail and (7) give the cumulative recurrence

    L_next<=(1+839808/s_next)L
                     +279936C_E sqrt(s)/s_next
            <=(1+G/s_next)L+G sqrt(s)/s_next.      (10)

The forcing is normalized correctly because `e+1/3=M_loss`. Require `F^d>=A`; then `s_N>=A^2`. Repeatedly replace s by `s^(2/3)` while `s>A^(3/2)`, then append A. The schedule is finite, decreases every cutoff and keeps next multipliers above 288.

For intermediate steps `sqrt(s)/s_next=s_next^(-1/4)`. In reverse order the exponents grow as `(3/2)^j>=1+j/2`. The same explicit geometric series give

    sum 1/s_next<3/A,
    G sum sqrt(s)/s_next<3,
    product(1+G/s_next)<exp(3G/A)<3.

Thus every valid late prefix is bounded by

    L<L_final:=3(L_pre+3).                         (11)

To validate the entire sequence rather than assume its final mass, impose

    F^(1/3-d)>=2L_final.                          (12)

This positive-power condition ensures seed mass at least F/2. Given a valid preliminary prefix with f at least F/2, its recurrence bounds its next loss by (9), still at most `L_finalF^M_loss<=F/2`. This validates the next preliminary invocation. After all N such steps the same argument with (10)-(11) validates each late prefix and the terminal invocation. Every use of (5)-(7) and the tail is therefore licensed by the preceding actual state. Uniform eta, r, beta and cross gates were already established over the whole admitted range.

## 6. Actual deficit and regenerated interface

At terminal `D=A F^(1/3)`, rearrange the exact slack (5), retaining `-E` before dropping it by nonnegativity. The component cost bounds underlying (7) and (11) give

    K_*F^(2/3)-R
      <=[3L_final+C_Esqrt(A)]F^e=:C_new F^e.        (13)

This is an actual original-mass deficit, not a conclusion drawn merely from an upper bound on E. The very same estimates bound the actual terminal slack by `E<=C_new F^e`. Its completion scale is `L_0=sqrt(AT)F^e`. The accepted reduced-surplus square gives

    Z_new<=4E+16L_0
           <=[4C_new+16sqrt(AT)]F^e,
    K_new<=5832C_new F^(1+d).                      (14)

The terminal matching has f at least F/2, Y at most `54F^(4/3)`, c at least `c'F^(4/3)`, and support `A F^(1/3)`. The original threshold hub ratio was already at most one-half. To apply the general reserved-index all-hub bound, first require

    F^(2/3-4d)>=H_*^2/c'.                         (15)

This exponent is positive, and (2)-(3) then imply `h^2<=c`, hence `lambda_H>=1/sqrt(2)`. The general constant form is

    C_rest<=1+11664/sqrt(c')+4sqrt(2),
    h<=D+2C_rest E
      <=[A+2C_rest C_new]F^e.                    (16)

It uses the **current carried** lower-cross coefficient c'. The special numerical constant requiring c at least `F^(4/3)/24` is not reused after that coefficient changes.

Equations (3), (14) and (16) regenerate interface (1) with

    delta_new=d=2delta/3,
    t_new=T, d_new=A, c_*,new=c_*/2,
    k_new=5832C_new,
    z_new=4C_new+16sqrt(AT),
    h_new=A+2C_rest C_new.

All these are fixed constants for this outer step. Sufficient F is the maximum of the old interface threshold and the inverse positive powers of the explicit requirements in Sections 2-6. No threshold depends on the graph beyond F, and no threshold depends on the number of inner stages once these constants are fixed. Since `0<d<=2/27`, all relevant powers, including `1/3-d`, `1/3-delta`, and `2/3-4d`, are strictly positive.

For the numerical inequality (13), the remaining bounded F interval is covered using `R>=0` after adding `3F_*^(1/3-d)` to C_new. The interface itself is needed only above its new finite threshold. F=0 and above-leading graphs are immediate. Thus one outer step proves a uniform all-graph estimate and a new large-F structural interface.

## 7. Fixed outer iteration and its exact limit boundary

Start from the accepted interface at `delta_0=1/9`. Apply the proved finite implication a fixed k times. At every fixed stage its new delta lies in the admissible range and its regenerated constants are positive and finite. Induction gives

    delta_k=(2/3)^k/9,
    R>=K_*F^(2/3)-C_k F^(1/3+delta_k)

for all finite simple graphs, with a constant C_k depending on k. Each outer witness is used only for graph parameters; the matching-loss proof in each outer step starts afresh from an original optimum and records all its own removals. This is not recovery of deleted weights inside a restriction sequence.

For every fixed epsilon>0 choose a **finite** k with `delta_k<=epsilon`. The displayed estimate then implies the announced `O_epsilon(F^(1/3+epsilon))` remainder for `F>=1`, with bounded masses covered as above. This is a rigorously uniform statement for each fixed epsilon; it is not only a sequencewise `o(F^(2/3))` claim.

No endpoint follows from taking k to infinity. Already the preliminary count `N=ceil((1/3-3d)/d)` grows without bound as d tends to zero; the present L_pre contains `2^N`, while G, A, T, the carried c_* and all subsequent interface constants also depend on earlier rounds. Conditions such as `F^d>=A` have increasingly severe thresholds. No uniform bound in k for C_k or F_* has been proved. Selecting k as a function of F without controlling those constants would be unjustified. A one-third theorem, an endpoint logarithmic loss, an optimal rate and a historical novelty claim remain unproved here.

## Work and validation receipt

Only this assigned note was written. Symbolic derivation and self-review checked the carried c_* gate, every new hub and adaptive partition, current paid coefficients, the finite preliminary exponent ladder including its clipped last step, every prior original loss, finite late geometric sums, and regenerated interface. Numerical/search diagnostic time zero, literature queries zero, seeds none. No delegates, source/manuscript edits, compilation, commits or publication. Canonical current shared guidance and quality contract apply; no graph-research adapter is available. Applied principles: fixed finite proof before exponent interpretation, explicit constants and dependencies, exact original-degree accounting, and honest endpoint limitation. Independent exact-source audit is required before promotion.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "fixed outer Randić interface improvement and positive-epsilon remainder",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Explicit general finite interface, graph gates, adaptive preparatory ladder, all-prefix loss induction, actual deficit and regenerated interface supplied."],"limits":["Self-reviewed candidate; independent exact-source audit pending."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned symbolic exploration note written."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Fixed-round constants and positive-power thresholds explicit; endpoint not inferred from formal limit."],"limits":["No numerical or historical-priority work."]},
    "policy_compliance": {"status":"pass","evidence":["No queries, numerics, delegates, shared edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Single owned output; source and manuscript untouched."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Complete finite continuation and exact constant-dependence limitation delivered."],"limits":["Independent acceptance and integration belong to lead."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed proof or repair operation arose."]},
    "learning_quality": {"status":"pass","evidence":["Cross coefficient carried rather than resetting special constants; fixed outer iteration proves epsilon theorem but not endpoint."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and exact artifact identifiers only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Candidate proof, independent dependency audits, fixed-epsilon conclusion and unproved endpoint clearly separated."],"limits":[]}
  },
  "decision": "ready"
}
```
