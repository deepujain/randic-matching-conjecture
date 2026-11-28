# Independent audit of the tolerant-peeling cascade obstruction

Reviewed source: `research/overnight-payment-cascade.md`.

Accepted SHA-256:
`0d7521bbe44ab4d00ff6c57e0df9617fd6cbb4e10069cb0a7d0d8d37e3d1d90d`.

**PASS.** For all sufficiently large t through positive multiples of
eight, the constructed connected graphs satisfy the actual localization
definitions and matching support cap, have

    R/F^(2/3) -> 3/2^(1/3),

and have initial discarded original index o(F^(2/3)). Nevertheless
every exhaustive order of the specified tolerant exceptional-neighbor
peeling ends with H_*=U_*=empty and loses retained matching mass
N/2=(1-o(1))F. The first-wave and conditional ledger statements from
the preceding note remain valid; the missing cascade condition fails.

This audit independently reconstructs the matching/cover certificate,
edge counts, thresholds, constants, and order propagation. No numerical
process, query, diagnostic, source/core edit, or publication was run.
This is an AI mathematical audit, not formal verification or human
peer review. It does not refute a different selection rule or global
structural transfer theorem.

## 1. Integrality, adjacency, and exact F

For t divisible by eight, r=t/4 is an even integer. The quantities
b=t^100/4^10 and n_i=t^270 r^i are even integers, as are y and w.
The exact identity n_30=b^3 follows from
t^270(t/4)^30=t^300/4^30. Since successive n_i have ratio r,
N=n_30(1+O(1/t)). There are only 31 layers, so no number of layers
is hidden in that estimate.

The four stated edge types are disjoint and create precisely the
displayed degrees. Complete joins connect the consecutive U/H layers;
W connects H_0 to Y. Thus the graph is finite, simple and connected.

For the lower matching certificate, w>y+b eventually, so all b
vertices of H_0 and all y vertices of Y can be matched to distinct
W vertices. In each U_i for 1<=i<=30, choose b/2 of its disjoint
matching edges and match their b endpoints to H_i instead. This is
possible since n_i>=b and b is even. Replacing b/2 edges by b edges
gains b/2 per layer. Retaining the U_0 matching and all unused core
pairs therefore gives exactly

    N/2+30b/2+b+y=N/2+16b+y

integral matching edges.

The fractional cover puts 1/2 on U_i and on H_i for i>=1, 1 on
H_0 and Y, and 0 on W. Every U-internal edge has endpoint sum one;
every cross edge between U and H_i for i>=1 has sum one; U_0-H_0
edges have sum 3/2; W-H_0 and W-Y edges have sum one. The total
cover weight is N/2+15b+b+y. Summing cover inequalities against any
feasible fractional matching proves the matching upper bound directly.
Hence the claimed exact F=N/2+16b+y is certified independently of
any solver. In particular F~t^300/(2*4^30), and N/2~F.

## 2. Actual localized sets and capped support

The thresholds have t-exponents

    a:75, A:225/2, B:250, delta:-25/4.

Every H_i degree has exponent at least 270, and every Y degree has
exponent 269, so all these vertices are above B. Every U_i degree
has exponent 100, and W has exponent 120; neither exceeds B.
Thus H is exactly the stated union of the 31 hub sets and Y.

Every U_i lies between a and A and has exactly one nonhub neighbor,
its internal matching partner. Its nonhub fraction is O(t^-100),
which is smaller than delta eventually. W has degree y+b>A and
is excluded. No other vertex type can enter the good peripheral set.
Consequently U is exactly the union of the U_i.

With epsilon=1/300, A_0=F^(1/3+1/300) has exponent 101.
Every endpoint of the internal matching has degree O(t^100), so the
entire mass N/2 survives the support cap. The larger-degree W vertices
are irrelevant to this cap because they carry none of that support.
Also delta=o(theta), where theta=tau=F^-1/300 has exponent -1.

Initially the exceptional population is precisely the original hubs
plus W; the latter have degree greater than 4a. Thus
N_0=31b+y+w=O(t^269), which is both o(F) and within the source's
looser O_C(F^47/48) bound, whose exponent is 1175/4=293.75.
There is no incompatibility with the previously audited first-wave
hypotheses.

## 3. Original index and discarded budget

Each of the five terms in the displayed exact R formula corresponds
to a disjoint edge class: internal matching, U_i-H_i, U_i-H_(i+1),
W-H_0, W-Y. Their degrees give exactly the denominators in the source.

For the last layer n_30=b^3, its matching term is asymptotic to b^2/2.
Its own-hub contribution is asymptotic to b^2, since
D_30=b^3(1+1/r) and d_30=b+1. Earlier matching contributions sum
to O(b^2/r). For earlier own-hub terms, the upper bound
sqrt(b n_i) and their geometric sum give O(b^2/sqrt(r)).
For group-to-next-hub terms, D_(i+1)>=r n_i supplies the extra
factor 1/sqrt(r), giving O(b^2/r) after summation.

The seed exponents also check independently:

    b w/sqrt(D_0(y+b)) = O(t^(100+269-195))=O(t^174),
    y w/sqrt(w(y+b)) ~sqrt(yw)=2t^(389/2).

Both are lower order than b^2, whose exponent is 200. Therefore
R=(3/2+o(1))b^2, and dividing by F^(2/3) gives exactly
(3/2)2^(2/3)=3/2^(1/3).

The initially selected induced graph omits exactly W-H_0 and W-Y;
Y is included but isolated there. Thus the initial original-degree
discarded contribution is exactly those seed terms and is asymptotic
to 2t^(389/2)=o(F^(2/3)). The full edge count is Theta(b n_30),
with exponent 400, whereas the W-Y count has exponent 389. The
claimed edge-count regime is consistent as well.

## 4. Every exhaustive order destroys the retained mass

Using the exact F asymptotic gives

    tau*t -> (2*4^30)^(1/300)=2^(61/300)<2.

Hence tau<2/t eventually, theta<1/3, and
4/(t+4)>2/t for t>4. Initially every Y vertex has all its neighbors
in excluded W, so it is eligible. Every H_0 vertex has exceptional
fraction exactly w/(n_0+w)=4/(t+4)>tau, so it too is eligible.

Hub eligibility persists as U vertices are removed: exceptional counts
cannot decrease. Peripheral eligibility also persists as hubs are
removed. Therefore any terminal exhaustive process must have removed
every Y and H_0 vertex, regardless of its interleaving order.

After H_0 is gone, every U_0 vertex has at most b remaining hub
neighbors out of original degree 2b+1. Since theta<1/3, this is
strictly less than (1-theta)(2b+1), so U_0 must also disappear.
Its original degree exceeds 4a, so its removal supplies n_0
exceptional neighbors at each H_1 vertex. Their exceptional fraction
is at least n_0/(n_1+n_0)=1/(r+1)=4/(t+4)>tau.

Inducting on layers forces every H_i to disappear, and then every
U_i for i<30 loses its own block and fails the same peripheral
condition. U_30 loses all its hub neighbors once H_30 disappears,
so it also fails. Applying this argument to an arbitrary terminal set
proves the every-order assertion; no synchronous-order assumption is
needed. Early partial deletions only accelerate eligibility.

Thus the only terminal H/U sets are empty. The internal matching
support loses exactly N/2=(1-o(1))F mass, and the terminal induced
graph has F_*=R_*=0.

## 5. What the obstruction establishes

The initial hub wave is Y and H_0; the first peripheral wave is U_0.
Its matching loss n_0/2=o(F) agrees with the established first-wave
bound. Subsequent layers amplify the removed peripheral population,
so the initial N_0 cannot stand in for its terminal maximum. At the
end the exceptional population is order F and the final discarded
index is all of R. The conditional count hypothesis and any attempt
to reuse the initial discarded budget therefore fail as identified.

The original graph itself has the broad structural partition with
all U_i and W in the periphery: hub count O(t^120)=o(F), no
hub-internal edges, and only N/2=o(m) peripheral-internal edges.
Admitting W leaves no initial exceptional-neighbor trigger, while its
hub fraction is one. Thus the source correctly separates the failure
of this repeated deletion rule from the possibility of a different
selection, global charging, reinstatement, or direct original-degree
proof.

No correction is requested at the accepted source hash. The exact
construction refutes universal near-full matching retention for the
specified tolerant rule under its current hypotheses, including at
the stated candidate sharp R scale. It makes no contrary claim about
the global unrestricted sharp Randić theorem.
