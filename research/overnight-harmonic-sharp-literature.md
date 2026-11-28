# Focused literature audit of the sharp harmonic square-root coefficient

Audit: 2026-11-28T07:08:32Z. This follow-up targets the new leading
coefficient, rather than repeating the earlier ceiling-bound search.
Only this report was written. No numerical search, contact, payment,
core edit, publication, or subagent was used.

## Conclusion

No direct predecessor for the unrestricted lower bound

\[
H\ge2\sqrt{2F}-O(F^{1/4})
\]

or its sharp rank consequence was identified in this bounded audit.
That is a search result, not a novelty certification. Several primary
full texts and some indirect-implication questions remain outside the
inspected boundary.

There is exact, substantial prior overlap on the sharpness side:
Bıyıkoğlu's published 2026 construction and harmonic formula already
contain a sequence with \(H/\sqrt F\to2\sqrt2\). The same published
single-sided construction also suffices for \(H/\sqrt r\to2\), by the
rank calculation below. The candidate contribution therefore lies in a
universal lower-bound argument and its precision, subject to priority
review; it does not include a new extremal construction.

The statement needs correct quantifiers. Its universal content is
\(\liminf H/\sqrt F\ge2\sqrt2\) along every sequence with
\(F\to\infty\), together with the existence of a sequence attaining
equality. Equality of that liminf is not asserted for every sequence.

## Audited targets and search equivalences

Local sharp-proof candidate:
`overnight-harmonic-constants.md`, SHA-256
`3f09593fa4e214c126fa6a94c10d264b07eea7df02a35c8ec816187c80c85a95`.
The earlier framework follow-up was also consulted, SHA-256
`782a03cceba222b7aa011253365e740ba3cf2a6716020059d6ce2a913023af6b`.
No correctness verdict on the candidate proof is supplied by this
literature audit.

The index is the ordinary harmonic sum
\(H=\sum_{uv\in E}2/(d_u+d_v)\). The parameters are maximum
fractional matching mass \(F\), maximum ordinary matching size \(\nu\),
minimum maximal matching size/saturation number \(s\), and real ordinary
adjacency rank \(r\). They are not interchangeable.

The sharp target can also be sought as

\[
F\le\frac18H^2+O(H^{3/2}),\qquad
r\le\frac14H^2+O(H^{3/2}),
\]

or through the harmonic case \(H=2\chi_{-1}\) of general
sum-connectivity, or fractional vertex cover via LP duality.
The error-term inversion follows by solving the quadratic in
\(F^{1/4}\); it requires no numerical calculation.

## Primary 2026 overlap, checked against the new target

### Bıyıkoğlu, MATCH 96 (2026), 1097--1099

Türker Bıyıkoğlu, *A Note on the TxGraffiti Conjecture about Harmonic
Index and Minimum Maximal Matching Number*,
[official full text](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf),
[DOI](https://doi.org/10.46793/match.96-3.28425).
All three pages were readable as primary PDF text. Theorem 1 and its
proof on printed page 1098 construct
\((kK_2)\vee\overline K_b\), establish \(s=k\), and give

\[
H=\frac{k}{b+1}+\frac{4kb}{2k+b+1}.               \tag{1}
\]

The source uses this to disprove a linear saturation conjecture, including
arbitrarily large violation factors. Its final page additionally mentions
semiregular bipartite replacements for the complete join. No universal
square-root lower bound, matching-normalized sharp coefficient, or
adjacency-rank theorem appears in the inspected three pages.

**Independent inference from the published formula.** Take
\(k=2b^2\), with \(b\) positive and even. There is a perfect matching:
use \(b\) cross edges to cover the endpoints of \(b/2\) blade pairs,
and retain all other blade edges. Hence

\[
F=\nu=(4b^2+b)/2=2b^2+b/2,
\qquad H=4b+O(1),
\]

so \(H/\sqrt F\to2\sqrt2\). This is an elementary deduction from
prior art, not a newly discovered graph family or evidence of the
universal lower bound. Optimizing the two dominant terms
\(k/b+2b\) in (1) leads to the same choice of scale.

**Independent rank inference from the same published construction.**
Let \(a=2k\), and let \(P\) be the matching permutation on the large
side. Its adjacency matrix is

\[
A=\begin{pmatrix}P&J_{a,b}\\J_{a,b}^T&0\end{pmatrix}.
\]

Since \(P^{-1}=P\) and \(P\mathbf1=\mathbf1\), its Schur complement
is \(-aJ_b\). Therefore \(r=a+1\) whenever \(b\ge1\). At
\(a=4b^2\), this gives \(r=4b^2+1\), hence
\(H/\sqrt r\to2\). The small side need not receive an additional
matching to witness the sharp rank coefficient. The rank evaluation is
a deduction here; the underlying construction and (1) are published.

### Gupta, arXiv:2606.15761v3

Chakshu Gupta, *Sharp bounds between the saturation number and the
harmonic index*,
[primary HTML](https://arxiv.org/html/2606.15761v3),
[current arXiv record](https://arxiv.org/abs/2606.15761).
The record identifies v3, last revised 18 June 2026. The primary body,
Theorems 1--6, conclusion, and reference list were inspected again for
the new sharp target. Theorem 4 gives the same generalized-windmill
formula, with fixed hub count and limiting \(s/H\to b+1\).
The general inequality in Theorem 5 is \(H<4s\), which points in the
opposite direction from a matching ceiling. Theorem 2 is a linear tree
bound. No \(\sqrt s\), \(\sqrt\nu\), \(\sqrt F\), sharp quadratic
envelope, or rank statement was located in the inspected version.

The older title, *The saturation number is not bounded by the harmonic
index*, and the unbounded ratio examples do not rule out a nonlinear
bound such as \(s\le(1/8+o(1))H^2\). They rule out uniform linear
corrections. Treating that title as a proof of nonlinear impossibility
would be a serious mathematical misreading.

## Saturation formulations are relevant but not equivalent in strength

These comparisons are independent mathematical checks, not claims made
by the cited sources. Every minimum maximal matching has its \(2s\)
saturated vertices as a vertex cover. Summing fractional loads over
that cover gives

\[
s\le\nu\le F\le2s.                              \tag{2}
\]

Consequently the proposed sharp \(F\)-bound would imply

\[
H\ge2\sqrt{2s}-O(s^{1/4}),
\]

and the published windmills attain its leading coefficient. Thus a prior
sharp *saturation* square-root theorem would be meaningful overlap and
was searched for explicitly. But such a theorem by itself would only
give \(H\ge2\sqrt F-o(\sqrt F)\) via (2), not the target
\(2\sqrt{2F}\). Likewise a theorem only about \(\nu\) does not
automatically yield the same sharp statement about \(F\).

The retained distinction is therefore: saturation and ordinary matching
results may establish a weaker theorem, a shared method, or a special
case, without constituting the full fractional result.

## Reference branches and indirect overlap limits

- **Davila--Brimkov--Pepper 2025.**
  [Primary HTML](https://arxiv.org/html/2507.17780), Section 2.4, is
  the conjecture source traced by both 2026 papers. It concerns a linear
  minimum-maximal-matching comparison. No sharp square-root result was
  identified in that inspected source. This source is context for the
  falsified conjecture, not a pending conjecture that the present bound
  would newly refute.

- **Vetrík 2023.**
  *General approach for obtaining extremal results on degree-based indices
  illustrated on the general sum-connectivity index*,
  [primary journal page](https://www.ejgta.org/index.php/ejgta/article/view/1735),
  [official PDF](https://ejgta.org/index.php/ejgta/article/download/1735/pdf_258),
  DOI 10.5614/ejgta.2023.11.1.10. The primary abstract and indexed
  opening were inspected because Gupta cites it near prescribed matching
  and vertex-cover extremal questions. The advertised results maximize
  degree-based indices in specified classes, with stated sum-connectivity
  cases \(\alpha\ge0\). This does not advertise the unrestricted
  harmonic lower bound at \(\alpha=-1\). Its full theorem system was
  not audited here, so this is a scope observation rather than blanket
  indirect-implication clearance.

- **Deng--Balachandran--Elumalai 2019.**
  *Some tight bounds for the harmonic index and the variation of the
  Randić index of graphs*, Discrete Mathematics 342, 2060--2065,
  [publisher](https://www.sciencedirect.com/science/article/pii/S0012365X19301098).
  This newly followed Bıyıkoğlu reference has indexed primary abstract
  text describing maximum/minimum edge degree-mean-rate bounds.
  Direct body access returned HTTP 403. The coefficient-targeted indexed
  theorem query did not expose its theorem list. No conclusion that its
  inequalities cannot indirectly imply a matching bound is justified by
  that access state.

- **Ilić 2012.**
  *Note on the harmonic index of a graph*,
  [primary HTML](https://arxiv.org/html/1204.3313).
  This is a newly inspected primary reference from Gupta's bibliography.
  Its displayed general Cauchy bound is \(H\ge2m^2/M_1\), followed by
  tree transformations and upper bounds. The inspected body contains no
  matching or rank theorem providing the target coefficient. Cauchy in
  degree-based index arguments is classical; use of that tool alone
  cannot support a novelty claim for the local proof.

- **Prescribed matching number in sparse classes.** The primary titles
  and abstracts reached through the two 2026 papers concern trees,
  unicyclic graphs, or bicyclic graphs, including perfect-matchings in
  those classes. The 2014 tree and unicyclic papers and 2017 general
  sum-connectivity paper were already identified in the earlier report;
  their failed full-text retrievals were not repeated. New
  perfect-matching/conjugated-graph searches again led to those sparse
  classes, including the primary Romanian journal listing for unicyclic
  conjugated molecules. No unrestricted sharp coefficient was located.
  This does not constitute an inspection of every restricted-class proof
  or all papers citing them.

- **Lin frameworks.** Their specific axiomatic substitution route was
  already examined in `overnight-harmonic-framework.md`; it was not
  re-queried. The recovered axioms force an admissible parameter below
  the coloring number, so it cannot uniformly dominate a growing
  function of matching number on paths. That excludes the simple
  parameter-substitution argument, not all future uses of their methods.

## New search scope and exclusions

The new rationale was to search the exact coefficient, reciprocal
coefficients \(1/8,1/4\), asymptotic minima, prescribed perfect matching,
and saturation/edge-domination formulations. Reopening the two 2026
primary texts was necessary because the earlier audit asked only about
the weaker ceiling theorem. No exhausted full-text access route was
repeated without such a new target.

Representative exact queries executed in this follow-up:

```text
"harmonic index" "matching" "sqrt" "8"
"harmonic index" "matching" "2√2"
"harmonic index" "matching" "asymptotic"
"harmonic index" "matching number" "asymptotically"
"harmonic index" "matching" "2\sqrt"
"harmonic index" "fractional" "8"
"harmonic index" "rank" "square"
"minimum harmonic index" "matching" graphs -unicyclic -tree -bicyclic
"harmonic index" "matching" "eight"
"harmonic index" "matching" "quadratic bound"
"harmonic index" "saturation" "square root"
"harmonic index" "saturation" "asymptotic"
"harmonic index" "matching number" "minimum" "general graphs"
"harmonic index" "nullity"
"harmonic index" "adjacency rank"
"harmonic index" "fractional matching number" -site:huggingface.co -site:aixiv.online
"harmonic index" "sqrt(8"
"harmonic index" "perfect matching" -unicyclic -tree -trees -bicyclic
"harmonic index" "matching number" "lower" -tree -trees -unicyclic -bicyclic -saturation -researchgate -aixiv -huggingface
"harmonic index" "2\sqrt{2"
"harmonic index" "H^2" matching
"harmonic index" "matching" "asymptotic minimum"
"harmonic index" "matching" "one eighth"
"harmonic index" "matching" "1/8"
"harmonic index" "rank" "1/4"
"harmonic index" "edge domination" square
"harmonic index" "minimum maximal" "sqrt"
"harmonic index" "saturation number" "quadratic"
"harmonic index" "2.828"
"harmonic index" "fractional vertex cover"
"harmonic index" "vertex cover" "square"
"harmonic index" "conjugated graphs" lower bound
"sum-connectivity" "matching number" "asymptotic"
"general sum-connectivity" "fractional matching"
"Some tight bounds for the harmonic index" 2019
"S0012365X19301098" "Theorem"
"Some tight bounds for the harmonic index" "matching"
"harmonic index" "H(G)^2" matching
"harmonic index" "eight times"
"2606.15761" harmonic bounds sqrt -site:huggingface.co -site:aixiv.online
"10.46793/match.96-3.28425" "cited"
"harmonic index" "minimum" "matching number" "2026" -site:huggingface.co -site:aixiv.online
"General approach for obtaining extremal results" "sum-connectivity" Vetrik 2023
"harmonic index" "asymptotic" "perfect matching"
"harmonic index" "sqrt{8"
```

The search results repeatedly surfaced AI agent traces, generated answer
datasets, review aggregators, and unrelated meanings of harmonic index.
Those were excluded as evidence of mathematical priority or theorem
validity. Search snippets describing a graph paper were followed to its
primary page where possible. Absence of relevant search hits does not
establish absence from the literature.

## Disposition

The strongest supported positioning remains: a candidate universal sharp
asymptotic lower bound, mathematically separate from the finite ceiling
theorem, with an exactly credited prior extremal construction and
unconfirmed historical priority. The prior papers' published formula
already supplies both matching and rank sharpness sequences. The
unrestricted lower bound and its \(O(F^{1/4})\) error are the precise
items requiring continued expert and citation review.
