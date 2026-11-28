# Executable-code and explanatory-document review

Baseline: b6f3e8fda0069f2159b952b09a56f2eae3918d17. This report collects comments before implementation. The lead read every line of all seven tracked Python programs, test_ui.cjs, index.html, and every paragraph of the top-level Markdown documents. Mathematical claims in the current paper receive the separately partitioned mathematical review. Historical research reports are supporting records, not all re-proved sentence by sentence in this pass.

## Comments

| ID | Severity | Location | Comment and proposed disposition |
| --- | --- | --- | --- |
| C01 | Medium | CLAIMS.md, harmonic rows | The current ledger falsely says the main PDF still retains constant 285 pending consolidation. It omits the strongest universal Randić theorem and exact asymptotic harmonic deficit. Replace with current theorem/evidence rows and separate finite, asymptotic, restricted-class and historical claims. |
| C02 | Medium | README.md, mission and checkpoint narrative | The question and research goal are obscured by a chronological accumulation of checkpoints. State the objective plainly, put current results and limits first, and replace the long interim chronology with links to dated records. Roles and actual evidence should remain inspectable. |
| C03 | Medium | research/exploration-check.py; research/check_harmonic_finite_envelope.py | Both use assertions as mathematical acceptance checks but return success under python3 -O. Reproduced: optimized exploration reports passed=true and optimized envelope prints a certificate. Reject optimized execution before doing work, as the two fixed-witness verifiers already do. Add a regression checking rejection for all assertion-based scripts. |
| C04 | Low | verify_harmonic_witness.py; verify_constant_one.py CLI outputs | Default output paths depend on the caller's working directory, unlike the first two fixed-witness programs. Running an absolute script path elsewhere creates misleading receipts outside the repository. Resolve default outputs from the script directory; add an explicit output option to the harmonic checker so verification can preserve historical receipts. Caller-specified relative paths should remain caller-relative. |
| C05 | Medium | test_ui.cjs | Matching vertex/edge counts cannot establish that the drawing has the certified topology. Compare every drawn line's endpoints against saved edge lists for all three witnesses. Verify displayed exact values against saved certificate records. Exercise each selection at mobile width too. |
| C06 | Low | index.html, universal-proof description | Calling the universal proof self-contained omits its stated classical connected-order input. Say analytical proof with explicit classical inputs; keep the distinction from exact finite witness certificates. Repair the missing spaces in the initial graph's accessible description. |
| C07 | Low | HARMONIC-BOUND.md, sections 5 and 11 | Section 5 says proving (1), but the finite-envelope inequality has not been numbered there; (1) earlier denotes a different prefix bound. State the envelope explicitly and refer to it by name. Remove the stale fourteen-page count. Make the strongest current harmonic conclusions visible at the start. |
| C08 | Low | STRONGER-RESULT.md introduction; UPPER-BOUND.md introduction | Current navigation leads to superseded constants without first directing readers to the constant-one result. Add current-result pointers while preserving the valid historical derivations and their historical scope. |
| C09 | Low | research/ directory and linked checkpoints | The research archive contains superseded statements, scoped PASS labels and exact-hash reviews. Add a reader guide marking historical records as snapshots and directing users to current paper, claim ledger and this review. Do not silently rewrite old reports and invalidate their reviewed hashes. |
| C10 | Low | reproduction and recorded script hashes | Re-running scripts with elapsed-time or script-hash fields can change historical receipts. Keep original receipts as provenance snapshots; save this review's verification runs separately, with commands, current hashes and timings. Document regeneration versus historical evidence. |

No demonstrated error was found in the fixed witness inverse, determinant, finite-field or exact rational arithmetic. Their constructors are deliberately limited to the recorded families and parameter choices; they are not arbitrary graph ingestion APIs. The small-graph double-cover diagnostic uses exact matching, rational elimination and integer lower intervals, and fails explicitly when such an interval is inconclusive. It is a finite diagnostic, not a universal proof. The search program preserves a fixed perfect matching and recomputes strict improvements; its local delta method is scoped to valid internally generated toggles. It does not certify optimality from search failure. No new search was run.

## Coverage

| Sources | Coverage and assessment |
| --- | --- |
| verify.py, verify_extensions.py | All functions and main paths read; inverse/determinant certificates plus modular rank checked against intended fixed witnesses. Assertions already protected. |
| verify_constant_one.py | Entire polynomial arithmetic, rational rank, double-cover augmentation, radical interval inequalities and CLI read. C04; no universal proof inferred from diagnostics. |
| verify_harmonic_witness.py | Entire graph construction, degree checks, perfect matching, two harmonic calculations, positive exact gap, hashing and output read. C04. |
| research/exploration-check.py | Entire fixed parameter enumeration, integer transformations, modular rank and inverse checks read. C03; no global minimum-order claim licensed by bounded family enumeration. |
| research/check_harmonic_finite_envelope.py | All statements read. C03; displayed decimal deficits are diagnostics while certificate comparison uses exact fractions. |
| research/search_harmonic_outside_family.py | All methods and main paths read; deadline and output protections retained. No research rerun. |
| index.html and test_ui.cjs | Every HTML/CSS/JavaScript line and test read. C05-C06. Site is a visual explanation, not a graph solver. |
| README.md and CLAIMS.md | Every paragraph/table row read. C01-C02, C10. |
| CONSTANT-ONE.md | Every paragraph/display read against the current statement and conventions. No separate mathematical correction identified by lead; independent manuscript core review owns detailed proof audit. |
| HARMONIC-BOUND.md | Every paragraph/display, including all 15 sections, read. C07; intermediate results must remain clearly scoped. |
| PROOF.md, FRACTIONAL-BOUND.md, UPPER-BOUND.md, STRONGER-RESULT.md | Every paragraph/display read. Historical-status banners mostly distinguish the valid weaker proofs; C08 improves current navigation. |
| PLAN.md, LICENSE, .gitignore, .nojekyll | Read as original selection plan, licensing and repository configuration. No behavioral correction proposed. |

The review is evidence and editorial judgment, not external human refereeing or formal verification. No conclusion here certifies novelty or award significance.
