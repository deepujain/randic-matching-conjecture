# Independent audit of the finite harmonic envelope

Reviewed source: `research/overnight-harmonic-finite-envelope.md`.

Accepted SHA-256:
`472ef2b424312967e926d5895e162987839d81f883f307bd5a277a77836d914c`.

**PASS.** The source proves, for every finite simple graph,

    H >= sqrt(8F) - 185/6,

and the conditional finite envelope

    F >= 10H+6  implies  8F <= H^2+(185/3)H+33.

Its counterfamily also correctly proves that a universal additive constant
must be at least 31/8. In particular, constant 3 is false. The universal
upper constant 185/6 and lower obstruction 31/8 are not equal, so the
optimal finite constant remains open.

This audit independently reconstructs the inequalities and the finite
counterexample arithmetic. No numerical process, solver, enumeration,
diagnostic script, literature search, or publication was run. Symbolic
fraction manipulations below are checks of the written proof. This is an
agent audit, not formal verification or outside human peer review.

## 1. Cutoff count, including ceiling slack

For a nonempty graph H >= 1. Put

    Q = 5H/3, K = Q+1, D = 25H/12+5/4,
    j = ceil(Q).

The already independently checked degree-prefix lemma says
H >= j-j(j-1)/(2D_j) when the next degree D_j exists. Since
j-H >= 2H/3 > 0, j <= Q+1, and j-1 <= Q, it implies

    D_j <= j(j-1)/[2(j-H)]
        <= Q(Q+1)/(4H/3)
        = 25H/12+5/4 = D.

If j reaches the full nonisolated order n, there are at most j <= K
vertices to count instead. Thus k = |{d_v>D}| <= K in every case.
The +1 in K and +5/4 in D are present and sufficient; no hidden removal
of ceiling slack has occurred. Also

    (4/5)D = Q+1,

so the weaker Q/D <= 4/5 used subsequently is valid. For any particular
hub there are at most k-1 <= K-1 = Q other hubs. This subtraction of
one is valid even though Q and K need not be integers.

## 2. Retained mass and Cauchy

Removing fractional weights on edges meeting the hubs loses at most k,
because summed hub capacities count every removed edge at least once.
Consequently P >= F-K. Retained loads on B are at most one and total
2P. For P > 0 there is a positively weighted retained edge, so its full
harmonic contribution y satisfies y > 0.

Since original degrees in B are at most D, every B-internal edge has
harmonic weight at least 1/D, giving e(B) <= Dy. No graph edges have
been deleted.

For w = sum_A min(1,d_u/(2P)), the reciprocal factor is exactly
T = (1/2)sum_B ell_v d_v. Its B-neighbor part is at most e(B); its
part associated to a hub u is at most (1/2)min(d_u,2P). Hence
T <= e(B)+Pw. Weighted Cauchy, followed by z_e <= 1, gives

    P^2 <= yT <= Dy^2+Pwy,
    w >= P/y-Dy/P.

Every denominator is positive where this expression is used. The lower
bound on w is allowed to be negative, and subsequent substitutions do
not assume it is positive.

## 3. Multiplicative charge

For a hub of original degree d>D, at most Q neighbors are hubs, while
all other neighbors have degree at most D. Its original cross contribution
is therefore at least

    c(d) = 2(d-Q)/(d+D).

For P >= 4D define alpha = 2(2P-Q)/(2P+D). Since Q <= (4/5)D and
D > 0, its numerator is positive and 0 < alpha < 2.

On [D,2P], the ratio of c(d) to d/(2P) is

    g(d) = 4P(d-Q)/[d(d+D)].

Differentiating leaves the sign polynomial -d^2+2Qd+QD, with exactly
one positive root. The sign goes from positive to negative, so an
interior critical point can be a maximum, not a minimum. Thus endpoints
suffice. At 2P the ratio is alpha. At D, writing x=P/D >= 4 and
r=Q/D <= 4/5, the difference needed after clearing positive denominators
is

    L(x,r) = x(1-r)(2x+1)-(2x-r).

Its derivative in r is 1-x(2x+1)<0. Its minimum over the allowed r is
therefore bounded below by its value at 4/5:

    L(x,4/5) = (2x^2-9x+4)/5
             = (2x-1)(x-4)/5 >= 0.

For d >= 2P, c is increasing and c(2P)=alpha. Consequently the source's
piecewise scalar inequality holds, including P=4D. Summing distinct
cross edges and adding the disjoint B-internal contribution proves

    H >= y+alpha w
      >= (1-alpha D/P)y+alpha P/y.

The substitution direction is correct because alpha > 0. Both
coefficients in the last line are positive; in fact
1-alpha D/P > 1/2. AM-GM followed by nonnegative squaring therefore gives

    H^2 >= 4alpha P-4alpha^2 D.

The two weakenings then have the correct directions:

    4alpha P = 8P-8P(Q+D)/(2P+D) >= 8P-4(Q+D),
    -4alpha^2 D >= -16D.

Thus H^2 >= 8P-4Q-20D is proved without an asymptotic assumption.

## 4. Envelope and the complement of its domain

The cutoff identity is exact:

    K+4D = 10H+6.

Hence F >= 10H+6 ensures P >= F-K >= 4D > 0 and supplies every
hypothesis used above. Substitution of P >= F-K gives

    8F <= H^2+8K+4Q+20D
        = H^2+(185/3)H+33.

There is no missing additive term: 8K+4Q contributes 20H+8, while
20D contributes (125/3)H+25.

Since 33 < (185/6)^2, this implies sqrt(8F) <= H+185/6. In the
other branch, F < 10H+6 implies

    8F < 80H+48 < (H+21)^2,

with exact positive difference

    (H+21)^2-(80H+48) = (H-19)^2+32.

Thus the remaining branch has an even smaller deficit, less than 21.
It includes every case where P=0 or P<4D. The edgeless graph was
handled before introducing the cutoff, so there is no zero-denominator
scope issue analogous to the predecessor note's corrected formula.
The rank consequence uses r <= 2F in the correct direction.

## 5. Counterfamily: matching, edge counts, and limit

For even b, a=4b^2, the graph has b clique hubs, a-b paired vertices,
and b singleton vertices on the other side of the join. Matching each
hub to a different singleton and taking all paired edges is a perfect
matching. Consequently F=(a+b)/2, independently of any index estimate.

The degrees are a+b-1 at a hub, b+1 at a paired vertex, and b at a
singleton. The four edge classes therefore contribute respectively

    (a-b)/[2(b+1)],
    2b(a-b)/(a+2b),
    2b^2/(a+2b-1),
    b(b-1)/[2(a+b-1)].

These agree exactly with formula (7). At a=4b^2 their constant-order
expansions are 2b-5/2, 2b-3/2, 1/2, and 1/8, each with error O(1/b).
They sum to H=4b-27/8+O(1/b). Since
sqrt(8F)=sqrt(16b^2+4b)=4b+1/2+O(1/b), the deficit tends to 31/8.
The graph is connected and simple.

For b=4 and a=64, the four terms simplify to

    H = 6+20/3+32/71+6/67 = 188476/14271.

Thus H+3=231289/14271. Independently expanding the integers gives

    14271^2 = 203661441,
    231289^2 = 53494601521,
    272*203661441 - 53494601521 = 1901310431 > 0.

This confirms the exact finite certificate in the source without invoking
its diagnostic script. Since H+3 is positive, the squared inequality
indeed implies H < sqrt(8F)-3. The finite example and asymptotic family
independently disprove universal constant 3.

## Scope of acceptance

No correction is requested. The source's universal constant, finite
envelope, lower obstruction, and exact certificate pass at the recorded
hash. The proof does not establish optimality of 185/6 or 31/8, nor a new
extremal classification. The attributed starting join construction remains
prior art; no literature-priority decision was made in this audit. The
source's diagnostic execution receipt was not independently rerun, and
no claim about that run is needed for the symbolic acceptance here.
