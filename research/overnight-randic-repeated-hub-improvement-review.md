# Independent exact-source audit of fixed outer hub improvement

Reviewed 2026-11-28. Verdict: **PASS for the finite interface improvement and the fixed-epsilon all-graph conclusion**.

Exact reviewed source: `overnight-randic-repeated-hub-improvement.md`, SHA-256 `dcdd21484a71d04bb85c956bb7cd7c978dd55a5ed8fe40f9f60d11d01bb1284d`.

No mathematical correction is required. The conclusion is that, for each fixed epsilon>0, a finite constant C_epsilon gives R>=K_*F^(2/3)-C_epsilon F^(1/3+epsilon). Neither this review nor the source establishes the endpoint O(F^(1/3)), a uniform outer-round constant, historical novelty, or external peer review.

## Scope, independence and accepted inputs

This reviewer did not author the reviewed repeated-improvement source. The reviewer did author its all-hub input `overnight-randic-next-hub-scale.md` at `ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d`; this review is not counted as independent validation of that input. Its separate independent acceptance is bound to `overnight-randic-next-hub-scale-review.md`, hash `2d706334aa8608d5d0a8266f4261729883534e27080d3503c1f44baf7b58223b`.

The accepted reciprocal source at `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`, four-ninths schedule at `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`, and independently reviewed all-hub boundary are the inputs. The special eleven-twenty-sevenths continuation is consistent with the general step but is not used to infer that step for arbitrary delta. The audit reconstructs the full fixed-delta continuation and regenerated interface.

Only this assigned review is written. Symbolic verification only: zero numerical/search diagnostic time, zero queries, no seeds, delegates, shared source/core or manuscript edits, compilation, commits, publication or contact. Hashing and whitespace checking are metadata work.

## 1. Base interface and the exact outer exponents

The four-ninths terminal state supplies actual E_o,L_o=O(F^(4/9)), retained mass at least F/2 and support multiplier fixed at the natural one-third scale. Its reduced-surplus square gives actual Z_o<=4E_o+16L_o=O(F^(4/9)); the unloaded debt gives K_o=O(F^(10/9)). The preexisting h_o=O(F^(5/9)) and c_o>=F^(4/3)/24 establish lambda_o>=1/sqrt(2) above a finite threshold before applying the independently audited all-hub improvement. That improvement gives actual h_o=O(F^(4/9)). Thus interface (1) is available at delta=1/9 without assuming its own strengthened hub count.

For a general 0<delta<=1/9, set d=2delta/3. The new exponents satisfy

    0<d<=2/27,
    b_o-b=d,
    b-e_o=delta/3>0,
    e_o+(b_o-b)/2=b,
    a_0-b=1/3-3d>0,
    e+1/3=M_loss=2/3+d.

These identities support the entire argument, not just a formal balance. In particular the later preparatory interval is nonempty and 4d<=e.

## 2. Every new hub and every adaptive cross count

The lower bound on T gives h_*<=T/4 and 32z_o sqrt(t_o/T)<=T/4, so H_*<=T/2. The finite gate F^d>=T/t_o ensures B_low<=B_o. Since T>=2d_o and F>=1, D_o<B_low. Also B_low>=4h_o from T>=4h_* and b>e_o.

Every newly admitted hub has old cross degree at most h_o<d_v/2, so its old nonhub degree is greater than d_v/2. Its exact old surplus summand exceeds sqrt(B_low)/(32sqrt(B_o)). Summing over distinct new vertices and adding old hubs yields the full count (2). No unloaded-volume K class is omitted: the already established old hub count excludes that class for every such vertex. Old Z is only used to constrain a graph parameter.

For B(D)=max(64D,B_low), original threshold hub monotonicity gives h(B(D))<=B(D)/2. All old loaded vertices remain new nonhubs. If the adaptive threshold is lower than B_o, their old loaded cross incidences survive. If it is higher, only removed old hub rows can lose these incidences; at most h_o rows are removed, each of original degree at most B_max. Therefore

    c(B(D))>=c_o-K_o-h_oB_max

holds uniformly, including above-old-threshold partitions. The two stated gates bound each subtraction by c_*F^(4/3)/4. Their exponent differences are exactly 1/3-delta and 1/3-delta+d, both positive. Thus c>=c'F^(4/3), with c'=c_*/2, before any current certificate is used.

Simplicity then gives P<=h(B_low)^2/(2sqrt(c))<=H_*^2F^(4d)/(2sqrt(c')). Since d<=1/9, that cost is at most p_*F^e. The cross coefficient really halves at this step and is correctly retained throughout later constants.

## 3. Current paid inequality, cost bounds and tail

At any current invocation with f>=F/2, B>=64D gives eta<=1/8 and a>=1/2. Weighted used Cauchy and R<3F^(2/3) give tau>=F^(1/3)/6. Since D<=F^(2/3-d), one obtains r>=F^d/288; the finite gate F^d>=9216 gives r>=32, rho<=1/2 and beta>=1/2. All reciprocal-source positivity conditions, including independent c positivity, are therefore verified uniformly.

Using f<=F and the actual original R_X<=R gives the stated epsilon allowance [432+288^(3/2)/2]D. The completion cost is bounded by 32D+4sqrt(T)F^e sqrt(s). The current paired allowance is absorbed using 4d<=e. This proves (6) with the source's constants and preserves every unit of original matching loss ell. On D<=F^b, the inequality sqrt(s)<=F^d gives D<=F^e sqrt(s), proving (7).

The full simultaneous debt gives E>=a[g+2f^2J/Y^2], so the accepted moment tail is compatible with this actual current slack. Its bound 12EY^2/(af^2M) is valid for M>=8tau. With Y<=54F^(4/3), f>=F/2 and a>=1/2, its coefficient is 279936F^(2/3); tau<=m/f<=36F^(1/3) makes every next cutoff at least 288F^(1/3) sufficient. Each invocation uses its own partition's paid terms; no old or previous-step surplus is added to it.

## 4. Finite preliminary ladder and complete original loss

The fresh seed at exponent a_0=2/3-d loses at most 2m/F^a_0<=36F^(2/3+d). This starts from an original optimum and does not rename old deleted mass.

The ladder a_i=max(b,a_0-id), with N=ceil((a_0-b)/d), is finite for fixed d. Its last value is exactly b, every decrease is at most d, and all current exponents are at least b. These facts also justify the final clipped step; it cannot have a larger decrease than preceding steps.

At each preliminary cutoff, F^e sqrt(s) has exponent (a_i+b)/2<=a_i, so the entire additive current cost is at most C_EF^a_i. Consequently the next forcing exponent is a_i+2/3-a_next<=2/3+d, exactly the normalized original-loss budget. The multiplier increment is at most 839808F^(-2d), hence at most one under F^(2d)>=839808. That gate also establishes the next tail cutoff.

Thus each valid normalized preliminary step has L_next<=2L+J_*. Induction from L_0<=36 gives

    L_i<=2^i36+(2^i-1)J_*<=2^N(36+J_*)=L_pre.

The source's coarse L_pre therefore covers every preliminary prefix, not just the final value. Its dependence on N, hence d, is allowed and explicitly retained.

## 5. Finite late schedule and mass bootstrap at every invocation

Once D=F^b, T>=64 fixes all later partitions at B_low. The tail and (7), normalized by F^(2/3+d), give recurrence (10): the forcing has the correct exponent because e+1/3=2/3+d. G dominates both constants.

The gate F^d>=A gives s_N=F^(2d)>=A^2. The two-thirds-power schedule is finite and decreasing, ending by appending A from a value in (A,A^(3/2)]. Every next multiplier exceeds 288. For the intermediate steps, sqrt(s)/s_next=s_next^(-1/4). Reverse exponents grow at least as 1+j/2, giving the stated reciprocal and forcing geometric sums. With A=G^4, total weighted forcing is below three and amplification below exp(3/G^3)<3, independent of the number of late steps.

Every valid late prefix is therefore below L_final=3(L_pre+3). The single condition F^(1/3-d)>=2L_final gives seed loss at most F/2, then validates every preliminary step by its actual preceding mass and the bound L_pre. After entry to the late schedule it similarly closes each prefix and the terminal invocation. No future mass assertion is used to license an earlier reciprocal certificate. All uniform cross, eta, r, beta and tail conditions were already established independently.

## 6. Actual deficit and regenerated interface

At the final natural cutoff D=A F^(1/3), rearrangement of the actual slack retains -E before dropping it. The proven original loss and component costs give

    K_*F^(2/3)-R<=[3L_final+C_Esqrt(A)]F^e.

The same estimates bound the actual terminal E by that coefficient times F^e; this does not assume E equals the deficit. The completion scale is exactly sqrt(AT)F^e. The reduced-surplus square then proves the displayed Z_new bound. The unloaded debt gives K_new<=5832C_new F^(1+d); that coefficient depends only on the unchanged Y and f bounds and need not be altered with c'.

Before applying the all-hub input, the new structural count and c lower bound imply h^2<=c whenever F^(2/3-4d)>=H_*^2/c'. Its exponent is positive throughout the permitted range. Hence lambda_H>=1/sqrt(2) is established before using the improved count.

The general all-hub constant is correctly

    C_rest<=1+11664/sqrt(c')+4sqrt(2).

The resulting h<=D+2C_rest E uses sqrt(2)<=2 and produces exactly the source's regenerated h_new. It does not reuse 120000 after c' has changed. The new t,d-support,c,K,Z,h constants therefore reproduce the same interface with delta_new=d=2delta/3 and c_*,new=c_*/2. All are finite and fixed for this outer round.

The required threshold is a maximum of the old threshold and inverse positive powers of the displayed finite gates. Powers 1/3-delta, 1/3-delta+d, d, 2d, 1/3-d and 2/3-4d are all strictly positive. The constant may depend on the current round, while the bound remains uniform over graphs and over the length of the finite late schedule. For bounded F, adding 3F_*^(1/3-d) covers the numerical inequality using R>=0. The regenerated interface is only needed above its threshold, as stated.

## 7. Fixed-epsilon quantifiers and the endpoint boundary

Starting from delta_0=1/9, any fixed finite number k of the proved outer implications yields delta_k=(2/3)^k/9 and a finite C_k. At each round the preceding witness supplies only graph structure; the new original-optimum restriction independently records all its own losses. The interface induction therefore does not restore weights deleted inside a matching restriction sequence.

For a fixed epsilon>0, choose finite k with delta_k<=epsilon. On F>=1, F^(1/3+delta_k)<=F^(1/3+epsilon), so the resulting estimate has a graph-independent constant depending on epsilon. A nonempty finite simple graph has F>=1 by assigning weight one to an edge; the empty-edge case has F=0 and is immediate. Thus there is no small-positive-mass quantifier gap.

The source correctly refuses to take k to infinity. The preliminary count N diverges as d tends to zero, L_pre contains 2^N, c_* repeatedly halves, and other constants and gates depend on earlier rounds. No uniform C_k or threshold is proved. Choosing k as a function of F, an endpoint remainder, or a logarithmic endpoint loss would require additional control absent here.

## Delivery receipt

Correctness, scope, evidence, collision avoidance, policy, privacy and truthful reporting pass for this local exact-source review. Only the assigned review is written; numerical/search diagnostic time and literature queries are zero. No delegates, shared edits, compilation, commit or publication occurred. Current canonical guidance and shared engineering/quality references were reread; no matching graph-research adapter is present. Runtime validation and recovery are not exercised.

This PASS applies to the exact finite fixed-epsilon theorem and its stated accepted dependencies. It does not independently reaudit the reviewer's own all-hub input, claim an endpoint, or establish historical priority. A changed source requires renewed exact-artifact review.
