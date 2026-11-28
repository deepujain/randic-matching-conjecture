# Independent second audit of sharp Randić remainder and stability

Reviewed source: `research/overnight-randic-sharp-stability.md`.

Accepted SHA-256:
`64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`.

**PASS for the improved O(F^(4/7)) remainder, finite certificate (10),
and the separately stated structural necessities (12)-(18).** The
remainder is uniform with an absolute implicit constant. The structural
statements require an actual sequence attaining the sharp leading
coefficient; they are not consequences for every bounded-ratio graph.
The matrix conclusion concerns only the specified original cross-edge
biadjacency matrix and gives relative Frobenius rank-one approximation,
not a complete-bipartite edit-distance or full-graph classification.

The new proof and equality implications were reconstructed directly.
The accepted paid-ledger input remains at SHA-256
`0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`.
No numerical process, query, diagnostic, source/core edit or publication
was performed; only this report was written. This is an AI mathematical
audit, not formal verification, external human peer review or novelty
certification.

## 1. Relative credit and improved finite remainder

Regrouping the endpoint credit by retained edges gives exactly

    epsilon=sum_(uv) [z_uv/sqrt(d_ud_v)]
                      (sqrt(d_u)+sqrt(d_v))/(2sqrt(B)).

Both endpoints on every retained edge have original degree at most D,
so the multiplier is at most sqrt(D/B). Thus epsilon<=eta U;
there is no factor-two loss, omitted load, or assumed degree floor.
Since eta<1, the original paid ledger gives
R>=(1-eta)U+X_tilde and hence the stated finite certificate with
U>=f^2/T. The used contribution is reduced once rather than
counted as free payment a second time.

For D=F^(3/7), B=F^(5/7), the matching loss, tau, delta
and eta have exponents 19/21, 26/21, -2/21 and -3/21
respectively, exactly as stated. The condition F^(2/21)>=8C^2
implies F>1, f>=F/2, delta<=1/2 and eta<1 before any such
division or square root is used. The original-degree edge scale is
valid under R<=C F^(2/3). Cauchy gives T>=f^2/R; comparison
with tau and T<=c/2+tau then proves the positive c scale and
tau/c bound. This avoids assuming the necessary cross scale in
advance.

The scalar minimization gives the displayed factors
[(1-eta)(1-delta)/(1+xi)]^(1/3) f^(2/3) with coefficient
3/2^(1/3). All monotone substitutions in (10) weaken this
positive expression in the correct direction. The normalized f factor
and 1-delta are at least one half, 1+xi<=2, and 1-eta is also
uniformly separated from zero under the explicit threshold. Therefore
the fixed-power derivative estimate is valid on compact positive
intervals. Its largest relative error is O_C(F^(-2/21)), giving
F^(2/3-2/21)=F^(4/7). The smaller eta error is included.

Fixing C=3 yields one absolute constant and threshold; the complementary
class R>3F^(2/3) already exceeds the leading term. The remaining
bounded F range can be absorbed into an all-F error constant using
R>=0 if desired. Nothing in this step asserts a zero-error finite
sharp inequality or an optimal remainder exponent.

## 2. Cross scale and equality of the used matching estimates

For a sharp-leading-coefficient sequence, x=c/F^(4/3) lies in a
compact positive interval by the finite scale estimates. The normalized
certificate implies K_*>=2/x_*+sqrt(x_*) at every accumulation
point. This scalar function has unique global minimum K_*=3/2^(1/3)
at x_*=2^(4/3). Thus the entire sequence has the limit (12),
not merely a selected subsequence.

The stronger inequality retaining U gives its upper normalized limit
at most K_*-2^(2/3)=2^(-1/3). The lower bound U>=f^2/T
and upper bound T<=c(1+xi)/2 give the reverse limit. Conversely
T>=f^2/U gives the required lower limit for T, matching its
upper limit. Since f/F tends to one, all four conclusions in (13)
follow, including TU/f^2->1. They do not assume Cauchy equality
as an unexplained equality-case premise.

## 3. Original degree volume and matching endpoint concentration

The chain 2T<=W<=D_L<=c+2tau is valid in original degrees.
The first is edgewise AM-GM summed with the retained coefficients;
the second uses loads at most one; the third is the original edge
count estimate. Since 2T~c and tau=o(c), both nonnegative gaps
D_L-W and W-2T are o(F^(4/3)). This proves (14).
Also D_L-e(L,H) counts only L-N incidences and is at most
2tau, so almost all cross edges meet L. These are weighted-volume
or edge-count statements, not pointwise saturation of every low vertex.

For probability weights p_e=z_e/f and mu=T/f, direct expansion
gives

    E_p[(sqrt(a_e/mu)-sqrt(mu/a_e))^2]
       =1+mu(U/f)-2=TU/f^2-1.

Thus (15) has the correct constant. The nonnegative scalar function
y+1/y-2 is bounded away from zero outside any fixed neighborhood
of one, so a_e/mu tends to one in matching-weight probability.
Likewise summing (sqrt(d_u)-sqrt(d_v))^2 over retained edges
gives W-2T, proving the normalization in (16) exactly.

Writing X=sqrt(d_u/mu), Y=sqrt(d_v/mu), the two conclusions
are XY->1 and (X-Y)^2->0 in probability. They imply X,Y->1
and hence each endpoint degree divided by mu tends to one. Since
mu~2^(1/3)F^(1/3), this yields precisely the fixed-epsilon degree
window stated in the source and retained exceptional matching mass o(F).
No assertion about the count of exceptional edges or vertices follows
without their weights.

The matching removed in forming L loses at most
2m/D=O(F^(19/21))=o(F) mass. Adding this discarded mass back
proves the same o(F) exception statement for the original chosen
optimal fractional matching. The argument holds for any choice of
optimum: the loss bounds and squeezes have no special half-integral
or integral support assumption. It does not say every individual
edge appearing in some optimum has concentrated degree.

## 4. Paid spectral squeeze and precise rank-one scope

The original ledger identity is
R=U+X_tilde+(V-Gamma)+R_HH, and V-Gamma>=-epsilon
with epsilon<=eta U=o(F^(2/3)). Therefore

    X_tilde<=R-U+epsilon,
    X_tilde>=sqrt(1-delta) R_B
                         >=sqrt(1-delta)sqrt(c).

The previously established limits squeeze X_tilde/sqrt(c) and
R_B/sqrt(c) to one. In particular possible negative payment residual
is bounded explicitly and cannot invalidate the upper squeeze.

For the original cross biadjacency matrix M, its largest singular
value sigma_1 satisfies sigma_1<=sqrt(c), whereas the bipartite
index estimate gives R_B>=c/sigma_1. Thus
1<=sqrt(c)/sigma_1<=R_B/sqrt(c)->1, proving
sigma_1^2/c->1. For leading unit singular vectors the exact squared
Frobenius error is c-sigma_1^2, so (18) follows.

This is a normalized best rank-one matrix approximation with real
entries; it is not the statement that M has literal rank one,
that its underlying graph differs from one complete bipartite graph
by o(c) edges, or that the full original adjacency matrix has this
structure. Those stronger structural claims need additional argument.
The source correctly does not promote them, and no unpaid induced-index
comparison is used in deriving the accepted conclusion.

No blocking issue was found at the accepted hash, checked again after
completion of the audit. The remainder, endpoint concentration and
cross-matrix necessity are accepted with the separate hypotheses and
limits stated above.
