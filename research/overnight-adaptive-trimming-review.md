# Independent audit of adaptive trimming

Reviewed source: `research/overnight-adaptive-trimming.md`.

Accepted SHA-256:
`9db1835f5eae8d4b2e9fbb1db141488951be419c967be16a300b077495532026`.

**PASS as a partial result.** The finite peeling lemma, lost-mass estimate,
asymptotic application, structural regime, and original-index bound are
correct. The explicit connected fixed-selection obstruction is removed.
The final index control has an arbitrarily slowly diverging factor; it
does not establish a coefficient-one comparison or the sharp unrestricted
Randić constant. The source maintains that distinction correctly.

No numerical process, search, enumeration, core edit, or publication was
performed in this audit. This is an independent agent reconstruction,
not human peer review, formal verification, or a novelty assessment.

## 1. Peeling and degree-volume accounting

The algorithm terminates after at most |H|+|U| removals. Its conditions
are measured against original degrees, while current opposite-side
neighbor counts can only decrease. No confluence or unique terminal set
is needed for the conclusions.

At removal, a deleted peripheral vertex u has lost strictly more than
(theta-delta)d_u original hub edges through earlier hub removals. At each
such earlier hub removal u was still present, so the relevant edge is
included in that hub's current peripheral-neighbor count. Each edge has
only one hub endpoint and is charged once. A removed hub is charged at
most epsilon d_v, and the sum of original hub degrees is at most 2m.
Therefore

    (theta-delta) sum_{deleted u} d_u <= 2epsilon m.

The strict comparison available at individual removals may safely be
weakened to the displayed non-strict bound. Cascades do not multiply the
charge budget. Peripheral vertices of original degree zero cause no
problem: they carry no matching mass or degree volume and need not be
removed. The stopping conditions give the two terminal inequalities.

## 2. Oriented matching loss

An edge lost from the initial fractional matching has at least one deleted
endpoint. Choosing one such endpoint for each edge is legitimate even if
both endpoints are deleted. The selected-endpoint sum is bounded by

    sum z_e d_(selected endpoint) <= sum_{deleted u} d_u = V,

because the total selected incident weight at any vertex is at most its
fractional load, hence at most one. The other endpoint still belongs to
the initial capped U set, so its degree is at most A_0, whether it is
retained or deleted. Thus

    sum z_e d_(other endpoint) <= A_0 p.

Weighted Cauchy gives T_del <= sqrt(V A_0 p), and a second application
gives p^2 <= R T_del. The use of the full original Randić index is valid:
the weighted original contribution of these edges is at most R, since
z_e <= 1 and every degree remains original. For p>0, squaring and
dividing by p proves

    p^3 <= R^2 V A_0.

For p=0 the conclusion is immediate without division. In particular,
the proof does not assume both endpoints of a lost edge are deleted.

## 3. Cap and g exponents

Removing peripheral vertices of degree above A_0 loses at most their
number, at most 2m/A_0. With

    A_0 = F^(1/3)g^(1/4), theta = g^(-1/4),
    epsilon = g^(-2), delta = F^(-1/48),
    g -> infinity, g <= F^(1/24),

the cap satisfies A_0 <= F^(11/32) < F^(3/8), and
delta/theta <= F^(-1/96) -> 0. Thus all strict parameter hypotheses
of the general lemma hold eventually. Capping U does not remove any
of a retained vertex's original H neighbors before peeling starts.

The preliminary mass loss is at most 4C^2 Fg^(-1/4). The degree-volume
bound becomes

    V <= 8C^2 F^(4/3)g^(-7/4).

Multiplying by R^2 <= C^2F^(4/3) and A_0 gives

    p^3 <= 8C^4 F^3g^(-3/2),
    p <= 2C^(4/3)Fg^(-1/2).

All powers and constants agree with the source. Together with the initial
localization loss this proves f_*=(1-o(1))F and its stated explicit lower
bound. No positive retained-mass assumption is made until this estimate
establishes it for large F.

## 4. Structural induced graph and index control

Restricting the original matching supplies mass f_* in the terminal
induced graph; extending a terminal matching by zero shows F_* <= F.
Hence F_*/F -> 1. For original-degree T_* on the retained matching,

    f_*^2 <= R T_*,
    T_* <= (1/2)sum_{U_*}d_u.

The terminal neighbor condition then gives at least
2(1-theta)f_*^2/R cross edges. Using m <= 2R^2 yields exactly

    m_*/m >= (1-theta) f_*^2/R^3
           >= (1-theta)C^(-3)(f_*/F)^2.

Thus m_*=Theta(m). The initial bounds |H|=O(F^(1/2)),
e(H)=O(F), e(U)<=delta m, and m=Theta(F^(4/3)) imply the desired
small hub count and negligible internal-edge fraction after restriction.
The structural theorem applies to G_*, as asserted, but says nothing
yet about a coefficient-one transfer to the original index.

Terminal original-degree retention is at least 1-theta on U_* and
greater than epsilon=g^(-2) on H_*. The cross-edge inflation factor is
therefore at most g/sqrt(1-theta); the U_*-internal factor is at most
1/(1-theta). The former dominates eventually. The H_*-internal total
is at most |H_*|/2: for each such edge use
1/sqrt(d_u^*d_v^*) <= (1/d_u^*+1/d_v^*)/2 and sum internal loads.
Consequently

    R_* <= [g/sqrt(1-g^(-1/4))]R + 2C^2F^(1/2)
         = (1+o(1))gR.

The source's lower scale R=Omega(F^(2/3)) makes the additive term
negligible. The separate hub-denominator estimate
Gamma_* <= (g-1)R_(X,*) also has the correct direction and uses only
finally retained cross edges.

## 5. Connected counterexample cleanup

For the accepted t-parameter gadget, the capped upper degree is
asymptotic to 2^(-1/3)t^100 g^(1/4), so both the core peripheral
vertices of degree t^100+1 and gadget peripheral vertices of degree
t^75+1 survive this first cap eventually.

A gadget hub's peripheral-neighbor ratio is asymptotic to t^(-69).
The restriction g<=F^(1/24) ensures
epsilon=g^(-2)>=F^(-1/12), of order t^(-25), which is much larger.
Every gadget hub is therefore eligible to be peeled. Eligibility cannot
be lost while other vertices are removed. Once these hubs are gone,
all gadget peripheral vertices become eligible and are removed.

Core vertices survive in any removal order by induction: while all core
vertices remain, a core hub has peripheral-neighbor ratio tending to one,
whereas epsilon tends to zero. A core peripheral vertex loses only its
one internal matching neighbor relative to hub degree, so its hub deficit
is O(t^(-100)). Quantitatively theta>=F^(-1/96), of order t^(-25/8),
is much larger than that deficit. Neither core removal condition can
first become true. Adding the hub-to-hub bridge changes no peripheral
neighbor count and only adds one to the affected original hub degrees;
the same comparisons hold. The terminal graph is the core, also for the
connected version.

The gadget's optimal peripheral loads can all equal one, so this cleanup
does address the earlier matching-load-filtering obstruction.

## 6. Precisely what remains unproved

For this estimate to force negligible worst-case loss with
A_0=F^(1/3)L, L tending to infinity, and theta tending to zero, it
requires epsilon L/(theta-delta) -> 0. Thus its sufficient accounting
forces epsilon -> 0; the resulting worst-case inflation allowance
epsilon^(-1/2) diverges. Choosing it arbitrarily slowly divergent does
not turn it into 1+o(1), nor justify subtraction of discarded Randić cost.

This is a limitation of the proved bound, not a counterexample to some
stronger adaptive theorem. The source states that limit correctly. No
mathematical correction is requested at the accepted hash.
