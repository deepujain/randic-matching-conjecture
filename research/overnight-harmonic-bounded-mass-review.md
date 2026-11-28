# Independent audit of bounded-mass harmonic compression

Reviewed source: `research/overnight-harmonic-bounded-mass.md`.

Accepted SHA-256:
`71582bf893b1d6c5909f8ecb0c8855531bd6fb8954b825af0241bc7b5281d944`.

**PASS for the compression theorem:** for q=2F>=1, after deleting
isolates, there exists an induced subgraph with the same F, no larger
harmonic index, and at most

    B(q)=q+3q(q+1)[16q(q+1)]^q

vertices. The proof works for disconnected finite simple graphs.
This establishes a finite representative reduction for bounded F;
it neither bounds the original vertex count nor performs the resulting
enormous enumeration. The universal finite 31/8 conjecture and novelty
remain unresolved.

I reconstructed the source directly, including the LP facts, deletion
accounting and recurrence. The eventual strict theorem is not assumed
in the compression proof. No numerical process, query, diagnostic,
core/source edit or publication was performed; only this report was
written. This is an AI mathematical audit, not formal verification
or external human peer review.

## 1. The protected primal/dual core

The standard extreme-point description of the fractional matching
polytope used here is correct: positive support consists of disjoint
unit-weight edges and odd cycles with edge weights one half. All
support vertices are saturated, so their number is exactly twice
the objective value. Therefore q=2F is an integer and |W|=q.

An optimal fractional vertex cover can be chosen with values in
{0,1/2,1}. Complementary slackness holds between the chosen optimal
primal and any optimal dual: y_v(1-load_v)=0. Each v outside W
has load zero and hence y_v=0. Any neighbor must consequently
have y=1. This shows C is a subset of W, c<=F, U is independent,
and all nonisolated U vertices have nonempty neighborhoods in C.
It does not merely assert an ordinary vertex cover of size F.

Deleting vertices of U leaves every protected support edge intact
with unchanged matching weights and saturated loads. Thus the new
fractional optimum is at least F. Extending any new feasible matching
by zero gives the reverse inequality. F is preserved exactly after
every deletion. The same cover remains feasible and optimal because
its mass is still F, and W,C can be kept fixed throughout. No vertex
of U can acquire isolation from another U deletion, since U is
independent. Initially discarded isolates have no effect on H or F.

## 2. Exact edge averaging with recomputed degrees

For a candidate edge uw, w in X, deleting w contributes its original
weight 2/(d_u+s_w). Exactly t_u-1 other candidate deletions lower
the degree of u and preserve this edge; none lowers w's degree,
because X is independent. Subtracting their exact recomputed-weight
increases gives

    2/(d_u+s_w)
      -2(t_u-1)/[(d_u+s_w-1)(d_u+s_w)]
     =2(k_u+s_w)/[(d_u+s_w-1)(d_u+s_w)].

Since 1<=s_w<=c, this is at least
2(k_u+1)/(d_u+c)^2 per candidate edge. Thus the positive candidate
contribution is counted exactly before applying the conservative
degree bound.

For a noncandidate edge with old degree sum D, a candidate deletion
lowers h endpoints, h in {0,1,2}. The exact increase is
2h/[(D-h)D]. Charging 2/[(D-2)D] to each affected endpoint
is an upper bound even when h=1, and is exact for h=2. This
explicitly handles a candidate adjacent to both endpoints. For each
active hub u there are t_u candidate deletions affecting it and
k_u noncandidate edges incident to it. A noncandidate neighbor has
old degree at least one, so

    (D-2)D >=(d_u-1)(d_u+1)>=(d_u-1)^2.

All these denominators are positive under the stated large-degree
hypothesis. Summing gives the claimed upper charge
2t_u k_u/(d_u-1)^2. Edges with two active endpoints receive both
charges; there is no lost cross-term. Edges wholly unaffected
contribute zero. This proves the lower bound on the total deletion
gain using actual new degrees, not frozen denominators.

For each active hub the bracket is positive exactly when

    (d_u-1)^2 >k_u(c+1)(2d_u+c-1).

The assumed d_u>=16(k_u+1)(c+1) gives d_u>=16,
d_u>=c-1, (d_u-1)^2>d_u^2/2 and
k_u(c+1)(2d_u+c-1)<3d_u^2/16. This proves strict positivity,
including k_u=0. Hence at least one candidate deletion strictly
decreases H while preserving F. No monotonicity for arbitrary
vertex deletion is assumed.

## 3. The degree-gap candidate set exists

If |U|>cT_c, counting its nonempty hub neighborhoods shows that
some hub has degree greater than T_c. Of the c disjoint intervals
(T_i,T_{i+1}], at least one contains no hub degree, since this
high hub occupies none. With that interval fixed, S={d>T_{i+1}}
is nonempty and every hub outside S has degree at most T_i.

The vertices of U excluded from X are precisely those having at
least one neighbor outside S. There are at most cT_i such vertices,
by incidence counting; double-counting only strengthens that upper
bound. For u in S, at most q-1 neighbors are in W and at most
cT_i neighbors are in U outside X. Thus

    k_u<=q-1+cT_i,
    d_u>T_{i+1}=16(c+1)(q+cT_i+1)
                 >=16(c+1)(k_u+1).

In particular d_u>k_u, so every u in S has a candidate neighbor.
Conversely X has no neighbors outside S by definition. Therefore X
is nonempty, its active hubs are exactly S, and the previous averaging
lemma applies. It is not necessary to count the 2^c possible exact
neighborhood types; the degree gap already supplies the required set.

Every iteration deletes one unprotected vertex and retains the same
core and cover. Recomputing current degrees and applying the same
fixed thresholds is legitimate at each iteration. The finite vertex
count strictly decreases, so the iteration terminates with
|U|<=cT_c and the promised weak harmonic inequality. If c=0,
there are no nonisolated outside vertices and no recurrence is needed.

## 4. Closed recurrence and finite reduction

With A=16c(c+1), the recurrence is
T_(i+1)=A T_i+16(c+1)(q+1), T_0=q+1. Its exact geometric
solution at i=c is the displayed formula in the source. The ratio
16(c+1)/(A-1) is at most 32/31 for c>=1, and hence

    T_c<3(q+1)A^c.

This gives q+3c(q+1)[16c(c+1)]^c; using c<=q gives B(q).
B is increasing on positive integers. The zero-edge case, q=0,
is handled separately and does not require evaluating this formula.

If a graph with 2F<=Q violates H>=sqrt(8F)-31/8, its compressed
induced representative has the same F and no larger H, so it also
violates that bound and has at most B(Q) vertices. This proves the
finite counterexample reduction. It does not claim that all original
bounded-mass graphs themselves form a finite class.

Combining with the independently audited eventual theorem at
F_0=16*10000^4, Q=2F_0 safely covers the remaining F<F_0 range.
There are finitely many simple graphs on at most B(Q) vertices,
but their number is beyond a practical exhaustive check and none
has been enumerated here. Finiteness alone does not prove the conjecture.

Finally H>=1 for any graph with an edge follows by summing the
maximum-degree vertex's incident edge weights, each at least 1/D.
For F<=5/2, sqrt(8F)<=sqrt(20)<39/8, so H>sqrt(8F)-31/8.
The edgeless case also satisfies the proposed inequality strictly.
The stated small-mass consequence is therefore valid.

No blocking issue was found at the accepted source hash, which was
checked again after completing the audit.
