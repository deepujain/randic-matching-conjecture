# Post-edit framing and harmonic review

Baseline comparison: `b6f3e8fda0069f2159b952b09a56f2eae3918d17`. This report inspects the working-tree corrections after all initial comments were collected. It covers HF-001–006, overlapping C01/C02/C07/C08, the research archive guide, and reproduction wording. It does not rerun numerical searches, executable diagnostics, PDF compilation, browser checks or a literature search. Only this report was written by its reviewer.

## Dispositions

| Comment | Post-edit disposition | Evidence |
| --- | --- | --- |
| HF-001 / C01 | Addressed | CLAIMS.md now leads with the fixed polylogarithmic theorem, includes both harmonic thresholds and distinguishes eventual/asymptotic31/8 from the all-mass interval. It removes the false pending-PDF285 statement and marks weaker stages as historical. |
| HF-002 / C02 | Addressed | README opens with the actual optimization question and strongest results; it explains the necessary error scale, unproved bounded multiplier, unoptimized constants, plain-language proof mechanism and limitations. Manuscript adds an objective/organization paragraph directing readers to polylogR and sharpH while retaining constant-one as an accessible entry. The abstract still begins with the simpler theorem, a reasonable organizational choice now that the hierarchy is explicit immediately afterward. |
| HF-003 | Addressed | Current manuscript1394–1396 defines J_a/J_b and matching involutions. The unchanged block product remains valid. |
| HF-004 | Addressed | Current manuscript1700–1707 explicitly discards the positive3b/(4P) and identifies replacement of(7b²−3b)/(4P) by7b²/(4P). Formula and subsequent derivatives are unchanged. This correctly explains the conservative inequality. |
| HF-005 / C10 | Wording addressed; receipt generation belongs to lead | Manuscript1782–1810 and README provide manifest location, baseline/hashes/commands, Python standard-library requirement, root-directory execution and Tectonic export. README distinguishes historical receipts from current reruns and documents output overrides. The manifest was not yet present when inspected; lead had explicitly reported that it was being generated from actual checks. This report therefore does not certify its contents or final artifact agreement. |
| HF-006 | Addressed | Current manuscript1563–1572 and1760–1764 explicitly say every finite mass, preserve the unresolved interval, and link the specified matching-core family note. Eventual theorem1574–1583 retains both exact thresholds and says smaller masses are not established here. |
| C07 | Addressed | HARMONIC-BOUND.md now summarizes eventual31/8 near the beginning, identifies the finite envelope by its actual inequality rather than a conflicting equation number, and removes the obsolete fourteen-page count. Its historical threshold sequence remains explicitly chronological. |
| C08 | Addressed | STRONGER-RESULT.md and UPPER-BOUND.md now begin with current uniform bounds and links to current claims/paper; their weaker historical derivations remain intact. UPPER-BOUND's earlier proof still correctly does not itself prove suggested c=1. |
| C09, contextual archive check | Addressed | research/README.md directs readers to current claims and explains snapshot scope, historical PASS labels, source hashes and superseded open-status wording. It preserves provenance instead of silently updating historical reports. |

## Scope and consistency checks

The changed manuscript math was read against the baseline diff. Definitions and exposition corrections do not change the harmonic185/6 proof, eventual31/8 theorem, thresholds7,777,636 and15,555,272, the lower-obstruction family, or the rank bridge. No new mathematical defect was found in these changes. The revised README and claim ledger distinguish uniform constants one/two from asymptotic multipliers, finite witnesses from universal proof, published constructions from deductions, mathematical validity from historical priority, and review from external referee/formal certification.

The manuscript objective paragraph accurately describes a fixed logarithmic correction above the one-third scale; README explicitly says the logarithm has not been proved necessary. “Not established here” avoids an unsupported worldwide-open claim. Public explanations make no claim of award significance, novelty certification or practical small numerical constants.

FMS attribution remains to the same primary source and printed14. The lead reports direct visual inspection of the official scan: its both-parts-matched K_(3q,2q) example for evenq≥10 confirms that narrow attribution; printed19 confirms its cited order bound. This is explicitly **lead-supplied primary inspection evidence**, not a new direct visual check by this delegate. The earlier report's retrieval limitation remains historically unchanged. Akbari and Bıyıkoğlu attributions retain the distinctions checked in the baseline review. No complete new Chen–Guo/Cazenave or novelty audit is claimed.

The reproduction instructions now explain source/artifact identity and receipt mutation honestly. Final publication should wait for the lead's actual manifest generation, hash verification, PDF rendering and executable/browser results. The working review index explicitly marked these in progress when inspected. This is an integration condition already assigned to the lead, not an additional research request.

## Exact reviewed snapshot

SHA-256 recorded after inspection:

| Artifact | SHA-256 |
| --- | --- |
| manuscript.tex | ba876ee0818025c798d7f2b985e7d01b38c3380860fc1bbce05289bdb515dacb |
| README.md | d53e605e0dc08d5e550510a229bc01ec7224447d0e3cdf98c7d928a589418b5a |
| CLAIMS.md | 434876f9581b8686f74f469c2a68b460261bd1d494a5f60fdfe7b23fb571debe |
| HARMONIC-BOUND.md | c0d1e5a0acc6f383a39e2f7aab584ec017991a01f56d05f641727ffbe57c2081 |
| research/README.md | 570530b21d08f09074c812b1399b8c332fa8256559e980ace8c0cd1a2b6be07c |
| UPPER-BOUND.md | 1abfd9f7ac676732b9edde930b333c641fa892ff15b629a6c0da9b434f5b59b5 |
| STRONGER-RESULT.md | cd4149af99b020702055b962a7c4eb454011e6c585a9ac16c6bb2480b3077fd7 |

`git diff --check` passed for the current working diff during this inspection. No unresolved content correction was identified within this post-edit assignment. Receipt contents and rendered deliverables remain the lead's separate verification boundary.

## README rendering addendum

Compared the final README working diff against `89754cb`: exactly three display-math delimiter pairs changed from LaTeX bracket delimiters to `$$`. All mathematical expressions, surrounding prose and scope statements are unchanged. This focused presentation correction preserves the preceding content review. New README SHA-256: `b916f09b8c790a05950d6ba4eb1e5a5dd326a8352f005c839f3c8f636cc576df`.

The lead reports that GitHub's real Markdown rendering endpoint now emits three display-math renderer elements; this delegate inspected the exact source diff and hash, without rerunning the remote renderer. No additional mathematical check was needed for the delimiter-only change.
