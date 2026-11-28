# Independent audit of the sharp universal asymptotic harmonic deficit

Reviewed source: `research/overnight-harmonic-effective-cross-volume.md`.

Accepted SHA-256:
`5ebd4063ecac0518df8eda10cd4bbf308abca2349e673250beb58acd626ea215`.

**PASS for the stated universal asymptotic theorem:** uniformly over
finite simple graphs as F tends to infinity,

    limsup [sqrt(8F)-H] <=31/8.

The previously verified private-leaf sequence has deficit tending to
31/8, so this asymptotic additive constant is optimal. The proof does
not establish the finite all-graph inequality with error 31/8, an
effective convergence rate, an extremal classification, or novelty.

This audit independently reconstructs the scale-stability and exceptional
hub arguments, rather than treating the preceding conditional 31/8
theorem as universally applicable. No numerical process, query,
diagnostic, source/core edit, or publication was performed. Acceptance
is an AI mathematical audit, not formal verification or human peer review.

## 1. Exact input premises and absence of circularity

The greedy degree-selection estimates and the count-dependent lower
bound (8) are the previously audited 13/2 argument. For terminal
b>=6 the selected ORIGINAL degrees are at least
L_b=b^2-6b+6, and the complement satisfies
Delta<=b^2-4b. The stronger 4b^2 minimum-degree premise from
the earlier conditional theorem is not assumed.

Removing optimal matching weights touching A loses at most b mass,
so F-b<=P<=F. Every z_e<=1, hence E=m-P>=0 is exactly unused
edge coefficient mass. With positive P, the reciprocal Cauchy factor
is at most m+Pw, where

    w=(1/(2P))sum_(v in B) ell_v d_A(v).

The used/unused estimate (4) consequently follows with original
degrees. Since w<=b, its weakened form (5) follows by the same
subtraction as in the accepted input. The nonnegative correction in
(5) is justified by b+Delta<=(b^2-3b)<(b+1)^2. At P=0 the
needed weaker H_B>=P/(b+1)=0 uses no denominator in P.

The individual-degree external charge (6) is also preserved exactly:
cross Taylor loss, actual internal-hub harmonic credit, and the
kernel K account for every edge meeting A. No recomputed hub degree
or unproved deletion monotonicity enters it.

## 2. Nonnegative-deficit sequences force the leading scale

Take any sequence with F->infinity and H<=sqrt(8F). If its greedy
counts had a bounded subsequence b<=M, the accepted estimate
H>=(F-M)/M^2 would contradict this square-root upper bound.
Therefore b tends to infinity, not merely along a chosen subsequence.
The explicit count-dependent certificate applies eventually.

Set x=sqrt(F)/b. Dividing that certificate by b yields exactly

    (b alpha_b)x^2+2-K_b/b-alpha_b <=sqrt(8)x.

Because b alpha_b tends to one, the positive quadratic coefficient
is bounded away from zero and the remaining constant is bounded;
this inequality bounds x from above. Every convergent subsequence
then has a nonnegative limit satisfying
x_*^2+2<=sqrt(8)x_*, whose only solution is sqrt(2).
Compactness and uniqueness of that possible limit imply

    F/b^2->2.

The retained mass differs from F by at most b, giving P/b^2->2
and in particular P>0 eventually. Squeezing H/b between the exact
lower certificate and sqrt(8F)/b gives H/b->4. None of these
steps assumes a bound on E or the desired 31/8 conclusion.

## 3. Boundedness precedes normalized equality stability

The unused contribution alone is at least E/(b+Delta). Since
H=O(b) and b+Delta<=b^2-3b, it follows that E=O(b^3).
Together with P~2b^2, this gives m=O(b^3). The coarse external
charge is thus H_ext>=2b-O(1), because its m term is
4bm/L_b^2=O(1). Consequently limsup H_B/b<=2.

Now v=w/b lies in [0,1], and e=E/(Pb) is bounded by the
already proved estimates. The normalized full split is exactly

    H_B/b >= (P/b^2)/(1/b+v+e)
                  +(P/b^2)e/(1-3/b).

In particular the unused term is not dropped during this stability
step. On a convergent subsequence of (v,e), a zero value of v_*+e_*
would make the first term diverge, contradicting the bound on H_B/b.
Passing to the limit is therefore legitimate and gives

    1/(v_*+e_*)+e_* <=1.

Since v_*<=1, its left side is at least

    1/(1+e_*)+e_*=1+e_*^2/(1+e_*).

Thus e_*=0, and the remaining inequality forces v_*=1. Every
convergent subsequence has the same limit; boundedness therefore
proves w/b->1 and E=o(b^3) for the full sequence. Since P=O(b^2),
also m=P+E=o(b^3). There is no interchange of an unbounded
quantity with a limit in this argument.

## 4. Saturated effective volume controls the ORIGINAL hub degrees

The decomposition w=sum_(u in A)c_u is exact by reversing the
incidence sum. Each c_u is at most one because the total retained
load is 2P, and is at most d_u/(2P) because each neighboring
load is at most one. Consequently, for any fixed 0<eta<1, every
hub with d_u<(1-eta)2P contributes more than eta to b-w.
Their number is at most (b-w)/eta=o(b).

Thus all but o(b) hubs have ORIGINAL degree at least (1-eta)2P,
with 2P~4b^2. The exceptional hubs still have original degree
at least L_b~b^2 from the greedy argument. This fallback bound
is crucial; the proof does not drop or reclassify exceptional vertices.

## 5. Every exceptional-hub loss is negligible

For fixed eta, the good hubs contribute at most
b^2/[(1-eta)2P] to b sum 1/d_u, and the bad hubs contribute
at most b*o(b)/L_b=o(1). Hence

    limsup 2b sum_(u in A)1/d_u <=1/[2(1-eta)].

Letting eta decrease to zero after the graph limit gives at most 1/2.

The kernel K is decreasing in both positive arguments. A good-good
edge has kernel at most 3/[(1-eta)2P], and there are at most
b(b-1)/2 of them. Their kernel sum has limsup at most
3/[8(1-eta)]. Edges with at least one bad endpoint number at
most b*o(b)=o(b^2); every such kernel is at most 3/L_b=O(b^-2).
Their entire contribution is therefore o(1), including edges
between bad hubs. Letting eta decrease to zero gives total limsup
at most 3/8.

Finally,

    4m sum_(u in A)1/d_u^2 <=4mb/L_b^2=o(1)

uses the strengthened m=o(b^3), not just the earlier O(b^3).
Substitution into the exact external charge proves

    H_ext>=2b-7/8-o(1)

along the entire nonnegative-deficit sequence. The order of the fixed
eta estimates and subsequent eta->0 step is valid; no uniform
bad-hub estimate in eta was assumed.

## 6. Final constant and uniform graph quantifiers

Combining H_B>=P/(b+1), P>=F-b, and the improved external
charge gives exactly

    H >= F/(b+1)+2(b+1)-31/8+1/(b+1)-o(1).

The constant collection is correct: subtracting b/(b+1) loses
one, changing 2b to 2(b+1) loses two, and the external loss is
7/8; their sum is 31/8. AM-GM on F/(b+1)+2(b+1) gives
sqrt(8F). Dropping the positive 1/(b+1) therefore proves the
claimed asymptotic bound on every sequence with nonnegative deficit.

If uniformity over all graphs failed, one fixed positive tolerance
would admit violating graphs with F arbitrarily large. Selecting
them along F->infinity gives a positive-deficit sequence to which
the whole argument applies, a contradiction. Negative-deficit graphs
already satisfy the positive additive bound. This proves the exact
uniform quantifiers in the statement, without an unstated partition
existence assumption.

## 7. Sharpness and remaining finite boundary

The inherited private-leaf sequence has a=4b^2, F=a/2+b, and
the displayed four-term exact H formula. Its expansion is
H=4b-23/8+O(1/b), while sqrt(8F)=4b+1+O(1/b).
Thus its deficit tends to 31/8 and supplies the matching lower
asymptotic obstruction. Its previously verified kernel certificate
also gives full rank r=2F, if a rank consequence is separately drawn.

The upper proof contains uncontrolled o(1) terms and two limiting
stability arguments. They cannot be removed to obtain a finite
universal 31/8 inequality, and the source does not do so. No
effective convergence rate or characterization of all near-extremal
graphs is proved. No mathematical correction is requested at the
accepted hash; the sharp universal **asymptotic** statement passes
this independent reconstruction.
