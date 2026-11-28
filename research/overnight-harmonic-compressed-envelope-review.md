# Independent audit of the regular-component harmonic envelope

Reviewed source: `research/overnight-harmonic-compressed-envelope.md`.

Accepted SHA-256:
`e31985d5824f59e4ebe56ee256c5a4170ecb57e71634e676c52e917e25c8788a`.

**PASS for the stated structured-family theorem and both transformation
barriers.** For a disjoint union of positive-degree regular core
components, complete core-to-hub incidence, arbitrary hub graph and
independent satellites adjacent only to hubs, the condition a>=b+K
implies H>sqrt(8F)-31/8. Odd core order and different regular degrees
are allowed. This is not a reduction from arbitrary compressed graphs.

The source and its accepted matching-core extension input were read
directly. The homotopy, parity-free scalar argument and exact barriers
were reconstructed symbolically. No numerical process, query, diagnostic,
core/source edit or publication was performed; only this report was
written. This is an AI mathematical audit, not formal verification,
external human peer review or a priority determination.

## 1. Fractional mass and the regular-degree homotopy

On a k_j-regular positive-degree component, assigning 1/k_j to
each internal edge saturates every vertex and has mass a_j/2.
The full graph's cover values (1/2 on the core, 1 on hubs and
0 on satellites) cover every allowed edge and give F<=a/2+b.
With distinct hub witnesses, the displayed core matching plus b
disjoint witness edges attains this bound. A half-integral optimum
can then be selected on the fractionally perfect core, as stated.
No ordinary perfect matching on an odd core is assumed.

The internal contribution of R_j is exactly a_j k_j/[2(b+k_j)],
and its cross contribution is a_j sum_i2/(D_i+b+k_j). Since every
hub is adjacent to every core vertex, D_i=a+r_i+s_i is independent
of the core component's regular degree. The scalar derivative is
therefore precisely the one in the source. Using D_i>=a and
a>=b+K>=b+x bounds it below by zero throughout every interval
1<=x<=k_j. Thus replacing each degree parameter by one lowers
the expression while holding all other terms fixed.

This comparison is valid even if intermediate degree values cannot
be realized by graphs. The resulting a/[2(b+1)] term is a virtual
scalar contribution for odd a, not an assertion that a/2 graph edges
exist. The proof does not transfer fractional matching mass to that
virtual object. The separate original cover upper bound is retained.

## 2. Satellite and hub comparisons have no hidden parity premise

Satellite degrees are at most b. Thus the virtual core-to-hub terms
together with satellite terms are at least
sum_i2(a+s_i)/(D_i+b+1). Substituting
a+s_i=D_i-r_i gives exactly L(D) after adding the hub-edge terms.
For every coordinate-lowering path D_i down to a+r_i, all other
D_j remain at least a>=b+1. Therefore

    L_Di=2(r_i+b+1)/(D_i+b+1)^2
                -sum_(j adjacent i)2/(D_i+D_j)^2
          >=2(b+1)/(D_i+b+1)^2>0.

Setting the satellite counts to zero in this lower bound is legitimate
on the full path, without asserting generic deletion monotonicity.

For a missing hub edge, the endpoint-loss calculation uses a core
cross terms and r existing hub terms. It is a finite rational identity
and inequality valid for positive real a>=b+1. At x=a+r+1,

    (4a+r)x-(x+b)(x+b+1)
       =(3a-2b-2)x-b(b+1)>0.

Indeed 3a-2b-2>=b+1 and x>=b+2 give a lower bound 2(b+1).
Hence each endpoint loses more than 1/(2x), and the two losses
exceed the new edge's 2/(x+y) contribution. Existing endpoint
edge classes are distinct because the added hub edge was absent.
Completing the hub graph consequently gives h_0(a,b) with the
claimed direction. Neither the core term nor this calculation needs
even a.

## 3. Full parity-free scalar check

Put u=b+1>=2 and z^2=a+2b>=3u-2. The clique denominator is
z^2-u=a+b-1>0. Replacing its reciprocal by 1/z^2 gives

    h_0>=z^2/(2u)+2u-3+1/u
                     -(7u^2-13u+6)/(2z^2).

Subtracting 2z-31/8 and multiplying by the positive 2uz^2 gives
exactly N(z) in the source, with B=7u/4+2.

For z>=u, set v=z-2u and rewrite

    N=z^2v^2+B(z+2u)v+21u^2-6u.

Completing the square and using (z+2u)^2/z^2<=9 bounds this
below by 21u^2-6u-9B^2/4. Expansion gives exactly

    (903/64)(u-2)^2+(555/16)(u-2)+63/16>0.

For sqrt(3u-2)<=z<=u, the derivative
4z(z-2u)(z-u)+2Bz is positive, including the endpoints. At
z_0=sqrt(3u-2), direct substitution gives

    N(z_0)/u=5u^2+(77/4)u-31/2
                      -4(3u-2)sqrt(3u-2).

The tangent inequality sqrt(3u-2)<=(3u+14)/8 follows from
(sqrt(3u-2)-4)^2>=0. Its substitution yields the lower bound
(2u^2+5u-6)/4>0 for u>=2. Thus both scalar ranges give
strict positivity, and no parity or graph-realization hypothesis has
entered this proof.

Combining the scalar lower bound with F<=a/2+b preserves the
direction 2sqrt(a+2b)>=sqrt(8F). This proves the strict family
inequality. The previously verified private-leaf matching-core sequence
has K=1, a=4b^2 and satisfies the enlarged hypothesis, so its
deficit tending to 31/8 still proves optimality within this class.

## 4. Both exact barriers are valid and limited

On P_4 the protected disjoint end edges give F=2 by capacity,
while H=2/3+1/2+2/3=11/6. Deleting the unsupported middle edge
keeps F=2 and gives H(2K_2)=2, an increase of 1/6. This defeats
unconditional deletion of non-support core edges for a lower-envelope
argument; it does not defeat the family theorem.

In the five-vertex second example, the protected edges up,vq and
cover values one on u,v certify F=2 before and after adding vw.
The old degrees are (3,2,1,1,1) and its harmonic edge sum is
1/2+2/3+2/5+1/2=31/15. After the addition the hub degrees are
both three and w has degree two, giving
1/2+1/2+1/3+2/5+2/5=32/15. The claimed increase of 1/15
is exact. Here w is outside the protected optimum and initially has
a nonempty neighborhood only in the one-valued cover hubs, so the
example matches the intended compression setting.

These examples refute the specified uncharged transformations,
not every possible paid transformation or universal reduction.
Irregular cores and nonuniform core-to-hub incidence remain outside
the proof. No finite enumeration or universal finite 31/8 theorem
is inferred from the structured envelope.

No blocking issue was found at the accepted source hash, checked
again after completion of this audit.
