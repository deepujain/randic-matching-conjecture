# Reviewer 3: harmonic index and weighted graph inequalities

## Identity, boundary and coverage

This is an independent expert-style model review, not external human refereeing. Frozen source: `baseline manuscript`, SHA256 `d66c92f6cec926c8e2506db6a557840f34d52b0c8320bc6ea8dfc4a77febd1d7`, supplied baseline revision `d09b89a5c8261e64b084eaddbf2788286efeb07f`.

I read all 2,026 source lines once, including the complete Randić appendix, bibliography and disclosures. I independently rederived the harmonic appendix at proof-checking depth (lines 1631–1935), the statements and private-leaf extremal construction (approximately lines 365–489), and the rank certificate in the uniform argument. My Randić appendix reading establishes context and proof dependencies, not a second complete algebraic certification of its long iteration. I did not use historical reports, PASS labels, or repository verifiers as premises. I ran a fresh standard-library Fraction calculation for selected rational boundary checks, the final square-completion residual and threshold arithmetic, and numerical family evaluations as diagnostics only.

## Verdict

**The harmonic universal bound and eventual strict 31/8 theorem survived this focused audit. No mathematical error requiring correction was found in these results.** The eventual theorem has unusually narrow rational margins at b=35, but the displayed estimates retain the correct signs and cover that endpoint. The construction establishes the claimed asymptotic obstruction for both fractional matching and rank. This is a qualified mathematical audit, not novelty certification or a claim that the entire Randić argument is independently verified.

The main revision requests below concern auditability and presentation. They should not be represented as discovered theorem defects.

## Independent derivation: universal harmonic bound

At lines 1637–1662, with X a degree prefix, an X–Y edge contributes at least 1/d_u at its X endpoint. For an internal X edge, the overcharge relative to its two endpoint charges is at most 1/min(d_u,d_v), hence at most 1/D. Thus H_X ≥ k−e(X)/D. Feasible mass touching X is at most k and internal Y edges contribute at least 1/D, proving

    F ≤ D(H−k)+k(k+1)/2.

Taking k=ceil(H) gives the ceiling bound; k≥n and the empty graph are covered separately. The argument uses the original degrees, so no invalid degree-monotonicity assumption enters.

The chosen Q=5H/3, K=Q+1, D=25H/12+5/4 correctly bound the number of degree>D vertices by K and their possible internal neighbor count by Q. For retained mass P, weighted Cauchy has reciprocal factor T=(1/2)Σℓ_v d_v≤e(Y)+Pw; therefore P²≤Dy²+Pwy. The external charge c(d)=2(d−Q)/(d+D) dominates α min(1,d/(2P)) for P≥4D. Its only possible interior stationary point is a maximum; the endpoint test at q=4/5 gives (2x−1)(x−4)/5≥0.

Consequently H²≥4αP−4α²D≥8P−4Q−20D. Substituting P≥F−K yields exactly

    8F ≤ H²+(185/3)H+33 < (H+185/6)².

The alternate F<10H+6 branch is valid because (H+21)²−(80H+48)=(H−19)²+32>0. There is no uncovered mass range or requirement that the displayed large-mass hypothesis hold for every graph.

## Independent derivation: greedy selection and defect algebra

### Stopping certificate (lines 1756–1783)

Failure at b−1 gives an integer current maximum at least (b−1)²−6(b−1)+1=b²−8b+8=L. Earlier current maxima are no smaller; original degrees are no smaller than selected current degrees. This licenses the reciprocal bounds for every selected vertex when b≥35. Forced selections at b=7 are handled by the separate bounded-b branch.

For internal Y matching mass P, let E=m−P. Cauchy on used coefficients gives P²/(m+Pw), while unused coefficients contribute E/(b+Δ). These are disjoint fractional pieces of the same edge weight, not a double count. Replacing w≤b and using 1/(s+t)≥1/s−t/s² yields the displayed linearized finite-core bound. The P=0 case is explicitly covered.

### External charge and its kernel (lines 1785–1796)

For p_u=d_X(u), expansion on cross edges gives

    Σcross 2/(d_u+d_v)
    ≥ Σu [2−2p_u/d_u−2b/d_u−4m/d_u²],

because Σ_{v∈N(u)∩Y}d_v≤b d_u+2m. Adding internal-X harmonic contributions leaves exactly K_0(d_u,d_v)=2/d_u+2/d_v−2/(d_u+d_v), as claimed. In reciprocal coordinates this kernel increases in each coordinate, with derivatives in [0,2], hence K_0≤3/L. This independently recovers K=(7b²−3b)/(2L).

For b≥35, L≥7b²/9, δ_b>0, 1−2/b≤bα≤1 and K<9/2 all hold. The small strict margin δ_b>0 is supported by 420175>419904. This is a genuine strict endpoint check, not a rounded decimal estimate.

### Localization of a putative violation (lines 1814–1852)

The lower bound H≥αF+2b−K−bα and a deficit at least 31/8 imply g_b(x)≤0. The endpoint estimates exclude x≤sqrt(1+1/b) and x≥2. Since P≥F−b, they imply b²<P<4b² before any division by P.

The normalized upper bound on H_Y retains the full 31/8 constant. Its A bound is valid even if K+1−31/8 is negative, since the desired upper bound is positive. For e≥1/3, φ'(e)>1−1/5−9/16>0. At e=1/3, the stated rational polynomial follows directly from

    1/(4/3+1/b) ≥ 3/4−9/(16b),
    1/[3(1−5/b)] ≥ 1/3+5/(3b),
    γ/3 ≤ 108/(49b).

After subtracting the displayed A bound this is

    1/12−6409/(2352b)−324/(49b²).

Its numerator is 233 at b=35 and strictly increases afterward. Therefore e<1/3 follows with no appeal to a numerical search.

### Eliminating the two defects (lines 1854–1892)

For c_u≤min(1,d_u/t), t=2P and d_u≥L, the claimed reciprocal majorants are valid in both cases d_u≥t and d_u<t. In the latter case use 1−c_u≥1−d_u/t. For squared reciprocals, the required comparison reduces to monotonic decrease of (t+d)/d² as d increases from L.

Summing K_0≤3/t+2h_u+2h_v and the individual reciprocal terms gives internal loss (7b²−3b)/(4P). Dropping the positive 3b/(4P) explains exactly the weakened loss 7b²/(4P); this is not an algebraic sign error. The coefficient of a/L is initially 4b−2 and can safely be weakened to 4b.

When varying a on [0,b] at fixed actual P,E, the denominator is ≤(143/105)b. Thus the positive derivative is >(105/143)²>1/2. The negative derivatives admit bounds 6/b, 10/b, 1/b from P>b² and E/P<b/3. Since 1/2−17/b>0 even at b=35, a can be reduced to zero. Only after a=0 is E reduced: its derivative is then positive for every intermediate E≥0. This ordering avoids the otherwise invalid joint monotonicity shortcut.

### Final scalar comparison (lines 1895–1914)

The identity for G and the gap is correct. If the rational loss exceeds 7/8, its numerator 7q−13b−14 is positive. Only then does P≥b² permit replacing 1/P by 1/b² in an upper bound for that loss. Reversing that order would indeed be invalid, but the source explicitly uses the correct order. Rationalizing G gives denominator <13b³ under P<4b² and b≥35. The final polynomial has exact identity

    k²/13−7k/8+101/40 = (k−91/16)²/13+47/1280 > 0.

This establishes strict positivity, including the equality case in the assumed deficit violation.

### Bounded terminal b and threshold (lines 1916–1927)

For 7≤b≤34, Δ≤b²−6b gives original Y degree≤b²−5b≤986. Thus H≥P/986≥(F−34)/986, including P=0. At F≥8·986²+68=7,777,636,

    (F−34)²−8·986²F = F[F−(8·986²+68)]+34²>0.

The quantities squared are positive there. The explicit mass threshold is therefore correct, conservative and not dependent on an unproved monotonicity of the actual optimum. Combining r≤2F with the mass theorem yields the stated rank threshold 15,555,272.

## Extremal construction and asymptotic claim

The four terms of H in the private-leaf construction count respectively core matching edges, core–hub edges, clique edges and leaf edges with the stated original degrees. With a=4b² they have constant terms −2, −1, +1/8, and 0, giving H=4b−23/8+O(1/b). Meanwhile sqrt(8F)=sqrt(4(a+2b))=4b+1+O(1/b). The deficit therefore tends to 31/8. All integers b≥1 give even a, so there is no missing parity restriction.

A perfect matching uses core pairs and hub–leaf pairs. In an adjacency kernel vector, leaf equations kill all hub coordinates, core equations kill core coordinates by invertibility of a disjoint matching, and hub equations kill leaf coordinates. Hence r=a+2b=2F. Connectedness holds for b≥1. The family proves the obstruction for both parameters; the eventual theorem proves the matching upper asymptotic bound.

The source carefully separates this asymptotic conclusion from a universal finite-mass inequality with constant 31/8. That separation should be preserved. Literature comparison and publication priority were not independently established in this review.

## Substantive objections, counterarguments and resolution

1. **Possible hidden degree replacement or double spending in the finite core.** Original degrees include cross edges, so merely applying an induced-subgraph theorem would fail. Resolution: the proof uses T≤m+Pw and explicitly splits used/unused fractional edge weights. Both degrees and the two disjoint coefficient masses are retained. Objection dismissed by direct derivation.
2. **Possible circular use of P>0, P≈b² or E/P<b/3.** Resolution: bα/K bounds and the putative violation first establish b²<P<4b²; only then are e and the reciprocal load distribution introduced. The e bound then precedes all derivative estimates. No circular dependency found.
3. **Nonuniform derivative minimization.** Reducing both defects without checking the path could lose the bound. Resolution: the proof reduces a at fixed actual E and only subsequently reduces E with a=0; the derivatives have the required signs on exactly those paths. Objection dismissed.
4. **Sign-sensitive rational replacement in the final gap.** Resolution: the numerator is proved positive before using P≥b². The manuscript already identifies the necessary ordering. No error.
5. **A limiting family might approach from the wrong side or fail full rank.** Resolution: either side suffices for an asymptotic obstruction; the direct kernel proof establishes full rank, and fresh numerical diagnostics approach 3.875 from below. Neither rank nor asymptotics depends on those diagnostics.
6. **Finite universal sharp constant might be incorrectly claimed.** Resolution: it is expressly left in [31/8,185/6], and the inequality below the threshold is expressly unestablished. No overclaim found on this point.

## Actionable exposition requests and replacement prose

**E1, moderate editorial priority, lines 1785–1796:** show the intermediate external-charge sum. Suggested insertion:

> Write p_u=d_X(u). Since Σ_{v∈N(u)∩Y}d_v≤b(d_u−p_u)+2m≤bd_u+2m, the cross edges contribute at least Σ_{u∈X}(2−2p_u/d_u−2b/d_u−4m/d_u²). Adding the actual internal-X contributions converts the p_u term to the kernel K_0 in (externalfinite).

**E2, moderate editorial priority, lines 1846–1851:** replace “reciprocal tangent bounds give” with the two explicit tangent inequalities and the γ/3 bound written above. The margin 233 at b=35 is sufficiently small that reproducing its exact derivation substantially helps a referee.

**E3, minor editorial priority, lines 1880–1888:** make the derivative order explicit and display

    Q_a=P/(b+1−a+E/P)²−4b/L−4m/L²−2m/(LP).

Suggested prose:

> First minimize in a while P and the actual E remain fixed. The resulting value at a=0 is then increasing in E on [0,E_actual], so the two reductions are sequential.

**E4, minor editorial priority, main theorem on the asymptotic constant:** define the intended asymptotic extremum once. Suggested prose:

> Equivalently, lim_{M→∞} sup_{G:F(G)≥M}(sqrt(8F(G))−H(G))=31/8; the analogous expression with r(G) and 2sqrt(r(G)) has the same limit.

This is a clarifying definition, not an additional result or stronger finite-mass claim.

**E5, minor editorial priority, eventual-proof notation:** v=w/b at line 1829 is unused. Remove it. H_X and H_Y could also be redefined at the start of the eventual proof as contributions from edges touching X and edges internal to Y, to avoid reliance on notation introduced in the earlier proof.

## Validation and limits

The frozen hash matched the brief. Independent exact arithmetic checked δ_b positivity, bα≥1−2/b, K<9/2 and the φ endpoint polynomial at b=35,36,100,10000; these samples corroborate the analytical estimates and do not replace them. Exact residual 47/1280 and exact threshold 7,777,636 were recovered. Family diagnostics at b=10,100,1000,10000 gave deficits approximately 3.64519, 3.85050, 3.87253, 3.87475, consistent with the analytical limit.

No complete graph enumeration, proof-assistant formalization, external literature audit, historical verification, PDF visual audit or full independent reconstruction of the Randić iteration was performed. The absence of a discovered error is limited to the stated review depth. No files beyond this report were written.
