# Independent audit of the weighted-core conditional harmonic theorem

Reviewed source: `research/overnight-harmonic-universal-route.md`.

Accepted SHA-256:
`5cb945485a9e3666ca91a26d105a486e7eaaf8d70db9a318d45605f38dc05345`.

**PASS as a conditional theorem.** If A has b>=3 vertices, every
original degree in A is at least 4b^2, and the maximum internal
degree in B=V\A is at most b^2, the source proves

    H > sqrt(8F)-31/8.

The constant is least possible over this degree-defined class. The
proof does not show that an arbitrary graph, or every graph with a
large additive deficit, admits such A. No universal 31/8 theorem,
extremal classification, or novelty certification follows.

This audit independently reconstructs the used/unused decomposition,
zero-mass branch, original-degree external charge, coefficient product,
and sharpness. No numerical process, query, diagnostic, source/core
edit, or publication was performed. It is an AI audit, not formal
verification or external human peer review.

## 1. Weighted core and unused fractional edge weights

Every vertex in B has original degree at most b+Delta. For any
feasible fractional matching z supported on E(B), its edge weights
are at most one. Thus E=m-P=sum_(E(B))(1-z_e)>=0 exactly; this
quantity does not assume integrality or a perfect matching.

For P>0, weighted Cauchy gives used harmonic contribution at least
P^2/T, where T=(1/2)sum ell_v d_v. Splitting original degrees into
internal and A-neighbor parts gives

    T <= m+bP=(b+1)P+E.

The internal part is at most m because ell_v<=1, and the external
part is at most bP because the total retained load is 2P.
These inequalities have the correct direction for replacing T in
the denominator. Positive matching mass ensures T>0 and a
positively weighted internal edge.

Every core edge has full harmonic weight at least 1/(b+Delta).
Its unused coefficient is exactly 1-z_e. Consequently the two
contributions combine to

    H_B >= P/(b+1+E/P)+E/(b+Delta).

Subtracting P/(b+1) produces exactly the bracket in equation (2).
Under Delta<=b^2, its lower bound is

    1/[b(b+1)]-1/(b+1)^2=1/[b(b+1)^2].

Thus the claimed positive E surplus is valid. When P=0, the
separate estimate H_B>=m/(b+Delta), with E=m, proves the same
weakened bound directly and divides by neither P nor E. This also
covers an empty B, for which m=E=0 and the stated Delta convention
is harmless. The weaker condition Delta<=b^2+b+1 gives a
nonnegative bracket as claimed.

## 2. External original-degree charge and internal-hub credit

The reciprocal estimate

    1/(x+t)>=1/x-t/x^2

holds for x>0,t>=0; its difference is t^2/[x^2(x+t)]>=0.
For u in A, applying it to every cross edge gives its exact leading
count 2(d_u-r_u)/d_u. Moreover

    sum_(v in N(u) intersect B) d_v
       <= b(d_u-r_u)+2m <= b d_u+2m.

Here each B vertex has at most b A-neighbors, and summing internal
B degrees over a subset is at most their total 2m. Substitution
proves equation (4), using original degrees throughout.

Summing -2r_u/d_u across hubs charges each internal A-edge by
-2/d_u-2/d_v. Adding its actual harmonic contribution leaves
the loss

    2/d_u+2/d_v-2/(d_u+d_v).

Its derivative in either variable is strictly negative, so on
d_u,d_v>=L its maximum is exactly 3/L at L,L. Therefore

    H_ext >= 2b-(3m_A+2b^2)/L-4bm/L^2.

No hub-internal edge is omitted or credited twice. Since m_A<=b(b-1)/2
and L>=4b^2, the loss becomes at most
7/8-3/(8b)+m/(4b^3), proving equation (7). This is precisely
where retaining the internal harmonic credit improves the constant.

## 3. Combining the two budgets

The retained matching obtained by zeroing optimal weights touching A
has P>=F-b by summed hub capacities. With m=P+E, equations (3)
and (7) combine exactly to equation (10), with

    alpha_b=1/(b+1)-1/(4b^3),
    E coefficient=1/[b(b+1)^2]-1/(4b^3).

The latter is nonnegative for b>=1 because 4b^2>=(b+1)^2.
Alpha_b is positive as well. It is therefore valid to replace
P by F-b even if F-b is negative, and to discard the nonnegative
E contribution. This step also remains valid at P=0 because the
needed core bound was proved separately there.

Adding 31/8 and collecting the constant term gives exactly

    H+31/8 >= alpha_b F+B_b,
    B_b=2(b+1)+1/(b+1)+3/(8b)+1/(4b^2).

In particular the 1/(4b^2) term comes from subtracting alpha_b b;
there is no lost hub-capacity correction.

## 4. Product and strict inequality

The estimate 3/(8b)>=1/[3(b+1)] follows from
9(b+1)>=8b. Hence B_b>=2(b+1)+4/[3(b+1)].
Multiplication by positive alpha_b and exact common-denominator
expansion yield

    alpha_b B_b-2
      >=(5b^3-9b^2-11b-5)/[6b^3(b+1)^2].

The numerator is identically

    (b-3)(5b^2+6b+7)+16,

which is strictly positive for every integer b>=3. Thus alpha_b B_b>2.
Both AM-GM terms alpha_b F and B_b are nonnegative and in fact
positive: the high original degrees imply the graph has an edge,
so F>=1. Therefore

    H+31/8 >= 2sqrt(alpha_b B_b F) > sqrt(8F).

All strictness and denominator conditions hold at b=3. Cases b=1,2
are correctly excluded from the final sharp conditional theorem;
the earlier more general certificates retain their own stated ranges.

## 5. Sharpness and the missing universal step

The accepted private-leaf sequence has b clique hubs of degree
4b^2+b, an a=4b^2 disjoint-edge core fully joined to them, and
one private leaf per hub. Choosing those hubs as A gives L>=4b^2
and maximum internal B degree one, so every member with b>=3
satisfies the new criterion. Its exact perfect-matching and kernel
certificates give F=(a+2b)/2 and r=a+2b=2F. Its harmonic deficit
tends to 31/8. This proves least possible constant within the stated
degree-defined class, including the corresponding rank obstruction.

The class allows arbitrary B-edge patterns satisfying the maximum
internal-degree cap and arbitrary cross neighborhoods. The weighted
argument does not silently assume a disjoint-edge core or equal loads.
Conversely, it supplies no reason that all graphs have this partition.
The source's regular-graph illustration confirms that point: a
d-regular graph satisfying both requirements would force
4b^2<=d<=b^2+b, impossible for b>=1. A nonempty complement
is automatic under the proposed high-degree requirement, since
A=V would give d<=b-1 instead.

The unavailable universal dichotomy is explicitly identified rather
than assumed. The source also does not assert that arbitrary edge
deletion preserves H. Its earlier satellite example illustrates the
general danger of such monotonicity reasoning; the present proof
instead accounts for used and unused weights and actual internal-hub
contributions.

No mathematical correction is requested at the accepted source hash.
The conditional theorem, its optimal class constant, and its stated
limits pass this audit. Historical priority and the universal 31/8
question remain unresolved.
