# Independent audit of pointwise fixed-hub admission

Reviewed source: `research/overnight-adaptive-admission.md`.

Accepted SHA-256:
`2ebce8dea9caff3eed0c106d339fbf68d0204ba9be25a5582b1f04b4d615aab4`.

**PASS with the source's explicit restricted scope.** Maximal admission
by original near-total hub-neighbor fraction, using the fixed original
H and eta=F^-1/300, can leave the induced index larger by an unbounded
factor even though it retains asymptotically all F and every selected
peripheral degree exactly. The construction satisfies the actual
localization definitions and has original R/F^(2/3) tending to
3/2^(1/3). The connected modification preserves these conclusions.

This is not a barrier to all fixed-H admission, batch admission, role
promotion, or the broad structural transfer. Both explicit repairs in
the source are valid. In particular, admitting W and Y together already
repairs the example with the original H; promoting Y is sufficient
but unnecessary.

This is an independent symbolic audit. No numerical process, query,
diagnostic, source/core edit, or publication was performed. Acceptance
does not establish historical novelty or external human peer review.

## 1. Finite weighted-leakage criterion

For a retained edge uv, its recomputed-to-original weight ratio is

    sqrt((1+lambda_u)(1+lambda_v))
      <=1+(lambda_u+lambda_v)/2.

This is ordinary AM-GM with positive terms 1+lambda_v=d_v/d'_v.
Summing over retained edges gives exactly inequality (1), with
r_v^K interpreted as the original-degree sum over retained edges
incident to v. Retained isolated vertices contribute no edge and
are correctly omitted where lambda_v is undefined.

Subtracting the full final discarded original contribution from R
then proves the sufficient criterion (2). The source does not assume
that criterion automatically holds. Its uniform-retention consequence
R(G[K])<=R/(1-epsilon) is valid by directly bounding both endpoint
degree ratios. For a newly admitted nonhub batch S disjoint from U,
the additional peripheral internal edges are exactly E(S) and E(S,U),
so e(S)+e(S,U) is the correct cost.

## 2. Integer construction and matching certificate

All powers and block counts are integers for positive even t. Each V
group has even size t^706, so its internal perfect matching exists.
The W partition has t^5 groups of size t^996, totaling t^1001,
and its private Y blocks have total size 4t^599.

The four displayed gadget degrees follow directly from its edge types:

    d_V=t^300+1, d_T=t^1001+t^706,
    d_W=t^598+4t^594, d_Y=t^996.

The proposed integral matching is feasible. After saturating every Y
block into its own W block, each W block has remaining vertices,
and their total exceeds |T|. Every T vertex sees every W vertex,
so T can be matched into distinct remaining W vertices. These edges
are disjoint from the complete V matching. Their total is
t^1004/2+t^598+4t^599.

The fractional cover with weights 1/2 on V, 1 on T and Y, and
0 on W covers V-matching, V-T, W-T and W-Y edges. Its total
equals that integral matching size. Thus the exact fractional value
in (4), and the additive disjoint-union formula (5), are certified
without a solver. The main core's perfect matching construction is
also valid because t^400 and t^1200 are even and there are enough
large-part pairs.

## 3. Actual memberships and maximal admission

From F~t^1200/2, the actual thresholds have exponents 300,450,
1000, with constants 2^-1/4,2^-3/8,2^-5/6. Therefore the original
hub set is precisely the main core's small part and T. Their degrees
have exponents 1200 and 1001. The other types V,W,Y have exponents
300,598,996, all below B.

The actual good U consists exactly of the core large part and V.
The V lower threshold is strict eventually because its leading
degree coefficient is one, while a has coefficient 2^-1/4<1.
The upper thresholds are separated by strict exponent gaps. Each
selected vertex has exactly one nonhub neighbor, its matching partner;
its nonhub fraction is O(t^-300), smaller than delta of order
t^-25. W and Y are above A and are not selected.

Removing the upper degree cap for pointwise admission changes nothing.
W has missing-H fraction 4/(t^4+4), while

    eta*t^4 ->2^(1/300)<2.

Thus W fails the pointwise near-H test for all sufficiently large t.
Y has no H neighbors and fails as well. The main core and V pass,
since delta=o(eta). No other vertex type exists, so P_eta=U.
All retained peripheral degrees are unchanged after this selection;
only the gadget hubs suffer a large degree collapse.

## 4. Index exponents, ratio and matching retention

The four edge counts in the exact gadget R expression are respectively
t^1004/2, t^1304, t^1599 and 4t^1595. Combining each with its
displayed original degrees gives the exponents and coefficients

    (1/2)t^704, t^(1307/2), t^(1599/2), 4t^798.

Hence the dominant original gadget contribution is t^799.5, lower
order than the core's (3/2)t^800. Since F^(2/3)~2^-2/3 t^800,
the claimed original ratio limit is exactly 3/2^(1/3).

After excluding W and Y, gadget hub degrees become t^706, so its
cross contribution has exponent

    1304-(300+706)/2=801.

The internal matching term remains order t^704. The recomputed
gadget therefore dominates the retained core and gives
R(G_eta)/R(G)=(2/3+o(1))t. The omitted original T-W and Y-W
contributions are both o(F^(2/3)), as stated.

The source's matching-loss estimate O(t^1004)=o(F) is conservative
and valid. One can additionally perfect-match each retained V/T
block, which gives F(G_eta)=F_core+t^1004/2+t^598/2 in the
disjoint example. That sharper observation is not needed for F'~F.
The retained edge count is Theta(t^1600), hub count O(t^598)=o(F),
and internal peripheral matching edges are o(t^1600). Thus the
induced structural regime persists despite its inflated index.

## 5. Connected variant and exact limits of the obstruction

A bridge between one main-core hub and one T hub makes the graph
connected. Both endpoints remain above B. No original nonhub degree
or hub-neighbor count changes, and the asymptotic F perturbation by
at most one cannot affect any separated threshold comparison. The
bridge is retained, and its changes to old hub denominators have
relative size tending to zero. Its own weight vanishes. Hence all
claimed index asymptotics persist.

The source correctly avoids a stronger impossibility claim. Admitting
W and Y simultaneously keeps the original H and recovers the whole
graph with exact degrees and R'=R. The only new peripheral-internal
edges are 4t^1595 W-Y edges, whereas total m~t^1600. Thus their
cost is o(m), and the broad structural partition already holds with
the fixed original H. Its hub-internal edges are zero, or one in
the connected modification.

Promoting Y to hubs is another valid repair. The enlarged hub count
is O(t^599)=o(F), W then has all neighbors among hubs, and only
matching edges remain inside the periphery. There are no new internal
edges between the relevant hub types. This confirms that role promotion
can repair the gadget but is not necessary to do so.

The demonstrated failure is precisely the combination of retaining
the initial U and requiring every admitted vertex individually to
have near-total adjacency to the original H. Global internal-edge
accounting accepts a batch that this pointwise condition rejects.
Nothing here disproves a universal batch-admission rule or a direct
structural argument. No correction is requested at the accepted hash.
