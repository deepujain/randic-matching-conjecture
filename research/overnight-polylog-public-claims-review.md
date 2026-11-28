# Final public-claim consistency review

Reviewed 2026-11-28. **PASS for the substantive strongest theorem and its stated limitations; one pending local link and one recommended terminology clarification were found.** This is a presentation consistency review, not a new proof or priority audit.

Artifacts at inspection:

- README.md: `c9ae93454213f6f76fb7d2491cc3e2e4dba6f4599c7e01b060cde3ffc9ab3915`.
- index.html: `ac5a3102c84b1cc7b022f24aaf9d2dfafa409ced7d1bc19c84bc2983f6136943`.
- Final manuscript.tex: `0ed1452320362532f6e950cd6539b0c61432438acecfdd1f66292959513c5c96`.

## Concrete publication findings

1. At inspection, the README's checkpoint-23 link targets `research/OVERNIGHT-CHECKPOINT-23.md`, which does not yet exist locally. Create that intended checkpoint before publication or replace the link. All other local README links and every local HTML href/src target exist. This is a local target-existence check; external HTTP availability and GitHub Pages deployment were not queried.
2. README line 19 describes the sharpness construction as a known matched bipartite family. The manuscript explicitly starts with K_(t^3,t) and adds an internal core matching. The resulting graph contains triangles, so the phrase can be read incorrectly as saying the final graph is bipartite. Recommended wording: a known complete bipartite graph with an internal core matching. The manuscript's analogous inherited matched-bipartite phrase can receive the same clarification. Its explicit construction is correct, so this is not a theorem or attribution failure.

The lead was informed of both findings. No shared file was edited by this reviewer.

## Strongest statement and quantifiers

README, HTML footer and final manuscript agree on the strongest reviewed formula: the ordinary Randić index is at least K_*F^(2/3) minus C F^(1/3)[log(2+F)]^P, with fixed finite absolute C,P. They distinguish the best possible leading coefficient from the unresolved bounded-multiplier one-third endpoint. README's fixed-positive-epsilon consequence follows from the fixed polylogarithmic power. The statement that each new outer round reduces the excess exponent by one quarter matches delta_new=3delta/4.

The known sharp family forces an error at least of order F^(1/3); neither public surface claims that it forces the logarithmic loss. The inherited windmill, complete-bipartite-derived constructions and classical rank bridge are credited. Publication priority is explicitly unconfirmed, and the work is described as a research draft rather than a first-ever solution, award result or externally refereed paper.

The retained epsilonR theorem is legible as a precursor: it precedes the stronger subsection, its limitation is explicitly scoped to the preceding argument alone, and the next construction states that it controls constants before a graph-dependent finite round choice. The abstract and README lead with the stronger result. Adding the word precursor to that subsection would be optional editorial help, not a required correction.

## Numerical evidence, roles and page count

The universal bounds are attributed to analytical proofs. Exact certificates and small labeled-graph diagnostics are described as finite checks, with their scope distinguished from universal proof. Narrow search failure is explicitly not treated as a universal theorem. No new computations were run in this review.

The agent-role section describes a lead, separate report owners and bounded delegate roles. It says agent agreement is not proof, does not claim exact unavailable model identifiers, and explicitly distinguishes independent agent checks from external human refereeing and proof-assistant verification. The named initial-role evidence links exist. This review checks the consistency of those public assertions with the recorded workflow; it does not recreate every historical assignment.

PDF metadata and its current compilation log both report 25 pages, matching the README's twenty-five-page description. PDF text/page metadata was inspected only; no new rendering or visual-layout inspection was performed. The README's statement about rendered-page inspection is the lead's existing QA record, not an action claimed by this reviewer.

The harmonic asymptotic constant, eventual finite threshold and unresolved smaller-mass distinction are consistently stated across README and HTML. They are not confused with the Randić logarithmic error. Those unchanged harmonic proofs and literature priority were not reaudited here.

## Receipt

Only this owned public-claims review and the explicitly requested final-format addendum to the owned integration review were written. No manuscript, README, HTML, numerical process, literature query, delegate, compilation, commit or publication was performed. Hashing, local target-existence checks and PDF metadata inspection are presentation metadata checks. The lead owns completing the pending checkpoint link, any wording change, final formatting and publication. Mathematical PASS for the final integrated polylogarithmic proof is recorded separately, with the authored all-hub fragment's independent-review boundary preserved.
