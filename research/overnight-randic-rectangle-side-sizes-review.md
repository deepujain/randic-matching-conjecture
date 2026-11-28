# Independent audit of the sharp rectangle side sizes

Reviewed 2026-11-28. Verdict: **PASS** for the stated original cross-edge conclusions.

Exact source: `overnight-randic-rectangle-side-sizes.md`, SHA-256
`14d5a4aa6e4f65eb687b96541c3bec44e1fee3263a6f992b21c126075dcfc30d`.

For a sharp sequence, every sequence of nonempty rectangles `I x J` in the specified original `H,N` partition with symmetric-difference error `o(c)` has

    |I|~2^(1/3)F^(1/3),    |J|~2F.

The average original retained matching load on `J` tends to one. This review does not promote a statement about the full graph, matching preservation after editing, quantitative rates, or historical novelty.

## Plan and fixed inputs

1. Reconstruct the finite weighted discrepancy and outside-column volume bounds.
2. Verify the conversion of edit error into a load-tail estimate at the correct degree scale.
3. Check both separate dimension squeezes, eventual denominator positivity, and the any-rectangle quantifier.
4. Verify the average-load conclusion and the exact original-graph scope.

All four checks pass. The accepted input sources were read directly and their hashes agree with those cited in the candidate:

- `overnight-randic-sharp-stability.md`: `64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`.
- `overnight-randic-rectangle-stability.md`: `dcbbd6548eb74870721965f505653522caee5bbcbcac1179d7bf5de7d331e359`.

Only this assigned review file is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**. No computations, core edits, source edits, commits, publication, or delegates are used. The project Warp Speed adapter is absent; parent orchestration and integration remain separate from this bounded review.

## Finite inequalities reconstructed

Write `M_uv` for the original zero-one cross matrix and `Q_uv=1_I(u)1_J(v)`. Then

    i L_J-C_load=sum_(u in H,v in N) ell_v(Q_uv-M_uv).

Every nonzero term is an edited entry with absolute weight at most one. The triangle inequality proves `|i L_J-C_load|<=Delta`, with no need for a density, dimension, or matching assumption.

Every original cross edge incident to `N minus J` is outside the rectangle. Thus its total weighted contribution is at most `Delta`. The remaining original degree volume outside `J` consists of internal-`N` incidences, bounded by `S_load`, proving

    sum_(v outside J)ell_v d_v<=Delta+S_load.

For vertices outside `J` with degree at least `alpha`, dividing this bound by `alpha` bounds their load. Vertices below `alpha` contribute at most `B_low`. Consequently the displayed `A_0` is a valid lower bound on `L_J`.

When `A_0>0` and `C_load>Delta`, one also has `L_tot>=L_J>0`. Combining the discrepancy estimate with `A_0<=L_J<=L_tot` proves both bounds on `i` in equation (5). Independently `|ij-c|<=Delta`; combining this product bound with the two bounds on `i` proves both bounds on `j` in equation (6), in the stated directions. The additional condition `c>Delta` makes the lower product bound positive. All denominator conditions are explicit and sufficient.

## Original loads and the scale-sensitive tail

For sufficiently large `F`, the retained support lies in `L subset N`, because `F^(3/7)<F^(5/7)`. The retained fractional matching has endpoint loads in `[0,1]` with total load exactly `2f`; these are the loads required by the finite lemma.

The accepted source supplies `f~F`, `c~2^(4/3)F^(4/3)`, `W~c`, and the bound `t<=tau` on original internal-`N` edges incident to `L`. An edge internal to `L` can contribute twice to the sum of degrees over `L`, so the factor two in `S_load<=2t<=2tau` is necessary and correctly retained. Since `tau=O(F^(26/21))` and `26/21<4/3`, this gives `S_load=o(c)` and hence `C_load=W-S_load~c`.

Set `alpha=2^(1/3)F^(1/3)/2`. Endpoint concentration with a fixed one-half relative window implies that retained matching mass incident to vertices of degree below `alpha` is `o(F)`. Summing the loads of these vertices counts each exceptional retained edge at most twice, so `B_low=o(F)`. Zero-degree vertices have load zero and cause no exception.

For an arbitrary rectangle with `Delta=o(c)`, the volume tail becomes a load tail only after division by this degree scale:

    (Delta+S_load)/alpha=o(F^(4/3))/Theta(F^(1/3))=o(F).

Thus `A_0=L_tot-o(F)~2F`. In particular `A_0>0`, `C_load>Delta`, and `c>Delta` all hold eventually. No vertex-count bound is substituted for a weighted-load bound.

## Separate side sizes and quantifiers

Both bounds on `i` are asymptotic to `c/(2F)`, proving `i~2^(1/3)F^(1/3)`. The product bound then gives `j~2F`; equivalently the two finite bounds on `j` have that same limit. Thus the conclusion determines each dimension individually.

The matching and partition estimates depend on the original graph and the chosen optimum, and the finite inequalities apply to every rectangle. The only rectangle-specific hypothesis used in the limiting argument is its `o(c)` error. Therefore the conclusion holds for every sequence of such rectangles, regardless of the algorithm or pivot that chose them. The accepted stability source explicitly allows an arbitrary chosen optimal fractional matching, so no special support is silently selected. The rounding source provides existence but is not used to restrict this quantifier.

The bounds also give `L_J>=2F-o(F)`, while `L_J<=2f<=2F`; hence `L_J/(2F)->1`. Combining this with `j/(2F)->1` proves `L_J/j->1`. It does not force every individual column load to equal one. Additional zero-load or small-load columns are already charged through missing rectangle entries and the weighted discrepancy estimates. Restricting `J` to `L` is optional, as claimed.

## Scope and delivery

The proof uses three distinct accepted inputs: cross-edge scale, original weighted volume saturation, and matching endpoint concentration. A product-size or spectral approximation by itself would not supply this proof of separate sizes. No asymptotic rate follows from the qualitative inputs alone.

All degrees, matching loads, and edge counts remain those of the original graph. The rectangle supplies a comparison set of cross pairs; no graph is edited during the argument, and no post-edit index or fractional matching mass is invoked. The exact-source theorem is ready for parent consideration with these limits. No mathematical correction is required. Any source change requires renewed review.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "independent rectangle-side-sizes audit, source 14d5a4aa6e4f65eb687b96541c3bec44e1fee3263a6f992b21c126075dcfc30d",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Finite inequalities and both limiting squeezes reconstructed in this review."], "limits": ["Conditional on the two fixed accepted sources; no novelty conclusion."]},
    "scope_discipline": {"status": "pass", "evidence": ["Only the assigned independent review is written."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Direct source reading, matching hashes, and symbolic proof of every new step."], "limits": ["No numerical or literature work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read; symbolic-only delegated boundary respected."], "limits": ["Project adapter absent; no adapter validation claimed."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Review has its own assigned output path; candidate and core files untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Local exact-source review delivered to parent for integration."], "limits": ["No publication, commit, or CI is in the delegated contract."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed mathematical step, mutation recovery, or retry needed."]},
    "learning_quality": {"status": "pass", "evidence": ["Review identifies division by the endpoint degree scale as the justified conversion from edit volume to missing load."], "limits": ["No shared instructions changed."]},
    "privacy_safety": {"status": "pass", "evidence": ["Artifact contains mathematical reasoning and public-scope source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Any-rectangle theorem, average-load limit, cross-only scope, and unresolved rates distinguished explicitly."], "limits": []}
  },
  "decision": "ready"
}
```
