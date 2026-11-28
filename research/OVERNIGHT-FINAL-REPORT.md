# Overnight final report

28 November 2026 UTC. Mathematical work is complete for this campaign. All three delegated roles have completed, and no owned numerical search remains. The 25-page paper, proof records, review reports and visualization are preserved. **To be continued:** the bounded one-third correction and historical-priority assessment remain unfinished; no further research is scheduled by this campaign.

## Result in plain words

A graph is dots joined by links. Its Randić score gives less weight to a link when its endpoints have many neighbors. A fractional matching distributes weight among links, with each dot allowed at most one unit in total. We asked how large that matching can be when the score is small.

The manuscript gives a universal bound with the best possible leading coefficient, and progressively reduces its error. The final error is a one-third power times a fixed power of a logarithm. A credited family of graphs shows that at least a one-third-power error is necessary. Removing the remaining growing multiplier is not proved here. The result is analytical for every finite simple graph; enumeration only supplied diagnostics.

![Reviewed proof progression](../data/research-progress.png)

## Strongest accepted statements

Let F be the maximum fractional matching mass, R the ordinary unordered-edge Randić index, H the harmonic index, and r the ordinary adjacency rank. The [paper](../output/pdf/manuscript.pdf) proves

    R >= [3/2^(1/3)] F^(2/3) - C F^(1/3)[log(2+F)]^P

for fixed finite absolute constants C,P. The coefficient 3/2^(1/3) is sharp. The logarithmic exponent and constants are enormous and unoptimized, so this is not a practical finite numerical estimate. It implies an error O_epsilon(F^(1/3+epsilon)) for every fixed positive epsilon, but does not prove O(F^(1/3)). The inherited extremal family starts complete bipartite and adds a matching inside its larger part; the resulting graph need not be bipartite.

Other accepted results include R >= F^(2/3), matching number <= R^(3/2), and r <= 2R^(3/2), with sharp uniform constants. The harmonic argument proves H >= sqrt(8F)-185/6 universally, sharp asymptotic additive deficit 31/8, and H > sqrt(8F)-31/8 for F >= 7,777,636. The corresponding asymptotic rank deficit is also 31/8. The finite 31/8 statement at every smaller mass remains unproved here. Cross-rectangle stability concerns specified cross edges, not classification of an entire near-extremal graph.

## Method and review

The proof keeps the original degrees and accounts separately for matching weight, unused edge weight, cross edges and exceptional high-degree vertices. It reserves enough edge score to pay each deletion once. A finite iteration reduces the excess exponent by one quarter per round. Smaller preliminary steps control total lost matching mass. Every coefficient and size threshold is bounded uniformly before the graph-dependent finite number of rounds is chosen. This avoids taking an invalid limit in constants that depend on epsilon.

The [source proof](overnight-randic-slack-interface-exploration.md) and integrated manuscript each received [two](overnight-manuscript-polylog-review.md) [application audits](overnight-manuscript-polylog-second-review.md). The final [global adversarial read](overnight-final-global-adversarial-review.md) reconstructed the Randić chain and found no concrete defect. Its coverage includes definitions, original-weight identities, debts, finite schedules, restarts, all-hub counting, uniform constants and the final finite iteration. It treated the classical connected-order bound as a trusted input and did not fully reaudit the later harmonic endpoint argument; that argument retains its separate earlier reviews.

These are correlated language-model checks, not external human peer review or proof-assistant certification. One integration reviewer authored the all-hub composition; the other independently audited that fragment. The final global reviewer did not use earlier PASS labels as correctness premises. Failed shortcuts and narrower conditional conclusions remain in the research record.

The lead integrated the paper and public artifacts; bounded researcher, mathematical reviewer and exploration/literature roles wrote isolated reports, with at most three active delegates plus lead. Assignments and inherited model/reasoning limitations are recorded in the [plan](OVERNIGHT-PLAN.md) and checkpoints. No unobserved provider identity or model setting is inferred. Symbolic arguments have no random seed; numerical seeds and commands remain in their original receipts.

## Novelty and significance

The final [independent priority assessment](overnight-polylog-final-priority-assessment.md) found the saved source comparisons correctly scoped and directed, and recommended retaining a serious analytical candidate. It did not repeat the searches or independently inspect every primary paper. The [bounded comparison](overnight-polylog-priority-comparison.md) records four new targeted queries and two inspected primary statements. No duplicate was exposed in those inspected statements. This does not establish historical novelty, journal suitability or an award-level result.

Classical inequalities, the rank-to-fractional-matching bridge and extremal graph patterns retain their attribution. The candidate contribution being assessed is the exact universal lower bound and its controlled error, not invention of those ingredients. The manuscript is a research draft and is not certified submission-ready. Focused specialist proof and priority assessment would be more useful next than repeating exhausted searches or running more small graphs.

## Frozen artifacts and reproducibility

| Artifact | SHA-256 |
| --- | --- |
| [LaTeX source](../manuscript.tex) | `0ed1452320362532f6e950cd6539b0c61432438acecfdd1f66292959513c5c96` |
| [25-page PDF](../output/pdf/manuscript.pdf) | `e96d3462a633d12e6df141dae42f59ad348bf64324bf6e9d00c9ce24f4546736` |
| [Final global review](overnight-final-global-adversarial-review.md) | `0575bbb0985393b1092b95a8c983d6469833e20e3c036e2111d360d4f90fb0c3` |
| [Final priority assessment](overnight-polylog-final-priority-assessment.md) | `5c7fd132ac388b77ff1c3f9e7e4915cf766a8744729c396020bdde5f964b5700` |
| [Figure review](overnight-progress-figure-review.md) | `bc8713fbbb29a94c6c09f965311640326b50f72193d92054543aa30c8fa53a13` |

Native compilation and a warning-free PDF export passed. All 25 rendered pages were visually inspected; the last formatting-only adjustment affected two pages and both were reinspected. The final review addenda cover the frozen source hash. The PDF is 217,490 bytes. Browser checks cover all three exact witness values, every drawn vertex/edge count, switching and mobile overflow. The [editable progress figure](../data/research-progress.svg) has its own independent claim/layout review. The [checkpoint](OVERNIGHT-CHECKPOINT-23.md) preserves detailed source hashes and verification history. The frozen mathematics and PDF were not changed during final reporting.

## Resource account and shutdown

Numerical process wall time totals 2.879625 measured seconds plus 108 conservatively charged seconds, against a 3,600-second limit. Outstanding numerical reservations: zero. A filtered process inspection and live agent inspection found zero owned numerical processes and all three delegates completed. Proof writing, source reading, compilation and browser rendering are not numerical graph searches and are not counted as such. No paid compute, new keys, submissions, contacts or profile changes were used.

The automation control tool repeatedly failed internally with a hook-payload error. An authorized local fallback changed only the existing heartbeat status from ACTIVE to PAUSED; all other fields were verified unchanged. The saved configuration was read back as PAUSED. The app's automation-view tool remains unavailable, so app-level readback is not claimed. Its original finite schedule also expires shortly after the hard deadline. Any already-queued wakeup must treat this completed state as terminal and launch no new research.

The previous paper checkpoint was published as `40abbc679b2791a781d2eebf369b82beabd893cb`; its exact remote head was verified and Pages run `46157791955` succeeded. Final-report publication is verified separately after committing, avoiding a self-referential commit hash. See the [repository](https://github.com/deepujain/graph-conjecture-lab) and [live visualization](https://deepujain.github.io/graph-conjecture-lab/).
