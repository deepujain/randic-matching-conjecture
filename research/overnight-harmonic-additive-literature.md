# Bounded-error harmonic theorem: finite-priority audit

Audit date: 2026-11-28 UTC. Role: independent AI literature referee. This
follow-up targets finite/additive formulations and a previously unresolved
degree-bound source. It is neither external human peer review nor a
certification of historical novelty. No numerical experiment, contacting,
payment, access bypass, core edit, or publication was performed.

## Verdict

**Retain the bounded-error result as a serious candidate contribution;
historical priority remains unconfirmed.** No direct predecessor for

\[
H(G)\ge\sqrt{8\nu_f(G)}-C
\quad\text{with an absolute constant }C
\]

was identified in the new finite/additive searches. The exact local
result has \(C=185/6\), and its stronger conditional statement is

\[
\nu_f\ge10H+6\quad\Longrightarrow\quad
8\nu_f\le H^2+\frac{185}{3}H+33.
\]

The local proof has an independent mathematical audit at the source hash
recorded below. This literature report does not substitute for that
audit, and a search miss does not establish originality. In particular,
the theorem body of Deng--Balachandran--Elumalai (2019) remains unread.
Its possible indirect implication cannot honestly be marked cleared.

The meaningful refinement over the preceding local asymptotic theorem
is a uniformly bounded additive deficit. The numerical value 185/6 is
not optimal; the local construction only establishes the interval
\(31/8\le C_{\rm opt}\le185/6\). Neither endpoint should be advertised
as the exact finite constant. The construction is a modification of an
attributed published join family, rather than a basis for claiming a
new construction without a separate priority check.

## Inputs actually checked

The finite-envelope note and its independent review were read in full.
The remainder note/review and prior sharp-literature and framework
reports were read as the preceding source trail; the earlier general
harmonic literature report and its query record were also read.

| Artifact | SHA-256 at audit |
| --- | --- |
| `overnight-harmonic-finite-envelope.md` | `472ef2b424312967e926d5895e162987839d81f883f307bd5a277a77836d914c` |
| `overnight-harmonic-finite-envelope-review.md` | `85c28c5f012dc642ccbaad57a1c287a429a14e897d0540ac43b47613cdbd00e2` |
| `overnight-harmonic-remainder.md` | `f8e8591e16677023a7e48fcbd9f28d843604b8bc7b8a89c6e0219f22be7794c9` |
| `overnight-harmonic-remainder-review.md` | `e64b0b50a14d9c83015b2ceba569d5351a849e23e665d642cc55b63126f88244` |
| `overnight-harmonic-sharp-literature.md` | `229e2a1d6e4183d223c215a07657e71a39bc2729aa52f9976ef1027599180256` |
| `overnight-harmonic-framework.md` | `782a03cceba222b7aa011253365e740ba3cf2a6716020059d6ce2a913023af6b` |

## Unresolved 2019 source: what improved and what did not

Hanyuan Deng, Selvaraj Balachandran, Suresh Elumalai, *Some tight bounds
for the harmonic index and the variation of the Randić index of graphs*,
Discrete Mathematics 342 (2019), 2060--2065,
[DOI](https://doi.org/10.1016/j.disc.2019.03.022),
[publisher](https://www.sciencedirect.com/science/article/pii/S0012365X19301098).

New PII/theorem/degree-rate searches recovered the primary indexed
abstract, but no theorem list or readable formulas for its degree-mean
rates. The publisher indexing labels the item open archive. That label
is a reason to seek an ordinary lawful manuscript route, not evidence
that this tool has read the article. One alternate abstract URL opening
returned HTTP 403; that route was not retried. Evidence handles:
`turn273search0`, `turn274search0`, `turn277search0`, `turn279view0`.

The abstract concerns bounds using extrema of edge degree-mean rates,
and mentions a degree-dependent average-distance application. It does
not state a fractional-matching additive theorem. However, absence from
an abstract is insufficient to exclude an implication from a theorem in
the body. The rate definitions were not guessed from missing rendered
math, and no invented inequality was attributed to these authors.

The [SASTRA institutional publication list](https://www.sastra.edu/sashmaths/index.php/publications.html)
confirms the exact authors, title, volume and pages, but supplies no
manuscript link (`turn276view1`, lines 97--103). The
[author's DBLP page](https://dblp.org/pid/218/0802.html) and the
[MaRDI record](https://portal.mardi4nfdi.de/wiki/Publication:2421872)
were inspected as bibliographic routes. MaRDI's full-work link points
back to the DOI; its linked zbMATH item 1414.05083 returned 403. These
are metadata/access outcomes, not full-paper inspections.

A same-author continuation, *Sharp bounds for the harmonic index and
variation of Randić index of graphs with given minimum and maximum
degree*, is confirmed by the
[primary publisher's volume listing](https://combinatorialpress.com/ars/vol155/),
Ars Combinatoria 155 (2021), 247--259 (`turn276view0`, lines 207--212),
and SASTRA's list. No body or manuscript link was exposed on that
volume page. The MaRDI metadata instead lists a 2022 record date;
the primary volume's 2021 date is the bibliographic date used here.
This related paper remains another unread degree-bound source, not a
newly established duplicate. No abstract-only dismissal is warranted.

## Exact comparison rules for the finite target

The finite target is stronger than a leading-coefficient limit with an
unbounded error term. Thus a result
\(H\ge\sqrt{8F}-O(F^{1/4})\), even if historically prior, would not by
itself settle bounded deficit. Conversely, a prior inequality
\(8F\le H^2+aH+b\), with absolute \(a,b\) and suitable finite-domain
handling, could imply bounded deficit without using the word
"additive." Both formulations were included in the search rationale.

The invariant and implication directions still matter:

- A lower bound on H in terms of ordinary matching \(\nu\) is not
  automatically the same fractional theorem. The standard relation
  \(\nu\le F\le3\nu/2\) would turn
  \(H\ge\sqrt{8\nu}-C\) only into
  \(H\ge\sqrt{16F/3}-C\).
- A saturation-number theorem with \(s\le F\le2s\) similarly loses
  coefficient: \(H\ge\sqrt{8s}-C\) implies only
  \(H\ge2\sqrt F-C\).
- The previously inspected Gupta inequality \(H<4s\) has the opposite
  direction for bounding F from H. Its additive rearrangements cannot
  supply the target.
- A sharp restricted-class theorem for trees, unicyclic graphs, or
  bicyclic graphs requires a separate reduction to apply to arbitrary
  graphs. Deleting edges changes the harmonic weights, so monotonicity
  cannot be silently assumed.

The Lin-framework direct substitution route was already closed by the
actual axioms in `overnight-harmonic-framework.md`; it was not searched
again. Its deletion axiom forces admissible parameters below coloring
number, which stays two on arbitrarily long paths. This excludes a
direct unbounded fractional-matching substitution, while leaving other
uses of their methods outside that particular exclusion.

## Additional newly followed finite-search hit

The finite/formula searches surfaced a reference to *On Unicyclic Graphs
with a Given Number of Pendent Vertices or Matching Number and Their
Graphical Edge-Weight-Function Indices*, Mathematics 12 (2024), 3658,
[primary DOI](https://doi.org/10.3390/math12233658),
[author-institution copy](https://researchportal.northumbria.ac.uk/ws/portalfiles/portal/175887787/mathematics-12-03658-v2.pdf).
The primary indexed abstract and theorem-application remarks were
inspected (`turn283search0`--`turn283search2`). Its harmonic application
is explicitly in a unicyclic theorem system. The inspected material
therefore does not state the unrestricted fractional result. The entire
proof system was not audited for reusable lemmas.

The preprint whose bibliography led to this item was also opened and
identified as *Resolving an Open Problem on the Exponential
Arithmetic-Geometric Index of Unicyclic Graphs* (2025), rather than a
paper proving the present harmonic result. No priority was inferred
from an isolated bibliography snippet. Repeated AI traces and generated
answer datasets were excluded as evidence.

## Queries executed in this bounded follow-up

The first tool attempt used a wrong query-field name and returned a
schema error; it executed no search. The following records actual
queries, including targeted refinements that returned only metadata.
No numerical search was run.

```text
"S0012365X19301098" "degree"
"Some tight bounds for the harmonic index" "Theorem 1"
"harmonic index" "matching" "additive"
"harmonic index" "matching" "bounded" "constant"
"Some tight bounds for the harmonic index" "degree-mean"
"S0012365X19301098" properties
"Deng" "Balachandran" "Elumalai" harmonic 2019 pdf
"harmonic index" "sqrt" "constant" fractional -site:huggingface.co -site:aixiv.online
"S0012365X19301098" "Theorem" "H"
"S0012365X19301098" "Introduction"
"10.1016/j.disc.2019.03.022" pdf -site:researchgate.net -site:sciencedirect.com
"harmonic index" "degree mean rate" theorem
"Some tight bounds" "harmonic" "Deng" filetype:pdf -site:sciencedirect.com -site:researchgate.net
"Suresh Elumalai" "harmonic" "2019" manuscript
"Sharp bounds for the harmonic index and variation" "155"
"harmonic index" "bounded error" OR "additive constant" OR "finite bound"
"Sharp bounds for the harmonic index and variation" pdf
"S0012365X19301098" "gamma"
"Some tight bounds for the harmonic index" preprint
"harmonic index" "matching" "square root" "constant" -site:aixiv.online -site:huggingface.co -site:researchgate.net
"S0012365X19301098" "lower"
"S0012365X19301098" "gamma_H"
"Deng" "Balachandran" "Elumalai" "harmonic" "Theorem 2.1"
"harmonic index" "fractional matching" "constant" -site:aixiv.online -site:huggingface.co
"harmonic index" "perfect matching" "sqrt" "constant" -site:huggingface.co -site:aixiv.online
"harmonic index" "perfect matching" "2√"
"harmonic index" "matching" "H²"
"harmonic index" "matching" "O(1)"
"harmonic index" "saturation" "additive"
"harmonic index" "matching" "185"
"harmonic index" "perfect matching" "lower bound" "general" -tree -trees -unicyclic -bicyclic -site:aixiv.online -site:huggingface.co
"S0012365X19301098" "inequality"
"matching number and their graphical edge-weight-function indices" harmonic
```

## Disposition for the manuscript

State the accepted bounded-error theorem precisely, attribute the prior
join construction, and retain "historical priority unconfirmed." The
2019 and related 2021 source bodies are specific remaining literature
gates. Nothing in this audit supports "never existed," "first," or an
award prediction. It also supplies no reason to discard a checked
uniform theorem as empty text: the bounded remainder and explicit
finite obstruction are concrete mathematical statements. Their
publishable significance remains a separate expert judgment.
