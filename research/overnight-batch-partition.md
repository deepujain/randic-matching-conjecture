# A soft batch-selection functional and a conditional rounding theorem

Written 28 November 2026. Bounded symbolic exploration only. No numerical
process, enumeration, literature query, core edit, publication, or spawning.
This report needs independent mathematical review before integration.

Inputs include the audited local-payment report at SHA-256
`1993f7da032dfd6504eb53fd43cce7572fd3317af7a9cdb69cbd6ba0ebe05628`
and the adaptive-admission report at
`2ebce8dea9caff3eed0c106d339fbf68d0204ba9be25a5582b1f04b4d615aab4`.
Their failed hard local rules are not reused as global hypotheses.

## Outcome

Two positive finite tools replace another pointwise rejection rule:

1. A continuous vertex-admission relaxation has a global minimum no
   larger than the original Randić index while protecting a specified
   feasible matching. Every unprotected batch at such a minimum obeys
   an exact weighted influence-balance inequality.
2. Independent rounding satisfies an explicit expectation bound. If
   every positive-weight vertex has expected degree at least L>1,
   then the expected ordinary index after rounding is at most
   L/(L-1) times the soft functional. No log n condition, simultaneous
   degree concentration, or independence of the two endpoint degrees
   is required.

Together these give an induced structural selection with F'~F,
R'<=(1+o(1))R, sublinear hubs, and negligible internal-edge fraction
**provided** a soft solution has the corresponding weighted structural
budgets and its positive expected degrees tend to infinity.

The remaining existence problem is substantial. Minimization alone is
not proved to force either the weighted structural partition or this
degree floor. Thus this is a conditional reduction and a finite batch
optimality lemma, not the unrestricted sharp-constant theorem.

## 1. Definitions and protected matching

Let G be a finite simple graph. Fix a feasible fractional matching z
of mass f>0, and let P contain every endpoint of an edge with z_e>0.
For vertex admission weights x_v in [0,1], impose x_v=1 on P. Define

    D_v=sum_{u adjacent v} x_u,
    m_x=sum_{uv in E} x_u x_v,
    R_x=sum_{uv in E} x_u x_v/sqrt(D_u D_v).                  (1)

Terms with x_u x_v=0 are zero. Positive-numerator terms have positive
denominators. This is a vertex-measure functional. It is deliberately
not identified with the usual normalized index of a graph whose edge
weights are x_u x_v; that different construction has different degrees.

When x is a zero-one vector, (1) is exactly the ordinary Randić index
of the induced graph on its admitted vertices. When all x_v=1 it is
the original index R. Keeping P fixed ensures that every rounded graph
retains all edges needed by z, with their original feasible weights.

### Existence of a minimum

For any edge, D_u>=x_v and D_v>=x_u. Its term in R_x is therefore
at most sqrt(x_u x_v). It extends continuously by zero to a boundary
where either endpoint weight vanishes. Thus R_x is continuous on the
compact feasible cube, and has a global minimum. The all-ones vector
is feasible, so its minimum is at most R. No claim about how to compute
this possibly nonconvex minimum is made.

## 2. Two soft scale bounds

These statements hold for every feasible x, not just a minimizer:

    f^2 <= R_x m_x,
    m_x <= 2R_x^2.                                          (2)

For the first, all supported matching endpoints have x=1. Hence
z_uv<=x_u x_v on every edge, and the fractional load at each vertex
is at most x_v. Weighted Cauchy gives

    f^2 <= (sum z_uv/sqrt(D_u D_v))
            (sum z_uv sqrt(D_u D_v)).

The first factor is at most R_x. By AM-GM and the load bound, the
second is at most (1/2)sum_v x_v D_v=m_x.

For the second bound let B_x have entries A_uv sqrt(x_u x_v), where
A is ordinary adjacency, and put
S_x=sum x_u x_v sqrt(D_u D_v). The Rayleigh vector with entries
sqrt(x_v D_v) has squared norm 2m_x and quadratic form 2S_x. Thus
S_x<=m_x rho(B_x). Moreover tr(B_x^2)=2m_x, so rho(B_x)^2<=2m_x.
Cauchy on edge weights x_u x_v gives m_x^2<=R_x S_x. Combining
proves R_x>=sqrt(m_x/2), equivalently the second part of (2).

The positive protected mass implies m_x>0, so these divisions are safe.
Consequently, in a sequence with f~F and R_x<=C F^(2/3),

    m_x=Theta(F^(4/3)).

## 3. Exact global batch balance at a minimum

Let x minimize R_x subject only to the protected weights. Define its
incident soft contribution and weighted neighbor fraction by

    r_v=sum_{u adjacent v} x_u x_v/sqrt(D_u D_v),
    p_v(S)=sum_{u in S, u adjacent v}x_u/D_v

when D_v>0; use p_v(S)=0 if D_v=0, in which case r_v=0.
For every batch S disjoint from P,

    sum_{v in S}r_v <= (1/2)sum_v r_v p_v(S).                  (3)

To prove it, multiply every x_v in S by a common s<=1. This is a
feasible one-sided variation. At s=1 the left derivative of R_x
as a function of s is nonpositive, since s=1 is a minimum relative
to smaller s. Differentiating the numerators and denominators of
the positive-edge terms gives exactly

    derivative = sum_{v in S}r_v
                 -(1/2)sum_v r_v p_v(S).

Zero-weight edges remain zero under this variation. Positive terms
have positive denominators for s near one, so the differentiation
does not require a global expected-degree floor.

Since 0<=p_v(S)<=1, (3) also implies

    2R_x(E(S))+R_x(E(S,V minus S))
        <=sum_{v outside S}r_v p_v(S).                       (4)

The notation R_x of an edge class means its contribution to (1),
with all D_v kept at their full soft values. The right side measures
the batch's weighted influence on degrees outside it. It is neither
an initial discarded budget nor a final discarded budget, and no
substitution of either kind is made.

Two finite consequences illustrate its scope:

- An original component disjoint from P cannot have positive soft
  edge mass at a minimum: take S to be that component in (4).
  Its outside influence is zero. One may set the entire component
  to zero without affecting protected matching mass or the minimum.
- For the full unprotected set W=V minus P, (4) and p_v(W)<=1 give
  R_x(E(W))<=R_x(E(P)). This is an index-contribution comparison;
  it does not assert the analogous internal-edge-count inequality.

The first observation automatically removes disconnected clique padding
without harming z. The second does not force the desired small
internal-edge fraction. No stationary-point sufficiency or convergence
claim is attached to these necessary optimality conditions.

## 4. Finite independent-rounding bound

Assume that every v with x_v>0 has D_v>=L>1. Admit vertices
independently with probabilities x_v, and call the induced graph G_X.
Then

    E[R(G_X)] <= [L/(L-1)] R_x.                              (5)

For an original edge uv with x_u x_v>0, condition on both endpoints
being admitted. The resulting degree of u is 1+T_u, where T_u is
a sum of independent Bernoulli variables with mean

    mu_u=D_u-x_v>=D_u-1>0.

For any such sum T, the integral identity and 1-p+pt<=exp(-p(1-t))
give

    E[1/(1+T)]
      =integral_0^1 product_j(1-p_j+p_j t) dt
      <=(1-exp(-mu))/mu
      <=1/mu.

Thus E[1/d'_u | u,v admitted]<=1/(D_u-1), and similarly for v.
The two degrees can be dependent because their neighborhoods overlap.
Cauchy on their reciprocal square roots nevertheless gives

    E[1/sqrt(d'_u d'_v) | u,v admitted]
      <=1/sqrt((D_u-1)(D_v-1)).

Multiplying by x_u x_v and summing edges proves (5), since
D/(D-1)<=L/(L-1) for D>=L. Every selected edge has positive
recomputed endpoint degrees, and isolated selected vertices contribute
zero to R. This is a direct expectation bound, not a claim that all
sampled degrees are simultaneously close to their expectations.

## 5. Conditional hard structural-selection theorem

Consider a sequence of original graphs with F tending to infinity and
R<=C F^(2/3), for fixed C. Suppose there are:

1. Protected feasible matchings of masses f~F.
2. Feasible vertex weights with R_x<=R.
3. Partitions V=A union B for which

       h_x=sum_{v in A}x_v=o(F),
       q_x=sum_{uv internal to A or B}x_u x_v=o(m_x).

4. A lower bound L->infinity on D_v for every x_v>0.

Then there is an induced graph G' with partition A',B' satisfying

    F(G')~F, R(G')<=(1+o(1))R,
    |A'|=o(F(G')),
    e(A')+e(B')=o(m(G')).                                  (6)

Here is a positive-probability proof, including the joins between the
separate objectives. Independently round x, so the expected selected
hub count is h_x and expected selected internal-edge count is q_x.
Let

    tau=max{L^(-1/4),(h_x/F)^(1/4),(q_x/m_x)^(1/4)}.

It tends to zero and is positive. Markov gives bad-event probabilities
at most tau for exceeding h_x/tau hubs and q_x/tau internal edges,
respectively. If either expectation is zero its bad event has probability
zero instead. By (5), the probability of satisfying

    R(G_X)<=(1+4tau)[L/(L-1)]R_x

is at least 4tau/(1+4tau). For sufficiently small tau this exceeds
2tau, so all three events hold for at least one realization. Its hub
count is at most tau^3 F and internal-edge count at most tau^3 m_x.
Its index is at most (1+o(1))R_x.

The protected matching survives deterministically, so F(G')>=f,
whereas extension by zero gives F(G')<=F. Hence F(G')~F. Also
f^2<=R(G')m(G'), while m_x<=2R_x^2. It follows that

    m(G')/m_x >= f^2/[2(1+o(1))R_x^3],

which is bounded away from zero. Thus the selected internal-edge
count is o(m(G')), not merely o(m_x). No edge-count concentration
or independence from the index event is assumed. Equations (2) and
the original bound m<=2R^2 also show both edge scales have order
F^(4/3). This establishes every assertion in (6).

The accepted sharp structural theorem could then be applied to G'.
But that would prove the unrestricted coefficient only after the
four soft hypotheses were established for every bounded-ratio sequence.
They are not established here.

## 6. Precise remaining boundary

The variational minimum supplies R_x<=R and protected matching
retention automatically. The necessary batch balance (3)-(4) is a
global weighted ledger, unlike a pointwise neighbor-fraction cutoff.
It already accommodates cancellation of cost across a batch.

What is missing is a theorem that some such minimum, or a comparably
good soft point, admits weighted hub mass o(F), weighted internal-edge
mass o(m_x), and divergent positive expected degrees. Neither the
batch stationarity inequality nor small R alone has been shown here
to force those properties. The functional is not asserted convex or
concave, and a convenient local minimum is not assumed to be global.

In particular, one cannot replace weighted internal edge mass by its
index contribution; large degree denominators can separate those two
quantities. Nor can the expected-degree floor be inferred merely from
the original localization floor after admission weights change.

This is a concrete conditional bridge from soft batch selection to all
the desired hard conclusions, with an explicit finite rounding factor
and an exact variational batch condition. It leaves a new stated
existence problem rather than claiming that minimization by itself
solved the original one. No numerical/search budget was used, and
no novelty or unrestricted sharp theorem is claimed.
