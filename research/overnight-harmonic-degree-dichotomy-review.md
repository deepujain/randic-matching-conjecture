# Independent audit of the greedy-degree asymptotic harmonic bound

Reviewed source: `research/overnight-harmonic-degree-dichotomy.md`.

Accepted SHA-256:
`971d8b129aa54c7f9319c8b77f197ea5e9fab5c554f76e67df56a84d23997059`.

**PASS for the universal asymptotic statement with its stated
quantifiers:** for every sequence of finite simple graphs with maximum
fractional matching mass F tending to infinity,

    limsup [sqrt(8F)-H] <=13/2.

The proof establishes the equivalent uniform asymptotic lower bound
H>=sqrt(8F)-13/2-o(1). It does not establish a finite universal
13/2 or 7 constant, does not prove 31/8 universally, and does not
give a family attaining 13/2. The explicit finite certificate is the
count-dependent C_b for greedy terminal count b>=100.

This is an independent adversarial symbolic reconstruction. No numerical
process, query, diagnostic, source/core edit, or publication was run.
Acceptance is not proof-assistant verification, historical novelty
certification, or outside human peer review.

## 1. Greedy termination and minimum ORIGINAL selected degree

For order n>=5, the forced first five selections are well defined;
if all remaining degrees are zero, a maximum-degree vertex still
exists until the complement is empty. Once all n vertices are
selected, the maximum complement degree is zero and the stopping
threshold n^2-4n is positive. Thus the process terminates with b>=5
and Delta(G[B])<=b^2-4b, independently of tie choices.

For terminal b>=6, the previous step had b-1>=5 selected vertices
and did not satisfy the stop test. The last selected maximum current
degree is therefore strictly above

    (b-1)^2-4(b-1)=b^2-6b+5.

Integrality supplies the additional one, giving at least
L_b=b^2-6b+6. Deleting a vertex cannot increase the maximum degree
of the remaining induced graph, so every earlier chosen current degree
was at least that last current degree. Each chosen original degree is
at least its degree at selection. Hence **every selected vertex's
original degree** is at least L_b. This reasoning does not assert
that their final degrees inside A have that size, and the source does
not make that substitution.

The forced b=5 endpoint has no such last-step premise and is properly
reserved for the bounded-count argument. Graphs with fewer than five
vertices satisfy F<=2 and are irrelevant once F tends to infinity.

## 2. Used/unused core estimate, including P=0

Zeroing matching weights touching A loses at most b mass, so P>=F-b.
The excess E=m-P equals the sum of unused edge coefficients and is
nonnegative. Every B vertex has original degree at most b+Delta.
For P>0, weighted Cauchy and capacities give reciprocal factor at most
m+bP=(b+1)P+E. The remaining unused coefficients supply
E/(b+Delta), with original graph degrees throughout.

The resulting difference from P/(b+1) is exactly

    E[1/(b+Delta)-1/((b+1)(b+1+E/P))].

Replacing the denominator of the negative correction by (b+1)^2
makes the lower bound weaker, in the correct direction. Under the
greedy stop test b+Delta<=b^2-3b, proving equation (6). That
denominator is positive for all terminal b>=5.

At P=0, E=m and the direct lower bound H_B>=m/(b+Delta)
dominates the weakened right side of (5)--(6). Thus no division by
P is required or implicitly reused. The case m=P=E=0 is covered.

## 3. External original-degree charge

The restated external estimate is valid for any selected set with
minimum original degree L>0. At a hub u, applying
1/(x+t)>=1/x-t/x^2 to each cross edge gives the lower charge
2-2d_A(u)/d_u-2b/d_u-4m/d_u^2. This uses the full original
degree of every endpoint, not a recomputed degree after selection.

Adding actual harmonic weights of the hub-internal edges leaves
loss 2/d_u+2/d_v-2/(d_u+d_v), at most 3/L on each such edge.
Summing and using e(A)<=b(b-1)/2 therefore gives exactly

    H_ext >=2b-(7b^2-3b)/(2L)-4bm/L^2.

For b>=100, L=L_b is positive, so this application is legitimate.
The m term includes both P and E; neither part disappears before its
coefficient is accounted for.

## 4. Explicit coefficient positivity from b=100 onward

For b>=100,

    L_b>= (47/50)b^2,
    t_b=4b/L_b^2 <=10000/(2209b^3)<5/b^3.

The first inequality follows by multiplying through by b^2 and using
6/b-6/b^2<=6/100. Independently collecting the other excess term
gives

    1/(b^2-3b)-1/(b+1)^2
      =(5b+1)/[b(b-3)(b+1)^2]
      >=50000/(10201b^3).

The numerator can be lowered to 5b, and the denominator raised using
b-3<=b and b+1<=(101/100)b, so this is a valid lower bound.
The exact comparison

    50000/10201 >10000/2209

reduces to 11045>10201. Hence delta_b>0 throughout b>=100,
not just eventually. Similarly
alpha_b>=1/(2b)-5/b^3>0 on that entire range.

Combining the core and external estimates with m=P+E gives
H>=alpha_b P+2b-K_b+delta_b E. Because both coefficients are
positive and E>=0, replacing P by F-b is justified even if F-b
is negative. This yields exactly equation (9), with no additional
partition, matching-support or neighborhood assumption.

## 5. Count-dependent finite bound and its limit

For alpha>0, completing the square gives the exact identity

    sqrt(8F)-alpha F
      =2/alpha-alpha(sqrt(F)-sqrt(2)/alpha)^2
      <=2/alpha.

Applying it to the preceding certificate proves

    sqrt(8F)-H <=C_b,
    C_b=2/alpha_b-2b+K_b+b alpha_b,

for every graph whose greedy count is at least 100. No optimality
assumption on F relative to b is needed for this inequality.

The reciprocal formula in the source is exact:

    1/alpha_b=(b+1)/[1-4b(b+1)/L_b^2].

Its denominator correction is O(b^-2), so subtracting b+1 gives
O(b^-1), which tends to zero. Also b alpha_b tends to one and
K_b tends to 7/2. Therefore

    2/alpha_b-2b ->2,   C_b ->2+1+7/2=13/2.

This establishes the stated limit, without showing C_b<=13/2 at
every finite b. The source correctly refrains from that inference.

## 6. Bounded counts and uniformity over all graphs

If the greedy count satisfies 5<=b<=M for fixed M, every remaining
vertex has original degree at most

    b+Delta <=b^2-3b <=M^2.

Each retained matching edge consequently has original harmonic weight
at least 1/M^2. Since its mass is at least F-M,
H>=(F-M)/M^2. Negative right sides and an empty complement cause
no exception. Thus the deficit tends uniformly to minus infinity
on graphs in this bounded-count class as F tends to infinity.

For any tolerance epsilon>0, the proved limit of C_b supplies a
single integer M>=100 controlling every b>=M. The remaining counts
b<M are all controlled by the same linear estimate with this fixed
M once F is sufficiently large. This argument does not require a
count sequence to converge, or an unjustified bounded/unbounded
subsequence dichotomy. It proves exactly the uniform asymptotic
quantifiers claimed in the introduction.

## 7. Checks on the limitations and optional weighted refinement

For k>=6 disjoint stars with k^2 leaves each, the maximum current
degree stays k^2 until all k centers are selected. Before then it
exceeds the stop threshold; afterward the complement is independent.
Thus b=k and original selected degrees are b^2, confirming that the
greedy procedure alone does not yield the former 4b^2 condition.
The exact values F=k and H=2k^3/(k^2+1) are correct. These are
easy graphs for the target inequality, so the example is not wrongly
promoted to an obstruction to 31/8.

For P>0, the proposed weighted cross volume w is the exact cross
part of T divided by P. Summed retained loads are 2P, so 0<=w<=b.
The internal factor is at most m; hence T<=m+Pw and equation (13)
follows by the same split. Each selected vertex contributes at most
min(d_u,2P)/(2P) to w. This optional refinement is valid, but the
source supplies no proof that its improvement pays the remaining
constant gap, and none is assumed in this audit.

No mathematical correction is requested at the accepted hash. The
universal asymptotic 13/2 statement passes; finite universal 13/2 or
7, the sharp universal 31/8 constant, and historical priority remain
unresolved separate questions.
