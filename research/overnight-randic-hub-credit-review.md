# Independent adversarial audit of unused internal-edge credit

Reviewed source: `research/overnight-randic-hub-credit.md`.

Accepted SHA-256:
`0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`.

**PASS for the sharp universal asymptotic coefficient and error form:**

    R >= [3/2^(1/3)]F^(2/3)-O(F^(3/5)),

with an absolute implicit constant. The matched complete-bipartite
family in the source proves that the leading coefficient is best
possible. The explicit finite certificate (15) is also valid under
its stated bounded-ratio and threshold assumptions.

This acceptance does not establish a zero-error universal finite
coefficient, an optimal error exponent, extremal classification,
historical novelty, or publication readiness. All original-degree
payment steps were reconstructed directly rather than assuming an
induced-index transfer or a previous candidate theorem. No numerical
process, query, diagnostic, core/source edit or publication was
performed; only this report was written. This is an AI mathematical
audit, not external human peer review or formal verification.

## 1. Cross inflation is bounded with the correct sign and factor

For v in N with c_v>0, write d_v=c_v+q_v. Bounding each original
hub reciprocal by 1/sqrt(B) gives exactly

    Gamma_v <=q_v sqrt(c_v)/
       [sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))].

Since sqrt(c_v)/(sqrt(d_v)+sqrt(c_v))<=1/2, the displayed bound
Gamma_v<=q_v/(2sqrt(Bd_v)) follows. This is an upper bound on
the actual rise in the cross sum when only the N denominators are
replaced. It has no unstated neighborhood or mean-degree premise.
For c_v=0 the rise is zero; for an isolate the reciprocal term can
be omitted. These boundary cases are handled in the source.

## 2. Unused internal coefficients pay once, with the matching protected

The retained matching is supported entirely in N, and each coefficient
is in [0,1]. At v, the unused coefficients on N edges sum to
q_v-ell_v>=0. Along any such edge vw, d_w<=B, so its unused
incident contribution at v is at least
(1-z_vw)/sqrt(Bd_v). Summing incidences counts each unused edge
twice. Thus V>=(1/2)sum(q_v-ell_v)/sqrt(Bd_v) has exactly the
stated direction and factor one half.

Combining this inequality with the inflation bound gives

    sum Gamma_v<=V+(1/2)sum ell_v/sqrt(Bd_v)
                <=V+f/sqrt(B).

The last step uses d_v>=1 whenever ell_v>0 and sum ell_v=2f.
The contribution U=sum z_e/sqrt(d_ud_v) is not used as payment;
it remains separately bounded below by f^2/T. Therefore the ledger
U+V+X>=U+X_tilde-f/sqrt(B) does not double-count the matching
contribution. Vertices with no cross neighbors can waste credit but
cannot invalidate the inequality.

## 3. The remaining hub change and auxiliary bipartite bound

For a cross-edge hub u, its auxiliary bipartite degree is
a_u=d_u-d_H(u). As d_H(u)<=h-1 and d_u>B,
a_u/d_u>=1-h/B. Under delta=h/B<1 this gives the edgewise
comparison X_tilde>=sqrt(1-delta) R(cross graph), with the
correct direction. Cross edges have a_u,c_v>0, so this comparison
does not divide by zero.

For the bipartite cross graph with c edges, its adjacency radius
is the biadjacency operator norm, at most its Frobenius norm sqrt(c).
Its degree-vector Rayleigh bound and edge Cauchy inequality give
R_cross>=c/rho>=sqrt(c), for c>0. The c=0 case is immediate.
This use of a bipartite auxiliary index transfers no matching mass.
Dropping the nonnegative original H-H contribution now gives exactly
the finite paid lemma (7).

In particular the argument does not assert arbitrary monotonicity
under deleting N-internal or H-internal edges. The N denominator
rise is fully paid above, and the H denominator comparison has its
own small relative factor.

## 4. Original-volume bound and positive cross-edge scale

Zeroing an optimal matching outside L loses at most 2m/D mass by
the vertex-load bound. For its retained support, AM-GM and loads
give T<=(1/2)sum_L d_v. Counting edges incident to L gives
sum_L d_v<=c+2t. Each of the t distinct N-internal edges touching
L has one endpoint of degree at most D and the other at most B,
so its original index is at least 1/sqrt(DB). Thus
T<=c/2+R sqrt(DB) follows using original degrees throughout.
No induced matching assertion enters this estimate.

The elementary inequalities F^2<=Rm and m<=2R^2 justify the
edge scale in the bounded-ratio class. With D=F^(2/5), B=F^(4/5),
the four bounds in (11) have the correct exponents:

    matching loss O_C(F^(14/15)),
    tau<=C F^(19/15),
    delta<=4C^2 F^(-4/15),
    f/sqrt(B)<=F^(3/5).

The explicit condition F^(1/15)>=8C^2, C>=1, implies F>1,
1<=D<B and f>=F/2 before the paid lemma is normalized. Cauchy
gives T>=f^2/R>=F^(4/3)/(4C), whereas
tau<=F^(4/3)/(8C). Combining T<=c/2+tau therefore yields

    c>=F^(4/3)/(4C)>0,
    tau/c<=4C^2F^(-1/15).

This justifies T<=(c/2)(1+xi) with xi=8C^2F^(-1/15).
There is no circular assumption that cross edges already dominate.
The same condition gives xi<=1 and
delta<=4C^2/(8C^2)^4=1/(1024C^6)<=1/1024<1.
Thus all roots and denominators in the finite certificate are valid,
including at equality in the explicit threshold condition.

## 5. Scalar coefficient, all errors, and universal quantifiers

For A,B>0 the scalar minimum of Af^2/c+B sqrt(c), c>0,
is exactly [3/2^(2/3)]A^(1/3)B^(2/3)f^(2/3).
Taking A=2/(1+xi) and B=sqrt(1-delta) gives (14) and the
leading coefficient 3/2^(1/3). Replacing f by its lower bound,
delta by its upper bound, and the unpaid credit by F^(3/5) all
weaken the lower certificate in the correct directions. Hence (15)
is an actual finite inequality under its stated hypotheses.

The factors f/F and 1+xi stay in compact positive intervals; the
hub factor 1-delta is uniformly separated from zero. Their fixed
powers have bounded derivatives there. The largest relative error
is O_C(F^(-1/15)), giving O_C(F^(3/5)) after multiplication
by F^(2/3). The separate unpaid credit is already F^(3/5).
The smaller hub-relative error is included rather than silently
discarded. This proves the stated error form.

Fixing C=3 supplies one absolute constant and one absolute large-F
threshold. Graphs with R>3F^(2/3) already exceed the target leading
coefficient, because 3/2^(1/3)<3. Thus the conclusion is universal
over all graph sequences with F tending to infinity. An all-F reading
of the error form can absorb the remaining bounded F range into the
absolute constant using R>=0; F=0 is immediate. Disconnected graphs
and isolates cause no exception.

## 6. Sharpness and boundaries

For even t, the source's graph has large-part degree t+1 and small-part
degree t^3. Matching the t small vertices into the endpoints of t/2
large-part pairs and retaining all other pairs gives a perfect matching,
so F=(t^3+t)/2 by vertex capacity. Counting pair and cross edges
gives the stated exact index and R=(3/2+o(1))t^2. Therefore its
normalized limit is (3/2)2^(2/3)=3/2^(1/3), proving sharpness
of the leading coefficient. This does not assert a new construction.

The previous relaxed scalar optimum with positive internal-hub
fraction is not used or contradicted. The present threshold and
paid comparison avoid that relaxation, while explicitly retaining
its denominator costs. No actual saturation sequence for the older
weaker coefficient was needed. The finite zero-error question and
literature-priority question remain separate.

No blocking issue was found at the accepted source hash, checked
again after completion of the audit.
