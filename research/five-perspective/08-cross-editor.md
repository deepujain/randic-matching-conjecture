# Reviewer 5 cross-examination and rewrite acceptance criteria

## Scope

Read all of the newly completed `04-sources.md`, `02-quantitative.md` and `03-harmonic.md` after my initial independent full reading and report.  This is an editorial integration assessment of the proposed changes, not a new independent correctness certificate for either long appendix. No shared source was edited.

## Challenges and dispositions

### Source caveats: distinguish attribution from search administration

Reviewer 4 is right that naming the two specific unread harmonic sources makes the specialist packet more useful. I challenge any expansion of this into another manuscript caveat paragraph. The paper already identifies the bounded-search limitation and makes no priority claim. A list of inaccessible or unread sources describes the review process, not a mathematical dependency established by the paper. Put the named comparisons and report link in `submission/PRIOR-ART-COMPARISON.md`; put a brief pointer in the review brief only if useful. Do not cite an unread theorem body as supporting or conflicting with a claim. No additional main-text disclaimer is needed.

Reviewer 4's local construction-lineage improvement belongs in the paper because it identifies inherited mathematics. However, do not add a precise theorem number solely on the strength of another agent's paraphrase. The report explicitly says that number/family mapping requires a final primary-PDF check. If that check is outside this integration, cite `biy` without a theorem number and say only what the existing verified source trail supports. This is not a reason to start a new literature campaign or withhold an exposition revision.

Suggested local replacement, subject to that source mapping:

> The matched-core join with independent hubs and its harmonic-index formula occur in Bıyıkoğlu~\cite{biy}. The family here makes the hubs a clique and attaches one private leaf to each hub. Its fractional-matching and rank deficits are given by the calculation above.

Retain the general priority qualification once in Scope; there is no need to append another disclaimer to this paragraph and the caption.

### Local notation dictionaries beat global renaming in this revision

My initial report suggested renaming the indexed support multiplier and the Randić hub allowance as possible repairs. The strongest counterargument is persuasive: these symbols are locally valid, mathematical reviewers have just checked the existing identities, and global renaming creates a large error-prone diff with little gain. I withdraw renaming as an acceptance requirement. The coordinator's proposed local indexed dictionary, retaining `d_j`, is acceptable and preferable for this integration.

Required dictionary before the coefficient/threshold induction:

> At round \(j\), let \(d_j,t_j,k_j,z_j,h_j\) denote the support multiplier and the four upper coefficients of \eqref{outerinterface}. Thus the old support cutoff is \(D_{o,j}=d_jF^{1/3}\), while the exponent is \(\delta_j\). In the update, \(d=\delta_{j+1}\) denotes the new exponent, not the multiplier \(d_j\).

Explicitly identify which coefficient belongs to which quantity: \(t_j\) to \(B_o\), \(k_j\) to \(Q_{0,o}\), \(z_j\) to \(Z_o\), and \(h_j\) to the old hub count. The proposed prose must not leave the reader to infer that mapping from “four coefficients.”

At Appendix B's start, announce that \(P\) is retained matching mass and that \(H_X,H_Y\) partition the original index into edges touching \(X\) and edges internal to \(Y\). That resolves the largest cross-proof burden without touching equations. Remove unused \(v=w/b\), if confirmed unused by source search. Ordinary local reuse of \(P,Q,E\) then needs no global campaign.

### Threshold choice: accept an explicit all-gate recursion

Reviewer 2 correctly identifies the quantifier issue: an arbitrary sufficient threshold can be needlessly enormous, so an upper bound cannot be asserted for every such choice. The current proof clearly intends to choose thresholds. The proposed recursion should say that \(S_{j+1}\) is the maximum of \(S_j\), one, and the explicit lower bounds on \(F\) obtained by solving every gate in the table. Fix \(S_0\) first; choose the master \(Q\) large enough for that seed; then prove the coefficient and chosen-threshold bounds together. Do not define \(S_j\) using a subsequently chosen \(k(F)\), and do not characterize the change as repairing a false theorem. This is a useful logical exposition improvement at the decisive uniformity step.

### Added harmonic equations: accept targeted expansion, not duplicate proofs

Reviewer 3 identifies the best places to spend additional space: the external charge before kernel compression, the exact tangent bounds behind the margin 233 at \(b=35\), and the derivative order that first decreases \(a\) and then \(E\). Those additions expose the fragile steps to a referee. They are more valuable than expanding every routine inequality.

The derivative display must state that \(m=P+E\) is fixed while differentiating in \(a\); only the subsequent path sets \(a=0\) and varies \(E\). Otherwise an inserted formula can obscure rather than clarify the proof's valid order. State that the tangent estimates are used for \(b\ge35\), and retain the exact integer margin rather than substituting decimals. The expanded equations should be checked against the mathematical reviewer's reconstruction, not accepted because they render successfully.

## Concrete main prose and caption priorities

1. **Formal harmonic tail assertion.** Define the two suprema over graphs with \(F\ge M\) and \(r\ge M\), with limits equal to \(31/8\). Keep the eventual strict inequalities and their thresholds unchanged. Keep the all-mass interval and unresolved smaller-mass question adjacent. This clarifies meaning without weakening or enlarging the claims.
2. **Appendix A roadmap.** Add the five-stage dependency/interface paragraph proposed in `05-editor.md`. State original degrees, fixed original optimum within each schedule, total loss \(F-f\), and old witness used only for graph structure. A short stage table is also acceptable if it names the actual labels and avoids implying independence of intermediate claims.
3. **Round dictionary and threshold recursion.** Preserve verified equations and provide the explicit indexed names and gate-maximum choice described above.
4. **Harmonic charge/tangent/derivative additions.** Use Reviewer 3's concrete displays, in their actual dependency order, with local index conventions reintroduced.
5. **Main-text navigation.** Rename “Why the power cannot be lowered” to “Sharpness of the rank exponent and Randić coefficient.” Refer to the principal main-text theorem for the rank multiplier where either it or the weaker appendix theorem would suffice.
6. **Caption compression with mathematical content retained.** Suggested harmonic caption:

> The harmonic-deficit family, drawn with six core vertices and two hubs to illustrate the edge pattern. Every core vertex is joined to every hub; the hubs form a clique and each has one private leaf. Thick edges form a perfect matching. The limiting sequence uses \(a=4b^2\), and the text proves full rank and both deficit limits.

If attribution is established locally in the construction paragraph, it need not be repeated as a caveat here. For the both-matched family, retain the FMS citation, the illustrative sizes, the asymptotic sizes and the rank conclusion. For the proof map, retain the definitions of S,T and the disjoint-edge exception; those are useful caption content, not defensive clutter.

## Acceptance criteria for the integrated revision

- Numerical theorem statements, sharp coefficients, strictness, explicit thresholds and unresolved endpoints agree across manuscript, README, CLAIMS and review brief.
- The tail suprema range over finite simple graphs and use \(F\ge M\) and \(r\ge M\), respectively. The construction plus eventual bounds are explicitly identified as the two directions establishing their limits.
- The dependency roadmap accurately names the square-root witness, four-ninths witness, all-hub lemma, fixed-exponent update and controlled polylog update. It does not portray finite diagnostics as proof.
- Indexed multiplier \(d_j\), exponent \(\delta_j\), and next exponent \(d\) are explicitly distinct before the gate table. Every named interface coefficient has its owner stated.
- Thresholds are chosen recursively using all gates before any graph-dependent round selection. No extra proof gate is silently omitted by shortening the prose.
- Added harmonic displays retain original degrees, disjoint edge charges, the exact narrow endpoint margin and sequential derivative minimization. Have the relevant mathematical reviewer inspect these additions.
- The private-leaf lineage identifies the actual inherited operation without an unchecked theorem number or invented novelty claim. Specific unread-source tasks reside in the specialist packet.
- The disclosure remains before references and accurately states substantive assistance and unrecorded human approval. No editing action supplies that approval.
- Compile and inspect the final PDF, cross-references, wide TikZ bounds and page count. Update the submission packet's page count only from that final PDF.
- Freeze one final source/PDF receipt and identify the exact changed-source snapshot. Preserve old receipts and characterize this as model review plus integration checks, not external refereeing or mathematical formalization.

## Disposition

The coordinator's planned scope is appropriate and addresses the highest-value clarity defects. Approve the editorial plan with the source-number and local-notation conditions above. The additional specialist reports strengthen confidence in the existing mathematics within their stated boundaries; this cross-examination itself establishes no new proof certification or historical-priority conclusion.
