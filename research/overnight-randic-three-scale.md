# Original-degree Randić budgets: partial lemma and a deletion obstruction

Symbolic exploration, 28 November 2026. This report does not establish a new
unrestricted asymptotic constant. No numerical search or enumeration was run.
It complements `overnight-extremal-reduction.md`, rather than repeating its
mass-localization proof. The proved universal asymptotic coefficient remains
3/2; the target coefficient is 3/2^(1/3).

## Outcome

The hub-degree inflation gap remains open for the explicit scale-defined
reduction. A general shortcut claiming that deletion costs at most O(number
of hubs) is false, even with all peripheral degrees preserved exactly and
with essentially all fractional matching mass retained. An integral
counterexample is proved below. Importantly, the explicit good-set selection
in the reduction retains the padding vertices in this counterexample, so the
counterexample does not refute that reduction's missing budget inequality.

A sufficient per-hub inequality is also proved. It pays the inflation from
discarded cross edges whenever their neighbors have a suitable average
reciprocal square-root degree. Establishing this condition, or a global
substitute for it, remains necessary before promoting the sharp target.

## 1. Exact local budget

Temporarily suppose a hub v has c > 0 retained neighbors in U, q discarded
neighbors in W, and no neighbors among other hubs. Write d = c + q, and use
original degrees on all peripheral vertices. Define

    mu_U = (1/c) sum_{u in N(v) cap U} d_u^(-1/2),
    mu_W = (1/q) sum_{w in N(v) cap W} d_w^(-1/2)  (q > 0).

Changing only the hub denominator from sqrt(d) to sqrt(c) increases its
retained cross contribution by exactly

    Gamma_v = c mu_U (1/sqrt(c) - 1/sqrt(d))
            = q mu_U sqrt(c) / [sqrt(d)(sqrt(d) + sqrt(c))].

The original contribution from its discarded cross edges is

    R_vW = q mu_W / sqrt(d).

For q > 0 the necessary and sufficient local payment condition is therefore

    mu_W >= mu_U sqrt(c)/(sqrt(d) + sqrt(c)).                 (1)

In particular, mu_W >= mu_U/2 suffices. A stronger, easily checked sufficient
degree condition is max_{N(v) cap W} d_w <= 4 min_{N(v) cap U} d_u.
For q = 0 the inflation is zero and no mean over W is needed.

This calculation uses original peripheral degrees. Recomputing their
degrees after deletion would require the separate relative degree-retention
factor already present in the reduction report.

### Internal hub edges

For the reduction's hub set H, all original hub degrees exceed
B = F^(5/6), while h = |H| = O(F^(1/2)). Remove hub-to-hub edges first,
solely for this comparison. Every affected hub degree decreases by at most h,
so its reciprocal square root changes by a relative O(h/B) = o(1), uniformly.
The total change of original cross contributions is consequently o(R).
The original U and W degrees are held fixed in this comparison.

Now apply (1) with c = d_U(v) and q = d_W(v). The target induced graph has
hub degree at least c, so using c as the final denominator is an upper bound
on its inflation. If the sufficient condition holds for each hub with c,q > 0,
summing proves

    Gamma <= R_HW + o(R) <= R_rest + o(R).

Here Gamma and R_rest are those of the reduction report. This would close
the comparison in that report. It is a conditional statement: the mean
condition has not been proved for its U. Vertices in W can have much larger
degrees than vertices in U, and then the simple pointwise bound fails.

## 2. General additive hub-loss comparison is false

Let t tend to infinity through positive multiples of 6. Make 9t hubs, in
nine blocks of t hubs each. Make t^3 peripheral vertices U, in nine equal
groups of t^3/9 vertices each. Join every U vertex to every hub in its
corresponding block, and add a perfect matching within each U group.
Each group size is an even integer. Finally make t^3/9 independent vertices
W, each adjacent to every hub. There are no other edges.

The original degrees are exactly

    d_U = t + 1,       d_W = 9t,       d_H = 2t^3/9.

Let G' = G[H union U]. All U degrees survive exactly; hub degrees become
t^3/9. Both G and G' have fractional matching number F = t^3/2 + O(t):
the matching within U proves the lower bound, and assigning fractional
vertex-cover weights 1/2 to U, 1 to H, and 0 to W proves the upper bound
t^3/2 + 9t. This cover is feasible on every edge. The same bounds hold for
G' after omitting W.

There are t^4 H-U edges, t^4 H-W edges, and t^3/2 U-U edges. Hence exactly

    R(G) = t^4/sqrt((t+1) 2t^3/9)
         + t^4/sqrt((9t) 2t^3/9)
         + t^3/[2(t+1)]
         = (2 sqrt(2) + 1/2 + o(1)) t^2,

    R(G') = t^4/sqrt((t+1) t^3/9) + t^3/[2(t+1)]
          = (3 + 1/2 + o(1)) t^2.

Therefore

    R(G') - R(G) = (3 - 2 sqrt(2) + o(1)) t^2,

while h = 9t. The loss is not O(h), and is not o(F^(2/3)). This example
also has R(G) = O(F^(2/3)), h = o(F), and internal edges o(m), in both
the original and reduced graph. Thus those hypotheses and exact U-degree
retention do not suffice for an index comparison.

Here the inflation budget itself fails: Gamma minus R_rest has positive
leading coefficient (3 - 2 sqrt(2)) t^2. There are no hub-internal edges;
R_rest consists exactly of H-W edges. The local means have ratio
mu_W/mu_U tending to 1/3. The exact right-side factor in (1) tends to
1/(sqrt(2)+1), which is greater than 1/3.

### Why this does not refute the scale-defined reduction

In that reduction, a = F^(1/4), A = F^(3/8), B = F^(5/6), and
delta = F^(-1/48). In this family both t+1 and 9t lie between a and A
eventually, whereas 2t^3/9 > B. Every W vertex has all neighbors among
the hubs. Thus all W vertices satisfy the definition of the retained good
set. Deleting W is permitted by a generic hub/periphery formulation but
is not what the specific reduction does. Its selection rule is substantive.

## 3. Another false shortcut: a cut does not supply sqrt(cut size)

The assertion R(G) >= sqrt(e(A,B)) for an independent part B is false.
Take the join I_b vee K_b. Its b^2 cross edges have endpoint degrees b
and 2b-1; its clique has b(b-1)/2 edges. Exactly

    R = b^2/sqrt(b(2b-1)) + b(b-1)/[2(2b-1)],
    R/b -> 1/sqrt(2) + 1/4 < 1.

The maximum cut has at least b^2 edges, so R >= sqrt(MaxCut) fails too.
This example does not refute a small-hub asymptotic inequality: its hub
count is b, of the same order as the missing bound.

## 4. Why the simplest three-scale transfer stalls

Under R = O(F^(2/3)), the established estimates give m = Theta(F^(4/3)).
Choose low threshold D = F^(1/3+epsilon) and hub threshold
E = F^(1-3epsilon), for fixed sufficiently small epsilon > 0.
Deleting matching weights incident to degrees above D loses at most
2m/D = O(F^(1-epsilon)) = o(F). Low-low edges number at most RD = o(m).
Edges between low vertices and vertices of degree at most E number at
most R sqrt(DE) = O(F^(4/3-epsilon)) = o(m).

These estimates explain concentration of the retained incidence toward
hubs. They do not bound the hub inflation: the number of vertices above D,
O(F^(1-epsilon)), can exceed the minimum hub degree E. Replacing E by
F^(1-epsilon) removes the useful strict power gap in the middle-edge
estimate because DE = F^(4/3). This is an obstruction to this simple
threshold argument, not an impossibility theorem for other choices or
more refined charging.

## 5. Literature and disposition

Six targeted web queries about ordinary Randić index, maximum cut,
independent sets, vertex deletion, subgraphs, and degree sums did not locate
a theorem closing the budget. This is not a novelty audit. A primary lead
was the paper "The Randić index and the diameter of graphs":
https://doi.org/10.1016/j.disc.2011.03.020
with author PDF https://people.math.sc.edu/lu/papers/randicindex.pdf.
Search snippets describe sufficient deletion conditions, but the full
primary text was not inspected here, so none is invoked in a proof.

Proved here: the exact local payment criterion, its conditional global
application, and the two explicit obstructions. Unproved: sufficient
payment for the particular scale-selected U, and the unrestricted target
coefficient. No claim in this report should be promoted to a universal
sharp Randić theorem or a literature-priority claim.
