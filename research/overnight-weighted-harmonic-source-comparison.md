# Source comparison for the weighted harmonic degree criterion

Written 2026-11-28 UTC. Bounded source comparison, not a new novelty
search or mathematical referee report. No search-engine queries were
issued, no numerical process ran, and no source/core/public artifact
was edited. Existing accessible primary URLs were opened and specific
statements compared with the accepted local proof.

## Assessment

**The weighted core lemma uses classical inequalities and should be
presented as an elementary technical lemma.** Weighted Cauchy, splitting
an edge coefficient into z and 1-z, and the reciprocal tangent estimate
are not grounds for claiming a new general method. The potentially
substantive statement is their quantified combination: the sharp 31/8
bound throughout the stated degree-defined class.

The inspected primary results do not make that exact conditional theorem
an immediate substitution corollary. In particular, the usual global
Cauchy bound loses a factor two on the same sharpness sequence, and the
retrieved Lin axioms cannot supply a sufficiently large parameter even
within this conditional class. This rules out those specific shortcuts;
it does **not** prove independence from all known results or historical
novelty. Two previously identified degree-bound papers remain unread.

Keep the conditional theorem as a useful proved extension and possible
tool. Its current significance is limited by the absence of a reduction
from general potential counterexamples to its degree conditions. It is
not a universal 31/8 solution, a new algorithm, or a reason to advertise
the elementary lemma as a major standalone advance.

## Local artifact and exact item under comparison

The accepted source is `overnight-harmonic-universal-route.md`, SHA-256
`5cb945485a9e3666ca91a26d105a486e7eaaf8d70db9a318d45605f38dc05345`;
its independent review has SHA-256
`d1975b0dc13a0751a9cc190c575437c4ef12a089ee6eaa35b5cb1a4b65cfb8d6`.

For A of size b, B its complement, internal maximum degree Delta,
internal edge count m, feasible fractional matching mass P in B, and
E=m-P, its central estimate is

    H_B >= P/(b+1+E/P)+E/(b+Delta)       (P>0).

For Delta<=b^2 it becomes

    H_B >= P/(b+1)+E/[b(b+1)^2],

including P=0 by a separate argument. With every original A-degree
at least 4b^2 and b>=3, its external charge yields the strict sharp
conditional inequality H>sqrt(8F)-31/8. F denotes maximum fractional
matching mass, not saturation number or a degree-cube index.

The current saved framework report was read at SHA-256
`782a03cceba222b7aa011253365e740ba3cf2a6716020059d6ce2a913023af6b`;
the additive-literature report was refreshed at
`41a5d28466802135cc87c9730ed446fb3da031936aea55932ee11dc81db21f2c`.

## 1. The exact classical Cauchy comparison

[Ilić, arXiv:1204.3313v1](https://arxiv.org/html/1204.3313), Section 2,
displays H>=2m^2/M_1, with M_1=sum_v d_v^2, from Cauchy on edge
degree sums. This passage was reopened directly (`turn284view0`,
lines 69--80). The
[Ali--Zhong--Gutman survey](https://match.pmf.kg.ac.rs/electronic_versions/Match81/n2/match81n2_249-311.pdf),
Theorem 69, explicitly attributes the same bound to Ilić and records
other derivations (`turn286view2`, lines 1101--1109). Thus the
reciprocal-sum Cauchy ingredient has clear prior attribution.

Our comparison calculation: on the private-leaf family a=4b^2,

    m~4b^3,   M_1~16b^5,
    2m^2/M_1~2b,

whereas sqrt(8F)~4b and H=4b-23/8+O(1/b). Therefore this
particular global bound, substituted directly, cannot recover even the
desired leading coefficient on members satisfying the new criterion.
The condition does not collapse this simplest known inequality into
the proposed theorem.

## 2. Generalized-index inequalities versus the new bookkeeping

[Rodríguez--Sigarreta 2017](https://match.pmf.kg.ac.rs/electronic_versions/Match78/n2/match78n2_387-404.pdf)
was reopened directly. Inspected Theorems 2.3, 2.7 and 2.8 give
degree-based bounds and comparisons among H_alpha=sum(du+dv)^alpha;
their proofs explicitly use Jensen/Cauchy. Theorem 2.7 at alpha=-1,
beta=1 recovers the preceding reciprocal-sum inequality, after the
normalization H=2H_-1. These are classical method overlap, not a
fractional-matching theorem (`turn285view2`, `turn285view3`).

The local proof adds matching capacities to bound its weighted degree
factor and retains the unused-weight floor. Neither is supplied merely
by substituting an index exponent into those inspected statements.
This comparison does not exclude extracting other useful lemmas from
that paper, or deriving a related theorem by a different combination.
Only the named statements and relevant proof passages were compared;
no claim that all possible consequences of the entire paper are
exhausted is made.

## 3. Why the lemma itself should receive modest positioning

For any positive edge numbers h_e and nonnegative coefficients z_e,
weighted Cauchy says

    (sum z_e)^2 <= (sum z_e h_e)(sum z_e/h_e).

Taking h_e=2/(d_u+d_v) gives the local used-weight factor. The
identity h_e=z_e h_e+(1-z_e)h_e and z_e<=1 then permit a uniform
lower floor on the unused term. This is elementary weighted-sum
bookkeeping, independent of whether it has appeared under this exact
notation before.

The application-specific content is estimating the reciprocal factor
by m+bP using vertex capacities, and keeping enough E surplus to
cancel the external error -E/(4b^3). In particular the argument
cannot discard its unused term and still claim the same theorem.
The external estimate also explicitly credits hub-internal harmonic
edges, making its loss 3/L per such edge. These are concrete finite
estimates, but simplicity of their ingredients means that exact
literature attribution requires care. An expert could regard them as
a short application of known inequalities even if the resulting class
theorem is new. This report does not inflate that distinction into
methodological novelty.

## 4. Lin's frameworks: a conditional-class comparison

The saved framework audit records the retrieved primary axioms for
[Lin 2024](https://doi.org/10.1007/s40840-024-01662-y) and
[Lin--Wang 2025](https://doi.org/10.1016/j.dam.2025.03.030), including
minimum-degree deletion, isolate invariance and complete-graph
normalization. Those axioms force each admissible parameter p below
coloring number. The theorem is p<=2R_mod<=2H. Full source bodies
remain inaccessible; this comparison uses the previously recovered
primary indexed axioms, not a new full-paper inspection.

Our exact check within the new class: the private-leaf sharpness family
has degeneracy b+1 and coloring number b+2. Remove leaves; the
joined matching core has minimum degree b+1, and no induced subgraph
can have greater minimum degree. Hence p<=b+2. To deduce the target
H>=sqrt(8F)-31/8 directly from p<=2H would require p asymptotic to
at least 8b on this sequence. That route is impossible. Other uses
of their methods or graph transformations are not excluded.

## 5. Saturation results and constructions are different comparisons

[Gupta, arXiv:2606.15761v3](https://arxiv.org/html/2606.15761),
Theorem 5, was reopened and states H<4mu*, where mu* is minimum
maximal matching. Its vertex-cover proof bounds harmonic contribution
from above by charging saturated endpoints (`turn285view5`,
`turn286view3`). The direction and invariant differ from the new
fractional-matching lower bound. Degree separation does not reverse
that inequality. Its tree upper bound on mu* likewise supplies no
unrestricted fractional conclusion.

[Bıyıkoğlu 2026](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf)
was reopened in full. Theorem 1 gives the matched-core join and exact
harmonic formula for a saturation counterexample. Its final remark also
permits certain semiregular cross graphs (`turn286view4`). Thus neither
using a join family nor merely permitting noncomplete cross adjacency
is by itself a novelty claim. The inspected statement does not give
the arbitrary-internal-core, fractional-matching 31/8 criterion. The
local sharp sequence remains explicitly a variant of attributed
constructions, not an independently certified new family.

## 6. Specific unresolved source limits

The prior targeted audit could not read the theorem bodies of
Deng--Balachandran--Elumalai, Discrete Mathematics 342 (2019),
2060--2065, or their related Ars Combinatoria 155 (2021), 247--259
degree-bound paper. Their abstract/metadata scope is relevant to an
indirect degree-based implication; it cannot establish or exclude one.
No repeated exhausted title/DOI queries or blocked accesses were tried
here. These remain actual gaps, not cleared references.

The survey's lack of searchable fractional-matching text is also not a
proof that no older inequality implies the local statement. Missing
citations, equivalent invariant formulations and later publications
remain possible. No new concrete lead requiring either of the allowed
two queries arose; actual search-engine-query usage was zero.

## Disposition

No inspected primary theorem makes the conditional result an immediate
known corollary through the specific substitutions tested. Its tools
are classical and its sharpness construction is related to prior art.
Present the weighted lemma as elementary, the 31/8 degree criterion
as a proved conditional extension with priority unconfirmed, and the
universal structural step as open. Source comparison does not justify
either discarding valid mathematics as empty text or promoting it as
a historically new breakthrough.
