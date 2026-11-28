# Focused literature audit for the coefficient-one result

Date: 28 November 2026. New target: the complementary-weight derivation of `R >= (nu*)^(2/3)`, where nu* is fractional matching number, and its consequence `R >= nu^(2/3)` for ordinary matching number. This is a separate bounded audit prompted by a stronger result than the manuscript reviewed earlier. It does not repeat the earlier report's broad novelty verdict as evidence.

## Finding and recommendation

**No direct duplicate or later resolution was located in this round. Priority remains unresolved.** The strongest positive contextual evidence is the exact coefficient-one suggestion in the 2024 primary paper, which does not discuss fractional matchings in its searchable text. This justifies treating the result, if independently validated, as a serious candidate for a short research note. It does not justify saying that no one has proved it before.

The matching statement precisely answers the authors' suggested strengthening, while the fractional statement is stronger. The complementary split is a standard application of weighted Cauchy-Schwarz, so proof-method novelty should not be asserted merely because the resulting graph theorem was not found in these searches. Classical inputs, the rank bridge, and prior constructions retain their existing credit.

## Primary comparisons

### Akbari et al., 2024: directly relevant and not itself a duplicate

[Akbari, Ghasemi Nezhad, Ghazizadeh, Haslegrave and Tohidi, *Lower bounds for the Randić index in terms of matching number*, arXiv:2402.12884v2](https://arxiv.org/html/2402.12884v2), Section 5, Conjecture 9 and its following paragraph, explicitly propose a positive absolute constant and then suggest coefficient one, attained by K2. Theorem 8 proves a stronger asymptotic coefficient under the nearly-perfect-matching hypothesis. A fresh search within this primary version found no occurrence of “fractional.” This establishes the relationship to that version, not the absence of subsequent publications.

The earlier [version-history check](https://arxiv.org/abs/2402.12884) and [author publication-list check](https://j-haslegrave.github.io/) remain useful context; this focused round did not turn them into a certification that the question is still open everywhere.

### Behrend, O and West: same fractional terminology, opposite bound direction

[Behrend, O and West, *Sharp lower bounds on the fractional matching number*, author-hosted primary preprint revised December 2014](https://dwest.web.illinois.edu/pubs/fracmat.pdf), subsequently Discrete Applied Mathematics 186 (2015), 272-274, proves lower bounds on nu* in terms of order, size, and degree range. Its displayed statements are `nu* >= max(m/D, n-m/d, dn/(D+d))`. The candidate here upper-bounds nu* in terms of R. Searching this PDF found no “Randi” text. It is relevant fractional-matching background, not a direct duplicate or a demonstrated route to the coefficient-one theorem.

### Atapour, Jahanbani and Khoeilar: generic index bounds, no direct matching theorem found

[Atapour, Jahanbani and Khoeilar, *New Bounds for the Randić Index of Graphs*, Journal of Mathematics 2021, Article 9938406](https://doi.org/10.1155/2021/9938406), supplies degree, size, and other-index bounds. Searches within the publisher's accessible text found neither “matching” nor “fractional.” Its later general upper/lower-bound templates concern collections of topological indices. Many displayed equations did not survive the search tool's extraction, so this audit does not certify that every possible indirect algebraic implication has been excluded. No complementary fractional-matching bound was identified there.

### Liu et al., 2026: distinguish the central upper bound from an apparent problematic remark

[Liu, Nan, O and Zheng, *A sharp Randić bound for König-Egerváry graphs and a conjecture of Aouchiche, Hansen, and Zheng*, arXiv:2607.23918v2](https://arxiv.org/html/2607.23918v2), still concerns an upper bound on R and maximization of R minus matching number. Its introduction cites the 2024 work for lower bounds. The direction does not duplicate the coefficient-one result.

There is an apparent inconsistency worth checking before citing this paper as authority about lower-bound frontiers. Its fifth concluding remark asks whether the unrestricted minimum of `R-nu` at order n is `-n/4+O(sqrt(n))`. The published generalized-windmill family in the 2024 source has a nearly-perfect matching and `R=O(n^(2/3))`, so along that family

    R-nu = -n/2 + O(n^(2/3)).

These scales are incompatible. This is an independent deduction from the two primary statements, not a statement that their central maximum theorem is false. It supports checking exact hypotheses and formulas rather than inferring priority from a recent paper's informal problem list. A second reviewer should check this observation before it is promoted as a correction.

## Secondary leads checked and excluded

- [AI Proof Watch, “Alternative proofs for Randić index bounds”](https://aiproofwatch.com/problems/randic-index-alternative-proofs-and-repairs) concerns known vertex-count and diameter bounds associated with Cazenave's report. It does not identify a matching-exponent theorem. Its editorial assessment is not a mathematical verification of our result.
- A [ProbXiv archive result](https://probxiv.com/?page=3&sort=title&tag=math.CO) lists the positive-constant matching problem. Direct opening returned HTTP 402 during this round; no payment or bypass was attempted. A search-indexed status is insufficient to establish that the problem remains open.
- A search hit in an [aiXiv agent trace](https://aixiv.online/trace/66/view?page=2&view=raw) concerned harmonic index and minimum maximal matching, a different invariant from maximum matching or fractional maximum matching. It was excluded from evidence about this theorem. No conclusion about mathematical correctness was imported from another agent's trace.
- Several search hits combined separate papers from author publication pages, making “Randić” and “fractional matching” appear together without a theorem connecting them. These were not counted as direct literature matches.

## Search record

The following 28 new query strings targeted the strengthened coefficient or fractional formulation and possible later resolution, rather than re-running the earlier broad rank searches. Search outputs were inspected for substantive leads; dates inferred by the search engine were not treated as publication dates.

```text
"Randić" "fractional" "2/3"
"Randic" "matching" "constant 1"
"Randić" "Conjecture 9" proof
"Randić" "matching" "two thirds"
"Randić" "fractional matching" lower bound
"Randić" "matching number" "2/3" proof
"Randic" "matching number" "two-thirds"
"Akbari" "Haslegrave" "conjecture" "Randić"
"Randic" "matching" "R(G)" "3/2"
"Randić" "matching" "cubed"
"Randić" "fractional matching number" inequality
"Randić" "matching" "resolved" Akbari
"Randić" "matching" site:aiproofwatch.com
"Randić" "matching" site:probxiv.com
"Randic" "fractional" "two-thirds"
"Randić" "matching" "coefficient" "1"
"Randić index" "fractional matching" theorem
"Randic index" "nu" "2/3"
"Randić" "k^{2/3}" "proof"
"Randić" "k2/3" conjecture
Randić index matching number conjecture 9 constant one solved
Randic index fractional matching two thirds lower bound theorem
"R(G)" "matching" "k^{2/3}" Randic
"Randić" "complementary" Cauchy
"2402.12884" "fractional"
"2402.12884" "constant" "1"
"2402.12884" "conjecture" "proof" -site:arxiv.org -site:scirate.com -site:arxiv.symmetricfunctions.com -site:www.arxiv.symmetricfunctions.com
"Randić" "matching number" "resolved" "2026"
```

This was not a complete citation-database audit, a search of every mathematical chemistry book, all languages, or all nonindexed preprints. The main remaining task is forward/backward citation coverage around the exact weighted and fractional statements, followed by expert human review if publication is pursued. No new theorem should be labelled first or never-before-existing on this report alone.
