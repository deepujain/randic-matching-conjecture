# Skeptical novelty referee report

Date: 27 November 2026. Scope: the current `manuscript.tex`; independent fresh literature searches and comparison with primary sources. This is an AI-assisted critical assessment, not an external human referee report. Earlier agent verdicts were not treated as evidence that a claim is new.

## Recommendation

**Retain as a potentially useful short mathematical note; do not submit or market it as a novel breakthrough yet.** The general matching lower bound is the one result that could justify further work. The exact registry counterexamples alone are weak publication material because a published construction already implies them. I found no direct duplicate of the weighted fractional-matching inequality in this bounded search, but that does not establish priority. There is a concrete next gate: exhaust the citation trail for the weighted lemma and the 2024 matching conjecture. If a prior source already implies the same general lower bound, substantially downgrade the paper to a reproducible research record unless a stronger result survives.

Calling the whole document useless would be unsupported: a correct theorem connecting an explicit previously stated conjecture to a short proof has mathematical content. Calling it award-winning would be equally unsupported. The current evidence supports a modest research note with unresolved novelty.

## What appears inherited and what remains a novelty candidate

| Item | Assessment |
| --- | --- |
| Generalized windmill construction and its Randić formula | Explicit prior art in Akbari et al., Proposition 7. Do not claim a new graph construction. |
| Failure of every linear rank-versus-index bound | Elementary rank deduction from that published family. Useful correction of a registry, but a weak stand-alone research contribution. |
| Obstruction to exponents below 3/2 | Already implicit in the same family's index asymptotics once rank is calculated. The new both-parts-matched version adds nonsingularity and a perfect matching, rather than creating the basic exponent obstruction. |
| Edge bound `m <= 2R^2` | Classical, and weaker than the cited Bollobás-Erdős theorem. Self-contained reproof is exposition, not novelty. |
| Weighted lemma `F^2 <= Rm`, hence `nu^2 <= Rm` | Central candidate. Its proof uses standard Cauchy-Schwarz and AM-GM; simplicity neither proves nor disproves novelty. No matching duplicate located in this search. |
| Rank bound `r^2 <= 4Rm` | Application of the weighted lemma via a cycle cover in a nonsingular principal minor. The rank-to-fractional-matching bridge belongs to classical combinatorial matrix theory; it needs a citation audit rather than an invention claim. |
| General `R >= 2^(-1/3) nu^(2/3)` | Potentially meaningful because it implies the literal existence statement in the inspected 2024 Conjecture 9. It does not prove their stronger proposed coefficient 1. Later resolution history remains unconfirmed. |
| Bipartite coefficient 1 for matching | A valid consequence if the lemma is correct, but the auxiliary `m <= R^2` premise is classical and even extends to triangle-free graphs. Restricting the statement to bipartite graphs leaves scope on the table. |

## Primary sources freshly checked

1. [Akbari, Ghasemi Nezhad, Ghazizadeh, Haslegrave and Tohidi, arXiv:2402.12884v2](https://arxiv.org/html/2402.12884v2), specifically Section 5, Proposition 7, Theorem 8, Conjecture 9. The paper proves the order-of-growth lower bound for nearly-perfect matchings and states the general positive-constant version as a conjecture. Its text separately suggests coefficient 1. The windmill family and its index formula are explicit. This confirms relevance, not current open status.
2. The [arXiv version history](https://arxiv.org/abs/2402.12884) presently lists v2, 20 August 2024, as the latest version. [Haslegrave's own publication list](https://j-haslegrave.github.io/) still places this title among submitted papers and preprints. Neither fact rules out an independent later resolution elsewhere.
3. [Liu, Nan, O and Zheng, arXiv:2607.23918v2](https://arxiv.org/html/2607.23918v2), abstract and introduction. This proves an upper bound on R in terms of matching number and order for König-Egerváry graphs, and settles a difference-maximization problem. The inequality direction and extremal objective differ from this manuscript's lower-bound problem. It cites Akbari et al. as recent work on lower bounds. Its existence is not a duplicate result.
4. [Bollobás and Erdős, *Graphs of extremal weights*, 1998](https://combinatorialpress.com/article/ars/Volume%20050/volume-50-paper-18.pdf). The primary PDF was reached, but this search tool returned image-only pages without extracted text. The exact theorem statement should be retained only on the strength of its direct page inspection in the earlier audit, not represented as freshly text-verified here.

Odile Favaron, Maryvonne Mahéo and Jean-François Saclé, [*The Randić index and other Graffiti parameters of graphs*, MATCH Commun. Math. Comput. Chem. 47 (2003), 7-23](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf) reports `R >= sqrt(m)` for triangle-free graphs as Theorem 4.2. Direct PDF opening timed out during this round; the journal’s [official contents page](https://match.pmf.kg.ac.rs/content47.htm) independently confirms title, authors, year and pagination. This is a concrete citation lead, not a fully checked attribution. If its premise is confirmed, the weighted lemma immediately gives the same coefficients currently stated only for bipartite graphs throughout the triangle-free class. A related classical spectral premise is `rho^2 <= m` for triangle-free graphs. The lead was notified so this scope issue can be checked independently.

## Publication weaknesses independent of novelty

- A three-page self-contained proof is better than a large agent narrative, but the main matching consequence is buried below rank framing. If novelty survives, lead with the precise general extension of the 2024 conjecture and distinguish it from the stronger constant and asymptotic questions.
- Exact finite graph certificates are useful for auditability; they are not evidence of novelty and cannot validate a universal analytical theorem.
- Three independent prompts to the same model family are correlated evidence, not the equivalent of three expert human referees. The repository should describe them accurately.
- Remove any suggestion that finding six registry syntax rows is solving six independent research problems. The manuscript currently correctly counts three distinct inequalities.
- The bipartite optimal coefficient is attained by K2. That elementary finite equality does not demonstrate a sharp asymptotic multiplier. The current caution should remain.
- No practical chemistry, network-analysis, or algorithmic utility has been demonstrated by these inequalities. Do not add such claims to make the paper sound more important.

## Search record and limits

The fresh web search covered the following 29 query strings, with results dominated by the 2024 preprint, the 2026 upper-bound paper, surveys, and unrelated Randić-energy papers:

```text
"Randić" "fractional matching"
"Randić" "matching number" "Conjecture 9"
"Randic" "rank" "3/2"
"Randić" "matching" "Rm"
"Lower bounds for the Randić index in terms of matching number"
"Randic index" "fractional matching number"
"Randić index" "matching" "2/3"
"Randić" "rank" "fractional"
"Randić" "matching" "Cauchy"
"Randic" "matching" "sqrt" "m"
"Randić" "matching" "two-thirds"
"2402.12884" -site:arxiv.org -site:scirate.com -site:arxiv.symmetricfunctions.com -site:www.arxiv.symmetricfunctions.com
"Randić" "matching" "Cauchy-Schwarz"
"Randić" "matching number" "lower" "2025"
"Randić" "matching number" "lower" "2026"
"Randić" "adjacency rank"
"Lower bounds for the Randić index in terms of matching number" journal 2025 doi
"Randic" "fractional matching" inequality
"Randić index" "ν" "m" matching lower bound
"Randić index" "matching number" conjecture Akbari Haslegrave resolved
"matching number" "Randić index" "squared"
"fractional matching" "Randić index" bound
"rank" "Randić" "m" inequality
"Randic index" "matching" "2^{-1/3}"
"Randić" "matching" "fractional" -energy -forcing -outdegree -hypergraph
"Randić" "rank" "three halves"
"Lower bounds for the Randić index" resolution conjecture
"match47_7-23" "Randi"
"MATCH" "47" "7-23" Randic 2003
```

This was a bounded search, not systematic coverage of MathSciNet, zbMATH, all non-English papers, books, unindexed preprints, or forward citations. Search-result timestamps were not trusted as publication dates. Randić energy and the ordinary index were kept distinct. A failed search is not evidence of absence. No external people were contacted and no paper was submitted.

## Concrete go/no-go gate

Proceed only with a finite novelty audit centered on the weighted lemma and general matching bound. Require either a documented absence of direct duplicates across the relevant citation trails (still qualified, never absolute) plus a human expert check, or a genuinely stronger new theorem. If an equivalent published bound is found and no stronger claim remains, preserve the certificates and correction note, label the work as rediscovery, and move research effort elsewhere. Do not fund more graph enumeration merely to obtain another larger counterexample to an already refuted linear inequality.
