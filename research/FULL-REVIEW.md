# Full critical review and corrections

Requested 28 November 2026. Baseline: b6f3e8fda0069f2159b952b09a56f2eae3918d17; manuscript SHA-256 0ed1452320362532f6e950cd6539b0c61432438acecfdd1f66292959513c5c96.

## What was reviewed

Three bounded mathematical reviewers read every sentence, paragraph and displayed argument across all 1,788 baseline manuscript lines. Their contiguous range ledgers and the [79-block paragraph map](full-review-coverage.json) document coverage. The lead read all seven tracked Python sources, every browser-test and website source line, and every top-level explanatory Markdown paragraph. The dated archive contains more than two megabytes of text/code; its historical reports were used selectively as dependencies and were not all newly proved sentence by sentence. That limit is explicit rather than a claim to have reviewed an entire archive automatically.

The [core review](full-review-randic-core.md), [quantitative review](full-review-quantitative.md), [harmonic/framing review](full-review-harmonic-framing.md) and [code/document review](full-review-code-docs.md) collect the full comments before implementation. All were returned before the lead edited the baseline paper, code or public explanations. No reviewer demonstrated a false theorem or inequality in the assigned current-paper arguments. This is bounded agent scrutiny, not formal verification or external human peer review.

## Big-picture judgment

The coherent goal is to determine how small degree-weighted graph indices can be for a given maximum fractional matching mass, then derive matching and adjacency-rank consequences. The sharp leading Randić coefficient and the asymptotic harmonic deficit are the strongest current analytical conclusions. The smaller constant-one theorem is an accessible entry and a uniform bound, not the entire research contribution. The remaining one-third multiplier, all-mass harmonic constant and historical priority are distinct unfinished questions.

The work merits retention as a rigorous research candidate within the limits of the supplied proof audits. Its significance cannot be inferred from the number of agents, checkpoint reports or small graphs checked. Huge unoptimized constants restrict practical numerical usefulness. Specialist proof/priority assessment remains necessary before any claim of novelty or publication readiness. This review creates neither a novelty certificate nor an award claim.

## Consolidated comments and decisions

Every accepted item below was collected before implementation. Status at collection: accepted for correction; final patch/verification evidence is recorded in the closing section.

| IDs | Decision and intended correction | Owning artifacts |
| --- | --- | --- |
| RC-01 | Accept: say the bounded one-third error is not established here, without claiming worldwide open status. | Abstract and endpoint discussion |
| RC-02 | Accept: explicitly define loads, used/unused edge weights and the domains of unqualified vertex sums. | Randić partition proof |
| RC-03 | Accept: zero-load vertices contribute no exception; divide by internal degree only at positive-load vertices. | Additive-exception proof |
| RC-04 | Accept: name the last intermediate cutoff and index its reverse powers; recurrence and constants unchanged. | Square-root finite schedule |
| HF-001, C01 | Accept: replace stale constant285/pending-PDF ledger with current theorem hierarchy and exact scopes. | CLAIMS.md |
| HF-002, C02 | Accept: state question/mission, strongest contributions and proof roadmap first; move chronology behind archive links. | README and manuscript introduction |
| HF-003 | Accept: define square all-ones matrices and matching involutions in the inverse calculation. | Power-sharpness section |
| HF-004 | Accept: explain that a positive3b/(4P) term is discarded when deriving the conservative scalar certificate. | Finite harmonic proof |
| HF-005, C10 | Accept: link a versioned artifact/hash manifest, state runtime and build commands, and distinguish new verification receipts from historical ones. | Paper, README, verification receipt |
| HF-006 | Accept: distinguish best constant valid at every finite mass from the eventual/asymptotic constant; give an exact restricted-family source. | Harmonic conclusions and source link |
| C03 | Accept: reject Python optimization in the two assertion-based research diagnostics. Add regression checks for every assertion-protected program. | Two diagnostics and verifier tests |
| C04 | Accept: make default output locations script-relative; keep explicit relative paths caller-relative. Add harmonic --output for non-destructive reruns. | Fractional and harmonic verifier CLIs |
| C05 | Accept: validate every rendered edge against the saved certificate, rather than only matching counts; verify the exact displayed values and all mobile selections. | Browser tests |
| C06 | Accept: describe the universal proof as analytical with stated classical inputs; fix accessible-description spacing. | Website |
| C07 | Accept: explicitly state/name the finite harmonic envelope and remove stale page count; summarize current results first. | HARMONIC-BOUND.md |
| C08 | Accept: add current-result navigation to valid weaker historical proofs. | STRONGER-RESULT.md, UPPER-BOUND.md |
| C09 | Accept: add an archive reader guide without rewriting old exact-hash reviews. | research/README.md |
| Q-001 through Q-006 | Closed, no change: the existing proof pays clipped allowances, unloaded rows, changed thresholds, chronological mass, every uniform gate and finite-round selection correctly within this audit. | Detailed quantitative report |

The website-test gap was reproduced before edits: replacing matching edges by wrong same-count edges in a private copy still passed the original test. Both research diagnostics also returned success under python3 -O with assertions disabled. These are demonstrated verification defects, separate from mathematical theorem errors.

## Integration and validation

All accepted initial comments are implemented. The [post-edit mathematical review](full-review-postedit-math.md) and [framing review](full-review-postedit-framing.md) found no additional required correction in the inspected changes. The [independent code review](full-review-postedit-code.md) found three defects in the new tests themselves; each was corrected and checked at its actual failure boundary:

- PC-001: exercise acceptance and rejection directly in the inverse-product checker, instead of failing earlier on an unrelated degree-product check.
- PC-002: parse and rationally compare the stated exact excess; substring matching could accept10 when expecting1.
- PC-003: reject zero-denominator rational displays before cross multiplication.

A final comment-only correction in the exploration script removes a false implication of coefficientwise identity checking: the executable loop checks representative substitutions only; the universal family identity has a written proof. The code reviewer inspected that final change and recorded the superseding hash.

The [current artifact manifest](../data/review-verification.json) records exact final source/PDF/code hashes, runtime, executed commands, measured verification times and results. All fixed-witness checks and both independent rank procedures pass. The full constant-one diagnostic again covers33,868 labeled graphs and has the same enumeration digest as its historical receipt. The harmonic graph hash and exact values are unchanged. All five verifier contract tests pass. The real browser passes all three complete edge lists and exact displays on desktop/mobile, while wrong-edge, wrong-gap and invalid-fraction mutations are rejected. This checks a real gap the old browser test missed.

The final26-page PDF compiled successfully in the native editor and exported with Tectonic without warnings. All26 rendered pages were inspected for clipping, references, equations and page transitions. The final website screenshot was inspected. The lead directly viewed the official Favaron-Mahéo-Saclé scan at printed14 and19, confirming the two-matched construction attribution and classical order inequality; the earlier delegate's source-access limit remains a historical statement about its own review.

No theorem conclusion, leading coefficient, error exponent or finite threshold was changed. Historical source/PDF hashes and dated reports remain evidence for their own snapshots. Current publication is verified after committing, separately from this non-self-referential artifact manifest.


## Final GitHub rendering correction

Checking the actual GitHub-rendered README exposed one additional presentation defect: the three display equations using escaped bracket delimiters rendered as raw LaTeX paragraphs. Their mathematical content was intact, but the public rendering was poor. Only the three delimiter pairs were changed to GitHub-supported dollar delimiters. The real GitHub Markdown endpoint then emitted three display-math renderer elements. The framing reviewer inspected this focused change and appended the final README hash to its report. This correction changes no theorem, formula or prose. The manifest records the actual rendering check.
