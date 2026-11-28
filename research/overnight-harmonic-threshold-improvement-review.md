# Independent audit of the improved eventual harmonic threshold

Reviewed source: `research/overnight-harmonic-threshold-improvement.md`.

Accepted SHA-256:
`5430662878ee53219fbc006a3a8a2537fc5c5e6b1a41c62bedf1abf19c912a36`.

**PASS for the improved eventual finite theorem:** every finite simple
graph with F>=9*100^4=900,000,000 satisfies

    H>sqrt(8F)-31/8.

The proof preserves strictness and includes the threshold's equality
endpoint. It establishes neither an optimal threshold nor the universal
finite conjecture below this value. No enumeration or novelty conclusion
follows.

The proof was reconstructed symbolically from the source and the
previously audited original-degree certificate Q. In particular I did
not assume the old b>=10000 stability bounds at the smaller cutoff.
No numerical process, query, diagnostic, core/source edit or publication
was performed; only this report was written. This is an AI mathematical
audit, not formal verification or external human peer review.

## 1. The finite certificate itself is valid at b>=100

The derivation of Q uses L>0, P>0, d_u>=L, the individual
reciprocal and squared-reciprocal inequalities, the kernel's [0,2]
partial derivatives, and the bound b+Delta<=b^2-3b. None of those
steps requires the old tight stability region. For b>=100 all their
denominators are positive. On the full new domain a in [0,b],
b+1-a+E/P>=1+E/P>0. Thus the source correctly distinguishes
the domain of the finite certificate from the former proof of its
monotonicity.

## 2. New finite stability region and rational endpoint margins

The nonnegative-deficit premise and accepted greedy bounds give
g_b(x)<=0 as stated. Its derivative is positive on x>=2 and
negative on 0<=x<=11/10 for b>=100. Using sqrt(8)<17/6,
the two lower margins are exactly

    g_b(2)>61/300>0,
    g_b(11/10)>287/15000>0.

For the second sign, 2(1-2/b)x<=11/5<sqrt(8); for the
first, 4(49/50)>sqrt(8). Thus 11/10<x<2 holds for every
graph in the stated regime. Retention loses at most b mass, yielding
p>=x^2-1/b>6/5 and p<4. This justifies P>0 before its use
in the matching normalization. Also H<6b.

The unused term bounds E<6b^3, and adding P<4b^2 gives
m<(151/25)b^3 at b>=100. The coarse external loss is less
than 4+5*(151/25)=171/5<35, so H_ext>2b-35 is valid.
The exact cancellation sqrt(8)x-2<=x^2<=p+1/b therefore gives
H_B/(pb)<1+36/(pb)<1+30/b.

The normalized full used/unused split bounds
1/(v+e+z)+e above by H_B/(pb). For e>=1 its lower bound
1/(1+e+z)+e is at least 1+1/(2+1/b), since this function
is increasing on e>=0. The latter exceeds 1+30/b precisely
when b^2>60b+30, which holds throughout b>=100. Thus e<1.
It follows that E/P<b and m<4b^2(1+b)<=(101/25)b^3.
There is no unproved bound a<=36 or E/P<=6sqrt(b) in this chain.

## 3. Both complete defect paths have positive derivative

Fix actual P,E and vary a from zero to its actual value. The
denominator remains positive and is less than
2b+1<=(201/100)b. Consequently its positive derivative term
is greater than 12000/40401>2/7. The three negative derivative
terms are bounded above by

    5/b,
    (40400/2209)/b<19/b,
    (101/47)/b<3/b.

The last bound uses m/P=1+E/P, not an unnecessarily loose
independent upper bound on m and lower bound on P. Thus
Q_a>2/7-27/b>=11/700>0 on the whole path. This argument
allows every a in [0,b]; no graph realization of its intermediate
tuples is needed.

After setting a=0, varying E down to zero keeps its denominator
positive. The derivative is bounded below, for every nonnegative
intermediate E, by

    [3-25/36]/b^3>0,

using P>(6/5)b^2. Hence H>=Q(a,E)>=Q(0,0) with the stated
scalar expression. The order of the two comparison paths is correct;
an E derivative at positive a is not silently used.

## 4. Wider scalar interval and strict margin

The new region implies b^2<=P<=4b^2. The AM-GM decomposition
of the scalar excess R and the identity

    b(7b+4)/(4P)-7/8=(7delta-13b-14)/(8P)

are exact. If this loss is at most 7/8, R>=1/(b+1)>0.
Otherwise the numerator is positive and delta>0 before its
denominator is changed using P>=b^2. That sign is necessary,
and the source establishes it before making the replacement.

For the AM-GM gap, the two root bounds give
sqrt(P+b)<41b/20 and sqrt(2)(b+1)<29b/20. Multiplying
the squared sum by b+1<=(101/100)b therefore gives a denominator
less than (4949/400)b^3<13b^3. Since delta>0 in this case,
G>delta^2/(13b^3) is strict. Also 1/(b+1)>=9/(10b)
for b>=100. Combining these gives precisely

    R>[k^2/13-7k/8+101/40]/b+14/(8b^2).

The completed square is exact:

    k^2/13-7k/8+101/40
       =(k-91/16)^2/13+47/1280.

Its positive constant proves strictness without taking a limit or
assuming unattainability by a graph. Finally F<=P+b gives
sqrt(8(P+b))>=sqrt(8F) with the required direction.

## 5. Small-count exclusion and threshold endpoint

For M=100 and F>=9M^4, y=sqrt(F)>=3M^2. A hypothetical
nonnegative-deficit graph with b<=M would satisfy
H>=(F-M)/M^2, because its remaining original degrees are at
most M^2 and retained mass is at least F-M. Combining with
H<=sqrt(8F) yields

    y^2-M<(17/6)M^2 y.

But y[y-(17/6)M^2]>=(1/2)M^4>M on this entire range,
including y=3M^2. This is a contradiction, so b>M and the
finite scalar argument applies. Negative-deficit graphs already
satisfy the strict target, and graphs with fewer than five vertices
cannot reach this F range.

No assertion below the new threshold is needed or obtained. The
source hash was checked again after completing this audit; no
blocking issue was found.
