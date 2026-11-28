# Independent manuscript integration audit: four-ninths theorem

Reviewed 2026-11-28. **PASS for the integrated four-ninths proof and its abstract claim**, exact `manuscript.tex` SHA-256 `003bdd9ed986f1773a1b1ec7ab706af45b37ac117e675413f0c8c5fd90d490f4`. No required mathematical revision was found in the new subsection labelled `fourR` or in its use of the earlier square-root proof.

This is an integration audit. I authored the reciprocal-moment lemma, so this report does not independently certify that dependency. Its independent audit is `overnight-randic-reciprocal-moments-review.md`, SHA-256 `8b9ebc27e4a3161030e65fdeebbabd910ea4bc3a38231cb29f14f2a33453c8af`, for exact source `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`. The finite application source is `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`; my separate schedule/application review is `7fa3773e0907bb05a46db1a69f395fea7ce5b528754dd935273a0dd41c040167`. The present check reads the saved manuscript itself and verifies that it contains the needed reasoning rather than merely referring readers to those internal notes. A separate full-chain second schedule review also reports PASS for that exact application source, in `overnight-randic-additive-tail-schedule-second-review.md`, SHA-256 `366a508154ff89996b538aa9404169728aa7c0ff6001b650e82eab3c73bda3ed`.

## Exact exception identity and payment

The paper defines alpha, actual neighbor reciprocal average lambda, and chi with the correct `c_v=0` convention. Its cross inflation is exactly `q_v alpha_v lambda_v/(2sqrt(d_v))`. The displayed identity

    R=U+X_tilde+R_HH+Z-epsilon+G+Xi

has the original surplus Z, the correct endpoint factor one-half, and nonnegative unused remainders. Direct substitution of `1-alpha_v=q_v/(sqrt(d_v)+sqrt(c_v))^2` gives the displayed original endpoint baseline minus actual inflation. The source identity has not lost a term or changed original degrees in transcription.

The subsequent endpoint partition preserves the reciprocal-moment lemma:

- The exact matching Cauchy-gap identity and `r=tau^2/(8D)` imply total used index at most `4g` on edges incident to degree at most `2r`.
- Their exception is bounded by `eta` times that used index. Counting a bad edge once includes both low endpoint shares; later bounds on any high endpoint merely relax the upper bound.
- The small-cross, large-original-degree class has exception-to-surplus ratio at most `16ell_v/d_v<8/r`.
- The remaining alpha-lambda exception is bounded by the **actual original cross index** divided by `2r`, not by an assumed pointwise hub degree.
- The other component is `(ell_v/q_v)Z_v`. Positive load implies `q_v>=1`; the split at Q produces the stated `Z/Q` and `fQ/(sqrt(B)r^(3/2))` allowances.

Thus the integrated additive exception is correct. The available surplus is explicitly reduced to `(1-rho)Z`, and the paper's completion cost is correspondingly `2sqrt(DB)/(1-rho)`. It does not retain a second free copy of Z.

For `c>0`, the original-degree spectral and reciprocal-Cauchy comparison gives `X_tilde>=lambda_H c/sigma`. Since `sigma<=sqrt(c)` and `1-lambda_H<=e_H/c`, the paper correctly obtains `X_tilde+R_HH>=sqrt(c)-P`. This uses `R_HH` once. The full spectral-gap term from the research input is unnecessary here and is validly dropped.

The integrated new slack keeps coefficient one on `f^2/T` and on the scalar leading term. Its simultaneous gap and degree debts are exactly sufficient for the later tail estimate. In particular the text correctly explains why paying `4eta g` does not multiply the entire used contribution by `1-4eta`.

## The old structural witness is derived inside the paper

The preceding square-root proof actually constructs the old witness at `D_w=A F^(1/3)`, retains total loss below `117F^(5/6)`, and proves `halfslack`, `loadedrows`, the unloaded-volume debt, and the surplus estimate. The new proof uses those internal statements as follows.

At this fixed old cutoff, the slack is `O(F^(1/2))`. Its unloaded debt is therefore `O(F^(7/6))`. The loaded-row bound counts all hubs and gives `O(F^(1/2))`. Completing the old surplus square with half of its surplus gives `Z_0<=2E_0+4kappa^2sqrt(D_wB_0)=O(F^(1/2))`. Also `Y_0>=2f_w^2/R>=F^(4/3)/6`, while `S_0^2<=8sqrt(D_wB_0)Z_0Y_0=O(F^(7/3))`. Hence `c_0=Y_0-S_0>=F^(4/3)/12` eventually. Every quantity in the displayed old-witness bounds is thus justified in the manuscript body with absolute constants.

At `B=T_0F^(5/9)`, a sufficiently large fixed multiplier and sufficiently large F ensure `D_w<B<=B_0/2` and `B>=2h_0`. The moderate-vertex charge counts **every** new hub by a distinct summand of old Z. The bound `h<=H_*F^(5/9)<=B/2` follows. Positivity of the new graph cross count is then established using old loaded incidences, which remain on nonhubs and increase as the hub set grows: `c>=c_0-Q_(0,w)>=F^(4/3)/24`.

This establishes `P<=3H_*^2F^(4/9)` as a graph bound before the new matching schedule. The old witness is used only for these graph parameters, and the manuscript explicitly states that its mass is never inserted into the new schedule. Different original optimum matchings may be used without invalidating this argument.

## Finite new schedule and actual deficit

The manuscript uniformly maintains `D=F^(1/3)s`, `1<=s<=F^(2/9)`, with the fixed graph partition `B=T_0F^(5/9)`. Under the inductive hypothesis `f>=F/2`, it derives

    r>=F^(1/9)/288,
    eta<=T_0^(-1/2)<=1/8,
    rho<=1/2 eventually,
    1-4eta>=1/2.

Thus the new debt has a positive usable gap coefficient at every prefix, not merely at the terminal cutoff. The actual cross count was already proved positive. The two additive exception terms and declared reduced-surplus cost are each bounded uniformly by a fixed constant times `F^(4/9)sqrt(s)`; this uses exactly `s<=F^(2/9)`. The P cap is also covered since `s>=1`.

The adaptation of the earlier `tailR` proof is valid: the new J coefficient is at least `2(1-4eta)f^2/Y^2`, and the new g coefficient is `1-4eta>=1/2`. Its constant is therefore still `279936F^(2/3)` after using `Y<=54F^(4/3)` and `f>=F/2`. The tail threshold follows from `tau<=36F^(1/3)` and `s_next>=288`.

The fresh restriction at `D_0=F^(5/9)` loses at most `36F^(7/9)` original mass. Adding every previous loss to each new tail yields exactly the integrated recurrence with coefficients `839808` and `279936C_E`, both bounded by the chosen G. The finite two-thirds-power cutoff schedule is identical in its summation mechanism to the complete preceding proof: with `A_1=G^4`, both forcing and amplification have uniform geometric bounds, independent of F and stage count. Every valid prefix has total normalized loss below 117.

The proof validates the hypothesis before each use by induction: initialization has `f>=F/2` for sufficiently large F; a valid step and the uniform prefix bound imply `ell_next<117F^(7/9)<F/2`. Thus all later invocations and the final new slack are legitimate. Previous loss is never recovered or replaced by a bound on new loss alone.

Finally the manuscript rearranges the exact new slack, retains `-E`, and drops it only after `E>=0` has been established. At terminal `s=A_1`, cumulative mass loss contributes at most `351F^(4/9)` and costs at most `C_Esqrt(A_1)F^(4/9)`. This proves the stated four-ninths bound. Extending one absolute coefficient over the remaining bounded F interval using `R>=0` is legitimate and does not require bounded graph order.

The manuscript uses sufficiently large absolute thresholds in this proof instead of reproducing the research note's explicit giant maximum. This is sufficient for the theorem with an unspecified absolute C: all constants are fixed first, the full finite list of positivity conditions has a common finite threshold, and the schedule's bounds are uniform in length.

## Notation and claims

The final manuscript uses local `r_*` and surplus fraction omega, resolving the earlier collisions with global adjacency rank r and spectral radius rho. Its long multiplier definition is now displayed. I checked this final revision against the already audited predecessor by reversing only those two local symbol substitutions and that exact layout replacement; the reconstructed SHA-256 is `aa01e82a3fe10798747063717da671d7b2d82a9792570d72860cc4e2fa1755a5`, exactly the previous saved source. Thus no other text or mathematical content changed between the two audited versions. The proof checks above use r and rho as shorthand for the final local `r_*` and omega. No manuscript edit was made in this audit.

The abstract's `O(F^(4/9))` claim matches the integrated theorem. The sharp leading coefficient is justified by the earlier explicit family. The paper continues to call itself a research draft, credits classical ingredients/constructions, and leaves publication priority unconfirmed. The new proof does not establish optimality of four-ninths, the one-third upper remainder, or historical novelty. This audit has not reevaluated the separate harmonic results or unrelated literature claims.

Only this owned review was written. Numerical/search usage zero seconds; literature queries zero; seeds none. No mathematical computation scripts, delegates, manuscript/source edits, compilation, commits or publication. Native compilation success was reported by the lead and was not rerun or independently certified in this mathematical review. Canonical live guidance and relevant quality contract were reread; no graph-research project adapter is present. Selected principles: exact input boundaries, complete integration rather than inaccessible-note references, all-prefix finite proof, and independent-source acceptance.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "manuscript four-ninths integration 003bdd9ed986f1773a1b1ec7ab706af45b37ac117e675413f0c8c5fd90d490f4",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Integrated exact paid identity, reduced surplus, original witness derivation, graph caps, fresh mass initialization, prefix induction and actual deficit checked."],"limits":["Other manuscript theorems and historical priority outside this integration audit."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned review written; manuscript untouched."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Exact saved manuscript hash and complete body read; independent reciprocal dependency review distinguished from own input authorship."],"limits":["Native compilation reported by lead, not rerun here."]},
    "policy_compliance": {"status":"pass","evidence":["No numerics, queries, delegates, manuscript edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Unique owned review; source and other reviews read only."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Exact-hash PASS delivered after verifying the limited notation/layout revision and scope limits."],"limits":["Integration, compilation and publication belong to lead."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed proof or repair operation arose."]},
    "learning_quality": {"status":"pass","evidence":["Confirmed old witness bounds are derived in paper and new original loss never receives old witness mass."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and artifact hashes only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Internal exact-source proof audit kept separate from self-validation, external peer review, compilation and novelty."],"limits":[]}
  },
  "decision": "ready"
}
```
