# Post-edit mathematical diff review

Compared the current `manuscript.tex` with baseline commit `b6f3e8fda0069f2159b952b09a56f2eae3918d17`.

Inspected manuscript SHA-256: `ba876ee0818025c798d7f2b985e7d01b38c3380860fc1bbce05289bdb515dacb`.

## Result

RC-01 through RC-04 are addressed by the inspected changes. I found no new assumption or mathematical inconsistency introduced by these fixes, including their interaction with the later all-hub lemma and interface notation. No additional correction is requested from this bounded diff review.

This review read every changed manuscript prose passage and display against the baseline, with surrounding mathematical context where needed. It is not a fresh audit of every unchanged proof, an external source/priority check, or verification of the executable results and final artifact manifest. Compilation, rendering, final hashes, and publication remain the lead's responsibilities.

## Resolution of the original comments

| Comment | Current location | Post-edit check |
| --- | --- | --- |
| RC-01 | Abstract, line 27 | “A bound with error `O(F^{1/3})` is not established here” states the manuscript's limit without claiming worldwide open-problem status. The theorem and its logarithmic correction are unchanged. |
| RC-02 | Partition definitions, lines 180–198 | The load, moment, used index, and unused index now have explicit weighted definitions. Extending the retained weights by zero preserves feasibility and the existing quantities. `U+V_0` is exactly the original `N`-internal contribution; `T` still uses original degrees. The stated vertex-sum domains match the later uses. |
| RC-03 | Additive exception, lines 577–585 | Zero-load vertices are explicitly excluded from the exception calculation. Every remaining positive-load vertex has an internal positive-weight edge, so `q_v >= 1`. The quotient `ell_v/q_v` is consequently defined, without requiring an extra graph hypothesis. The existing exception constants and case split remain valid. |
| RC-04 | Finite cutoff schedule, lines 480–490 | The last intermediate endpoint `s_* > A`, the number of intermediate steps `j`, and the reverse index range are explicit. Since the existing initialization gives `s_0 >= A^2`, at least one intermediate step occurs. Reversing `s_next=s^(2/3)` gives precisely `s_*^((3/2)^r)`. Bounding this below by `A^(1+r/2)` preserves the two geometric sums and keeps the appended cutoff separate. |

## Summation-convention compatibility

The convention is explicitly limited to “these Randić partition estimates.” Unqualified sums indexed by `v` therefore use nonisolated vertices of the current nonhub set `N`; those indexed by `u` use the current hub set `H_0`. Explicitly specified subsets retain their stated domains. Edge sums, including sums indexed by `uv` or `e`, are not vertex sums and are not converted into cross sums by this convention.

I checked the affected load totals, `S_0`, `W`, `Q_0`, endpoint exceptions, `G`, and loaded-row sums. Zero matching weights on edges outside the retained support make the totals over `N` equal to the previously intended totals. Excluding isolates removes only zero-load vertices and does not remove an edge contribution.

In the current all-hub lemma (lines 717–885), the matrix explicitly has rows `H_0` and columns `N`. The row sums `C_u`, `sum_u C_u`, and sums outside `I` use the hub domain; the loads and diagonal column matrices use the nonhub domain. The neighbor sum in the matrix multiplication at line 790 is over its hub rows, consistently with this notation. The explicit double sum defining `X_IL` is unchanged. Omitting zero-load columns is a separate explicit step and does not redefine the original matching or graph.

In the interface construction (lines 887 onward), old quantities have their explicit old-witness interpretation, and current quantities use the current partition. The new convention does not freeze `N` or `H_0` at an earlier threshold, transfer old load to a new matching, or change any original degree. The old/current cross-incidence comparison retains its stated support condition. The later harmonic section introduces its own `X,Y` partition; the expressly limited Randić convention does not redefine its sums over those sets.

## Other changed passages read

- **Objective and organization, lines 53–65:** The roadmap agrees with the stated theorem hierarchy and distinguishes the eventual harmonic result from a bound valid at every finite mass. The reference to the necessary one-third scale agrees with the existing sharpness obstruction; it does not claim logarithmic loss is necessary.
- **Two-matched construction, lines 1392–1397:** Defining `J_a,J_b` and the matching involutions makes the existing block inverse explicit. The involution identities hold for the disjoint perfect-matching permutations already assumed. No construction or matrix formula changed.
- **Harmonic scope and family-note reference, lines 1563–1575 and 1760–1764:** The revised prose distinguishes the all-mass constant from the eventual/asymptotic constant and narrows “unresolved” to what is not determined here. The added link supplies a named source for the existing restricted-family claim. This diff review does not newly verify the linked note or remote availability.
- **Harmonic scalar-certificate explanation, lines 1700–1707:** The new sentence explains a conservative weakening. Subtracting `(7b^2-3b)/(4P)` instead of `7b^2/(4P)` differs by the positive term `3b/(4P)` because the surrounding proof has `b,P > 0`. Discarding that term weakens the lower bound in the correct direction; the existing displayed certificate is unchanged.
- **Manifest and reproducibility instructions, lines 1784–1813:** Read all added prose and commands. Their distinction between historical hashes and a new manifest is compatible with exact-source review. Actual manifest contents, command results, runtime requirements, receipt behavior, native compilation, PDF export, and final rendering are not independently validated in this mathematical diff check. The lead must retain their separate verification evidence.

## Handoff

Only this report was written. No shared source was changed, no new research or numerical search was performed, and no publication occurred. The conclusion applies to the inspected diff and source hash above; a later source edit requires checking its affected boundary again.
