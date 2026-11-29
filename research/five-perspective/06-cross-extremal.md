# Cross-examination by reviewer 1

Frozen subject: `baseline manuscript`, supplied revision `d09b89a5c8261e64b084eaddbf2788286efeb07f`, hash previously verified as `d66c92f6cec926c8e2506db6a557840f34d52b0c8320bc6ea8dfc4a77febd1d7`.

Read reports `02-quantitative.md` and `03-harmonic.md` in full and reread the source passages identified below. This is cross-review within the same correlated model family, not independent human verification. Only this report was written.

## Quantitative report: challenge to resolution 5 and threshold repair

**Concrete challenge.** Reviewer 2 accepts the graph-dependent round choice after bounding a sequence S_j of “sufficient thresholds.” Taken literally, arbitrary sufficient thresholds can be enlarged faster than any prescribed envelope. Does the proposed maximum clarification really repair this, or merely restate the intended conclusion? Could the recursion depend circularly on Q, which is selected using S_0?

**Rebuttal and independent reconstruction.** The source at lines 1351–1504 has already displayed each threshold gate as a finite inequality `F^a >= K`, with positive a. The inherited state coefficients and delta determine K and a before F is selected. The successor coefficients are explicit functions of the current cross coefficient, independent of Q. In particular, the preliminary step count N is determined by d, not by the unknown threshold. Thus define the actual successor threshold by

`S_(j+1) = max(1, S_j, max_gates K^(1/a))`.

Taking the maximum over these gates suffices; no gate is an asymptotic assertion with an unspecified future constant. S_0 is chosen once to validate the independently proved initial interface. Q is subsequently chosen to dominate its normalized logarithm and the initial coefficients. The recursive gates themselves do not use Q; Q only bounds them. Therefore there is no circular definition.

For these particular thresholds, multiplying the logarithm of the maximum by d gives exactly the maximum of the normalized logarithmic costs in the table at lines 1560–1577. The inherited term is at most

`(3/4)*10(j+1)log Q <= 10(j+2)log Q`,

and each new term is at most `5(j+2)log Q`. This proves the desired successor envelope. The positive-power restriction is essential: it holds here, since d>0 and d<=1/12, and the table includes the mass-bootstrap and final lambda gates as well as the coefficient-count gates. Requirements with K<1 are covered automatically by the included 1.

I also checked the potentially dangerous N normalization: `N=ceil(2/(3d)-6)<=2/(3d)=8(4/3)^j`. Thus the N gates cost at most `2(j+1)log Q` and `(j+2)log Q/2` after using Q>=10^6; N does not reappear as an uncontrolled multiplier of the propagated coefficient. Once this envelope is established, the final finite choice of k(F) is licensed before using its error bound. This is materially different from inserting epsilon(F) in a fixed-epsilon result.

**Resolution.** Reviewer 2's classification is sound: the source's surrounding “Taking the maximum” already indicates an existential choice, so this is a quantifier clarification rather than a theorem failure. The proposed repair is sufficient, provided it says the maximum of the explicit lower bounds furnished by **all** gates, includes 1 and the inherited S_j, and fixes S_0 before Q. No numerical or theorem change is necessary. I recommend the explicit recursion, as opposed to merely changing “a sufficient threshold” to “a suitably chosen threshold.”

## Harmonic report: challenge to the asymptotic obstruction and uniform conclusion

**Concrete challenge.** Reviewer 3's resolution 5 says that a limiting witness can approach the deficit 31/8 from either side. That is adequate to obstruct any smaller universal constant, but does it prove the claimed exact **uniform** asymptotic constant? A single sequence by itself cannot bound the supremum over all large graphs. Moreover, could a rank-tail formulation fail because large F does not force large rank?

**Rebuttal and independent reconstruction.** Set `c=31/8`, `T0=7,777,636`, and

`D_F(G)=sqrt(8F(G))-H(G)`,
`D_r(G)=2sqrt(r(G))-H(G)`.

The eventual theorem supplies the missing uniform direction: **every** graph with F>=T0 has D_F<c. The private-leaf witness has F_b=2b²+b tending to infinity and D_F(G_b) tending to c. For any fixed M and any positive epsilon, a sufficiently large b has both F_b>=M and D_F(G_b)>c-epsilon. Hence

`sup_{F(G)>=M} D_F(G) >= c`

for every M. For M>=T0 the uniform theorem supplies the reverse inequality. In fact the tail supremum equals c for every M>=T0, even though the strict theorem ensures no graph in such a tail attains it. Therefore its limit is c. Approaching from below does not weaken the lower bound on a supremum, because epsilon is arbitrary.

For rank tails, use the correct implication `r>=2T0 => F>=r/2>=T0`, together with `D_r<=D_F` from r<=2F. This gives D_r<c uniformly on those rank tails. The very same witnesses have `r_b=2F_b` tending to infinity and D_r(G_b)=D_F(G_b) tending to c. Thus

`sup_{r(G)>=M} D_r(G)=c` for every M>=2T0.

It is unnecessary, and generally false, to infer large r from large F in arbitrary graphs. The proof uses that implication only for the specially constructed full-rank witnesses, where equality is explicitly established.

**Resolution.** Reviewer 3's E4 formulation is correct uniformly, not merely along the example. The proof should retain both ingredients: the eventual bound over all graphs and the unbounded full-rank witness. A useful standalone replacement is:

> Writing c=31/8, the eventual bounds and the private-leaf sequence imply lim_{M→∞} sup_{G:F(G)≥M}(sqrt(8F(G))−H(G))=c and lim_{M→∞} sup_{G:r(G)≥M}(2sqrt(r(G))−H(G))=c.

These statements do not establish the finite-mass inequality below the thresholds. No disagreement with reviewer 3 remains after making the quantifiers explicit.

## Harmonic report: additional substantive challenge to sequential minimization

Reviewer 3 accepts the minimization of Q(a,E) in source lines 1880–1892. My challenge was whether the derivative bounds obtained using actual E remain valid on the entire minimization path. At fixed actual E and P, replacing a by any value between 0 and actual a keeps `b+1-a+E/P` positive; its upper bound by `(143/105)b` remains valid because a>=0. The negative a-derivative coefficients depend on actual m=P+E, so their stated bounds remain unchanged along this path. Only after setting a=0 is E decreased; then

`Q_E=-1/(b+1+E/P)^2+1/(b²-5b)-b/P²`,

which is bounded below by its displayed E-independent lower bound for all E>=0. Thus no unjustified extension of the actual-E bound occurs. Reviewer 3's sequential-order explanation is sufficient, and displaying this derivative would improve auditability.

## Rank bridge and all-graph constants

I rechecked the potential rank objection rather than treating either report's acceptance as evidence. For symmetric A of rank r, the characteristic coefficient indexed by r is the nonzero product of the r nonzero eigenvalues, hence some principal r-minor is nonzero. Its nonzero permutation term has no fixed points. Vertex-disjoint 2-cycles receive edge weight one, and longer cycles receive one-half per edge, producing mass exactly r/2 with each vertex load one. Negative eigenvalues and even cycles cause no cancellation issue at this stage; one needs only one nonzero principal minor and one nonzero term. The r=0 case is immediate. Thus the rank bridge survives the cross-check.

K2 simultaneously attains the uniform constants in R>=F^(2/3), nu<=R^(3/2), and r<=2R^(3/2). The larger asymptotic R coefficient imposes no contradiction: it concerns masses tending to infinity. Likewise the harmonic witness proves the lower obstruction c for every universal additive constant, while the universal proof supplies 185/6 as an admissible constant. Neither reviewer incorrectly identifies 31/8 as the proven best all-graph finite-mass constant.

## Disposition and limits

Both substantive challenges were resolved by explicit source arguments, not reviewer agreement. Accept the threshold-recursion clarification and the tail-supremum definition as precise exposition repairs. No new theorem defect, changed constant, or counterexample was found. This cross-review did not rerun graph enumeration or repeat every numerical gate and harmonic rational bound; its evidence is the displayed mathematical reconstruction against the frozen source.
