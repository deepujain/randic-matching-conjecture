# Independent audit of the linear-range harmonic family extension

Reviewed source: `research/overnight-harmonic-family-extension.md`.

Accepted SHA-256:
`852649324bf825fed45c084439d96facee1f84e2af9faf4385d8b0880bb813ce`.

**PASS in the exact stated range:** integers b>=1 and positive even
a>=b+1, with an a-vertex disjoint-edge core completely joined to b
arbitrary hubs, and any finite independent satellite set with arbitrary
satellite-to-hub neighborhoods. The source proves

    H > sqrt(8F)-31/8.

The constant remains least possible over this enlarged family, with a
connected nonsingular sequence attaining the deficit in the limit.
The additional satellite-removal lemma is valid for positive even a
with a>=b/2. Neither statement extends the full inequality to arbitrary
graphs or establishes novelty.

This audit independently reconstructs the algebra and boundary examples
against the prior accepted family theorem. No numerical process,
enumeration, diagnostic, literature query, source/core edit, or
publication was performed. This is an AI mathematical audit, not formal
verification or external human peer review.

## 1. Preserved matching and satellite arguments

The fractional matching upper bound F<=a/2+b is unchanged and valid:
core edges carry at most a/2 mass, while every other edge meets the
b hubs and is bounded by their summed capacities. Counting a hub edge
twice in that capacity sum does not reverse the upper bound.

For fixed hub graph R, with internal degrees r_i and satellite counts
s_i, put D_i=a+r_i+s_i. The source's outside-core lower bound is

    L(D)=2b-2 sum_i (r_i+b+1)/(D_i+b+1)
          +sum_(ij in E(R)) 2/(D_i+D_j).

Core endpoint degrees are exactly b+1, while satellite degrees are at
most b. Thus all external contributions have the correct lower-bound
direction, with equality at the satellite-free corner D_i=a+r_i.
For a>=b+1, every D_j>=b+1, and the coordinate derivative satisfies

    partial_i L >= 2(b+1)/(D_i+b+1)^2 >0.

Decreasing coordinates to that corner is legitimate throughout its
rectangular domain. The unchanged core term then proves
H(G)>=H(G-S). No general deletion monotonicity is assumed.

### Auxiliary extension to a>=b/2

For a neighbor j inside R, r_j>=1, hence D_j>=a+1. Therefore

    (partial_i L)/2 >= (r+b+1)/(D+b+1)^2
                       -r/(D+a+1)^2.

When b<=a, positivity follows directly by comparing denominators and
numerators. When a<b<=2a, the ratio
(D+b+1)/(D+a+1) decreases in D. Its maximum on D>=a+r occurs
at a+r. After clearing positive denominators, it is enough to check

    P(b)=(r+b+1)(2a+r+1)^2-r(a+r+b+1)^2>0.

For fixed a,r>=0, this polynomial is concave in b (linear if r=0).
Its endpoint values at 0 and 2a are positive. Independently expanding
the latter gives

    P(2a)=r^2+(3a^2+6a+2)r+(2a+1)^3.

Thus P is positive on the entire interval. The polynomial comparison
does not require the endpoint pairs to be realizable hub graphs.
The auxiliary range, including equality b=2a, is therefore sound.

## 2. The strengthened hub-edge completion is valid

The old proof's core-edge-only sufficient estimate does fail near the
new boundary, so the replacement is substantive. The new proof correctly
includes losses from existing hub edges.

For a missing edge ij, let r=r_i and x=d_i+1=a+r+1. At endpoint i,
the a old core edges lose exactly

    2a/[(x+b)(x+b+1)].

For an old hub neighbor k, d_k<=a+b-1, so

    d_i+d_k <2(x+b),
    d_i+d_k+1 <2(x+b+1).

Each old hub edge therefore loses at least
1/[2(x+b)(x+b+1)]. Summing gives

    ell_i >= (4a+r)/[2(x+b)(x+b+1)].

The decisive numerator difference is exactly

    (4a+r)x-(x+b)(x+b+1)
      =(3a-2b-2)x-b(b+1).

At a>=b+1, its coefficient is at least b+1 and x>=b+2, so
the difference is at least 2(b+1)>0. Hence ell_i>1/(2x).
The same reasoning holds at j with y=d_j+1.

No old edge is counted at both endpoints: ij was absent, and edges
from i and j to a shared third vertex are distinct. Their summed loss
is strictly greater than

    1/(2x)+1/(2y) >= 2/(x+y),

the exact new edge contribution. All other edges weakly decrease or
stay fixed. Thus every added missing hub edge strictly decreases H.
Completion preserves a>=b+1 at every step and yields exactly h_0.
For b=1 the assertion is vacuous, with no missing hub edge needed.

## 3. New scalar interval and all endpoints

Set u=b+1>=2 and z=sqrt(a+2b). The enlarged range gives
z^2>=3u-2, while z^2-u=a+b-1>0. The previous rational envelope
is therefore still valid even when z<u:

    h_0 >= z^2/(2u)+2u-3+1/u
            -(7u^2-13u+6)/(2z^2).

Subtracting 2z-31/8 and multiplying by positive 2uz^2 gives

    N=z^2(z-2u)^2+(7u/4+2)z^2-u(7u^2-13u+6).

The previously audited completion of the square proves N>0 when z>=u.
For the new interval, the derivative is exactly

    N'(z)=4z(z-2u)(z-u)+2(7u/4+2)z>0
           for 0<z<=u.

Thus the lower endpoint z_0=sqrt(3u-2) suffices. Direct substitution
and collection of terms gives

    N(z_0)/u=5u^2+(77/4)u-31/2
               -4(3u-2)sqrt(3u-2).

Writing t=sqrt(3u-2), the tangent estimate
t<=(t^2+16)/8=(3u+14)/8 follows from (t-4)^2>=0.
Its use subtracts a larger nonnegative quantity, so the lower-bound
direction is correct. The resulting polynomial is exactly

    N(z_0)/u >= (2u^2+5u-6)/4 >0   for u>=2.

This includes u=2 and the degenerate interval z_0=u=2. At that boundary
the clique numerator vanishes without causing division by zero.
Parity is not used in this scalar argument; requiring even a remains
necessary for the matching-core graph definition.

Therefore h_0>2sqrt(a+2b)-31/8 throughout the new range. Combining
with F<=a/2+b gives the claimed strict inequality in the correct
direction. No small-b or small-a exceptions were left to numerics.

## 4. Sharpness and rank

The previous sequence a=4b^2, clique hubs, and one private leaf per
hub belongs to the new range for every b>=1. Its core matching plus
the hub-leaf edges is a perfect matching, giving F=a/2+b. The exact
formula from the prior accepted source expands to

    H=4b-23/8+O(1/b),
    sqrt(8F)=4b+1+O(1/b).

The deficit tends to 31/8. Since the enlarged family has a strict
upper deficit bound and contains this sequence, its least valid
constant is still exactly 31/8.

The rank argument remains exact: private-leaf equations kill hub
coordinates in a kernel vector, the invertible disjoint-edge core
kills core coordinates, and the hub equations kill leaf coordinates.
Thus these members have r=a+2b=2F, and their rank deficit has the
same limit. Full rank is not asserted for arbitrary satellites.

## 5. Exact counterexamples to the method below the threshold

All three examples are correctly labeled as failures of intermediate
comparisons, not failures of the 31/8 theorem.

- At even a=b>=2 with empty hubs, the first hub edge adds 1/(b+1)
  and its 2b incident core edges lose
  4b/[(2b+1)(2b+2)]. Their difference is exactly
  1/[(b+1)(2b+1)]>0. At a=b=2 the values are indeed 29/15
  before completion and 2 afterward; F=2. This rules out a universal
  edge-by-edge completion extension across that boundary.
- At a=2,b=4, the relaxed scalar envelope equals 12/5, and
  12/5+31/8=251/40<2sqrt(10), since 63001<64000 after
  squaring with positive quantities. Direct counting gives h_0=3,
  which still satisfies the desired exact scalar inequality.
- At a=2,b=42 with a perfect matching among hubs, adding one universal
  satellite changes the hub degrees from 3 to 4 and leaves core
  degrees 43. The displayed old/new edge counts give
  Delta H=168/47-42/23-7/4. At denominator 4324 its numerator
  is 15456-7896-7567=-7, verifying -7/4324 exactly.
  This lies outside the proved satellite-removal range and correctly
  shows that unrestricted satellite removal is false.

## Disposition

No mathematical correction is requested at the accepted hash. The
linear sufficient condition, auxiliary satellite lemma, strict family
bound, least family constant, and three comparison counterexamples all
pass symbolic reconstruction. The condition a>=b+1 is sufficient for
the theorem and sharp for the universal completion method exhibited
here; it is not claimed necessary for the inequality itself.

The all-graph constant 31/8, a reduction to this family, the full family
below the threshold, construction priority, and publishable novelty
remain separate unresolved matters.
