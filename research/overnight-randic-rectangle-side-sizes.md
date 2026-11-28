# Original matching loads determine both sharp cross-rectangle side sizes

Written 2026-11-28. Symbolic candidate stability consequence, pending
independent exact-artifact review. For any sharp Randić sequence

    F->infinity,    R/F^(2/3)->3/2^(1/3),

use the accepted original-degree cross partition

    H={d>F^(5/7)},   N=V minus H.

If nonempty I subset H and J subset N give a cross rectangle whose
symmetric-difference error is o(c), c=e(H,N), then necessarily

    |I|~2^(1/3)F^(1/3),       |J|~2F.             (1)

In particular this holds for the rectangle supplied by the accepted
rounding lemma. This identifies the two side sizes separately rather
than only their product. It is a cross-edge statement; no edited graph,
matching-preservation assertion, induced-index comparison or full-graph
classification is made.

Only this note was written. No numerical processes, queries, diagnostics,
core edits, publication, commits, contacts or delegates were used.
Numerical/search usage is zero seconds, queries zero, seed none.

## Direct inputs and scope

The accepted sharp-stability source is
`overnight-randic-sharp-stability.md`, SHA-256
`64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`.
It supplies the cross-edge scale, original loaded degree-volume
saturation and endpoint degree concentration, stated precisely below.

The accepted rectangle source is
`overnight-randic-rectangle-stability.md`, SHA-256
`dcbbd6548eb74870721965f505653522caee5bbcbcac1179d7bf5de7d331e359`.
The present size implication needs only an o(c)-edit rectangle, so
it applies to any such rectangle and not only that algorithm's pivot
choice. Its elementary finite ingredient is proved next.

## 1. A finite loaded-rectangle counting lemma

Consider any finite graph with partition H,N and cross-edge count c.
Let numbers ell_v in [0,1] be assigned to v in N; they need not
come from a matching for this finite lemma. Set

    L_tot=sum_(v in N)ell_v,
    C_load=sum_(v in N)ell_v d_H(v),
    S_load=sum_(v in N)ell_v d_N(v).

Degrees d_v=d_H(v)+d_N(v) here are original. Suppose a rectangle
I subset H, J subset N has symmetric-difference error Delta with
the actual cross-edge set. Put i=|I|, j=|J| and

    L_J=sum_(v in J)ell_v.

Two exact or one-sided inequalities are useful:

    |i L_J-C_load|<=Delta,                         (2)
    sum_(v in N minus J)ell_v d_v<=Delta+S_load.   (3)

For (2), sum ell_v over all pairs in I x J. On actual inside
edges this equals the corresponding weighted cross contribution.
The discrepancy consists of missing inside edges and actual outside
edges, each with weight in [0,1]; their total number is Delta.
For (3), every cross edge incident to a vertex outside J is outside
the rectangle, so its weighted contribution is at most Delta. Its
weighted internal-N incidences are at most S_load. This proves
both inequalities without a degree or dimension assumption.

For any alpha>0 define the low-degree exceptional load

    B_low=sum_(v in N:d_v<alpha)ell_v.

Splitting the load outside J by this threshold and applying (3)
gives

    L_J>=L_tot-B_low-(Delta+S_load)/alpha=:A_0.    (4)

If A_0>0 and C_load>Delta, then (2) and L_J<=L_tot imply

    (C_load-Delta)/L_tot <=i
                       <=(C_load+Delta)/A_0.      (5)

For c>Delta, the identity ||1_I1_J^T||_F^2=ij and its edit
distance give c-Delta<=ij<=c+Delta. Therefore

    (c-Delta)A_0/(C_load+Delta) <=j
                        <=(c+Delta)L_tot/(C_load-Delta).   (6)

All denominators in (5)-(6) are positive under the displayed
conditions. These are finite weighted-counting inequalities; they
do not change the graph or its matching number.

## 2. Instantiate the loads from an original optimal matching

Return to a sharp Randić sequence. Choose any original optimal
fractional matching and retain its weights only on edges whose
original endpoint degrees are at most D=F^(3/7). Let their mass
be f, their loads ell_v, and put ell_v=0 off this low-degree set
L={d<=D}. The accepted source proves

    f~F,
    c~2^(4/3)F^(4/3),
    W=sum_(v in L)ell_v d_v~c.                    (7)

It also bounds the number t of original N-internal edges incident
to L by tau=R sqrt(DB), B=F^(5/7). Here
tau=O(F^(26/21))=o(F^(4/3))=o(c). Consequently

    S_load=sum_(v in L)ell_v d_N(v)
       <=sum_(v in L)d_N(v)<=2t<=2tau=o(c).

Since W=C_load+S_load, this gives

    C_load~c,             L_tot=2f~2F.            (8)

The counts and loads in (7)-(8) concern only the original graph.
There is no assumption that all N vertices are saturated or that
the rectangle itself contains a perfect matching.

## 3. Endpoint concentration provides the needed load floor

Set mu_*=2^(1/3)F^(1/3) and alpha=mu_*/2. The accepted
endpoint concentration states that the retained matching mass on
edges with either endpoint outside a fixed positive relative window
around mu_* is o(F). Choosing the one-half window gives

    B_low=sum_(v:d_v<alpha)ell_v=o(F).             (9)

Indeed every edge contributing to a low-degree vertex's load is an
exceptional matching edge; summing loads at such vertices counts an
edge at most twice. This uses weighted matching mass, not a bound
on the number of exceptional original vertices. No quantitative rate
beyond o(F) is required.

For any rectangle approximation with Delta=o(c), (8)-(9) give

    (Delta+S_load)/alpha=o(c/F^(1/3))=o(F),
    A_0=L_tot-o(F)~2F.

Thus the positivity conditions in the finite lemma hold eventually,
and (4) also shows L_J=2F-o(F). This is only a statement about
the sums of the original chosen matching loads on J.

## 4. Separate side-size limits

Substitute C_load~c, L_tot~2F, A_0~2F and Delta=o(c)
into the two bounds in (5). They squeeze

    i~c/(2F)~2^(1/3)F^(1/3).

Equation (6), or ij=c+o(c), then gives j~2F. This proves (1).
The inequalities prove the result for every sequence of rectangles
with o(c) error, even if their construction was independent of the
chosen matching. The optimal matching may be chosen arbitrarily
because the accepted concentration and volume bounds apply to each
chosen optimum.

The same argument also yields L_J/j->1. This does not assert
that every column has load one, only that the average original
retained load over this column set tends to one. Isolates or many
small-weight exceptional vertices cannot artificially enlarge a valid
o(c)-edit rectangle by a fixed relative factor: their missing edges
would be accounted for in (2)-(4).

If the rectangle source restricts J to L, the conclusion is unchanged.
Conversely, that restriction is not needed to obtain the side sizes;
the load and error estimates already handle columns in N minus L.

## Exact boundary and handoff

The side-size conclusion combines three different accepted inputs:
the cross-edge scale c, weighted degree-volume saturation, and
matching endpoint concentration. A rank-one or rectangle approximation
alone would determine only a product and would not force these sizes.
No rate for the side-size errors is obtained from the qualitative
inputs used here.

This note does not assert that the entire graph is a matched complete
bipartite graph up to a small edit count, control the original internal
edge sets, alter the graph, or compare an index or matching number
after edits. It supplies only the original cross-rectangle dimensions
and an intermediate original-load average. No novelty or optimal
stability rate is claimed.

Self-review checked the finite weighted discrepancy, the outside-J
volume bound, low-degree exceptional load, all positivity conditions,
the original-degree and original-matching scopes, and both squeeze
limits. Independent exact-artifact review is needed before promotion.
Only this note was delivered; no numerical process, query, core edit
or publication occurred.
