# Reviewer 5: journal exposition and reproducibility

## Scope and independence

Reviewed frozen `baseline.tex`, all 2,026 lines, SHA256 `d66c92f6cec926c8e2506db6a557840f34d52b0c8320bc6ea8dfc4a77febd1d7`, identified by the coordinator as baseline `d09b89a5c8261e64b084eaddbf2788286efeb07f`. I read every prose sentence, paragraph, display, caption and bibliography entry once in source order, including the entire technical appendices and disclosure. Also read current `README.md`, `CLAIMS.md` and all five submission documents (`README`, `REVIEW-BRIEF`, `PRIOR-ART-COMPARISON`, `VENUE-AND-DISCLOSURE`, `REVIEW-REQUEST-DRAFT`). Did not read the other new review reports. Did not modify manuscript, repository source, receipts, or external state. This report is an editorial and reproducibility assessment, not a fresh independent proof certification or literature audit.

## Overall assessment

The main mathematical claims, limitations and attribution are substantially more careful than the typical exploratory draft. The main-text/appendix separation is defensible. The uniform proof is readable and the two extremal families are sufficiently explicit to reconstruct. The long Randić appendix remains written as a chain of research improvements, with shared notation inherited across theorem proofs and several increasingly refined certificates. That is the most substantial exposition obstacle. Rewriting every valid algebraic identity would add risk without addressing it. Restructure the dependency interfaces, explain the invariant once at each transition, and preserve valid calculations.

I found no independently established mathematical error in this pass. The findings below are editorial, definition, navigation or reproducibility defects unless expressly marked otherwise. None is evidence that a stated theorem is false.

## Findings, objections and dispositions

### E1. Define the asymptotic additive constant explicitly (high editorial priority)

Locations: abstract, Theorem `sharpH` (lines 307–316), construction conclusion (382–385), Appendix B conclusion (1930 onward), matching README/CLAIMS language.

“Uniform asymptotic additive constant” and “exact asymptotic additive constant” lack a formal definition. The paper proves a particularly strong eventual strict bound plus a sequence approaching its boundary. A reader should not have to infer whether “exact” refers to a supremum at finite mass, a limsup, or an eventual non-strict constant. The later caveat correctly distinguishes all-mass optimization, but does not itself define the optimization already asserted.

**Strongest counterargument:** the theorem and extremal family make the intended meaning evident, and the all-mass caveat blocks the most likely misreading.

**Disposition:** retain all claims but add one definition and one precise consequence. This is a statement-precision repair, not a weakening or a new theorem.

Suggested replacement immediately before `sharpH`:

> To state the asymptotic assertion precisely, let
> \[
> D_F(M)=\sup_{G:\,F(G)\ge M}\bigl(\sqrt{8F(G)}-H(G)\bigr),\qquad
> D_r(M)=\sup_{G:\,r(G)\ge M}\bigl(2\sqrt{r(G)}-H(G)\bigr).
> \]
> The suprema range over finite simple graphs. The next theorem and the construction below show that both limits as \(M\to\infty\) equal \(31/8\).

Replace “The uniform asymptotic additive constant for either parameter is exactly \(31/8\)” by “Consequently \(\lim_{M\to\infty}D_F(M)=\lim_{M\to\infty}D_r(M)=31/8\).” Keep the existing smaller-mass caveat. If main-text length matters, put the definitions in the paragraph after the theorem and use a forward reference in its concluding sentence.

### E2. Turn Appendix A into an explicit dependency argument (highest-value substantive rewrite)

Locations: Appendix A opening (line 402), subsection transitions (421, 532, 776, 1137, 1348), interface `outerinterface` (1152).

The reader repeatedly encounters “the preceding,” “as before,” “the same,” “its,” and “all notation agrees.” The central mechanism is consequently distributed across long proofs of weaker theorems. In particular, the final proof needs the paid certificate, the retained-mass moment tail, the all-hub lemma, an initial structural witness and the controlled interface update. Merely seeing the sequence of exponents does not identify which conclusions are mathematical dependencies and which are optional numerical corollaries. This is an avoidable barrier to checking the main claim.

**Strongest counterargument:** the current chronological chain makes each refinement motivate the next; extracting a new abstract lemma could introduce a larger proof-maintenance burden.

**Disposition:** preserve the chronological calculations but add a dependency roadmap and locally stated inputs/outputs. Do not promise independent applicability of intermediate estimates beyond the hypotheses actually proved. A full lemma extraction is optional; a roadmap and local notation restatement are necessary.

Concrete replacement for the opening of Appendix A:

> This appendix proves Theorem~\ref{polylogR} in five stages. First, the original-degree payment in \eqref{paidR} yields the sharp leading coefficient. Second, Theorem~\ref{quantR} establishes a finite restriction schedule and a structural witness. Third, Theorem~\ref{fourR} strengthens that witness, and Lemma~\ref{allhubR} controls every threshold hub. Fourth, Theorem~\ref{epsilonR} states and improves the structural interface \eqref{outerinterface} for each fixed exponent. Finally, the proof of Theorem~\ref{polylogR} controls the coefficients and thresholds uniformly before choosing a finite number of rounds depending on \(F\).
>
> Throughout, every degree in a payment or restriction is a degree in the original graph. A retained matching is a restriction of one fixed original optimum within each schedule; its total lost mass is \(F-f\). A witness from an earlier stage is used only to bound graph parameters, never to contribute matching mass or to supply a second payment. The intermediate remainder estimates provide the inputs for this proof and are not separate priority claims.

At the beginning of each long stage, add a compact “Inputs / output” paragraph in prose naming the exact equation labels and the quantities passed to the next stage. Label the initial finite certificate and the terminal witness bounds consistently. In the final proof, collect the gate list once and explicitly identify it as the complete list, as the current later paragraph already endeavors to do.

### E3. Local notation should be reset rather than inherited invisibly (medium, verification burden)

Examples: `P` denotes a matching-permutation matrix in the construction, the logarithmic exponent in the principal result, the clipped hub allowance beginning near line 846, and retained harmonic matching mass in Appendix B. `Q` denotes a permutation, a splitting parameter, a harmonic degree-count parameter and the final master coefficient. `E` is the edge set globally, a Randić slack and harmonic unused edge mass. Most usages are local and mathematically legitimate, but the long source makes the resets costly. In the polylog gate table, `d_j`, `t_j`, `h_j`, `z_j`, `k_j` are used without one explicit indexed interface dictionary; `d_j` is especially close to the simultaneously active exponent `d` and `delta_j`.

**Strongest counterargument:** standard local notation reuse is normal, and wholesale renaming would worsen a large diff.

**Disposition:** do not rename globally for its own sake. Rename the hub allowance to `P_hub` everywhere in the Randić appendix (the final proof already does this once), and rename harmonic retained mass to `f_Y` or announce its reset prominently. Before the gate table write:

> At round \(j\), write \(a_j,t_j,k_j,z_j,h_j\) for the support multiplier and the four upper coefficients in \eqref{outerinterface}; thus \(D_{o,j}=a_jF^{1/3}\). The exponent is \(\delta_j\), and the next exponent is \(d=\delta_{j+1}\).

Then replace `d_j` in that table by `a_j`. Locally restate `S_0,W,Y,J,Q_0,Z` at the entrance to the all-hub lemma or point to a one-page notation table with exact definitions. This changes exposition only.

### E4. Main-text theorem consequences should stand on main-text statements (low)

Location: end of Section “Why the power cannot be lowered,” reference to `sharpR` for the asymptotic rank multiplier.

The cited appendix theorem is sufficient, so this is not a logical gap. But the principal Theorem `polylogR` is also sufficient and already introduced in the main text. Cite it there; reserve `sharpR` for the appendix chain. Rename the section “Sharpness of the rank exponent and Randić coefficient” to identify which exponent is being discussed. “Power cannot be lowered” immediately after a lower bound in power \(2/3\) can briefly suggest the wrong monotonicity question.

**Counterargument/disposition:** the paragraph resolves the intended meaning; accept as a small navigation improvement, not a correctness issue.

### E5. Figure captions are substantively accurate but can be shorter (low)

All three captions were read. Each identifies the edge pattern, degree convention or illustrated sizes; the harmonic illustration explicitly distinguishes six/two display sizes from \(a=4b^2\). No caption-to-formula inconsistency was found. The proof-map caption correctly limits the split to \(m>F\). Keep those statements. The repeated “not inferred from the drawing,” “not its asymptotic proportions,” and “no publication-priority claim” are defensive exposition. Attribution should remain in captions where useful, but consolidate general priority caveats in the related-work/scope paragraph. The claim that the block inverse proves full rank is useful and should stay.

This pass did not visually inspect the PDF, so I do not certify that the very wide TikZ constructions fit or that caption placement is satisfactory. Source correctness is not rendered-layout evidence.

### E6. Reproducibility is honest but the canonical snapshot should be easier to locate (medium)

The manuscript distinguishes finite diagnostics from analytical proof, gives executable root commands, explains receipt provenance and does not imply historical receipts certify the current source. README and submission packet use the same main constants, thresholds and open boundaries. No numerical inconsistency was found among them. The standalone Python dependency claim is scoped to scripts, while Tectonic/Playwright dependencies are disclosed separately in README.

For the next release, use one manifest for the final reviewed source/PDF and make the top-level README and submission packet both point to it by exact revision. The current prose names an earlier review manifest and the submission-preparation manifest, while saying repository history identifies the revision. That is accurate but unnecessarily indirect for a referee downloading a packet. Include the manuscript hash, PDF hash, exact revision, command set, finite-diagnostic scope, and explicit source-audit scope in the final receipt. Do not claim that rerunning the finite scripts verifies Appendix A or B.

**Strongest counterargument:** a committed manifest cannot contain its own enclosing commit hash without a self-reference issue.

**Disposition:** put the source baseline or tree identity and content hashes in the manifest; put the enclosing revision in the release/packet description or a stable Git permalink. No circular self-hash is required. Preserve historical receipts unchanged.

The packet says six main-text pages and 29 total pages. I did not independently recount the rendered PDF; any rewrite invalidates that count until rendering is checked. Treat this as a maintenance instruction, not a discovered count error.

### E7. Disclosure placement is appropriate; reduce repeated process caveats (low)

The substantive AI disclosure before references is suitably explicit and consistent with the packet. The absent author list and unrecorded human approval are clearly stated. No invented human attestation appears. Retain that honesty. It is reasonable for an assessment draft to state its status, but a final research paper should not repeatedly interrupt proofs or captions with publication-priority disclaimers. Keep precise inherited-result attributions at point of use; place the general bounded-search and review-status qualification once in Scope, with the full assistance declaration before references. Any later replacement of the human-approval sentence must reflect actual human action, not an agent rewrite.

## Coverage ledger

- Preamble, abstract, introduction and classical inputs: read all; conventions and attribution adequate; recommend definition precision.
- Uniform proof including disconnected order input, constrained regime, polynomial identity and rank argument: read all; no proof error established in this pass.
- Principal asymptotic statement, proof organization and both-parts construction: read all; useful distinction between uniform and asymptotic constants maintained.
- Harmonic principal statements, leaf family, scope/reproducibility section: read all; recommend formal deficit definition.
- Appendix A first certificate and sharp coefficient, square-root schedule, four-ninths payment, all-hub lemma, fixed-epsilon interface, fixed-polylog gate/threshold proof: read every sentence and display; principal objections are navigation and inherited notation, not a demonstrated algebraic failure.
- Appendix B degree-prefix universal bound, greedy eventual proof and scalar ending: read every sentence and display; no independently established error.
- Source/verification appendix, disclosure and five references: read all; reproducibility scope appropriately limited.
- README, CLAIMS and all five submission files: read all; constants and limitations agree on inspection; rendered page count and policy links were not revalidated.

## Recommended integration order

1. Define the asymptotic harmonic claim precisely, preserving the eventual strict bound and all-mass uncertainty.
2. Add Appendix A dependency and invariant roadmap; give each stage explicit interface inputs/outputs.
3. Resolve the indexed support-multiplier ambiguity and rename only the most burdensome collisions.
4. Polish captions, scope repetition and theorem references after mathematical reviewers settle proof changes.
5. Compile/render once the integrated source is final, verify every cross-reference and page-count claim, then generate one new exact-snapshot receipt.

A mathematical reviewer should decide proof repairs; an editor should not replace a valid inequality with prettier but unverified algebra. These recommendations support a substantive rewrite while retaining the existing mathematics wherever scrutiny has not found a defect.
