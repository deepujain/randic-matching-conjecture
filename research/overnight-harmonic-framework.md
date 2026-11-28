# Harmonic framework audit: Lin 2024 and Lin--Wang 2025

Audit timestamp: 2026-11-28T07:03:04Z. This is a bounded source and
implication check, not certified novelty or a complete citation audit.
Only this report was written. No numerical search, contacting authors,
payment, access bypass, core edit, or publication was performed.

## Outcome

The relevant axioms are now available in primary publisher-indexed text,
despite direct access failures. They exclude the suggested direct route:
one cannot instantiate these frameworks with an unbounded function of
fractional matching number, nor with any graph parameter that uniformly
dominates such a function. The minimum-degree deletion condition forces
every admissible parameter to be at most the coloring number. Paths give
a decisive obstruction.

This resolves the specific previously unread-axiom question. It does not
establish that neither full paper contains another useful lemma, that no
graph transformation could connect their methods to matching, or that the
candidate harmonic bounds are historically new. The full proofs were not
retrieved; that remaining access limit is explicit below.

## Inputs and target

The inspected local inputs were:

| File | SHA-256 |
| --- | --- |
| `overnight-harmonic-literature.md` | `6dd22192388662339fae9d923fd69d0a70891812926e3ee43ee410e3fe1023de` |
| `overnight-harmonic-constants.md` | `3f09593fa4e214c126fa6a94c10d264b07eea7df02a35c8ec816187c80c85a95` |

The two mathematical targets are the proposed general ceiling bound

\[
F\le\frac{\lceil H\rceil(\lceil H\rceil+1)}2
\]

and the proposed sharp asymptotic bound

\[
H\ge(2\sqrt2-o(1))\sqrt F,
\qquad H=\sum_{uv\in E}\frac2{d_u+d_v}.
\]

This audit assesses whether the two specified frameworks already give
those statements by admissible-parameter substitution. It does not
independently referee the local proofs of those statements.

## Access evidence and primary source actually inspected

1. Dazhi Lin, *The Relation Between the Harmonic Index and Some Coloring
   Parameters*, Bulletin of the Malaysian Mathematical Sciences Society
   47, article 66 (2024),
   [DOI/publisher page](https://link.springer.com/article/10.1007/s40840-024-01662-y).
   The live page was readable and explicitly displayed subscription
   preview/access options. Its abstract, bibliography, and publication
   metadata were available; its body and nine axioms were not present
   there. No purchase or institutional login was attempted.

2. Dazhi Lin and Tao Wang, *A simplified graph parameter and its relationship
   to the modified Randić index*, Discrete Applied Mathematics 371 (2025),
   60--64,
   [DOI](https://doi.org/10.1016/j.dam.2025.03.030),
   [publisher article](https://www.sciencedirect.com/science/article/abs/pii/S0166218X25001544).
   Direct opening returned HTTP 403. However, public web search returned
   the publisher-indexed introduction, including the complete lists P1--P9
   and spade1--spade5, Theorems 1.6--1.7, and the opening of Section 2.
   The decisive successful query was
   `"S0166218X25001544" "properties"`.
   Tool evidence handles: `turn256search0`, corroborated by
   `turn257search0`. This was primary publisher content returned by the
   search tool, not an aggregator's reconstruction or a generated answer.

3. The 2025 article's relevant framework facts, compactly recorded:
   its theorem is \(\zeta\le2R_{\rm mod}\le2H\), with
   \(R_{\rm mod}=\sum1/\max(d_u,d_v)\). Its new axioms include isolate
   invariance, complete-graph normalization, and the following deletion rule:

   \[
   1\le d_G(v)=\delta(G)<p(G)-1
   \quad\Longrightarrow\quad p(G-v)\ge p(G).       \tag{D}
   \]

   Here \(p=\zeta\); the reproduced antecedent has the same rule for
   \(p=\xi\). Complete-graph normalization gives \(p(K_n)=n\),
   and adding isolates preserves \(p\). The 2025 list labels these
   spade3--spade5; its reproduction labels the corresponding antecedent
   conditions P3, P4, P6. The remaining listed axioms do not weaken these
   three. These facts are sufficient for the independent deduction below.

4. Indexed Section 2 truncates inside a proof.
   Neither a primary full-paper PDF nor an author/preprint copy was
   located in this round. The 2024 axioms were read through their explicit
   reproduction in the 2025 primary paper, not through the inaccessible
   2024 body. Thus the provenance is a later primary author's quotation
   of the antecedent, with the antecedent publisher abstract separately
   checked.

5. [DBLP's 2025 record](https://dblp.dagstuhl.de/rec/journals/dam/LinW25.html)
   confirmed the bibliographic identity and displayed `access: closed`
   (metadata version 2025-05-01). Its generic Unpaywall link redirected
   through oadoi and failed the tool's URL-safety check; it did not supply
   an open manuscript. The Semantic Scholar search link returned 403,
   and Internet Archive Scholar returned a rate-limit page. These are
   retrieval outcomes, not evidence that no lawful open copy exists.

6. Author discovery was checked against the
   [Dazhi Lin DBLP page](https://dblp.dagstuhl.de/pid/381/9796.html),
   the [Tao Wang 0005 DBLP page](https://dblp.org/pid/12/5838-5.html),
   and their linked ORCID records. The former author's public ORCID route
   was inaccessible to the tool; the latter required JavaScript and
   exposed no manuscript link. ResearchGate records for both articles
   advertised full-text requests, which were not sent. Exact-title,
   PDF, preprint, author, and arXiv searches yielded no accessible primary
   manuscript. No unrelated same-name author was treated as this author.

## Independent mathematical consequence of the retrieved axioms

**Lemma.** Suppose a graph parameter \(p\) satisfies (D), is invariant
under adding isolates to a graph with an edge, and has \(p(K_2)=2\).
Then every graph with an edge satisfies

\[
p(G)\le\operatorname{col}(G)
=\operatorname{degeneracy}(G)+1.                  \tag{1}
\]

**Proof.** Induct on the number of vertices, deleting isolates first.
The single-edge case, with any isolates, has \(p=2=\operatorname{col}\).
Suppose for a contradiction that \(p(G)>d+1\), where \(d\) is the
degeneracy of \(G\). Choose a minimum-degree vertex \(v\); after
isolates are removed,

\[
1\le d_G(v)=\delta(G)\le d<p(G)-1.
\]

By (D), \(p(G-v)\ge p(G)>d+1\). Unless \(G\) consists of a single
edge, \(G-v\) still has an edge: if deleting a minimum-degree vertex
removed every edge, every other nonisolated vertex would have degree
one, forcing that minimum-degree vertex also to have degree one and the
graph to have only that edge. The induction hypothesis therefore gives

\[
p(G-v)\le\operatorname{col}(G-v)
\le\operatorname{col}(G)=d+1,
\]

a contradiction. This proves (1). The proof uses neither integrality
of \(p\) nor the other framework conditions.

Both retrieved frameworks satisfy the lemma's hypotheses. This is an
independent deduction from the stated axioms, not an attribution of a
new theorem to the source papers.

## Consequences for the possible matching instantiations

For the path \(P_{2s}\),

\[
F(P_{2s})=s,\qquad\operatorname{col}(P_{2s})=2.
\]

The lower equality follows from a perfect matching and the upper bound
\(F\le|V|/2\). Hence every admissible framework parameter is at most
two on all these paths. Consequently:

- No admissible \(p\) can obey \(p(G)\ge g(F(G))\) for all graphs
  if \(g(s)\to\infty\).
- In particular, replacing \(p\) by a square root, a triangular inverse,
  a ceiling-adjusted square root, or any other unbounded function of \(F\)
  cannot satisfy these axioms on all graphs.
- To turn \(p\le2H\) into even the coarse matching square-root bound
  by a graphwise lower bridge would require an unbounded \(p\) along
  those same paths. To get the proposed coefficient would require a
  stronger such bridge. Both direct routes are excluded by (1).

There is an even simpler normalization check for substitutions depending
only on \(F\). If \(p(G)=\phi(F(G))\), then complete graphs
\(K_{2s}\) force \(\phi(s)=2s\). Thus on paths \(P_{2s}\), such a
substitution would have to take the value \(2s\), contradicting (1)
when \(s>1\). Already on \(P_4\), the proposed \(p=2F\) violates
(D): a leaf has degree one, \(p(P_4)=4\), but deleting it leaves
\(P_3\) with \(p(P_3)=2<4\).

These checks address nonlinear substitutions as well as the already
excluded linear matching substitution. They do not confuse maximum
fractional matching with minimum maximal matching/saturation number.

## What this does and does not settle

The specific fear that one can simply choose a nonlinear matching
parameter inside these axiomatic theorems is resolved negatively by the
actual retrieved axioms. The obstacle is mathematical, not the lack of
access: admissible parameters cannot grow with fractional matching on
bounded-degeneracy graphs.

A different proof could still use a framework lemma, apply a theorem to
a transformed graph, or combine coloring with new degree and matching
estimates. None of those additional bridges is supplied by the retrieved
statements. The inaccessible portions may deserve inspection for method
   overlap. This
round provides no historical clearance of the ceiling theorem or sharp
square-root asymptotic theorem.

## Queries executed in this follow-up

The following includes exploratory misses and successful refined queries;
it is a retrieval log, not evidence of novelty. Some exact-title queries
overlap the earlier report, while the DOI/PII and axiom-targeted queries
refine that unresolved item.

```text
"10.1016/j.dam.2025.03.030"
"10.1007/s40840-024-01662-y"
"A simplified graph parameter" pdf
"The Relation Between the Harmonic Index" pdf
"Dazhi Lin" "Tao Wang" Randić
"Dazhi Lin" harmonic parameter properties
"Dazhi Lin" harmonic arxiv
"Tao Wang" "simplified" "parameter" graph
"harmonic" "Lin" "nine" properties parameter
"modified Randić" "zeta" Lin Wang
"Tao Wang" "Henan" graph homepage
"Dazhi Lin" mathematician homepage
"simplified graph parameter" "pdf" -researchgate -sciencedirect
"harmonic index" "Lin" "properties" "xi"
"林大志" "调和指数"
"Dazhi Lin" site:arxiv.org
"harmonic" "Wang" site:arxiv.org Lin
"A simplified graph parameter" -site:sciencedirect.com -site:researchgate.net -site:dblp.org -site:dblp.dagstuhl.de -site:dblp1.uni-trier.de -site:iris.sena.edu.co
"Dazhi Lin" "harmonic" filetype:pdf
"Tao Wang" "Randić" filetype:pdf
"simplified graph parameter" preprint
"Harmonic Index and Some Coloring Parameters" preprint
"S0166218X25001544" "properties"
"S0166218X25001544" "Introduction"
"s40840-024-01662-y" "properties"
"A simplified graph parameter" "five" "degree"
"s40840-024-01662-y" "P6"
"S0166218X25001544" "Proof of Theorem" induction
"A simplified graph parameter" "five required properties" filetype:pdf
"The Relation Between the Harmonic Index and Some Coloring Parameters" "P1"
```

Additional direct metadata API openings through the web tool were
unavailable: OpenAlex DOI-work routes and the Crossref DOI-work route.
They were not counted as manuscript inspections. No fabricated axioms,
guessed author manuscript URL, or search-miss-based priority conclusion
was used.
