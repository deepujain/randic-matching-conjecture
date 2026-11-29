# Independent review 1: extremal graph theory and matching

**Snapshot:** `baseline manuscript`, supplied baseline `d09b89a5c8261e64b084eaddbf2788286efeb07f`, supplied SHA256 `d66c92f6cec926c8e2506db6a557840f34d52b0c8320bc6ea8dfc4a77febd1d7`.

**Disposition:** No mathematical error found in the constant-one theorem, rank bridge, or the extremal constructions. The uniform theorem has a complete, independently reproducible proof. I do not recommend changing its mathematical statement. Two optional precision edits are below. This is a bounded independent model review, not external expert certification or a proof-assistant result.

## Task and coverage

Read the full 2,026-line manuscript, including the quantitative Randić and harmonic appendices and source-scope declarations. Deep rederivation concentrated on lines 76–102, 139–196, 261–286, 361–384, 429–530, and the extremal claims at 771–774 and 1731–1750. Checked the structural meaning of the all-hub lemma at 967–1135 and traced the later proof dependencies; I did not independently recalculate every numerical gate in the polylogarithmic iteration or every rational estimate in the eventual harmonic proof. Existing reports and PASS receipts were not treated as evidence.

## Independent derivation of the constant-one theorem

1. After deletion of isolates, a nonempty graph has `F >= 1`. Feasibility gives each `z_e <= 1`, and
   `T = sum z_uv sqrt(d_u d_v) <= (1/2) sum_v d_v load(v) <= m`.
   The equality case `m=F` means every edge has weight one; therefore all edges are disjoint. Its claimed treatment is correct.

2. Weighted reciprocal Cauchy separately on `z` and `1-z` gives exactly
   `R >= F²/T + (m-F)²/(S-T)`.
   For `m>F`, both denominators are strictly positive. There is no issue from edges of weight zero or one.

3. For `x_v=sqrt(d_v)`, `x^T A x=2S` and `||x||²=2m`, giving `S<=m rho`. Reciprocal Cauchy gives `m²<=RS`; the Frobenius eigenvalue bound gives `rho²<=2m`. Thus `R>=sqrt(m/2)` follows without an unmentioned connectedness condition. This settles `m>2F²`.

4. In `F<m<=2F²`, set `C=m sqrt(2m)`. The derivative of
   `g(t)=F²/t+(m-F)²/(C-t)`
   vanishes at `t=FC/m=F sqrt(2m)`. This is at least `m` precisely because `m<=2F²`. Consequently replacing `S` by `C` and then replacing `T<=m` by `m` has the claimed inequality directions. The constrained minimization does not silently use the opposite regime.

5. For `1<=F<=3`, `n>=2F` and the classical order bound yield `R>=sqrt(2F-1)`. The function `2F-1-F^(4/3)` is concave and nonnegative at both endpoints, so the small-mass argument works for arbitrary real F in that interval, including the half-integral actual values.

6. For `F>=3`, put `t=F^(1/3)` and `x=sqrt(2m)`. Direct expansion gives
   `B-F^(2/3) = F²/[2x(x-1)] * [u³-2u²-(4/t-2/t²)u+4]`, `u=x/t²`.
   I expanded this independently rather than assuming the displayed identity. At `t=10/7`, `4/t-2/t²=91/50<11/6`, and this function decreases for `t>=1`. The proposed sum of squares expands to the polynomial with coefficients `[4,-11/6,-2,1]` in ascending order. Its strictly positive constant remainder proves strictness throughout this branch. All denominators are positive since `m>=1`.

Thus the principal new theorem does not depend on the long appendices. K2 attains `R=F=nu=1` and `r=2`, establishing each claimed uniform coefficient sharply. Equality cases beyond the supplied witness are not characterized or needed.

## Rank bridge and extremal examples

### Rank certificate, lines 187–195

A real symmetric matrix of rank r has exactly r nonzero eigenvalues. The coefficient of degree `n-r` in its characteristic polynomial is, up to sign, their nonzero product and the sum of principal minors of order r. At least one such principal minor is nonsingular. A nonzero determinant term in that zero-diagonal principal adjacency matrix is a permutation with no fixed point. Its disjoint permutation cycles supply a feasible fractional matching: weight one on each 2-cycle edge and weight one-half around each longer cycle. A cycle of length k contributes k/2, so total mass is r/2. Longer even cycles are harmless; one does not need only odd cycles or an extreme fractional matching. Therefore `r<=2F` holds, including disconnected and singular graphs. For r=0 the result is immediate.

### Both-parts-matched complete bipartite graph, lines 261–286

For positive even a,b, each core matching block is an involution, fixes the all-ones vector, and is invertible. Multiplying the displayed two block matrices gives `(ab-1)I`: diagonal cancellation uses `JJ^T=b J_a`, and off-diagonal cancellation uses `1+(ab-1)-ab=0`. Since `ab>=4`, the scalar is nonzero. Thus the construction really has full rank, independently of merely having a perfect matching.

Degrees are b+1 and a+1, with a/2 and b/2 internal matching edges and ab cross edges. These give exactly the stated R formula. For odd t, `a=t³-1`, `b=t-1` are positive even integers. Expanding the three index terms gives exactly
`(3/2)t²-t-3/(2t)+3/(2t²)-1/(2t³)`.
Thus `r~t³`, `R~(3/2)t²`, and `F~t³/2`. This validates both the exponent obstruction and the Randić coefficient obstruction. Combining the uniform asymptotic lower bound with `r<=2F` yields the claimed asymptotic rank ratio `(2/3)^(3/2)`; the family attains it.

### One-part-matched sharpness graph, lines 516–529 and 771–774

For even t, the large-part matching can absorb all unmatched large vertices after matching the t small-part vertices across to the endpoints of t/2 distinct large-part pairs. This is a genuine perfect matching, not just a fractional matching. Degrees and the stated R formula are correct. The cross term expands as `t²(1+1/t)^(-1/2)=t²-t/2+3/8+O(1/t)`, and the internal term is `t²/2-t/2+1/2+O(1/t)`. Therefore
`R=(3/2)t²-t+7/8+O(1/t)`, while
`K_* F^(2/3)=(3/2)t²+1+O(1/t²)`.
Their difference is precisely the manuscript's `t+1/8+O(1/t)`. In particular, an `o(F^(1/3))` universal error is impossible for the stated leading coefficient.

### Harmonic private-leaf graph, lines 361–384

Degrees b+1, a+b and 1 are correct. Counting matching, core–hub, hub-clique and leaf edges yields exactly the four terms in the formula. At `a=4b²`, the four contributions have constant terms -2, -1, +1/8 and 0, respectively, so `H=4b-23/8+O(1/b)`. Since `F=2b²+b`, `sqrt(8F)=4b+1+O(1/b)`, giving deficit 31/8. The kernel argument proving full rank is valid: leaves kill hubs, the invertible core matching kills cores, and hubs kill the remaining leaf coordinates. This proves the same rank deficit obstruction. It does not prove a finite 31/8 inequality by itself; the text does not make that mistake.

For the registry example at 1944–1949, the one-part-matched graph with a=144,b=3 has rank `a+rank(-a J_b)=145` by a Schur complement, and R=18+18=36. Thus the advertised counterexample to `r<=4R` is numerically correct.

## Adversarial objections, counterarguments and resolutions

**Objection A: the scalar replacement T=m might be illegal outside the function's decreasing interval** (155–164). Strongest counterargument: the preceding branch forces `m<=2F²`, which is exactly the condition locating the stationary point at or beyond m. Resolution: dismissed by the derivative computation above. No replacement required.

**Objection B: a determinant term might give a cycle cover rather than a matching and hence fail the rank bridge** (187–194). Strongest counterargument: the target parameter is fractional matching and the cycles are vertex-disjoint; each cycle can be loaded to degree one. Resolution: dismissed. Replacing “longer cycles” by “cycles of length at least three” is optional clarity only.

**Objection C: perfect matchings do not imply full adjacency rank** (261–286, 376–381). Strongest counterargument: the manuscript supplies independent proofs, a block inverse and a kernel calculation. Resolution: dismissed after multiplying the blocks and tracing the kernel. The examples are valid even under the connected full-rank restriction.

**Objection D: sharpness of coefficient one conflicts with the larger asymptotic coefficient `3/2^(1/3)`** (76–81 versus 199–210). Strongest counterargument: K2 controls the all-masses uniform coefficient; the large families control the asymptotic coefficient. Resolution: no mathematical conflict. An optional explanatory sentence would prevent novice confusion.

**Objection E: the long iteration might repeatedly spend old matching mass or old surplus** (1147–1628). Strongest counterargument: old witnesses constrain graph parameters only, while every outer step starts a fresh optimum and tracks all loss within that step; the text explicitly bounds actual slack and actual surplus. I traced this separation and the reserved-cross-row argument and found no specific double payment. Resolution: no objection sustained, but a complete line-by-line numerical audit belongs to the quantitative reviewer; this report does not certify every gate.

## Optional specific replacement text

1. After line 196, append: “Sharpness here is uniform over all nonempty graphs and is attained by a single edge; the best coefficient as the fractional matching number tends to infinity is larger, as established next.” This is exposition, not a correction.

2. At lines 312–315, replace the phrase “The uniform asymptotic additive constant for either parameter is exactly 31/8” with: “Equivalently, the limiting supremum of `sqrt(8F)-H` over graphs with `F>=T`, as `T` tends to infinity, is `31/8`; the corresponding limiting supremum of `2sqrt(r)-H` over graphs with `r>=T` is also `31/8`.” Use proper LaTeX in the manuscript. This makes the precise asymptotic quantifier explicit and does not strengthen the claim.

Neither edit is a publication-blocking finding.

## Independent diagnostic evidence

Ran a fresh inline standard-library Python diagnostic, not repository verification code. It enumerated every nonempty labeled simple graph on 2–6 vertices (33,861 graphs), obtained F from a maximum bipartite matching in the double cover, and checked the numerical inequality `R/F^(2/3)>=1` with tolerance `1e-12`. Minimum observed ratio was exactly 1, attained first by K2. This is a finite floating-point diagnostic and does not replace the universal proof. The manuscript's 33,868 total additionally counts edgeless cases and orders 0 and 1, so the two counts are compatible.

Separately expanded the SOS coefficients using exact rational arithmetic: `[4,-11/6,-2,1]`. Evaluating the harmonic witness with exact rational H and numerical square root gave deficits approximately 3.64519, 3.85050, and 3.87253 at b=10,100,1000, consistent with limit 3.875.

## Remaining uncertainty and handoff

No counterexample or proof failure found in the deeply checked scope. Source attribution, publication priority and the exact historical novelty of the strengthened fractional statements were not independently researched. The long numerical threshold chains were read and locally traced, not fully recomputed. The eventual harmonic upper bound is necessary for the exact asymptotic-constant assertion; the construction alone only proves its lower obstruction, and the manuscript correctly supplies a separate proof.
