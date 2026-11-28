# Second independent review of the reserved-cross all-hub input

Written 2026-11-28. **PASS, no required correction**, for the exact source `overnight-randic-next-hub-scale.md`, SHA-256

    ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d

The loaded top-row payment, residual-cross bound, gated all-hub conversion, mixed threshold count and actual-surplus upper bound are correct under their stated finite hypotheses. This report also spells out the general positive cross-volume constant needed by later applications. The source's number 120000 must not be carried into an arbitrary smaller cross-volume regime without checking that dependence.

Independence boundary: this reviewer authored the separate eleven-twenty-sevenths application, but did not author the all-hub input reviewed here. This is an independent reconstruction of the base input from its exact original definitions and accepted dependencies. It is not an independent review of this reviewer's application, which requires and has its own separate auditor. No application or universal exponent is certified by this report.

## Review contract and completed plan

Only this assigned report was written. The target, its dependencies, the existing application and all core/manuscript sources were left unchanged. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical experiment, parameter search, delegates, compilation, commit, publication or contact.

Plan completed: verify the exact target and dependencies; reconstruct weighted top-k concentration from actual partial loads; reserve the full outside-row cross index; verify the Q_I coefficient and same-E allowance; count every original hub only after the h<=B/2 gate; check the finite specialization and general c_* dependence; check mixed threshold transfer and the actual old Z upper bound; deliver the exact-artifact verdict and its application limits.

Directly reread, with hashes checked:

- Reciprocal source, SHA-256 `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`.
- Weighted-row source, SHA-256 `f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`.

The original hub paired payment is reconstructed below rather than accepted merely from the target's conclusion. All degrees remain those of the full original graph. The source assumes `c>0`, `f>0`, `1<=D<B`, `beta>0` and `a=1-4eta>=0`, together with the reciprocal definitions and exception hypotheses. It does not supply its own later h/B or lower-c gate.

## 1. Weighted top-k concentration from actual loaded cross data

Let M be the actual zero-one cross matrix. With loads ell_v in `[0,1]`, put `C_u=sum_v M_uv ell_v` and `K=c-sum_u C_u`. K is exactly `sum_v(1-ell_v)c_v>=0`. The load support lies inside N since D<B. Each positive-load vertex has an internal matching neighbor, so `c_v<=d_v-1<=floor(D)-1`. Thus the source's integer k is in `[0,h]` and at most `max(0,floor(D)-1)`. If every loaded column has c_v=0, k is zero and I is empty.

For completeness, define `V=M diag(sqrt(ell_v))`. Omit zero-load columns and take the strictly positive test vector `t_v=sqrt(ell_v)` on the remaining columns. Then

    [(V^T V)t]_v/t_v=sum_(u adjacent v)C_u
                           <=sum_(u in I)C_u=C_I.

Each such column has at most k adjacent rows, so the top-k choice makes this inequality valid even with ties or nonintegral partial loads. Diagonal similarity gives spectral radius at most C_I; the matrix is nonnegative and positive semidefinite, hence `||V||^2<=C_I`. No irreducibility hypothesis is needed. If V is zero the result holds directly.

Moreover,

    MM^T-VV^T=M diag(1-ell_v)M^T

is positive semidefinite with trace K, so its operator norm is at most K. Therefore `sigma^2<=C_I+K` and

    sum_(u outside I)C_u<=c-sigma^2=g_sp,
    Q_I=c-C_I=K+sum_(u outside I)C_u<=K+g_sp.       (A)

The identity in (A) includes the unloaded fractions on I; no zero-load vertex or outside row is dropped.

## 2. Selective payment and complete residual reservation

The target defines

    X_IL=sum_(u in I,v adjacent u)ell_v/sqrt(d_u c_v),
    X_rest=X_tilde-X_IL.

Since every load is at most one, X_rest is nonnegative. It contains every full modified cross row outside I, not merely its loaded fraction, and also the unloaded fractions on I. A cross-edge denominator has c_v>=1 and d_u>0. If C_I>0, its weighted reciprocal-Cauchy denominator is positive and

    X_IL >= C_I^2/A_I,
    A_I=sum_(u in I,v adjacent u)ell_v sqrt(d_u c_v).

Let `x_u=1_I(u)sqrt(d_u)` and `y_v=ell_v sqrt(c_v)`. Then A_I is exactly `x^T M y`, while

    ||M||<=sqrt(c),
    ||x||^2<=sum_(u in H)d_u=c+2e,
    ||y||^2=sum_v ell_v^2 c_v<=c.

Consequently `A_I<=c sqrt(c+2e)`, yielding

    X_IL>=lambda sqrt(c)(C_I/c)^2
          >=lambda sqrt(c)-2lambda Q_I/sqrt(c).

The factor two is exactly the linear lower bound `(1-q)^2>=1-2q` for `q=Q_I/c` in `[0,1]`. If C_I=0, Q_I=c and the final right side is negative; X_IL>=0 suffices without dividing. This includes I empty.

The elementary inequality `1-lambda<=e/c` gives

    lambda sqrt(c)+R_HH>=sqrt(c)-P,
    P=(e/sqrt(c)-R_HH)_+.

If the untruncated credit is positive, dropping it only weakens the lower bound; thus clipping has the correct direction. Weakening only the negative Q_I term using lambda<=1 proves

    X_IL+R_HH>=sqrt(c)-P-2Q_I/sqrt(c).             (B)

All R_HH is used once in (B). X_rest remains reserved. No hub degree has been replaced by its cross degree.

## 3. Same-E debts and the residual coefficient

Insert (B) into the original precompletion paid ledger, with X_rest still present. The current surplus has its already reduced coefficient beta. The source's square completion uses precisely that same surplus, and scalar minimization retains coefficient one on `K_* f^(2/3)`. It gives

    E>=a g+2f^2(J+K)/Y^2+X_rest-2Q_I/sqrt(c).

Dropping the displayed nonnegative debts yields `X_rest<=E+2Q_I/sqrt(c)`. The separately derived full-leading certificate for this SAME actual E gives

    K<=E Y^2/(2f^2),
    g_sp<=2sqrt(c)E/lambda.

Combining these with (A) proves

    X_rest<=C_rest E,
    C_rest=1+Y^2/(f^2 sqrt(c))+4/lambda.            (C)

The coefficients follow exactly: multiplying K's upper bound by `2/sqrt(c)` gives `Y^2/(f^2 sqrt(c))`, and multiplying the spectral upper bound gives `4/lambda`. E is nonnegative under the accepted certificate. These are simultaneous upper allowances for actual quantities, not extra positive credits being added to an exhausted ledger. Their sum is conservative and valid even though the two estimates came from the same E. No second use of R_HH or restoration of the spent rho fraction of Z occurs.

All denominators used here are positive: c>0 gives lambda>0, and f>0, beta>0, T_m>0 and `Y-(J+K)=2T_m` give Y>0. The argument does not divide by a and permits a=0. It does not try to prove (C) at c=0.

## 4. Every original hub and the prior h/B gate

Only now impose the declared `h<=B/2`. Since c>0, h>0. Simplicity gives `p_u<=h-1`, and original threshold membership gives

    a_u=d_u-p_u>B-h+1>=B/2>=h,
    d_u=a_u+p_u<=a_u+h<=2a_u.

Thus every hub has positive cross degree, including every unloaded or originally cross-zero candidate row. For every actual cross edge c_v<=h, and hence every entire modified cross row has payment

    X_tilde,u>=a_u/sqrt(d_u h)
                    >=sqrt(a_u/(2h))
                    >=(1/2)sqrt(B/h).

All h-k rows outside I occur in full in X_rest, so

    h-k<=2sqrt(h/B)X_rest<=sqrt(2)C_rest E.        (D)

This counts all original hubs and includes the case k=h. The prior h<=B/2 hypothesis is essential to this conversion. Neither (A), (C) nor the conclusion in (D) establishes that gate; a continuation must prove it independently before using the all-hub estimate. The source makes this restriction explicit and is not circular.

## 5. Constants and arbitrary positive cross-volume lower bounds

For the exact specialization in the source, `f>=F/2`, `Y<=54F^(4/3)`, `c>=F^(4/3)/24` and `lambda>=1/sqrt(2)` give

    C_rest<=1+11664sqrt(24)+4sqrt(2)<60000.

For a symbolic check of the last strict inequality, use `sqrt(24)<5` and `sqrt(2)<2`; the resulting upper bound `1+58320+8` is already below 60000. Since `sqrt(2)<2`, (D) then gives the stated `h<=k+120000E<=D+120000E`. There is no missing leading-mass or F power.

For repeated applications, keep the POSITIVE CONSTANT in the cross lower bound explicit. Under

    f>=F/2, Y<=54F^(4/3),
    c>=c_* F^(4/3), lambda>=lambda_*>0,

where c_*>0 and lambda_*>0 are fixed constants for that application, (C)-(D) instead give

    h<=k+C_h(c_*,lambda_*) E,
    C_h(c_*,lambda_*)=
       sqrt(2)[1+11664/sqrt(c_*)+4/lambda_*].      (E)

A convenient weaker constant is `2[1+11664/sqrt(c_*)+4/lambda_*]`. More generally, if `f>=alpha F` and `Y<=y_*F^(4/3)`, replace 11664 by `y_*^2/alpha^2`. These are direct consequences of the exact source formula, not an extra structural hypothesis.

In particular, the coefficient grows as `c_*^(-1/2)` when c_* decreases. A later round with a smaller cross-volume constant must retain (E), or recompute a valid explicit upper constant; it must not simply inherit 120000 from the displayed `1/24` case. Fixed finite rounds can each use their own finite constants, but no round-uniform control as c_* tends to zero is supplied here. Likewise a lambda lower bound and the h/B gate must be verified afresh when the partition changes.

## 6. Mixed threshold transfer and actual old surplus

Let `D_old<B_1<=B_0`. Every new hub in `(B_1,B_0]` has original degree above the old support and therefore old load zero. Its contribution to K_0 is exactly its old cross degree c_0(v).

For the disjoint class `c_0(v)>d_v/2`, this K_0 contribution is greater than B_1/2, giving the count `2K_0/B_1`. In the complementary class q_0(v)>=d_v/2, and c_0(v)<=d_v. The exact old positive surplus summand obeys

    Z_(0,v)>=d_v^2/[32sqrt(B_0)d_v^(3/2)]
            =sqrt(d_v)/(32sqrt(B_0))
            >sqrt(B_1)/(32sqrt(B_0)).

Thus its count is at most `32Z_0 sqrt(B_0/B_1)`. Adding all old hubs gives precisely the source's mixed count. No new h/B assumption, B_1>=2h_0 assumption, or cross-volume continuity assumption is used. The two classes are disjoint, so they do not double-charge a new hub to both old quantities. This is an upper count from the old witness, not transferred positive surplus credit for a new ledger.

The source's actual Z upper bound also follows directly. Before discarding the scalar excess, the paired ledger gives

    E>=beta Z+2L/beta+sqrt(c)-sqrt(Y).

Since `sqrt(Y)-sqrt(c)<=S/sqrt(Y)` and the old exact surplus estimate implies `S<=sqrt(8LYZ)`,

    E>=beta Z+2L/beta-sqrt(8LZ)
       =(sqrt(beta Z)-sqrt(2L/beta))^2.

Taking square roots and using `(x+y)^2<=2x^2+2y^2` proves

    Z<=2E/beta+4L/beta^2,

and beta>=1/2 yields `Z<=4E+16L`. This bounds the actual original positive surplus Z, including the fraction previously spent, by a paid square identity. It does not restore that spent fraction as a new available credit.

Finally the source's scale exponents are arithmetically correct: terminal four-ninths bounds give h_0 power 4/9, K_0/B_1 power 10/9-b, and `Z_0 sqrt(B_0/B_1)` power 13/18-b/2. For b<5/9 the crude K exponent exceeds b. Thus the mixed bound alone does not establish the lower-threshold h/B gate, as the source correctly warns.

## Verdict and delivery boundary

The exact source passes all finite claims reviewed above, with no required source correction. Its all-hub conclusion remains gated by independently established h<=B/2, c>0, matching support and reciprocal positivity conditions. Its explicit 120000 specialization belongs to its stated finite constants; general later rounds should use (E). No new exponent, cross-volume gate, fresh matching schedule or repeated-round theorem follows from this base-input review.

Current canonical Warp Speed, engineering, playbook and quality contracts were directly reread. The matching project adapter is absent; no replacement was created. Applied principles: actual loaded incidence rather than rounded structure, exact original degrees, same-ledger allowance accounting, explicit finite gates and constants, and exact-source reporting. Only this report was written; numerics/search time **0 seconds**, queries **0**.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "second independent audit of next-hub source ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Weighted Schur input, original loaded reciprocal payment, residual coefficient, all-row conversion and surplus upper bound independently reconstructed."],"limits":["All-hub conversion still requires the declared prior h/B and positive-c gates."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned base-input review report written; target and application unchanged."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Exact source and dependency hashes checked; denominator cases, constants and general c_* dependence supplied."],"limits":["Application authorship disclosed; this does not independently certify that application."]},
    "policy_compliance": {"status":"pass","evidence":["No queries, numerics, delegates, source edits, compilation, commits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Single owned review path; separate application and future repeat-proof ownership preserved."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Exact-source pass verdict and reusable finite constant formula delivered to integrator."],"limits":["Integrator owns any promotion or new theorem."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed execution or repair was required."]},
    "learning_quality": {"status":"pass","evidence":["All-hub coefficient depends on positive cross-volume and lambda constants; later rounds must recalculate it rather than inheriting the special number."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Only mathematical definitions and exact artifact identifiers included."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Base-input independence, application authorship, prior gates and unproved universal consequences distinguished."],"limits":[]}
  },
  "decision": "ready"
}
```
