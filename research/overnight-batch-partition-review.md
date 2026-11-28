# Independent audit of soft batch selection and conditional rounding

Reviewed source: `research/overnight-batch-partition.md`.

Accepted SHA-256:
`ef276e25b7b605a2e64aeb8009904d946696683c07811ef04361ade6afae1ec2`.

**PASS with the source's conditional scope.** The continuous minimum,
soft scale estimates, necessary one-sided batch balance, finite
independent-rounding factor, and conditional hard-selection theorem
are valid. The source does not prove that a suitable minimum has the
weighted structural budgets or divergent positive expected-degree
floor. Those missing existence hypotheses remain essential.

This audit independently reconstructs the variational and probabilistic
steps. No numerical process, query, diagnostic, source/core edit, or
publication was performed. It is an AI mathematical audit, not formal
verification, historical novelty certification or human peer review.

## 1. Boundary continuity and minimum

For an edge uv, D_u>=x_v and D_v>=x_u. Its soft contribution is
therefore at most sqrt(x_u x_v), and is continuous wherever the
numerator is positive. As either endpoint weight tends to zero,
that upper bound tends to zero, so extending its value by zero gives
continuity at every remaining boundary, including zero denominators.
The finite sum is continuous on the compact cube with fixed protected
coordinates and attains a global minimum.

The all-ones point is feasible, proving the minimum is at most R.
There is no claim that the functional is convex, that a local minimum
suffices, or that this global minimum can be efficiently computed.

## 2. Both soft scale estimates

Positive z-support has both endpoints protected at x=1. Thus
z_uv<=x_u x_v on every edge, and fractional load ell_v<=x_v
at every vertex. Cauchy on the retained matching gives f^2 bounded
by a first factor at most R_x and a second factor

    sum z_uv sqrt(D_u D_v)
      <=(1/2)sum_v ell_v D_v
      <=(1/2)sum_v x_v D_v=m_x.

This proves f^2<=R_x m_x. Every denominator on positive matching
support is positive because its adjacent protected endpoint has
weight one. Positive f also ensures m_x>0.

For B_x with entries A_uv sqrt(x_u x_v), the vector
y_v=sqrt(x_v D_v) has norm squared 2m_x and quadratic form
2S_x, exactly as stated. Rayleigh gives S_x<=m_x rho(B_x).
The symmetric nonnegative matrix has spectral-radius square at most
tr(B_x^2)=2m_x. Edgewise Cauchy gives m_x^2<=R_x S_x.
Cancelling positive m_x therefore yields R_x>=sqrt(m_x/2).
This verifies m_x<=2R_x^2 without identifying the functional with
a different edge-weighted Randić normalization.

Together these bounds imply m_x=Theta(F^(4/3)) whenever f~F and
R_x<=C F^(2/3), with constants depending only on fixed C.

## 3. Direction and coefficient of the batch derivative

Scaling all x_v in an unprotected batch S by s<=1 is feasible.
For its objective g(s), global minimality at s=1 implies
g(s)>=g(1) for s<1; dividing by s-1<0 gives g'_-(1)<=0.
The sign in the source is correct.

Numerator differentiation counts an internal S-edge twice and a
cross edge once, hence gives sum_(v in S)r_v. Denominator
differentiation at v contributes -p_v(S)/2, giving total

    g'_-(1)=sum_(v in S)r_v-(1/2)sum_v r_v p_v(S).

Positive-numerator terms have positive denominators in a neighborhood
of s=1, and zero-weight terms remain identically zero under this
scaling. The derivative needs no uniform degree floor. This proves
equation (3) for every batch, including boundary coordinates.

Writing a=sum_(v in S)r_v and c=sum_(v outside S)r_v p_v(S),
equation (3) gives 2a<=sum_(v in S)r_v p_v(S)+c<=a+c.
Thus a<=c. Since a=2R_x(E(S))+R_x(E(S,V\S)), equation (4)
has exactly the right factor and direction.

Both stated finite consequences follow. A component disjoint from
the protected set has zero outside influence and thus no positive
soft edge contribution at a minimum; setting all its coordinates to
zero leaves the rest unchanged. For the entire unprotected set W,
bounding outside influence by sum_(v in P)r_v cancels the cross
contribution and gives R_x(E(W))<=R_x(E(P)). This remains an
index comparison, not an internal-edge-count statement.

## 4. Conditional Bernoulli reciprocal estimate

Conditioning on both endpoints of an edge uv being admitted has
positive probability whenever x_u x_v>0. All other vertex indicators
remain independent Bernoulli variables. The recomputed degree of u
is 1+T_u, with mean of T_u equal to D_u-x_v>=D_u-1>0.

The identity 1/(1+k)=integral_0^1 t^k dt, independence within
T_u, and 1-p+pt<=exp(-p(1-t)) give

    E[1/(1+T_u)] <=(1-exp(-mu_u))/mu_u
                   <=1/mu_u <=1/(D_u-1).

The same holds at v. Although the two degrees can share random
neighbors, ordinary Cauchy applies to their reciprocal square roots
without any independence between those degrees. This gives the
conditional edge-weight bound in the source.

Multiplying by x_u x_v and summing edges is legitimate by linearity
of expectation. The ratio to each original soft weight is at most

    sqrt([D_u/(D_u-1)][D_v/(D_v-1)])<=L/(L-1).

Consequently E[R(G_X)]<=[L/(L-1)]R_x. Isolated sampled vertices
have no edge contribution, so they do not require reciprocal degrees
or a separate concentration event.

## 5. Positive-probability intersection

The defined tau is positive because L^-1/4>0, and all three terms
tend to zero under the four conditional hypotheses. Markov bounds
the two count bad events by tau each. When an expectation is zero,
the corresponding nonnegative count is zero almost surely, as the
source explicitly handles.

The expected-index bound ensures probability at least
4tau/(1+4tau) of the stated index event. This exceeds 2tau whenever
0<tau<1/4. Subtracting the two bad-event probabilities therefore
leaves a strictly positive intersection for sufficiently large graphs.
No independence of the three events is assumed.

On that intersection, the hub count is at most tau^3 F and the
internal-edge count at most tau^3 m_x, directly from the fourth-power
choices in tau. The index is at most
(1+4tau)[L/(L-1)]R_x=(1+o(1))R_x.

## 6. Matching preservation and the necessary edge-scale comparison

Protected endpoints are admitted with probability one, so z survives
deterministically with its feasible weights. Thus f<=F(G')<=F by
extension by zero, and F(G')~F.

The ordinary matching Cauchy bound gives f^2<=R(G')m(G'). Combining
R(G')<=(1+o(1))R_x with m_x<=2R_x^2 yields exactly

    m(G')/m_x >= f^2/[2(1+o(1))R_x^3].

Since R_x<=R<=C F^(2/3) and f/F tends to one, this lower bound
stays strictly away from zero. Therefore tau^3 m_x=o(m(G')),
which is the required hard internal-edge fraction, not merely a
bound relative to an unrelated soft scale. The hard hub count is
o(F(G')) as well.

The original edge bound m(G)<=2R^2 and inclusion G' subset G
supply the upper hard edge scale, while the retained matching supplies
the lower one. Both hard and soft edge scales consequently have
order F^(4/3). No simultaneous degree concentration or edge-count
concentration was hidden in this step.

## Disposition

No mathematical correction is requested at the accepted source hash.
The finite tools and conditional bridge establish every claimed hard
conclusion once the four soft hypotheses hold. Minimization supplies
only the index comparison and protected matching retention. It does
not yet supply weighted hub mass o(F), internal-edge mass o(m_x),
or a positive expected-degree floor tending to infinity. Applying the
sharp structural theorem universally still requires those independent
existence results; this audit does not assume them.
