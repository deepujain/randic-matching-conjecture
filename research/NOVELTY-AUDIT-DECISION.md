# Targeted novelty audit: investment decision

**No-go for presenting this as established original research or funding a larger experiment campaign. Retain the proof as a candidate short note.** This is a decision under incomplete priority evidence, not a finding that the central theorem is false or already published. No direct duplicate of that theorem was located. No external human review occurred.

The accessible audit has reached its useful stopping point. Repeating the same searches or generating more counterexamples is not justified. Reopen the paper upon new primary evidence, an external expert check, or a substantive strengthening. Do not label the whole note a rediscovery without a source for an equivalent central theorem.

## Claim-by-claim comparison

| Component | Located evidence | Disposition |
| --- | --- | --- |
| Generalized windmill and its index formula | Akbari et al. 2024, Proposition 7 | Known construction |
| Complete bipartite graph with a matching inside each part | Favaron, Mahéo, Saclé 2003, printed p.14 | Known pattern; earlier attribution incomplete |
| Rank at most twice fractional matching number | Chen and Guo 2022, explicitly attributed in Wu and Lu 2025 | Known bridge, now cited |
| R at least m divided by spectral radius | Favaron et al. 2003, printed p.21, Theorem 4.11 | Known ingredient |
| R at least square root of m for triangle-free graphs | Same source, printed p.19, Theorem 4.2 | Known edge premise, broader than bipartite |
| Fractional matching squared at most mR | No equivalent located in accessible audit | Central novelty candidate; priority unresolved |
| General positive-constant matching lower bound | Follows from that lemma and the classical edge bound; implies the literal inspected 2024 Conjecture 9 | Potential short-note contribution conditional on priority |
| Rank exponent and finite witnesses | Correct deductions using known ingredients and constructions | Supporting consequences, insufficient for a breakthrough claim |

## Forward citations and equivalent formulations

The [forward-citation audit](audit-forward-citations.md) queried OpenAlex's exact source record and inspected all two returned citing records. Liu et al. studies an upper bound and difference maximization, not our lower bound. The other is a recent subcubic-graph article, [DOI 10.1016/j.dam.2026.11.041](https://doi.org/10.1016/j.dam.2026.11.041). Its publisher text was inaccessible. Its restricted stated scope differs, but an overlapping introductory lemma cannot be excluded. Two indexed citers are not guaranteed to be all actual citations. Semantic Scholar returned HTTP 429.

The [classical-equivalence audit](audit-classical-equivalents.md) searched 33 additional formulations and identified the specific 2022 rank prior art. It also derived the stronger harmonic-index form `nu_f^2 <= mH <= mR`. A published harmonic-index inequality could therefore subsume the proposed lemma. Targeted searches found no checked duplicate, but that trail is not exhausted. Search counts do not yield a probability of novelty.

## Primary PDF inspection

Source: O. Favaron, M. Mahéo and J.-F. Saclé, *The Randić index and other Graffiti parameters of graphs*, MATCH 47 (2003), 7-23. [Journal PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf).

The lead downloaded the image-only PDF, rendered its pages, and directly read printed pp.14, 19 and 21. SHA-256: `d930e5fef9a30b5eb942524c49cf28fa9133c65961263aac6ea5790ef35546b5`. The copyrighted PDF is not redistributed here.

Printed p.14 constructs K_(3q,2q), for even q at least 10, and adds a perfect matching inside each class. This is our construction pattern, although our parameter sequence and rank calculation differ. Printed p.19 states the triangle-free edge bound; p.21 states the spectral bound. Only those inequalities are used, not the survey's equality descriptions. This closes the prior report's PDF-retrieval gap.

For the rank bridge, the original 2022 publisher full text was inaccessible. The exact inequality and attribution are explicit in [Wu and Lu 2025, introduction](https://arxiv.org/html/2507.04728v1). This is direct inspection of a later primary paper, not a claim to have read the original theorem page.

## Corrections and final scope

The manuscript now credits the 2022 rank result and the 2003 construction and spectral ingredients. Self-contained proofs remain. The three-page PDF was regenerated without compiler warnings and all pages visually inspected. No mathematical claim required retraction.

Coverage excludes comprehensive MathSciNet, zbMATH, books, non-English and unindexed work. The result is **unverified originality with definite inherited components**. No submission, external contact, paid compute, or new experiment campaign followed this audit.
