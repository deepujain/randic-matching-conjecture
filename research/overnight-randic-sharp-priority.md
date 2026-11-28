# Bounded priority comparison for the sharp unrestricted Randić coefficient

Written 2026-11-28. **Retain as a substantive candidate theorem; historical
priority remains unconfirmed.** The reviewed universal fractional-matching
theorem attains the exact asymptotic constant supplied by the known
construction in the closest inspected primary paper. That paper proves
a smaller coefficient under a stronger matching hypothesis. No direct
duplicate was located in this bounded comparison. This is not a claim
of first resolution, external peer review, or award-level significance.

Only this report was written. There were exactly two new targeted
search-engine queries, no numerical processes, no core edits, and no
publication, submission, contact or paid access. No concrete new source
lead emerged from those queries, so the search was stopped.

## Exact theorem and proof artifact

The mathematically accepted source is
`research/overnight-randic-hub-credit.md`, SHA-256
`0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`.
Its independent adversarial audit has SHA-256
`6e8b5cbb371014e862ec6ca35f2e4293bd2b52a336163adfdf329bb3990b6632`.
With F the maximum fractional matching mass and ordinary edge index
R=sum_(uv in E)1/sqrt(d_ud_v), the theorem is

    R >= [3/2^(1/3)]F^(2/3)-O(F^(3/5)),

with an absolute constant, uniformly over finite simple graphs.
Consequently the limiting lower coefficient is 3/2^(1/3), and a
previously known matched complete-bipartite construction attains it.
The theorem is asymptotic, not the finite inequality with that
coefficient and zero error.

The same asymptotic lower coefficient holds for ordinary maximum
matching number nu: F>=nu and the fractional theorem is uniform.
For any sequence nu->infinity, F->infinity and
R/nu^(2/3)>=(R/F^(2/3))(F/nu)^(2/3). The sharp family has
F=nu, so the ordinary coefficient is best possible too. This reasoning
does not blindly substitute nu for F inside a negative error term.
The finite error can alternatively be recovered by rerunning the
paid-credit proof with an ordinary optimal matching as its feasible
matching mass, if that corollary is needed.

## Existing receipts read before searching

The following existing reports and their exhausted-query records were
read before choosing the two new queries:

- `overnight-constant-one-literature.md`, SHA-256
  `8b9412ff608c1fde08e3adadc46b0a1df476e58e7cd865d3b132cf32e080ccd2`.
- `overnight-structural-literature.md`, SHA-256
  `b3b86189df00456727d0120beeae53a4cd43f7e224d8f6df34b10ec9a82070c5`.
- `referee-novelty.md`, SHA-256
  `f33fb70829cb666a2215f4f05f1eb41edfa277cc7a6e8d0f3904bc3c969c0077`.
- `literature-independent.md`, SHA-256
  `c86ddff5a0a15e1088419b25f490c6a01992b5ee00820beb2cfda554b26bdbd4`.
- `NOVELTY-AUDIT-DECISION.md`, including its primary PDF inspection
  and forward-citation/classical-equivalence limits.

Their older restricted-theorem or no-go dispositions assessed weaker
artifacts. They should not be repeated as a verdict that the current
sharp unrestricted theorem is already known or mathematically trivial.
Their inherited-source findings and incomplete priority coverage remain
relevant.

## Closest primary comparison: the precise gap is now closed

[Akbari, Ghasemi Nezhad, Ghazizadeh, Haslegrave and Tohidi,
*Lower bounds for the Randić index in terms of matching number*,
arXiv:2402.12884v2](https://arxiv.org/html/2402.12884v2), Section 5,
was reopened directly for this comparison.

Proposition 7 supplies graphs with ordinary matching number k and
R=(3/2-o(1))(2k)^(2/3), the same target leading coefficient
3/2^(1/3). It explicitly uses a complete bipartite graph with a
perfect matching added to the even part. Thus the extremal candidate,
its coefficient and its single-sided matching construction are prior
art; they must retain attribution.

Theorem 8 proves R>=3k^(2/3)/2-sqrt(k/2) for a nearly-perfect
matching of size k. The concluding remark explicitly discusses the
factor 2^(2/3) between that coefficient and Proposition 7. Conjecture 9
asks for some positive absolute coefficient for arbitrary matching
number, and the following paragraph suggests the finite coefficient
one and asks about limiting optimal coefficients. These are distinct
questions. The new theorem identifies the exact limiting coefficient
for all graphs, and does so with the stronger fractional matching mass;
it does not prove a finite zero-error 3/2^(1/3) bound.

The inspected Theorem 8 is therefore not an equivalent theorem or
an immediate stronger predecessor. Its nearly-perfect hypothesis is
additional, and its leading coefficient is smaller. Conversely, the
new result asymptotically strengthens that statement and settles the
specific limiting-constant problem in that inspected version, subject
to the separate question of whether another source already did so.
This does not certify the present global open status or priority.

## Classical ingredients and possible indirect implication

The previous primary-source receipts establish R>=m/rho and the
degree-product spectral machinery in Favaron--Mahéo--Saclé, including
the [2003 MATCH paper](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf).
The earlier structural audit inspected
[Elphick--Wocjan, *Bounds and power means for the general Randić
index*](https://arxiv.org/pdf/1508.07950), which records the spectral
family and attribution. This round relies on those explicit existing
receipts, not a claim to have reread every page of those papers.

In particular, the auxiliary bipartite inequality R>=sqrt(m),
weighted Cauchy, AM-GM, degree-threshold counting and fractional
matching capacities are classical tools. Neither an elementary
reciprocal manipulation nor a new agent workflow is a mathematical
novelty claim. The potential contribution is the quantified joint
ledger: unused internal coefficients pay for cross-denominator
inflation while the retained matching contribution remains protected,
followed by the two threshold choices giving the unrestricted sharp
coefficient.

The classical ingredients in the inspected receipts do not by their
named direct substitutions supply that paid ledger. Merely combining
F^2<=Rm with m<=2R^2 gives a smaller coefficient, and using
the generic complementary parameter bound without additional volume
information also loses the sharp constant. This excludes those
specific shortcuts; it does not show independence from every possible
combination of older inequalities or an equivalent formulation through
fractional covers, degree bounds or graph parameters.

The recent
[Liu--Nan--O--Zheng preprint, arXiv:2607.23918v2](https://arxiv.org/html/2607.23918v2)
appeared again in the new query outputs. Its upper bound on R and
maximum of R minus ordinary matching number have already been checked
in the receipts and have the opposite extremal direction. No fresh
claim about its full contents or concluding remarks is made here.

## Exactly two new queries and their result

After checking the previous query logs, the new strings were:

```text
"Randić" "matching" "2^{1/3}" asymptotic
"Randic" "matching" "unused" "sharp"
```

The results led back to the already inspected upper-bound paper,
older ordinary-matching difference bounds, and unrelated index or
matching topics. No new primary statement asserting the sharp
unrestricted lower coefficient was returned. No further queries were
issued. Search-engine timestamps and results combining separate papers
were not treated as priority evidence. No external AI trace was used
as mathematical or bibliographic authority.

The 2022 Randić survey, the 2026 bond-incident-degree survey, the
inaccessible recent subcubic source and citation-database limits
identified in the receipts remain actual coverage gaps. This bounded
comparison is not a comprehensive MathSciNet/zbMATH, book, all-language,
unindexed-preprint or forward-citation audit. A missed equivalent theorem
or later resolution remains possible. Search misses do not establish
that a result never existed.

## Disposition

This is materially stronger than another registry witness, the
coefficient-one theorem alone, or the earlier conditional structural
result: it determines a precise unrestricted asymptotic extremal
constant already singled out by a directly relevant primary source.
That is a concrete reason to retain it as the central candidate result
and seek further expert assessment if publication is later pursued.

State that the proof is independently checked by AI agents, the
construction is inherited, classical inequalities are credited, and
historical priority remains unconfirmed. Do not call it first,
never-before-existing, externally refereed, award-winning, or ready for
submission on this report alone. No discovered duplicate presently
justifies discarding the accepted mathematics as a rediscovery, and
no bounded search can certify originality.
