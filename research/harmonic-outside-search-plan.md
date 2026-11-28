# Bounded search outside the starting matching-core partition

Status: **one approved bounded run completed; no candidate or improvement**.
The original algorithm was reviewed and a 45-second process cap reserved by
the lead before execution. Script: `research/search_harmonic_outside_family.py`.

## Question and exact certificate

The search asks whether a finite simple graph can satisfy

    H < sqrt(8F)-31/8.

That inequality's negation is not asserted universally by the research.
The accepted theorem establishes it only for a specified matching-core
family. The search always retains an explicit perfect matching on n
vertices, certifying F=n/2 by feasibility and summed vertex capacities.
It tests the equivalent strict inequality

    4n-(H+31/8)^2 > 0

using exact fractions. H+31/8 is positive, so squaring introduces no
spurious candidate. Any saved candidate is unpromoted and requires two
independent exact certificate checks before a claim is made.

## Starts and finite move neighborhood

There are 18 ordered starts. For b in (2,4,6,8,12,16) and shift in
(-1,0,1), take even a=4b^2+2b*shift, an a-vertex matching core fully
joined to a b-clique, and one private leaf at each hub. These are relevant
near-extremal constructions whose large-b deficit tends to 31/8.
They contain n=a+2b vertices, up to 1088 at the largest configuration.

The core matching and hub-to-private-leaf edges are protected. Seed
20261128+configuration_index drives a local Random instance. Six fixed
proposal modes cycle: one hub/core edge, a hub's two edges to a core
matching pair, hub/leaf, core/leaf, extra core/core, or the combined
toggle of hub/core and core/core edges. Proposals touching a protected
edge are skipped. This allows missing core/hub incidences and edges
between the original core and satellites, going outside the starting
family partition. It is a narrow fixed-matching neighborhood, not an
exhaustive search of all graphs or all possible matchings/partitions.

At fixed n, reducing H improves the exact target. Every non-increasing
move is accepted. An increasing move is accepted only when its exact
increase is at most

    1/[4b^2(1+floor(step/64))]

and a seeded integer draw equals zero among eight outcomes. This small
bounded uphill allowance can leave a strict single-toggle local minimum;
it is not a claim of convergence or optimality. No floating-point score
or probabilistic acceptance exponential is used.

## Delta derivation and safeguard

For a finite set of edge toggles, compute added and removed edges and
the resulting integer degree delta at each incident vertex. An existing
edge can change harmonic weight only if it meets one of these vertices.
Let E_aff be the union of their current incident edges. The proposed
index equals the current index minus the exact old weights of E_aff,
plus the exact new-degree weights of E_aff minus removed edges, plus
the exact new-degree weights of added edges. Unaffected edges retain
both their membership and denominator, so this identity is exact.
The union prevents double counting when both endpoints change.

All vertices retain their protected matching edge and have positive degree.
Edges are canonical integer pairs, toggles are sets, and each commit
updates both adjacency sets and degree integers. A complete independent
within-script edge pass recomputes degrees, verifies the perfect matching,
and sums all harmonic weights at each start and every new best. A mismatch
raises an error. Every potential target crossing must be a new best,
because the starts are inside the accepted finite family and have no
positive target gap. Thus no candidate is saved using a delta alone.

## Budget, outputs, and reproducibility

Proposed one-process command, from the repository root:

```sh
python3 research/search_harmonic_outside_family.py --wall-seconds 38 --attempts-per-case 256 --seed 20261128
```

The tool invocation must impose an external **45-second process timeout**.
The script refuses an internal budget above 38 seconds. It checks the
global deadline during arithmetic loops, leaving seven seconds for
serialization, output, and interpreter overhead. It shares remaining time
across remaining configurations; no child process is launched. Each case
has a finite attempt cap, and no loop can run indefinitely independently
of the global cap.

Default outputs, which must not already exist:

- `research/harmonic-outside-search-run.json`: exact best scores, seeds,
  proposal rounds, evaluated/accepted moves, full-check counts, stop
  reasons, command, script hash, and measured internal search duration.
- `research/harmonic-outside-candidate.json`, only if found: full edges,
  explicit perfect matching, graph hash, exact H, exact F, positive
  rational gap, configuration, seed and step. Its status is explicitly
  `unpromoted_pending_two_exact_checks`.

The script refuses existing output paths instead of silently overwriting
earlier evidence or leaving an ambiguous stale candidate. Different runs
must choose fresh explicit paths. Seeded proposal prefixes and exact
scores are reproducible; wall-clock cutoffs can change how long a prefix
is completed, so executed counts and stop reasons are retained. The
canonical candidate hash covers its labeled edges and matching.

No candidate found would be bounded negative search evidence only. It
would not prove the universal constant, characterize extremizers, or
establish a novel result. No publication or automatic claim promotion
is performed by this script.

## Completed execution receipt

The lead reviewed script SHA-256
`e74eb9a946d49c629f1f8d2c0ce227e9928b80286feb4f75c2b156bdd4f17c5b`
and approved one run under a newly reserved 45-second process cap.
The exact submitted command was

```sh
python3 research/search_harmonic_outside_family.py --wall-seconds 38 --attempts-per-case 256 --seed 20261128
```

The interpreter recorded in the run manifest was
`/opt/homebrew/opt/python@3.14/bin/python3.14`. The command completed with
exit code 0 and no timeout. All 18 configurations reached their finite
256-round caps. Seeds were 20261128 through 20261145, with exact individual
scores and evaluated/accepted counts retained in
`research/harmonic-outside-search-run.json`.

Results: 4,443 exact local-delta evaluations, 18 full exact baseline
checks, no fully verified improvement on any baseline, and no candidate.
No candidate file was produced. Accepted non-improving moves were explored;
this was not merely evaluation of the unchanged starts.

Measured internal search wall time was 1.7996081250021234 seconds.
The tool reported waiting wall time 1.790831834 seconds, slightly smaller
than the internal timer; it therefore does not supply a reliable complete
outer process duration. Conservatively charge the entire reserved
**45-second process cap**. No additional numerical run was authorized or
performed. The short run ended because every attempt cap was exhausted,
not because it spent the 38-second internal allowance.

Saved run-manifest SHA-256:
`a6fad5ee3ea47147ab0e046539d37044d1f1ee12af9ca76b86ed9859384fc794`.
This run gives only narrow bounded negative search evidence. It establishes
no universal inequality, finite constant, or absence of counterexamples
outside the inspected move neighborhoods.
