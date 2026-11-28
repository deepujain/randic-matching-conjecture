# Second exact-source audit of the below-five-ninths continuation

Reviewed 2026-11-28. Verdict: **PASS for the stated conditional all-mass eleven-twenty-sevenths continuation**.

Exact reviewed source: `overnight-randic-below-five-ninths.md`, SHA-256 `98689b0df2d67ef481cc3acc173db1a16d670a456dc730f2bb098c43a8750bd0`.

No mathematical correction is required. This verdict accepts the continuation from its explicit old structural witness; it does not establish historical novelty, optimality, a one-third remainder, or external expert peer review.

## Independence, scope and accepted boundary

This reviewer did not author this continuation. The reviewer authored its earlier all-hub input `overnight-randic-next-hub-scale.md`, SHA-256 `ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d`. That authorship is not counted as independent validation of the input. Its independent acceptance is supplied by `overnight-randic-next-hub-scale-review.md`, exact SHA-256 `2d706334aa8608d5d0a8266f4261729883534e27080d3503c1f44baf7b58223b`, read during this audit.

The accepted four-ninths schedule at `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12` and reciprocal input at `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430` were reread and rehashed. This audit reconstructs the new threshold transfer, adaptive cross-volume gate, preliminary restrictions, complete late schedule, and final original deficit rather than inferring the result from exponents alone. It does not use the other continuation review's conclusion as a proof step.

Only this assigned review is written. Symbolic verification only: numerical/search diagnostic time zero, literature queries zero, seed none, no delegates, source/core or manuscript edits, compilation, commit, publication or contact. Hashing and whitespace checking are metadata work.

## 1. Actual old quantities and the structural interface

The accepted four-ninths terminal witness has f_o>=F/2, Y_o<=54F^(4/3), E_o=O(F^(4/9)), D_w=d_o F^(1/3), B_o=b_o F^(5/9), and beta_o>=1/2. Before surplus completion its paid inequality implies

    E_o>=beta_o Z_o+2L_o/beta_o-S_o/sqrt(Y_o).

The bound S_o/sqrt(Y_o)<=sqrt(8L_o Z_o) then yields the exact square stated in the candidate. Taking square roots and using (x+y)^2<=2x^2+2y^2 gives Z_o<=2E_o/beta_o+4L_o/beta_o^2<=4E_o+16L_o. Thus this is a bound on actual old Z, not a newly transferable positive credit. Since L_o=O(F^(4/9)), it has the required order.

The accepted unloaded debt gives K_o<=E_oY_o^2/(2f_o^2)<=5832E_o F^(2/3), hence order F^(10/9). Before using the improved all-hub input, the older count h_o=O(F^(5/9)), c_o>=F^(4/3)/24 and h_o<=B_o/2 imply 2e(H_o)/c_o<=h_o^2/c_o=O(F^(-2/9)). At a sufficiently enlarged finite old-state threshold lambda_o>=1/sqrt(2). Every hypothesis of the separately independently audited all-hub input is now available; its conclusion h_o<=D_w+120000E_o supplies order F^(4/9) without circularity.

The constants and finite old-state threshold in interface (1) are fixed independent of the graph. The continuation is also valid as a standalone implication assuming that interface directly. Later matching restrictions do not inherit any old matching mass from it.

## 2. New hubs, adaptive partitions and cross positivity

The choice T>=4h_* gives h_*<=T/4. The other nontrivial T condition implies T^(3/2)>=128z_o sqrt(b_o), so 32z_o sqrt(b_o/T)<=T/4. Thus H_*<=T/2.

The requirements F^(2/27)>=T/b_o and F^(4/27)>=2d_o/T respectively give B_low<=B_o and D_w<=B_low/2. Also B_low>=4h_o follows from T>=4h_* and F>=1. For each newly admitted hub, its old cross degree is at most h_o<d_v/2, regardless of whether a hypothetical new hub count is already known. Hence every new hub belongs to the old-surplus class q_o(v)>d_v/2. Its exact old Z summand is at least sqrt(d_v)/(32sqrt(B_o)). Summing distinct such vertices, then adding all old hubs, proves

    h(B_low)<=h_o+32Z_o sqrt(B_o/B_low)
             <=H_*F^(13/27)<=B_low/2.

The powers are correct: the old hub term has power 12/27, while the surplus term has power 12/27+(15/27-13/27)/2=13/27. No K_o class remains because the already established old hub count rules it out for every new vertex. Old surplus is used solely to bound a graph parameter.

For all adaptive partitions B(D)=max(64D,B_low), the hub set is contained in H(B_low), so its count remains at most B(D)/2. All old loaded vertices remain nonhubs because D_w<B_low. If B(D)<=B_o, every old loaded cross incidence remains. If B(D)>B_o, only removed old hub rows can lose such incidences; each such row has original degree at most B(D)<=B_max, and there are at most h_o rows. Therefore the candidate's uniform lower bound

    c(B(D))>=c_o-K_o-h_oB_max

is correct even when the adaptive threshold rises above B_o. The two stated finite gates make the subtractions at most F^(4/3)/96 each, starting from c_o>=4F^(4/3)/96. Thus c>=F^(4/3)/48>0 before any current certificate is invoked.

Using that bound, simplicity and the complete new hub count gives P<=h^2/(2sqrt(c))<=2sqrt(3)H_*^2F^(8/27)<=p_*F^(8/27). This is the current partition's allowance, and no old hub credit or old Z is added to its ledger.

## 3. Uniform current certificate and tail compatibility

For a current retained mass f>=F/2, the adaptive rule gives eta<=1/8, a=1-4eta>=1/2 and D<B. Used Cauchy gives tau>=f/R>=F^(1/3)/6 and r>=F^(2/3)/(288D)>=F^(2/27)/288. The gate F^(2/27)>=9216 gives r>=32, rho<=1/2 and beta>=1/2. Together with the independently established c positivity, every reciprocal-certificate hypothesis holds for every cutoff in the stated interval.

The epsilon allowance is bounded correctly using f<=F, R_X<=R and B>=64D:

    R_X/(2r)<=432D,
    4f/[sqrt(B)r^(3/2)]<=4(288D)^(3/2)/sqrt(B)
                              <=288^(3/2)D/2.

The surplus completion cost is at most 32D+4sqrt(T)F^(11/27)sqrt(s). The P allowance of power 8/27 is absorbed in the second term since F,s>=1. Thus the constants C_D,C_L,C_E and inequality (7) are correct. On D<=F^(13/27), one has sqrt(s)<=F^(2/27), yielding D<=F^(11/27)sqrt(s), so (8) follows. Total original loss ell remains in both inequalities.

The full simultaneous debt implies E>=a[g+2f^2J/Y^2] because 0<a<=1. The accepted moment tail split is therefore compatible with this actual new E. A direct independent check is also available: for a used edge with maximum endpoint degree above M, put x=sqrt(d_ud_v) and b=d_u+d_v-2x. If x<M/4 then b>M/2, so its mass is paid by 2J/M. If x>=M/4 and M>=8tau, then x>=2tau and (x-tau)^2/x>=M/16, so its mass is paid by 16tau^2 g/M. Since tau<=Y/(2f), these payments are dominated by the candidate's conservative 12EY^2/(a f^2M) bound. This uses the same simultaneous debts, not separately available copies of E.

The uniform estimates Y<=3m<=54F^(4/3), f>=F/2, a>=1/2 produce exactly the coefficient 279936F^(2/3). Also T_m<=m gives tau<=36F^(1/3), so every next cutoff at least 288F^(1/3) qualifies. Changes of adaptive partition between steps do not change original endpoint degrees or the underlying fixed optimum.

## 4. Fresh seed and both preliminary restrictions

The fresh original optimum is first restricted at D_0=F^(16/27). The high-degree vertex count loses at most 2m/D_0<=36F^(20/27) matching mass. No old loss is reset or reintroduced.

The preliminary recurrence follows by adding existing ell to the new tail bound. Its multiplicative increment is 839808F^(1/3)/D_next. At D_1=F^(14/27) and D_2=F^(13/27), these increments have factors F^(-5/27) and F^(-4/27), respectively. The condition F^(4/27)>=839808 bounds each by one, so each full multiplier is at most two; it also makes both next cutoffs exceed 288F^(1/3).

The D-driven forcing powers are 20/27 for D_0 to D_1 and 19/27 for D_1 to D_2. The surplus-driven forcing power is 37/54 for each. All are at most 20/27. Therefore the normalized losses are bounded consecutively by

    L_1=72+J_*, L_pre=144+3J_*, J_*=279936C_E.

These bounds only invoke the current retained-mass hypothesis, which the later global threshold closes in chronological induction, rather than assuming final mass to justify these steps.

## 5. Finite late schedule and all-prefix bootstrap

For D<=D_2, T>=64 makes 64D<=B_low, so the late partition is fixed. Normalize original loss by F^(20/27). The tail and inequality (8) give recurrence (10) with the displayed coefficients, and G=10^6(1+C_E) dominates both.

The condition F>=A^(27/2) gives s_2=F^(4/27)>=A^2. Replacing s by s^(2/3) above A^(3/2), then appending A, gives a finite decreasing sequence with every next multiplier above 288. For intermediate steps the forcing ratio is s_next^(-1/4). Reversing the finite sequence gives powers increasing at least as 1+j/2, producing the two geometric estimates. With A=G^4, the intermediate forcing sum is at most 1/(G-sqrt(G)) and the final ratio at most 1/G. Thus total G-weighted forcing is below three, reciprocal sum below 3/A, and multiplicative amplification below exp(3/G^3)<3.

Every valid prefix consequently has normalized loss below L_final=3(L_pre+3). The gate F^(7/27)>=2L_final ensures 36F^(20/27)<=F/2 at the seed, L_1F^(20/27)<=F/2 after the first preliminary step, and L_preF^(20/27)<=F/2 after the second. The same bound and the strict finite-prefix estimate close each late step and the terminal invocation. There is no dependence on a future retained-mass assertion. All eta, r, rho and tail-cutoff gates were proved uniformly beforehand.

## 6. Actual deficit and bounded masses

The source rearranges the actual slack while retaining -E. Dropping only -E<=0 and using the already proved terminal mass and cost bounds gives

    K_*F^(2/3)-R
      <=[3L_final+C_Esqrt(A)]F^(11/27).

Here the mass-loss exponent is 20/27-1/3=11/27. The sum of all original restrictions is retained. This conclusion is not inferred merely from a nominal surplus scale.

The displayed maximum defining F_* includes the old-state threshold and each new finite gate with the correct reciprocal exponent: cross-volume gates, adaptive positivity, both preliminary multipliers, schedule initialization, and final mass bootstrap. All constants are independent of graph and schedule length. On 0<F<F_*, nonnegativity of R and K_*<3 make the added 3F_*^(7/27) coefficient sufficient, because 2/3-11/27=7/27. The above-leading class and F=0 are covered separately. No bounded-graph-order argument or unproved finite verification is used.

## Receipt and limit of this verdict

The finite continuation passes from the exact structural interface (1). The all-hub input's independent audit is explicitly external to its author; this review does not count as another independent audit of that input. Source status wording describing that input as pending is conservative historical wording and does not alter the conditional mathematical argument.

Correctness, scope, evidence, policy compliance, collision avoidance, privacy and truthful reporting pass for this local review. Only the assigned review file is written. No numerical experiments, literature queries, delegates, shared source edits, compilation, commits or publication occurred. Current canonical guidance and shared engineering/quality references were reread; no matching graph-research adapter is present. Runtime tests and recovery are not exercised. Any change to the exact candidate requires renewed artifact review.
