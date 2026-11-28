# Priority comparison for the universal sharp additive harmonic bound

Written 2026-11-28 UTC. Bounded independent source comparison. **Assessment: retain the reviewed universal sharp additive theorem as a substantive candidate result in extremal graph indices; historical priority remains unconfirmed.** No direct predecessor was identified in the primary statements inspected here or in the two new exact-constant searches. This is not a novelty guarantee, external peer review, or an award assessment.

## Exact new statements and prior audit boundary

The new target is stronger than the degree-conditional result discussed in the previous weighted-source comparison:

    For every sequence with F->infinity,
    limsup [sqrt(8F)-H]<=31/8,

with a sequence attaining this limiting deficit. Here `F` is maximum fractional matching mass, and `H=sum 2/(d_u+d_v)` is the ordinary harmonic index. The independently reviewed source is `overnight-harmonic-effective-cross-volume.md`, SHA-256 `5ebd4063ecac0518df8eda10cd4bbf308abca2349e673250beb58acd626ea215`.

The second reviewed target, `overnight-harmonic-finite-frontier.md`, SHA-256 `8183cf5456e5bbbdb4dd4a14c0174b9b582143a2fcb3255f1cdd849d61ff1b46`, proves the strict finite inequality

    H>sqrt(8F)-31/8 for F>=16*10000^4.

It leaves the range below that threshold unresolved. An equivalent formulation useful for source comparisons is the eventual strict bound

    8F<H^2+(31/4)H+961/64.

The quantity squared, `H+31/8`, is positive, so this equivalence has no sign qualification in the asserted range. The asymptotic theorem alone would retain a vanishing error rather than justify this exact finite polynomial.

Before searching, I read the existing harmonic literature, sharp-literature, additive-literature and weighted-source-comparison reports and their exhausted-query records. The latter three current hashes are respectively `229e2a1d6e4183d223c215a07657e71a39bc2729aa52f9976ef1027599180256`, `41a5d28466802135cc87c9730ed446fb3da031936aea55932ee11dc81db21f2c`, and `a97b6f4711fb4cbe1cb6325accadae9f2b83a30e0cd3f63785b8500cd99c8e30`.

## Primary statements compared directly in this audit

### Published construction: substantial overlap, distinct second-order calculation

[Bıyıkoğlu, MATCH 96 (2026), 1097-1099](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf), Theorem 1, uses `(k K_2) join independent_b` and gives

    H=k/(b+1)+4kb/(2k+b+1).

Its purpose is a saturation-number counterexample, not a universal fractional-matching lower bound. All three primary PDF pages were accessible and inspected.

**Independent deduction, not a theorem attributed to that paper:** set `k=2b^2` and restrict to even `b`. Use `b` cross edges to match the hubs to both endpoints of `b/2` blade pairs; the remaining blade pairs complete a perfect matching. Thus `F=2b^2+b/2`. The displayed formula gives

    H=4b-5/2+O(1/b),
    sqrt(8F)=4b+1/2+O(1/b),

so this published sequence has deficit tending to **3**. It already supplies sharp leading coefficient `sqrt(8)`, but this substitution does not supply the new additive constant `31/8`. The local clique-hub/private-leaf sequence is a modification of an attributed family; its historical priority has not been certified independently.

### Saturation theorems: different invariant and direction

[Gupta, arXiv:2606.15761v3](https://arxiv.org/html/2606.15761v3), Theorems 2, 4, 5 and the surrounding discussion were reopened as primary HTML. Theorem 4 repeats the join formula and the unbounded saturation separation. Theorem 5 states `H<4s`, for minimum maximal matching size `s`; Theorem 2 is a tree bound. None of these statements supplies a universal lower bound on `H` in terms of fractional matching mass. No additive `31/8` theorem was located in the inspected version.

### Classical inequalities: shared tools, insufficient direct substitutions

[Ilić, arXiv:1204.3313](https://arxiv.org/html/1204.3313), Section 2, explicitly gives `H>=2m^2/M_1`, with `M_1=sum d_v^2`, by Cauchy-Schwarz. This passage was directly reopened. On the local private-leaf sequence, elementary degree counting gives `m~4b^3` and `M_1~16b^5`, so this bound has right side asymptotic to `2b`, while the sharp target is asymptotic to `4b`. Direct substitution therefore loses the leading coefficient; it cannot explain the sharp additive theorem on that sequence. This excludes a specific shortcut, not all consequences of known degree bounds.

[Rodríguez and Sigarreta, MATCH 78 (2017), 387-404](https://match.pmf.kg.ac.rs/electronic_versions/Match78/n2/match78n2_387-404.pdf), Theorems 2.7 and 2.8 and their proof passages were reopened. They compare generalized degree-sum indices using Jensen/Cauchy. Theorem 2.7 with `alpha=-1`, `beta=1` recovers `H>=2m^2/M_1`, using their normalization `H=2H_-1`. These inspected statements contain no fractional matching parameter or sharp additive constant. Classical inequality machinery must be credited; it does not establish methodological novelty for the local argument.

## What changed in significance

The previous weighted-source report correctly limited the conditional theorem's significance because it lacked a reduction from arbitrary graphs to its degree assumptions. That specific limitation is now superseded by the reviewed universal theorem. It should not be repeated as if the present result were still confined to a prescribed partition class.

The present mathematical contribution, conditional on continued correctness and priority checks, is precise: a universal second-order extremal bound, with the optimal limiting additive constant identified by a construction, plus an explicit eventual finite theorem with that same constant. This is stronger than an optimal growth exponent, an optimal leading coefficient with an uncontrolled remainder, a nonsharp bounded deficit, or a collection of successful experiments.

The useful proof mechanism is the structural conclusion that every nonnegative-deficit sequence saturates effective weighted cross volume. This forces almost all greedy-selected original degrees to the useful `4b^2` scale; the remaining hubs retain a sufficient `b^2` floor to control their aggregate loss. The finite extension quantifies this argument and proves that its lower certificate increases with both defects. These are concrete mathematical steps, rather than extra precision asserted from an asymptotic estimate.

The ingredients themselves remain elementary: fractional matching capacities, weighted Cauchy, reciprocal tangent bounds, greedy deletion, and scalar optimization. No claim of a new general algorithm or foundational inequality is warranted merely from combining them. The exact universal theorem is the candidate contribution; its depth and venue fit require specialist judgment. The explicit threshold is very coarse and does not make the remaining graph family enumerable. The all-mass finite constant remains open in this work, and the construction remains close to known examples. These limitations matter, but do not make the reviewed universal theorem empty or justify discarding it as unsupported prose.

## Specific unread sources and priority limits

The following theorem bodies remain **unread in this audit and unresolved from the earlier source trail**:

- Deng, Balachandran and Elumalai, *Some tight bounds for the harmonic index and the variation of the Randić index of graphs*, Discrete Mathematics 342 (2019), 2060-2065, [DOI](https://doi.org/10.1016/j.disc.2019.03.022). Earlier ordinary primary retrievals exposed abstract/metadata but not theorem bodies. Its degree-mean-rate inequalities could require an indirect-implication check. The failed route was not repeated.
- The same authors' *Sharp bounds for the harmonic index and variation of Randić index of graphs with given minimum and maximum degree*, Ars Combinatoria 155 (2021), 247-259, [primary volume listing](https://combinatorialpress.com/ars/vol155/). The listing confirms the item, not the content of its unread theorem system. No claim that it cannot imply a relevant bound is made.

The Lin-framework substitution route was already analyzed in the saved framework/source-comparison reports; no new source-body claim or repeated query is made here. Restricted tree/unicyclic results and the older survey are similarly prior-context evidence, not newly read sources in this bounded audit. A citation/index search beyond the present budget, and full theorem-level checks of inaccessible works, could still change the priority assessment. Absence from these inspected sources does not establish absence from the literature.

## New query receipt

Exactly two new targeted search-engine queries were executed after reviewing the existing lists:

```text
"harmonic index" "31/8"
"harmonic index" "31/4" matching
```

These target the new sharp additive constant and its equivalent quadratic coefficient. Neither exact query appeared in the read exhausted lists. Returned material was unrelated index terminology, chemistry formulas, bibliographies and secondary pages; no source stating a duplicate was identified. Those results were not treated as primary theorem evidence. No third query, retry of the inaccessible papers, or repeated broad matching/Cauchy search was performed. Existing accessible primary URLs were reopened only for the new statement comparison.

Only this report is written. Numerical/search-experiment diagnostic usage: **0 seconds**; literature search-engine queries: **2**; no contacts, core edits, publication or new delegates. Recommendation: lead with the sharp universal additive theorem, accurately state the eventual finite extension, credit the construction lineage and classical tools, and retain **historical priority unconfirmed**. Nothing here supports “never existed,” external peer-review claims, or an award prediction.
