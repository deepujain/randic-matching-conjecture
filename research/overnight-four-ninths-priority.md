# Bounded priority and significance comparison for the four-ninths remainder

Written 2026-11-28. **Retain the checked theorem as a substantive research candidate; historical priority remains unresolved.** This bounded comparison found no source asserting the same unrestricted sharp-coefficient lower bound with the stated fractional-matching parameter and four-ninths error, and no checked general theorem implying it. It does not certify originality or a current worldwide open status.

The target is the new exact-source chain `overnight-randic-reciprocal-moments.md` (`724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`) and `overnight-randic-additive-tail-schedule.md` (`104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`), integrated in manuscript checkpoint `003bdd9ed986f1773a1b1ec7ab706af45b37ac117e675413f0c8c5fd90d490f4`:

    R(G)>=[3/2^(1/3)] F(G)^(2/3)-C F(G)^(4/9)

for every finite simple graph and one absolute C. Here R is the ordinary unordered-edge Randić index, and F is the **maximum fractional matching mass**, not minimum maximal matching, a count of perfect matchings, or an arbitrary fractional matching. This report compares scope and possible implication; mathematical correctness is established by the separate exact-source audits.

## Search discipline and actual coverage

Before choosing queries I read the existing sharp-coefficient, coefficient-one, sparse-core, structural, independent-literature and skeptical-referee receipts, together with `research/NOVELTY-AUDIT-DECISION.md`. Their broad matching, fractional, two-thirds, Cauchy, partition, sharp-coefficient and citation searches are exhausted within this campaign. Their negative results do not accumulate into a probability of novelty. Earlier dispositions assessed weaker proof checkpoints and cannot serve as findings that this stronger theorem is useless or already known.

Exactly four new query strings targeted the new subleading statement rather than repeating those broader searches:

```text
"Randić" "matching" "4/9"
"Randić" "fractional matching" "asymptotic"
"Randić" "matching" "remainder"
"Randić" "matching" "error term" "sharp"
```

These were sent together in one search call. Combined outputs were inspected; the tool did not partition each result by its originating query, so this report makes no per-query zero-hit claim. Results included the already checked 2026 upper-bound paper, unrelated zeroth-order indices, Randić energy, chemical ring-current matching counts, publication-page term aggregation, and a newly checked generic sandwich-index manuscript. A secondary problem list happened to contain both a Randić problem and an unrelated four-ninths problem; their co-occurrence is not a mathematical connection.

No fifth query was issued. No retries of the known inaccessible survey, recent subcubic article, subscription survey, or citation-database endpoints were made. No source-access failure arose in the new retrievals. Existing coverage gaps therefore remain open rather than being silently cleared.

## Closest primary source: stronger coefficient, parameter and error scope

[Akbari, Ghasemi Nezhad, Ghazizadeh, Haslegrave and Tohidi, *Lower bounds for the Randić index in terms of matching number*, arXiv:2402.12884v2](https://arxiv.org/html/2402.12884v2), Section 5, was reopened for this new error-term comparison. Proposition 7 supplies the inherited matched complete-bipartite sharpness family. Theorem 8 assumes an ordinary nearly-perfect matching of size k and gives `R>=3k^(2/3)/2-sqrt(k/2)`. Conjecture 9 and its following discussion concern arbitrary maximum matching and its optimal limiting coefficient. The final remark already identifies exceptional matching edges with large degrees and low-degree neighbors as an obstruction. Thus the example, target constant and qualitative neighbor-degree issue are established prior context. The inspected theorem neither has the unrestricted fractional parameter nor the sharp coefficient `3/2^(1/3)` of our target. Its square-root error has a smaller leading coefficient, so comparing only error exponents would misrepresent the overlap. This confirms a precise difference from this version, not absence of later or independent resolutions.

For ordinary maximum matching nu, the fractional statement also identifies the sharp limiting coefficient because `F>=nu`, `F->infinity` when `nu->infinity`, and the inherited sharp family has `F=nu`. One should not obtain a finite signed-error corollary merely by replacing F by nu independently in its positive and negative terms. For sufficiently large argument the function `K_*x^(2/3)-Cx^(4/9)` is increasing; that elementary extra step, followed by enlargement of the bounded-mass constant, justifies a corresponding asymptotic finite-error corollary if needed. The main result remains the stronger fractional formulation.

## New generic-bound lead: a checked direct exclusion

[Knor, Lužar and Škrekovski, *Sandwiching the (generalized) Randić index*, manuscript dated 22 January 2016](https://www.academia.edu/145996319/Sandwiching_the_generalized_Randic_index) was newly exposed by the query results. I read its accessible manuscript text, including its index definitions and extremal statements. This is a third-party-hosted copy of primary manuscript content; no publisher bibliographic verification is claimed. It studies degree-minimum/maximum surrogates, in particular

    R'(G)=sum_(uv in E)1/max(d_u,d_v),
    R''(G)=sum_(uv in E)1/min(d_u,d_v),
    R'<=R<=R'',  R'+R''=n

for graphs without isolates, and their extremal values in connected graphs and trees. Searchable matching occurrences are in references to restricted tree results; no fractional-matching or new target theorem was identified. These are related reciprocal-degree tools, not a demonstrated duplicate.

A direct limitation of the displayed lower sandwich can be checked on the **already inherited** sharp matching-core family, with `t^3` core vertices of degree `t+1`, t hubs of degree `t^3`, and even t:

    F=(t^3+t)/2,
    R'=t^3/[2(t+1)]+t=(1/2)t^2+O(t),
    R=(3/2)t^2+O(t).

Thus the lower surrogate alone loses a factor three at leading order on the target extremal sequence. Its identity with R'' and the number of vertices does not directly repair that lower bound. This excludes the named direct substitution, not every conceivable combination of that paper with other inequalities. No priority claim is attached to this elementary diagnostic.

## Other checked comparison and inherited machinery

[Liu, Nan, O and Zheng, *A sharp Randić bound for König–Egerváry graphs and a conjecture of Aouchiche, Hansen, and Zheng*, arXiv:2607.23918v2](https://arxiv.org/html/2607.23918v2) was reopened to confirm direction. Its displayed central bound is `R<=sqrt(nu(n-nu))` for König–Egerváry graphs, and its extremal objective maximizes `R-nu`. That upper-bound problem does not duplicate this lower bound. I make no new whole-paper correctness finding or claim about its concluding remarks.

The prior primary-source receipts already establish the spectral index premise `R>=m/rho`, degree-product Rayleigh estimates, weighted Cauchy, AM–GM, and the known graph constructions. They retain their existing credit; this round does not claim to have freshly reread every classical paper. Degree-threshold counting, the variance identity for a Cauchy gap, and square completion are elementary methods, not separate novelty claims.

The candidate contribution of the new step is specifically the quantitative aggregate ledger: actual neighbor reciprocal degrees reduce the matching exception; low-degree exception is charged to the retained matching Cauchy gap; a stated fraction of the **same** unused surplus is spent; the scalar retained leading coefficient remains one. A separate original graph witness then supplies a fixed partition while a fresh cumulative-loss schedule delivers four-ninths. Naming those steps describes the checked proof difference; it does not establish that no earlier equivalent payment argument exists. The agent roles and workflow provide auditability, not mathematical originality.

## Significance and stopping decision

Relative to the closest inspected primary statement, the full result reaches the construction's sharp asymptotic coefficient for arbitrary graphs and for the stronger maximum fractional parameter. The four-ninths refinement supplies a quantitative uniform approach to that coefficient beyond the previous square-root proof checkpoint. It is more substantial than additional registry witnesses or a new decimal instance of a known construction. The explicit finite constants are extremely large, and no application, algorithmic speedup or practical numerical guarantee has been demonstrated.

Four-ninths is not known optimal here: the inherited family requires correction of order one-third, and a universal one-third upper error remains unproved. The result is also not the finite zero-error sharp-coefficient bound. Correctness, novelty and significance are three separate questions: the exact-source audits support the first, this limited comparison leaves the second unresolved, and the precise match to a previously articulated extremal question supports retaining the work for serious assessment without guaranteeing publication or exceptional impact.

The untouched gaps include comprehensive forward/backward citation coverage, MathSciNet and zbMATH, books, non-English and unindexed work, the inaccessible recent subcubic article and surveys recorded in earlier receipts, and possible indirect graph-parameter formulations. Repeating the exhausted broad searches would not close them. No located source currently justifies labelling this central theorem a rediscovery, and a search miss never justifies labelling it first, never-before-existing, externally refereed or award-winning. Retain the draft with explicit priority uncertainty. Do not contact people or submit it on this report's authority.

Only this owned report was written. Exactly four new search queries; primary HTML and one readable primary-manuscript copy inspected; zero numerical experiments, mathematical computation scripts, delegates, core/manuscript edits, contacts, submissions, publication, payments or new keys. Query output timestamps were not treated as publication dates, and secondary AI traces or bibliographic term co-occurrences were not treated as theorem evidence.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "bounded four-ninths priority and significance comparison",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Exact parameter, inequality direction, coefficient and hypothesis comparisons made against readable primary statements."],"limits":["Historical priority unresolved."]},
    "scope_discipline": {"status":"pass","evidence":["Exactly four new targeted queries; only assigned report written."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Exhausted query records read first; exact statements, source URLs, new lead and direct implication limitation recorded."],"limits":["Known inaccessible sources and comprehensive citation coverage remain uncleared."]},
    "policy_compliance": {"status":"pass","evidence":["No repeated inaccessible retrievals, contacts, submissions, compute, new keys, delegates or shared edits."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Unique owned report; mathematical sources and manuscript untouched."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Bounded search receipt and qualified retain decision delivered."],"limits":["No comprehensive novelty certification or publication decision."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed new source access or recovery action arose."]},
    "learning_quality": {"status":"pass","evidence":["New generic sandwich lead excluded as direct sharp-coefficient implication using inherited extremal family."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Public sources and mathematical artifact hashes only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Search misses separated from absence, primary-copy access from publisher verification, and proof correctness from priority and significance."],"limits":[]}
  },
  "decision": "ready"
}
```
