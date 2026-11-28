# Second exact-source audit of the aggregate reciprocal-moment certificate

Reviewed 2026-11-28. Verdict: **PASS for the finite exception bound and full simultaneous debt certificate**, with the usual project convention F=F(G) for the scale specialization.

Exact audited source: `overnight-randic-reciprocal-moments.md`, SHA-256 `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`.

This reviewer authored the later cutoff-schedule application and a later hub-count application, but did not author this reciprocal-moment source. This audit reconstructs the base lemma from its endpoint definitions and accepted original paid inputs. It does not certify the reviewer's later applications, assess historical novelty, or replace external expert peer review. The other review's verdict is not used as a proof step.

## Scope and exact dependencies

The audit independently checks the exact Cauchy gap, low-degree bad-edge payment, the two remaining loaded vertex classes, actual cross-index aggregation, declared surplus spending, zero cases, original hub payment, completion loss, and simultaneous debts. The scale bookkeeping and original matching-loss statement are also checked under the intended meaning of F.

Accepted source inputs were read directly:

    matching-exception-frontier:
    b82265aa4c95e344ba7adc42d2d9ba67d76da4369866470b4f5ed9bde51fd229
    top-hub-payment:
    6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8
    remainder-frontier:
    e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f

The weighted-row lemma is not needed to prove the audited conclusions (1) or (7); no later schedule or row-concentration conclusion is assumed.

## 1. Reconstruct the low-degree payment without a factor-two loss

For each positive matching edge let x_e=sqrt(d_ud_v)>0. Since sum z_e=f and sum z_e x_e=f tau,

    sum_e z_e(x_e-tau)^2/(tau^2 x_e)
      =sum_e z_e/x_e-2f/tau+f/tau
      =U-f^2/T_m=g.

Thus g>=0 and the exact identity in the source is correct. If either endpoint has d<=2r, then x_e<=sqrt(2rD)=tau/2. Such edges carry total used index at most 4g.

Each endpoint's actual-neighbor exception is bounded by its old endpoint exception, because 0<=alpha<=1 and 0<=lambda_v<=1/sqrt(B). Summing the old exceptions over both endpoints of a single used edge gives its used index multiplied by

    (sqrt(d_u)+sqrt(d_v))/(2sqrt(B))<=sqrt(D/B)=eta.

The low-degree vertex contribution is a subset of those two endpoint charges, not a second copy of the whole edge payment. Sum over edges with at least one low-degree endpoint, taking each edge once. The resulting payment is at most 4eta g. This remains valid when both endpoints are low and when just one is low; no additional factor two is necessary.

## 2. Reconstruct the two other vertex classes

The remaining loaded vertices have d_v>2r. If c_v<r, then q_v=d_v-c_v>d_v/2. Their exact Z_v is positive, and

    epsilon_v/Z_v
      <=ell_v(sqrt(d_v)+sqrt(c_v))^2/q_v^2
      <=16ell_v/d_v<8/r.

The numerator bound uses c_v<=d_v, the denominator bound uses q_v>d_v/2, and ell_v<=1. These vertices are therefore paid by at most (8/r)Z, a declared spending of the old surplus.

The remaining class has c_v>=r>0. Its actual original cross contribution is exactly R_X,v=c_v lambda_v/sqrt(d_v). Its alpha-lambda exception is

    ell_v alpha_v lambda_v/(2sqrt(d_v))
      =(ell_v alpha_v/(2c_v))R_X,v
      <=R_X,v/(2r).

Summing over that vertex class is at most R_X/(2r). No uniform strengthening of the actual reciprocal hub degrees is used; each original cross edge contributes once through its nonhub endpoint.

For the other exception component, the identity

    1-alpha_v=q_v/(sqrt(d_v)+sqrt(c_v))^2

gives exactly epsilon_v,other=(ell_v/q_v)Z_v. Positive load implies q_v>=1, so this division is valid. When q_v>Q it is at most Z_v/Q. When q_v<=Q, use 1-alpha_v<=q_v/d_v and d_v>=c_v>=r to obtain

    epsilon_v,other<=ell_v Q/(2sqrt(B)r^(3/2)).

The endpoint-load identity sum_v ell_v=2f gives the source's remaining allowance fQ/[sqrt(B)r^(3/2)]. The three loaded vertex classes are disjoint and exhaustive. Adding their costs proves exactly

    epsilon<=4eta g+epsilon_0+(8/r+1/Q)Z.

Using the whole Z in both displayed class bounds only relaxes their sum to the stated rho Z; it does not retain those portions as unspent positive surplus later.

## 3. Zero and endpoint cases

Positive f and positive support-edge degrees imply T_m>0, tau>0 and r>0. Thus epsilon_0 is defined. An isolate has load zero and is omitted from reciprocal expressions. A nonisolated vertex with c_v=0 has alpha_v=lambda_v=0 under the source's convention; it can lie in the low-degree class or the large-original/small-cross class, and both proofs remain valid. Its q_v=d_v is positive when loaded.

A vertex with q_v=0 has no internal matching incidence and hence load zero. No division by q_v occurs at such a vertex. In the large-cross loaded class c_v>=r>0, the reciprocal hub average is defined. At a class boundary, d_v=2r belongs to the first class, c_v=r to the large-cross class, and q_v=Q to the bounded-q class, so no equality case is omitted.

The aggregate exception inequality itself does not require c>0 and allows no-cross-edge graphs. The later hub/spectral debt statement explicitly assumes c>0, ensuring sqrt(c), lambda_H and sigma are defined and positive. This restriction is correctly stated rather than hidden.

## 4. Full leading coefficient and simultaneous debt reconstruction

The accepted endpoint identity gives R>=U+X_tilde+R_HH+Z-epsilon. Substitute the exception bound and use U=f^2/T_m+g. The exact surviving terms are

    R+epsilon_0>=f^2/T_m+(1-4eta)g
                         +X_tilde+R_HH+beta Z.

Only the gap g has lost the coefficient 4eta. Multiplying the whole matching contribution by 1-4eta would be an unnecessary and materially different weakening.

The accepted original hub payment is

    X_tilde+R_HH>=sqrt(c)-P+lambda_H g_sp/(2sqrt(c)).

It uses original degrees and R_HH once. Its spectral debt is nonnegative because sigma^2<=c. The quantity P is an allowance; R_HH is not retained again as a separate debt.

For completeness, the surplus completion can be checked with t=S/sqrt(Y): since Z>=S^2/(8L_0Y) and sqrt(c)>=sqrt(Y)-S/sqrt(Y),

    sqrt(c)+beta Z
      >=sqrt(Y)-t+beta t^2/(8L_0)
      >=sqrt(Y)-2L_0/beta.

This requires beta>0 and spends the already reduced coefficient beta=1-rho, not a restored copy of Z. Its completion cost is therefore exactly 2L_0/beta.

Write A=J+K. Matching feasibility gives K>=0; edgewise AM-GM gives J>=0. Direct expansion gives Y-A=2T_m>0. Hence

    f^2/T_m=2f^2/(Y-A)
      >=2f^2/Y+2f^2A/Y^2.

The minimum of 2f^2/Y+sqrt(Y) is (3/2^(1/3))f^(2/3). Combining these steps proves the whole additive inequality

    E_new>=(1-4eta)g+2f^2(J+K)/Y^2
                          +lambda_H g_sp/(2sqrt(c))>=0.

These are simultaneous debts, not three alternative individual bounds obtained from different inconsistent payments. At 4eta=1 the gap coefficient is zero, while the other debts survive. Any later division by that coefficient must impose strict positivity separately, as the source notes.

## 5. Scale specialization and original mass

The displayed specialization is correct with F denoting the graph's original maximum fractional matching mass, so every retained feasible matching satisfies f<=F. This standard convention should be explicit in any manuscript integration; the fQ allowance uses f<=F, and the specialization is not asserted for an arbitrary unrelated comparison parameter F. This is an exposition clarification, not a correction to the finite lemma, which contains no F.

Under that convention, tau>=f/R>=F^(1/3)/6, yielding r>=F^(1/3)/(288d_0). Using R_X<=R gives the allowance 432d_0 F^(1/3); the other term has exponent 1-3/10-1/2=1/5 and the stated coefficient. The rho bound, F^(1/3)>=9216d_0 condition, eta exponent -2/15, and resulting surplus cost at most 4sqrt(d_0T_0)F^(7/15) all check.

For f>=F/2, the derivative of K_*x^(2/3) on [f,F] is at most 2F^(-1/3), proving the stated added matching-loss term 2(F-f)F^(-1/3). That original loss is not erased by the full retained leading coefficient. The two variable-s allowances are dominated by a fixed multiple of F^(7/15)sqrt(s) on 1<=s<=F^(1/5). The raw cutoff-loss bound 36F^(4/5) follows from losing at most 2m/D vertices' matching load when D=F^(8/15) and m<=18F^(4/3). None of these checks supplies the separately required full schedule.

## Receipt and promotion boundary

Only this assigned second review is written. Numerical/search diagnostic time zero; literature queries zero; seed none; no delegates, mathematical experiment scripts, source/core edits, compilation, commit or publication. Source hashes and whitespace checking are metadata validation. Current canonical guidance and shared engineering/quality references were reread. A matching graph-research adapter is absent.

Correctness, evidence, scope, collision avoidance, policy, privacy and truthful reporting pass for this bounded input audit. Delivery of the review is complete; runtime testing and recovery are not exercised. No new novelty, universal schedule, or external peer-review claim is made. A changed source requires renewed exact-artifact audit.
