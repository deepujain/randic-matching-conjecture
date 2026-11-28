# Independent audit: the two-stage adaptive Randić remainder

Written 2026-11-28. **PASS at the exact source hash below.** The finite slack/debt inequalities, matching-tail estimate, both adaptive restrictions, total original matching-mass loss, exponent `64/117`, and uniform quantifiers reconstruct without correction.

Reviewed source:

    research/overnight-randic-adaptive-remainder.md
    SHA-256 aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61

Accepted conclusion at this hash:

    R>=[3/2^(1/3)]F^(2/3)-O(F^(64/117))

uniformly as `F->infinity`, with an absolute implicit constant. This is a strict improvement in the proved error exponent over `4/7`. No optimality of `64/117`, zero-error finite bound, uniform one-third error, classification, or novelty is accepted.

## Scope and dependencies

Only this review is written. The source and shared core are unchanged. No numerical processes, searches, literature queries, scripts, compilation, publication, or new delegates were performed. Numerical/search usage **0 seconds**, queries **0**, seed none. The configured project adapter is absent; no replacement instructions are created. Parent integration and publication remain separate.

The source uses the original-degree paid ledger and relative credit from `overnight-randic-sharp-stability.md`, SHA-256 `64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`, and the retained-surplus ledger from `overnight-randic-remainder-frontier.md`, SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`. The latter has now passed my independent audit; the conditional dependency identified when the adaptive source was written is therefore resolved at the mathematical-review boundary. The new adaptive argument was checked separately below.

## 1. Finite slack and debts

The accepted retained-surplus ledger gives `R>=A U+kappa sqrt(c)+Z`, `Z>=S^2/(8L_0Y)`, and `2T<=W<=Y=c+S`, with all quantities defined using original degrees and retained feasible matching weights. Since `f>0`, the factors `T,W,Y` are positive.

With `t=S/sqrt(Y)`, the square completion retains the nonnegative term rather than losing it:

    R+2kappa^2L_0
      >=A U+kappa sqrt(Y)+(t-4kappa L_0)^2/(8L_0).

For `g=U-f^2/T>=0` and `J=W-2T>=0`, the inequalities imply `0<=J<Y` and

    U=g+f^2/T
      >=g+2f^2/(Y-J)
      >=g+2f^2/Y+2f^2J/Y^2.

The denominator direction is correct, and the last inequality follows from the positive remainder of the reciprocal expansion for `J/Y in [0,1)`. Subtracting the scalar minimum of `2Af^2/Y+kappa sqrt(Y)` leaves

    E_slack>=A g+2Af^2J/Y^2>=0.

Thus source (4) is finite and does not require a sharp-sequence assumption or equality in either Cauchy or AM-GM. The completed square may be discarded only as an additional nonnegative term, as done here.

## 2. Exact weighted identities and the tail bound

Let `mu=T/f`, `a_e=sqrt(d_ud_v)`, and `b_e=(sqrt(d_u)-sqrt(d_v))^2`. The identities are exact:

    sum z_e b_e=W-2T=J,
    sum z_e(a_e-mu)^2/a_e
       =T-2mu f+mu^2U
       =(T^2/f^2)(U-f^2/T)=T^2g/f^2.

They concern actual matching coefficients rather than unweighted edge counts.

For `M>=8mu` and an edge with maximum endpoint degree greater than `M`, the geometric mean either satisfies `a_e>=M/4>=2mu`, giving `(a_e-mu)^2/a_e>=M/16`, or satisfies `a_e<M/4`, giving `b_e>M/2`. Thus the stated pointwise indicator bound with coefficient `16/M` is valid, including its non-strict boundary in the first case.

Summing and using the two debts separately gives

    tail<=16[J+T^2g/f^2]/M
         <=12 E_slack Y^2/(A f^2 M).

The final coefficient follows from `J<=E_slack Y^2/(2Af^2)`, `g<=E_slack/A`, and `T^2<=Y^2/4`. Using the same slack as separate upper bounds is conservative, not a double counting of a lower credit. All divisions are by positive quantities under the finite hypotheses.

## 3. First restriction and absolute quantitative budget

It is legitimate to restrict the proof to `R<=K_*F^(2/3)`, where `K_*=3/2^(1/3)<3`: the complementary class already exceeds the final target leading term. This supplies the fixed absolute bound `m=O(F^(4/3))` without assuming near equality.

At `D_0=F^(53/117)` and `B_0=F^(83/117)`, the scales are

    F-f_0=O(F^((156-53)/117))=O(F^(103/117)),
    eta_0=F^((53-83)/(2*117))=F^(-15/117),
    delta_0=O(F^((156-166)/117))=O(F^(-10/117)),
    L_0=F^((53+83)/(2*117))=F^(68/117).

Consequently `f_0~F`, `A_0` and `kappa_0` stay uniformly positive for all sufficiently large `F`, and the slack is bounded above by `O(F^(68/117))`. In the latter computation the mass, relative-credit, and hub-factor portions have exponents `64/117`, `63/117`, and `68/117`, respectively; the additive volume has exponent `68/117`. These powers and their signs are correct.

No qualitative concentration result is needed to bound this slack. The hypothesis `R<=K_*F^(2/3)` provides its upper bound, and the finite certificate provides its nonnegativity.

The elementary estimates `Y_0<=3m=O(F^(4/3))`, `T_0<=m`, and `f_0~F` imply `mu_0=O(F^(1/3))` with absolute constants. Since `43/117>1/3`, the threshold `D_1=F^(43/117)` eventually satisfies the required `D_1>=8mu_0`, uniformly over the class being considered.

The tail bound then gives the additional removed retained mass

    O(F^(68/117)F^(8/3)/(F^2 F^(43/117)))
      =O(F^((68+78-43)/117))
      =O(F^(103/117)).

Both positivity and the tail threshold follow from absolute estimates and sufficiently large `F`; no hidden graph-dependent threshold is introduced.

## 4. Second restriction and complete original mass accounting

For `F>1`, `D_1<D_0`. Restricting the same original optimal matching to degrees at most `D_1` is exactly the first retained matching minus its just-counted tail. Therefore

    F-f_1=(F-f_0)+(f_0-f_1)=O(F^(103/117)).

This includes the entire first-stage loss. The source does not incorrectly replace the second-stage optimum by `F`, or discard the original loss when restarting its ledger.

With the new hub threshold `B_1=F^(85/117)`, the retained matching is supported inside the new nonhub side. The graph, degrees, and original index remain unchanged, so a new paid ledger is permitted without any induced-index transfer. Its parameters satisfy

    eta_1=F^(-21/117),
    delta_1=O(F^(-14/117)),
    sqrt(D_1B_1)=F^(64/117).

Using the closed retained-surplus certificate, the mass-relative error `O(F^(-14/117))`, the hub-relative error, and the additive volume all produce absolute errors `O(F^(64/117))`, since `2/3=78/117`. The relative credit produces only `O(F^(57/117))`. The claimed final exponent is therefore correct, and `64/117<4/7` by exact cross multiplication.

The below-leading-term class has one absolute implicit constant and threshold, and its complement needs no error. This proves the stated uniform asymptotic theorem. If desired, enlarging the constant covers the bounded positive-mass interval because nonempty graphs have `F>=1` and `R>=0`; `F=0` is immediate.

## 5. Relation to the earlier bookkeeping barrier

The earlier single-stage barrier used the unrefined bound `2m/D_1` for the final restriction. At the new final threshold this would have exponent `(156-43)/117=113/117`. The finite slack and tail argument reduces the loss bound to `103/117` while separately retaining the first-stage loss. It is therefore a genuinely additional inequality, not a contradictory reuse of the old threshold optimization or an assumed polynomial rate for qualitative sharp-sequence stability.

## Disposition

**PASS**, no blocking changes requested. The finite debt/tail estimates, both stages, all original matching loss, positivity, uniformity, and `O(F^(64/117))` remainder are accepted at the exact reviewed hash, using the now-audited retained-surplus ledger. Optimality, further adaptive stages, a universal one-third error, a zero-error sharp bound, classification, and novelty remain unproved and are not promoted by this review. Numerical/search usage remains **0 seconds**, literature queries **0**.
