# Independent claim check of the research progress figure

Reviewed 2026-11-28. Verdict: **PASS for the displayed mathematical progression and limitations.** No required mathematical correction found.

Exact inspected artifacts:

- data/research-progress.svg: `22f6f7642934f37a6f78f34f46827942c65f1841a24697a9c215160753d23575`.
- data/research-progress.png: `a2e2f58275a877ad8e85d04036623edc6b51a29f045143f2e1d9de789f9280c5`.
- Reference manuscript.tex: `0ed1452320362532f6e950cd6539b0c61432438acecfdd1f66292959513c5c96`.

The SVG text and rendered PNG were inspected directly. The leading factor is correctly 3/2^(1/3), multiplying F^(2/3), with an error subtracted. The five project stages accurately show the reviewed half-power, four-ninths, eleven-twenty-sevenths, every-fixed-positive-epsilon and fixed-logarithmic-power bounds.

The first three stages explicitly use absolute constants. The fourth correctly identifies its epsilon-dependent constant and does not imply a constant uniform in epsilon. Its arrow represents improvement to a family of bounds from which a sufficiently small fixed epsilon can be chosen; it does not claim every numerical choice of epsilon gives a smaller exponent than eleven-twenty-sevenths. The final stage uses fixed absolute C and P and displays the logarithmic factor explicitly, rather than erasing it into an alleged bounded multiplier.

The lower strip states the known family's natural one-third scale and separately says a bounded multiplier remains unproved. In context this describes the necessary error scale, not necessity of the displayed logarithmic loss. No arrow reaches a bounded one-third endpoint, and no optimal logarithmic power is claimed. The explicit huge-constant and no-numerical-performance disclaimer prevents interpreting the graphic as a runtime or practical-parameter benchmark. Its accessibility description says historical priority is unconfirmed; the rendered footer says the figure is not novelty certification. These agree with the manuscript's limits.

The progression is labeled reviewed proof stages in this project, which preserves its historical/project scope. It does not claim these are five independently novel discoveries or that agent review is external human refereeing. In the PNG, all formulas and qualifying labels are visible without clipping, and the final error expression remains inside its highlighted card.

Optional standalone-figure clarity improvement: add a short definition such as F is the fractional matching number, since the figure uses F while some public prose uses nu_f. This is not a mathematical error and does not block use within the manuscript/repository context.

Only this assigned review is written. No image, SVG, README, manuscript or shared source edits, queries, numerical/search diagnostics, delegates, compilation, commit or publication occurred. Image loading was visual inspection, and hashing was metadata validation. The global adversarial mathematical audit remains separate; this check certifies presentation consistency only. Any content change requires a fresh claim check of the affected figure.

## Final clarification addendum

Final SVG SHA-256: `4b35f3299aaf2dea49917b7bad5b3e48a34f431e7ea1f9c53845ecad7af8e6ca`. Final PNG SHA-256: `56e04f44f6cc5cf6c8bdd6629bb8ff7238fd8760e92abaa5a5d38452ce9e0766`. Both hashes were confirmed, the SVG label was read, and the final PNG was inspected directly. The added subtitle F = fractional matching number resolves the optional standalone clarification. It is legible without overlap; the reviewed formulas, qualifiers and endpoint limitation remain intact. PASS extends to these final artifacts, with no remaining figure-claim finding. No shared artifact was edited by this reviewer.
