# A conditional eleven-twenty-sevenths continuation below the five-ninths hub threshold

Written 2026-11-28. **Conditional candidate, requiring independent exact-source audit:** the accepted four-ninths retained state, together with the pending all-hub improvement specified below, permits a hub threshold `B=T F^(13/27)` and a finite fresh-optimum restriction schedule yielding

    R >= K_* F^(2/3)-C F^(11/27),  K_*=3/2^(1/3).

This note proves the continuation conditional on the finite structural witness in Section 1. It does not promote the pending all-hub input or claim an unconditional new theorem. Historical novelty and optimality remain unassessed. No exponent conclusion is drawn from balancing scales alone: the two preliminary restrictions, all-prefix retained-mass bound and final deficit are included.

## Scope, sources and plan

Exact sources directly read in this continuation:

- Accepted four-ninths schedule, `overnight-randic-additive-tail-schedule.md`, SHA-256 `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`.
- Accepted reciprocal-moment certificate, `overnight-randic-reciprocal-moments.md`, SHA-256 `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`.
- **Pending conditional input**, `overnight-randic-next-hub-scale.md`, SHA-256 `ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d`. Only its all-hub estimate `h<=D+120000E` is needed, with every hypothesis supplied by the old state before use.

Investigation plan: specify the conditional structural interface; count old and newly admitted hubs without assuming the desired count; preserve cross volume even at adaptive thresholds above the old one; prove the paid certificate uniformly; initialize a separate original optimum and perform two preparatory restrictions; sum a finite schedule and close every retained-mass bootstrap; derive the actual original deficit. All steps are supplied here. No implementation, runtime or literature investigation applies. Only this assigned note is written. Numerical/search diagnostic time **0 seconds**, literature queries **0**, seed none. No delegates, core or manuscript edits, compilation, commits or publication.

## 1. Conditional old structural witness

Throughout the main argument assume `F>=1` and `R<=K_*F^(2/3)<3F^(2/3)`, so `m<=18F^(4/3)`. Above-leading graphs already satisfy the claimed conclusion.

The finite structural interface is the following. There are fixed positive constants `b_o,d_o,k_o,z_o,h_*` and a finite old-state threshold such that every graph in this class above that threshold has a feasible old witness with original-degree support at

    D_w=d_o F^(1/3),     B_o=b_o F^(5/9),
    c_o>=F^(4/3)/24,     K_o<=k_o F^(10/9),
    Z_o<=z_o F^(4/9),    h_o<=h_* F^(4/9).             (1)

Here `K_o=c_o-sum_v ell_(o,v)c_(o,v)` is its exact unloaded cross-volume defect, and `Z_o` is the exact old positive surplus vertex sum from the reciprocal certificate. Degrees, hub sets and loads are original. In particular, (1) is a statement about actual quantities, not independent positive credits that can be added to a new ledger.

The accepted four-ninths schedule supplies all of this interface except the sharpened last hub bound. To see the old surplus bound directly from its paid ledger, put `L_o=sqrt(D_w B_o)` and `beta_o=1-rho_o>=1/2`. Its completion gives

    E_o >= (sqrt(beta_o Z_o)-sqrt(2L_o/beta_o))^2,
    Z_o <= 2E_o/beta_o+4L_o/beta_o^2 <=4E_o+16L_o.

Its terminal `E_o,L_o=O(F^(4/9))`, `f_o>=F/2`, `Y_o<=54F^(4/3)` and full-leading debt give `K_o<=5832E_o F^(2/3)`. These supply fixed `z_o,k_o`. The accepted terminal count already gives `h_o=O(F^(5/9))`, `h_o<=B_o/2` and the stated c lower bound. Hence `e(H_o)/c_o=O(F^(-2/9))` and `lambda_o>=1/sqrt(2)` after increasing the finite threshold. The pending all-hub lemma can then be applied, without bootstrap, to give

    h_o<=D_w+120000E_o=O(F^(4/9)).

This last implication remains conditional on acceptance of that exact lemma. Alternatively, the rest of this note is a standalone implication from the finite interface (1).

## 2. Lower threshold, every hub, and uniform positive cross volume

Choose a fixed real constant

    T>=max{64,4h_*,(128z_o sqrt(b_o))^(2/3)},
    B_low=T F^(13/27),
    H_*=h_*+32z_o sqrt(b_o/T)<=T/2.                  (2)

Enlarge the finite threshold so `D_w<B_low<=B_o` and `B_low>=4h_o`. Explicit sufficient requirements are

    F^(2/27)>=T/b_o,     F^(4/27)>=2d_o/T.

The last relation `B_low>=4h_o` follows from `T>=4h_*` and `F>=1`. Every new hub with `B_low<d_v<=B_o` was an old nonhub, and simplicity gives `c_(o,v)<=h_o<d_v/2`. Thus `q_(o,v)>d_v/2`. Its actual old surplus summand obeys

    Z_(o,v)=q_(o,v)^2 /
       [2sqrt(B_o d_v)(sqrt(d_v)+sqrt(c_(o,v)))^2]
       >=sqrt(d_v)/(32sqrt(B_o))
       >sqrt(B_low)/(32sqrt(B_o)).

Consequently the count includes all old and new hubs:

    h(B_low)<=h_o+32Z_o sqrt(B_o/B_low)
      <=H_* F^(13/27)<=B_low/2.                      (3)

There is no K term and no assumption about the desired new count in this argument: old `h_o`, already available in (1), makes every new vertex eligible for the surplus count. Old Z is used only to bound a graph parameter.

For current cutoffs in `F^(1/3)<=D<=F^(16/27)`, use the adaptive graph partition

    B(D)=max{64D,B_low},
    B_max=(T+64)F^(16/27).

Then `B_low<=B(D)<=B_max`, so `h(B(D))<=h(B_low)<=B(D)/2`. Positivity of its cross volume is established before any current paid certificate. All old loaded vertices remain new nonhubs since `D_w<B_low`. If `B(D)<=B_o`, all old loaded cross incidences remain and possibly more are added. If `B(D)>B_o`, incidences can be lost only from old hub rows removed by raising the threshold. Each removed row has original degree at most `B(D)<=B_max`, and there are at most `h_o` such rows. In both cases,

    c(B(D))>=C_load,new>=c_o-K_o-h_o B_max
      >=F^(4/3)/48>0,                               (4)

provided

    F^(2/9)>=96k_o,
    F^(8/27)>=96h_*(T+64).

Indeed each of the two subtractions is at most `F^(4/3)/96`, while `c_o>=4F^(4/3)/96`. The old-hub subtraction has exponent `4/9+16/27=28/27`, strictly below `4/3`. This explicitly handles the preparatory adaptive partitions above B_o; cross monotonicity alone is not assumed there.

For every such partition the original paired allowance obeys

    P=(e(H)/sqrt(c)-R_HH)_+
      <=h(B_low)^2/(2sqrt(c))
      <=2sqrt(3)H_*^2 F^(8/27)
      <=p_*F^(8/27),       p_*=4H_*^2.               (5)

This is a uniform graph bound. It does not transfer old surplus to the new partition or spend old hub credit again.

## 3. Uniform current certificate and tail

Start a separate original optimum of mass F, and always restrict this SAME optimum by original endpoint degree. Write f for its current mass and `ell=F-f` for its total original loss. The old structural witness supplies no retained mass to this schedule.

Assume only for the current invocation that `f>=F/2`. For its current cutoff D and partition B(D), set `s=D/F^(1/3)`, `Q=4`, `eta=sqrt(D/B)`, `a=1-4eta`, `tau=T_m/f`, `r=tau^2/(8D)`, `rho=8/r+1/4`, `beta=1-rho`. Then

    eta<=1/8,       a>=1/2,
    tau>=f/R>=F^(1/3)/6,
    r>=F^(2/3)/(288D)>=F^(2/27)/288.

Require `F^(2/27)>=9216`. Then `r>=32`, `rho<=1/2` and `beta>=1/2`. Equation (4) supplies c positivity independently. The accepted reciprocal certificate therefore applies with its exact current original-degree quantities:

    epsilon_0=R_X/(2r)+4f/[sqrt(B)r^(3/2)],
    E=R+epsilon_0+P+2sqrt(DB)/beta-K_* f^(2/3),
    E>=a g+2f^2(J+K)/Y^2
                      +lambda_H g_sp/(2sqrt(c))>=0.  (6)

It leaves the scalar retained leading coefficient one, spends the declared rho fraction of the current surplus, and pays hub credit only through P. Nothing from old Z is added to (6).

Since `B>=64D`, `R_X<=R<3F^(2/3)` and `f<=F`,

    epsilon_0<=432D+4(288D)^(3/2)/sqrt(B)
              <=[432+288^(3/2)/2]D.

Also `sqrt(max{x,y})<=sqrt(x)+sqrt(y)` gives

    2sqrt(DB)/beta<=4sqrt(DB)
       <=32D+4sqrt(T)F^(11/27)sqrt(s).

Define fixed constants

    C_D=464+288^(3/2)/2,
    C_L=4sqrt(T)+p_*,       C_E=C_D+C_L.

Using `K_*(F^(2/3)-f^(2/3))<=3ell F^(-1/3)`, equations (5)-(6) imply uniformly

    0<=E<=3ell F^(-1/3)+C_D D
                           +C_L F^(11/27)sqrt(s).   (7)

For `D<=F^(13/27)`, equivalently `s<=F^(4/27)`, one has `D<=F^(11/27)sqrt(s)`, and hence

    E<=3ell F^(-1/3)+C_E F^(11/27)sqrt(s).           (8)

The finite tail proof is compatible with the new slack: (6) implies `E>=a[g+2f^2J/Y^2]` because `a<=1`. The exact moment tail split then bounds retained mass above a next endpoint cutoff M by

    12EY^2/(a f^2 M),     provided M>=8tau.

Here `Y<=3m<=54F^(4/3)`, so its coefficient before division by M is at most `279936F^(2/3)`. Also `tau<=m/f<=36F^(1/3)`. Thus every next cutoff at least `288F^(1/3)` qualifies. The partition may change between restrictions: each tail invocation uses its current matching and current certificate, while original degrees and the original optimum remain fixed.

## 4. Fresh initialization and two preliminary restrictions

Use cutoffs

    D_0=F^(16/27),    D_1=F^(14/27),
    D_2=F^(13/27),    L_loss=ell/F^(20/27).

The initial restriction of the new original optimum loses at most

    ell_0<=2m/D_0<=36F^(20/27).                      (9)

It does not inherit or rename the old schedule's deleted mass. The general tail bound and (7), at each preliminary step, give

    ell_next <= [1+839808F^(1/3)/D_next]ell
       +279936F^(2/3)[C_D D+C_L F^(11/27)sqrt(s)]/D_next.

Require `F^(4/27)>=839808`. The multiplicative increment is then at most one at both preliminary steps. The forcing exponents in the two brackets are respectively

    D_0 to D_1:  20/27 and 37/54;
    D_1 to D_2:  19/27 and 37/54.

Each is at most `20/27` for `F>=1`. Thus, with fixed constants

    J_*=279936C_E,
    L_1=72+J_*,       L_pre=144+3J_*,

one has `L_loss,1<=L_1` and `L_loss,2<=L_pre`, whenever the current invocation has `f>=F/2`. The same threshold ensures both next cutoffs exceed `288F^(1/3)`. The final global mass requirement below closes these two implications in sequence, beginning with (9); it is not assumed from a terminal state.

## 5. Finite late schedule and every-prefix mass bootstrap

For `D<=D_2`, (2) gives `64D<=B_low`, so all later partitions are the SAME fixed partition `B_low`. Put

    s_2=F^(4/27),    G=10^6(1+C_E),    A=G^4.

The tail and (8) imply the cumulative recurrence

    L_loss,next <= (1+839808/s_next)L_loss
                    +279936C_E sqrt(s)/s_next
                 <=(1+G/s_next)L_loss+G sqrt(s)/s_next. (10)

Require `F>=A^(27/2)`, so `s_2>=A^2`. Starting from s_2, replace s by `s^(2/3)` while `s>A^(3/2)`, then append A. This is finite. Every next multiplier exceeds 288; all cutoffs decrease and stay above `A F^(1/3)`. For intermediate steps `sqrt(s)/s_next=s_next^(-1/4)`. Reading backwards, the exponents grow as `(3/2)^j>=1+j/2`. The geometric bounds, including the appended step, are

    sum 1/s_next<3/A,
    G sum sqrt(s)/s_next<3.

The second bound follows from intermediate sum at most `1/(G-sqrt(G))` and final term at most `1/G`. Amplification is at most `exp(3G/A)<3`. Consequently every valid finite prefix of (10) obeys

    L_loss < L_final:=3(L_pre+3).                    (11)

Finally require `F^(7/27)>=2L_final`. This implies the seed loss (9) is at most F/2. Given `f>=F/2` before the first preliminary step, its bound gives `ell_1<=L_1 F^(20/27)<=F/2`; the second similarly gives `ell_2<=L_pre F^(20/27)<=F/2`. Now (11) closes the finite late induction at each prefix and the terminal invocation. Thus no current use of (6), (7) or the tail depends on an unproved future mass. All other positivity and cutoff requirements were established uniformly before the induction.

## 6. Deficit, finite threshold and bounded masses

At terminal `D=A F^(1/3)`, rearrange the exact slack before discarding anything:

    K_*F^(2/3)-R <=3ell F^(-1/3)+epsilon_0+P
                                  +2sqrt(DB)/beta-E.

Since `E>=0`, (8) and (11) give

    R>=K_*F^(2/3)-[3L_final+C_E sqrt(A)]F^(11/27).    (12)

A single finite sufficient threshold F_* is the maximum of the old-state threshold, 1, and the powers of all explicit conditions above:

    (T/b_o)^(27/2), (2d_o/T)^(27/4),
    (96k_o)^(9/2), [96h_*(T+64)]^(27/8),
    9216^(27/2), 839808^(27/4), A^(27/2),
    (2L_final)^(27/7).

All constants are fixed independently of the graph and schedule length. For `0<F<F_*`, nonnegativity of R suffices after adding `3F_*^(7/27)` to the bracket in (12), since `2/3-11/27=7/27`. Graphs above the leading class already satisfy (12), and `F=0` is immediate. This proves the announced all-mass implication conditional on (1), rather than using a false finite-graph-order argument.

## 7. Interpretation and promotion boundary

A naive threshold at power `11/27` fails even to absorb the old `F^(4/9)` hub count. The safe new threshold here has power `13/27`: each newly admitted moderate-degree vertex is charged to actual old surplus after the conditional old hub count makes its old nonhub degree large. That count proves `h(B_low)<=B_low/2` without circularity and gives a smaller paired allowance. Its new surplus completion has order `F^(11/27)` at natural terminal support. A fresh cutoff `F^(16/27)`, two adaptive preliminary restrictions and the finite late schedule are necessary here to make the ORIGINAL matching loss compatible with that order.

No graph-theoretic lower barrier at eleven-twenty-sevenths is proved. No claim about one-third, optimal constants, historical novelty or external refereeing follows. The exact all-hub source is pending independent audit, and this note also needs exact-artifact audit. The integrator owns any promotion or manuscript change. Delivery here is a complete conditional symbolic candidate, with the all-hub hypothesis exposed and every other new finite gate supplied.

Live canonical Warp Speed, engineering, playbook and quality guidance was reread in this continuation; the matching project adapter is absent and no replacement was created. Applied principles: expose the conditional interface, preserve exact original degrees and cumulative mass, prove the changed finite boundary, and leave replayable equations rather than extrapolating from scale balance.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "conditional eleven-twenty-sevenths lower-threshold finite continuation",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Conditional structural interface stated; all-hub count, adaptive cross positivity, paid certificate, two preliminary restrictions and finite prefix induction supplied."],"limits":["Pending exact-source all-hub audit and independent audit of this candidate; no unconditional promotion."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned symbolic note written."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Exact source hashes named; all constants and finite thresholds explicit; every original loss retained."],"limits":["Symbolic self-check only; independent review remains separate."]},
    "policy_compliance": {"status":"pass","evidence":["No numerics, searches, literature queries, delegates, source edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Single owned note; independent reviewer informed of finite adaptive-partition boundary."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Complete conditional continuation delivered with exact promotion boundary and work receipt."],"limits":["Integrator owns theorem and manuscript promotion."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed execution or recovery action was required."]},
    "learning_quality": {"status":"pass","evidence":["Fresh original loss requires two adaptive preparatory restrictions before the usual fixed-partition schedule."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical note uses public project material and exact artifact identifiers only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Conditional old all-hub input, new symbolic candidate, accepted inputs and unperformed external review explicitly separated."],"limits":[]}
  },
  "decision": "ready"
}
```
