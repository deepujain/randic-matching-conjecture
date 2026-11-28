# Original hub credit: an exact alternative and a zero-cost obstruction

Written 2026-11-28. Bounded symbolic exploration; candidate pending
independent review of this exact artifact. Only this note was written.
No query, numerical experiment, core edit, publication or delegate was
used. Numerical usage: zero seconds. Seeds: none.

The result is an exact finite alternative to the relative hub loss
sqrt(1-h/B), together with a counterexample to paying that loss entirely
from original hub-hub edges. It does **not** improve the candidate
uniform O(F^(8/15)) remainder. The count-only specialization below is
worse. Literature novelty is unassessed.

Inputs are the original-degree paid ledger in
`overnight-randic-hub-credit.md` (SHA-256
`0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`)
and the retained positive surplus in
`overnight-randic-remainder-frontier.md` (SHA-256
`e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`).
The latter remains subject to its independent-review boundary. The
endpoint remainder source is
`overnight-randic-endpoint-remainder.md` (SHA-256
`93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`);
its endpoint claim is not promoted by this note.

## 1. Retain original hub degrees and their internal volume

Let G be a finite simple graph and H any vertex subset; put N=V minus H,
h=|H|, c=e(H,N), and k=e(H). For u in H write

    p_u=d_H(u), a_u=d_N(u), d_u=a_u+p_u.

For v in N write c_v=d_H(v). All d_u are original graph degrees.
Define

    X_tilde=sum_(uv in E(H,N))1/sqrt(d_u c_v),
    R_HH=sum_(uv in E(H))1/sqrt(d_u d_v),
    V_H=sum_(u in H)p_u d_u.

Empty sums are zero; every displayed edge denominator is positive.
If c>0, the cross biadjacency matrix has operator norm at most its
Frobenius norm sqrt(c). The vectors (sqrt(d_u)) and (sqrt(c_v))
have squared norms c+2k and c, respectively. Consequently

    sum_(uv in E(H,N))sqrt(d_u c_v)<=c sqrt(c+2k),
    X_tilde>=c/sqrt(c+2k).                         (1)

The second line is Cauchy applied to the c edge terms. If k>0, AM-GM
on each internal hub edge gives

    sum_(uv in E(H))sqrt(d_u d_v)<=V_H/2,
    R_HH>=2k^2/V_H.                               (2)

Here V_H>0 when k>0. Thus for c,k>0 the stronger, volume-sensitive
finite bound is

    X_tilde+R_HH>=c/sqrt(c+2k)+2k^2/V_H.           (3)

When k=0, interpret its second term as zero. When c=0, use (2) alone
instead of writing an unnecessary 0/0 cross term.

Define v=V_H/(c+2k) if c+2k>0, and v=0 otherwise. Since
p_u<=(h-1)_+, we have

    0<=v<=(h-1)_+.

Then a simpler consequence, valid in all zero cases, is

    X_tilde+R_HH>=sqrt(c)-v/8
                 >=sqrt(c)-(h-1)_+/8.             (4)

For c,k>0 put x=2k/c, y=sqrt(1+x), and z=1-1/y. Equations (1)-(2)
give cross credit at least sqrt(c)(1-z), and hub-hub credit at least

    c/(2v)*(y-1/y)^2
       =c/(2v)*z^2*(y+1)^2>=2c z^2/v.

The deficit from sqrt(c) is at most

    sqrt(c) z-2c z^2/v<=v/8,

by completing the square. If k=0 and c>0, (1) gives sqrt(c) directly
and V_H=v=0. If c=0, (4) is immediate from nonnegativity. These
arguments require neither a degree threshold nor h/B<1. The relaxed
bound (4) can lose substantially compared with (3).

## 2. A closed finite certificate with the retained unused surplus

Now specialize to the original-degree partition H={d>B}, N={d<=B}.
Suppose a feasible fractional matching of mass f>0 is supported on
vertices of original degree at most 1<=D<B. Put eta=sqrt(D/B),
A=1-eta>0, and L_0=sqrt(DB). Use U,T,S,Z as in the retained-surplus
source: U is used original Randić contribution,
T=sum_e z_e sqrt(d_u d_v), S=sum_v ell_v d_N(v), and Z is its
nonnegative unused-edge surplus. Its paid ledger, before discarding
original hub-hub edges or normalizing hub degrees, is

    R>=A U+X_tilde+R_HH+Z,
    U>=f^2/T,  2T<=c+S,
    Z>=S^2/[8L_0(c+S)].                            (5)

In particular Y=c+S>0. Substituting (4), and using
sqrt(Y)-sqrt(c)<=S/sqrt(Y), yields

    R+v/8>=2A f^2/Y+sqrt(c)+S^2/(8L_0Y)
            >=2A f^2/Y+sqrt(Y)-2L_0.

Minimizing over Y>0 gives the exact closed consequence

    R+v/8+2sqrt(DB)
       >=[3/2^(1/3)](1-eta)^(1/3) f^(2/3).        (6)

Replacing v/8 by (h-1)_+/8 is also valid. Unlike the relative hub
certificate, this alternative needs no delta=h/B<1 assumption.
Equation (6) depends on (5); the original hub estimates (1)-(4) do not.

This alone does not improve the universal remainder exponent. Under
the existing near-sharp edge bound m=O(F^(4/3)), the coarse estimate
h<=2m/B produces a hub error O(F^(4/3-b)) when B=F^b. Even if a
retained matching at the natural cutoff D proportional to F^(1/3)
has already been supplied, the additive square-root error is
O(F^(1/6+b/2)). Balancing these two costs gives b=7/9 and error
F^(5/9), worse than the candidate F^(8/15) endpoint. The relative
credit error has exponent 4/9 at this balance. This comparison does
not supply the retained matching for free, or replace the endpoint
source's adaptive mass-loss argument. It is only a limitation of
this particular count-only specialization of (6).

## 3. Original hub-hub edges cannot pay the entire loss

The attractive stronger assertion

    X_tilde+R_HH>=sqrt(c)                          (7)

is false, even on an asymptotically sharp sequence. For even t, take
t^3 core vertices with a perfect matching, join all of them to t hubs,
and make the hubs a clique. Core degrees are t+1; hub degrees are
t^3+t-1. The whole graph has a perfect matching (pair both groups),
so its maximum fractional matching mass is F=(t^3+t)/2.

There are c=t^4 cross edges, and exact original-hub credits are

    X_tilde=t^4/sqrt(t(t^3+t-1)),
    R_HH=t(t-1)/[2(t^3+t-1)].

Expanding at integer even t tending to infinity,

    X_tilde=t^2-1/2+1/(2t)+O(t^-2),
    R_HH=1/(2t)+O(t^-2),
    X_tilde+R_HH-sqrt(c) -> -1/2.                 (8)

The total original graph index is

    R=t^3/[2(t+1)]
       +t^4/sqrt((t+1)(t^3+t-1))
       +t(t-1)/[2(t^3+t-1)]
      ~(3/2)t^2~[3/2^(1/3)]F^(2/3).

Thus the obstruction is present at the sharp leading coefficient;
it is not created by moving far from the extremal regime. For the
exact t=2 instance, c=16 and hub degrees are 9. Then

    X_tilde+R_HH=8sqrt(2)/3+1/9<4,

because 24sqrt(2)<35, as follows by squaring 1152<1225.
No floating-point check is used.

On this sequence v=t-1, whereas the true deficit tends to 1/2.
Both terms of (3) are exact here: the cross graph is complete and
semiregular, and the hubs have equal degrees. Hence (3) retains
information that is lost in (4). The example rules out zero-cost
payment (7); it does not rule out an O(F^(1/3)) universal remainder.

## 4. Remaining boundary

Accepted qualitative rectangle stability, together with the separate
candidate side-size analysis, suggests examining the important hub
block of size proportional to F^(1/3), whose original degrees would
be proportional to F. This is a possible direction, not a proved
uniform weighted estimate. An o(c) edit count for a cross-edge
rectangle does not by itself control the Randić weight of its
exceptional edges at any stated polynomial rate. Exceptional edges
can have smaller degree denominators; the whole set H cannot silently
be replaced by rectangle rows, nor can an edited graph's index be
substituted for the original index.

No quantitative bound controlling the original weighted exceptional
cross-edge contribution from the retained ledger's finite slack was
proved here. Such a bound, or a different joint use of the actual
volumes in (3), is needed to turn this direction into an improvement
below the current candidate 8/15 exponent.

Self-checks covered the cross matrix norm, both Cauchy directions,
hub incidence count, zero cases, positivity, square completions,
the exact t=2 obstruction, the asymptotic sequence, and the 5/9
cost balance. Independent exact-source review is required before
promoting the finite alternatives (3), (4), or (6).
