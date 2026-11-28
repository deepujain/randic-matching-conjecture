# A counterexample to the fixed-threshold induced-index comparison

Symbolic exploration, 28 November 2026. No numerical search, enumeration,
core edit, publication, or literature-priority claim. This report checks the
specific sets in `overnight-extremal-reduction.md`, not an arbitrary
hub/periphery partition. The construction and exponent calculations were
also sanity checked independently by the author of that reduction report.
That check is not formal verification or human peer review.

## Result

The proposed sufficient inequality

    Gamma <= R_rest + o(F^(2/3))

is false for the reduction's particular degree thresholds and good-set rule.
There are graphs with R = O(F^(2/3)) for which its actual selected induced
graph G' satisfies R(G')/R(G) -> infinity, even though every retained
peripheral degree survives exactly. The proved mass-localization and
structural-reduction conclusions remain valid. What fails is the additional
original-index comparison needed to use that reduction for the sharp
unrestricted constant.

The bad retained component carries o(F) fractional matching mass. Thus this
does not refute an adaptive reduction that discards it, or the unrestricted
sharp Randić conjecture itself.

## 1. Explicit integer construction

Let t tend to infinity through positive even integers. The large exponents
are only a convenient way to avoid fractional vertex counts.

### Core C_t

Start with the complete bipartite graph having parts of sizes t^300 and
t^100. Add a perfect matching inside the large part. The degrees are
t^100 + 1 on the large part and t^300 on the small part.

The core has a perfect matching: use the t^100 small-part vertices to
match the endpoints of t^100/2 edges of the added matching, and retain all
other edges of that matching. Consequently

    F(C_t) = (t^300 + t^100)/2,

    R(C_t) = t^300/[2(t^100 + 1)]
           + t^400/sqrt(t^300 (t^100 + 1))
           = (3/2 + o(1)) t^200.                         (1)

### Gadget J_t

Make the following three disjoint vertex sets:

- H_g: t^147 hubs, in t^72 blocks of t^75 vertices each.
- U_g: t^255 vertices, in t^72 groups of t^183 vertices each.
- W_g: t^252 independent vertices.

Join each U_g group completely to its corresponding hub block. Add a
perfect matching inside each U_g group; its size t^183 is even. Join every
W_g vertex to every H_g vertex. There are no other gadget edges.
Writing L = t^252 + t^183, its degrees are exactly

    d_U = t^75 + 1,       d_H = L,       d_W = t^147.       (2)

The fractional matching number is exactly

    F(J_t) = t^255/2 + t^147.                            (3)

Indeed, the U_g perfect matching together with a matching saturating H_g
into W_g achieves this value integrally. A feasible fractional vertex cover
assigns weight 1/2 on U_g, 1 on H_g, and 0 on W_g, giving the matching upper
bound. In particular, every U_g vertex can have fractional matching load
one in an optimal matching. Removing only vertices with small matching
load would not eliminate this gadget.

Take G_t to be the disjoint union of C_t and J_t. Fractional matching
number and Randić index are additive over components, so

    F := F(G_t) = (t^300 + t^100 + t^255)/2 + t^147
               = (1/2 + o(1)) t^300.                    (4)

## 2. Original index is in the bounded-ratio regime

The gadget has t^330 H_g-U_g edges, t^399 H_g-W_g edges, and t^255/2
matching edges inside U_g. Using (2), exactly

    R(J_t) = t^330/sqrt((t^75 + 1)L)
           + t^399/sqrt(t^147 L)
           + t^255/[2(t^75 + 1)].                       (5)

The three terms are respectively asymptotic to

    t^(333/2),       t^(399/2),       (1/2)t^180.

Thus R(J_t) is asymptotic to t^(399/2) = o(t^200), and

    R(G_t) = (3/2 + o(1)) t^200,
    R(G_t)/F^(2/3) -> (3/2) 2^(2/3) = 3/2^(1/3).        (6)

The gadget also has o(t^400) edges, while the core has
t^400 + t^300/2 edges. Hence m = Theta(F^(4/3)), as required by the
reduction hypotheses. This construction is asymptotically at the known
family coefficient, rather than only at some large bounded ratio.

## 3. Apply the actual selected-set definitions

The reduction defines

    a = F^(1/4), A = F^(3/8), B = F^(5/6),
    delta = F^(-1/48), H = {v : d_v > B},

    U = {v : a <= d_v <= A and d_H(v) >= (1-delta)d_v}.

By (4), their asymptotic scales, including the useful constants, are

    a ~ 2^(-1/4)t^75,
    A ~ 2^(-3/8)t^(225/2),
    B ~ 2^(-5/6)t^250,
    delta ~ 2^(1/48)t^(-25/4).                          (7)

For all sufficiently large even t:

1. All core hubs, of degree t^300, and gadget hubs, of degree
   t^252 + t^183, exceed B. No other vertices exceed B. Thus H is exactly
   the union of these two hub sets.
2. Core large-part vertices, of degree t^100 + 1, lie in [a,A]. Their
   fraction of neighbors outside H is 1/(t^100 + 1), which is below delta.
   They all belong to U.
3. Gadget U_g vertices, of degree t^75 + 1, lie in [a,A]. Their fraction
   of neighbors outside H is 1/(t^75 + 1), also below delta. They all
   belong to U. The lower endpoint holds because the leading constant
   in a is 2^(-1/4) < 1.
4. Every W_g vertex has degree t^147, which is greater than A and less
   than B. Therefore no W_g vertex is in H or U, despite all its
   neighbors being hubs.

Consequently the actual selected induced graph G' is precisely the core
plus the gadget with W_g deleted. Every retained peripheral degree is
unchanged: its hub neighbors and its matching neighbor are all retained.
The degree of each retained gadget hub decreases from L to t^183.

The retained fractional matching mass is still (1-o(1))F, exactly as the
reduction promises: deleting W_g loses at most t^147 matching mass.

## 4. Induced index and inflation diverge from the required budget

Using the recomputed gadget hub degrees t^183 gives

    R(J_t[H_g union U_g])
        = t^330/sqrt((t^75 + 1)t^183)
          + t^255/[2(t^75 + 1)]
        = (1 + o(1)) t^201.                            (8)

It follows from (1), (6), and (8) that

    R(G') = (1 + o(1)) t^201,
    R(G')/R(G_t) = (2/3 + o(1)) t -> infinity.           (9)

In the notation of the reduction report, R_rest consists exactly of the
original H_g-W_g edges, so

    R_rest = t^399/sqrt(t^147 L) ~ t^(399/2).

The core hubs suffer no degree change. Summing the inflation on gadget
hubs yields exactly

    Gamma = t^330/sqrt(t^75 + 1)
            * [1/sqrt(t^183) - 1/sqrt(L)]
          = (1 + o(1)) t^201.                          (10)

Since F^(2/3) = (2^(-2/3) + o(1))t^200,
Gamma cannot be bounded by R_rest + o(F^(2/3)). In fact Gamma/F^(2/3)
diverges. The comparison formula proved in the reduction report is not
contradicted: it retains Gamma explicitly and is consistent with (9).

## 5. Connected examples and interpretation

To obtain a connected graph, add one edge from a core hub to a gadget
hub. This changes their degrees by one, retains the bridge in the selected
graph, and preserves all strict threshold comparisons above. Fractional
matching number increases by at most one: delete the bridge weight from
any fractional matching and use its upper bound one. All index
asymptotics above are unchanged, both before and after selection. Thus
connectedness does not repair the failed budget.

Deleting the entire gadget instead would discard only
t^255/2 + t^147 = o(F) fractional matching mass and leave the original
core. The obstruction comes from retaining a negligible-mass peripheral
configuration whose hub degrees collapse, not from an obstruction to a
good reduced graph existing. Even saturation of all its U vertices in an
optimal fractional matching does not distinguish it from the core.

An adaptive selection could trim this gadget, but no universal rule with
a proved original-index comparison is established here. In particular,
this report does not promote an adjusted threshold, component trimming,
or matching-load filtering as a completed sharp-constant proof.

## Disposition

Proved: the specific fixed-threshold Gamma budget fails, including on
connected graphs, on sequences tending to the known family coefficient,
and with exact retained peripheral degrees. The earlier mass-localization
theorem and structural induced reduction remain sound. Unresolved:
another reduction controlling the original Randić index, or a direct
weighted argument that avoids induced degree inflation.
