# Extending the 31/8 matching-core theorem to a linear size condition

Written 2026-11-28. The condition `a>=b^2+1` in the preceding matching-core family theorem can be replaced by

    a>=b+1,

with `a` even, `b>=1`, and the same arbitrary hub graph and arbitrary independent satellites. Thus the quadratic restriction was a proof artifact. The exact best additive constant over this enlarged family remains `31/8`:

    H(G)>sqrt(8F(G))-31/8.

The present branch does not remove every size restriction. It finds no counterexample to the 31/8 inequality below `a=b+1`, and does not claim that the remaining restriction is necessary for the inequality. It does give exact counterexamples to the current comparison method below that boundary. Exact-artifact independent review is pending. No novelty or priority claim is made.

## Scope, notation, and plan

The family has `a` core vertices inducing `a/2` disjoint edges; `b` hubs inducing an arbitrary graph `R`; every core-to-hub edge; and any finite independent satellite set `S` with arbitrary satellite-to-hub edges. There are no other edges. Core and hub counts are integers, `a` is positive and even, and `b>=1`.

The proof retains the fractional matching bound `F<=a/2+b`. It strengthens the hub-edge comparison by charging existing hub edges as well as core edges, and extends the scalar argument to a smaller interval. The satellite comparison is also shown separately to hold under the weaker condition `a>=b/2`.

The directly read starting source was `overnight-harmonic-extremal-family.md`, SHA-256 `32274437efa192e84674917e3526575d11b8f4b6237873a2b551112fb7c9cee3`. This note changes no earlier artifact. The result remains a theorem about this specified graph family, not about all graphs.

## 1. Matching bound and satellite removal

For any feasible fractional matching, at most `a/2` mass is on core matching edges, and every other edge meets the `b` hubs. Hence

    F<=a/2+b.                                          (1)

For a hub `i`, let `r_i` be its degree inside `R`, `s_i` its number of satellite neighbors, and `D_i=a+r_i+s_i`. Core degrees are `b+1`; satellite degrees are at most `b`. As in the preceding note, the contribution outside the core matching is at least

    L(D)=2b-2sum_i(r_i+b+1)/(D_i+b+1)
               +sum_{ij in E(R)}2/(D_i+D_j).           (2)

If `a>=b+1`, then every `D_j>=b+1`, and

    partial L/partial D_i
      >=2(b+1)/(D_i+b+1)^2>0.

Consequently, setting all `D_i` to `a+r_i` lowers this bound to the exact outside-core harmonic contribution with the satellites removed. The core contribution is unchanged, and therefore

    H(G)>=H(G-S).                                      (3)

These graphs are compared with their respective recomputed degrees; there is no claim of monotonicity under arbitrary graph deletion.

In fact (3) remains valid when `a>=b/2`. Here is the additional proof. A hub neighbor `j` of `i` has `r_j>=1`, so `D_j>=a+1`. With `r=r_i` and `D=D_i`,

    (1/2)partial L/partial D_i
      >=(r+b+1)/(D+b+1)^2-r/(D+a+1)^2.                (4)

For `b<=a` this is positive directly. If `a<b<=2a`, the ratio `(D+b+1)/(D+a+1)` decreases with `D`, so it is enough to prove positivity at `D=a+r`. After clearing positive denominators, that assertion is

    P(b)=(r+b+1)(2a+r+1)^2-r(a+r+b+1)^2>0.

For fixed `a,r`, this is a concave quadratic in `b`. Its values at the endpoints `0,2a` are positive:

    P(0)=(r+1)(2a+r+1)^2-r(a+r+1)^2>0,
    P(2a)=r^2+(3a^2+6a+2)r+(2a+1)^3>0.

Thus it is positive throughout `[0,2a]`. This proves (4), then (3), under `a>=b/2`. This extra satellite-removal range alone is not asserted to prove the final 31/8 inequality there.

## 2. Hub completion under a>=b+1

Work in the satellite-free graph and add a missing edge between hubs `i,j`. For one endpoint `i`, write

    r=r_i,   d_i=a+r,   x=d_i+1=a+r+1.

Its `a` core edges lose exactly

    2a/[(x+b)(x+b+1)]

from their harmonic contribution. Each of its `r` existing hub edges loses `2/[(d_i+d_k)(d_i+d_k+1)]`. Since every old hub degree is at most `a+b-1`, each such denominator product is at most `4(x+b)(x+b+1)`. Indeed

    d_i+d_k <=2a+r+b-1<2(x+b),
    d_i+d_k+1 <=2a+r+b<2(x+b+1).

Therefore the total loss from old edges incident with this endpoint is at least

    ell_i >=(4a+r)/[2(x+b)(x+b+1)].

Under `a>=b+1`,

    (4a+r)x-(x+b)(x+b+1)
      =(3a-2b-2)x-b(b+1)
      >=2(b+1)>0.

Here `x>=a+1>=b+2` and `3a-2b-2>=b+1` were used. Hence `ell_i>1/(2x)`. Writing `y=d_j+1` for the other endpoint gives similarly `ell_j>1/(2y)`.

The existing edges incident with these endpoints are distinct, since the edge `ij` was absent. Thus their total loss is greater than

    1/(2x)+1/(2y)>=2/(x+y),

which is exactly the new edge's harmonic contribution after the degrees increase. The total harmonic index therefore strictly decreases. If there are no missing edges, no comparison is needed.

Completing the hub graph consequently gives

    H(G-S)>=h_0(a,b),
    h_0(a,b)=a/[2(b+1)]+2ab/(a+2b)
                +b(b-1)/[2(a+b-1)].                   (5)

Including the old hub edges in this calculation is essential: the previous core-edge-only sufficient estimate does not reach this linear range.

## 3. The scalar inequality under a>=b+1

Put `u=b+1>=2` and `z=sqrt(a+2b)`. The new condition gives

    z^2>=3u-2.

As in the preceding note, a direct rewrite and a lower bound for the clique term yield

    h_0(a,b)>=z^2/(2u)+2u-3+1/u
                   -(7u^2-13u+6)/(2z^2).             (6)

The divided quantities are positive: in particular `z^2-u=a+b-1>0`. Subtracting `2z-31/8` from the right side and multiplying by `2uz^2` gives

    N(z)=z^2(z-2u)^2+Bz^2-u(7u^2-13u+6),
    B=7u/4+2.                                         (7)

For `z>=u`, the earlier completion of the square applies without change:

    N(z)>=21u^2-6u-(9/4)(7u/4+2)^2
         =(903/64)(u-2)^2+(555/16)(u-2)+63/16>0.        (8)

For completeness, (8) follows by writing `v=z-2u` and

    N=z^2v^2+B(z+2u)v+21u^2-6u,

then completing the square and using `(z+2u)^2/z^2<=9`.

It remains to treat `sqrt(3u-2)<=z<=u`. This interval is well defined because `u^2-(3u-2)=(u-1)(u-2)>=0`. On `0<z<=u`,

    N'(z)=4z(z-2u)(z-u)+2Bz>0.

Hence its minimum on the remaining interval is at `z_0=sqrt(3u-2)`. Exact substitution gives

    N(z_0)/u
      =5u^2+(77/4)u-31/2-4(3u-2)sqrt(3u-2).

The elementary tangent bound

    sqrt(3u-2)<=(3u+14)/8

is equivalent to `(sqrt(3u-2)-4)^2>=0`. Therefore

    N(z_0)/u >=(2u^2+5u-6)/4>0,

since `u>=2`. This proves `N(z)>0` throughout the new range, and (6) gives

    h_0(a,b)>2sqrt(a+2b)-31/8.                         (9)

Combining (1), (3), (5), and (9) proves the asserted extension with the entire arbitrary-hub and arbitrary-independent-satellite scope preserved.

## 4. Sharpness and exact rank persist

The previous extremal sequence still lies in the enlarged range: take `a=4b^2`, clique hubs, and one private pendant leaf at each hub. It has a perfect matching and full adjacency rank, with

    F=a/2+b,   rank=a+2b,
    H=4b-23/8+O(1/b),
    sqrt(8F)=2sqrt(rank)=4b+1+O(1/b).

Thus both deficits tend to `31/8`. The perfect matching consists of the core edges and hub-leaf edges. For rank, the leaf equations in the adjacency kernel force hub coordinates to vanish, the invertible disjoint-edge core then forces core coordinates to vanish, and the hub equations force leaf coordinates to vanish. The constant is therefore still exact over this enlarged family. No full-rank claim is made for arbitrary satellite arrangements.

## 5. Exact boundaries of the present proof

These are counterexamples to intermediate comparisons, not counterexamples to the 31/8 theorem.

**Hub-edge monotonicity fails immediately at a=b.** Let `a=b>=2` be even, take an empty hub graph, and no satellites. Adding the first hub edge changes the harmonic index by exactly

    Delta H=1/(b+1)-4b/[(2b+1)(2b+2)]
           =1/[(b+1)(2b+1)]>0.

Thus the completion argument cannot be extended unchanged even one integer step below `a>=b+1`. At `a=b=2`, the graph before completion is `K_4` with one edge missing, and its harmonic index `29/15` is smaller than the completed clique's index `2`. The universal 31/8 inequality nevertheless holds for this example; its actual `F` is 2.

**The relaxed scalar lower envelope also fails without a size condition.** At `a=2,b=4`, the right side of (6) is `12/5`, and

    12/5+31/8=251/40<2sqrt(10),

because `251^2=63001<64000`. Hence that relaxed envelope cannot prove the desired scalar inequality there. The exact value is `h_0(2,4)=3`, which does satisfy it. Failure of the relaxed envelope does not disprove the exact scalar statement.

**Satellite removal itself fails in the unrestricted family.** Take `a=2,b=42`, let the hub graph be 21 disjoint edges, and initially use no satellites. Add one satellite adjacent to all 42 hubs. The harmonic change is exactly

    Delta H=168/47-42/23-7/4=-7/4324<0.

To check it, the old hub degrees are 3 and new ones are 4; core degrees remain 43 and the new satellite degree is 42. Before addition,

    H_old=1/43+168/46+7;

after addition,

    H_new=1/43+168/47+21/4+84/46.

Their difference is the displayed negative rational number. This establishes that a complete proof without any size restriction needs an alternative to global satellite removal as well as an alternative to edge-by-edge hub completion. It does not establish a larger additive obstruction.

## What is and is not resolved

The accepted quadratic condition is replaced by the clean linear sufficient condition `a>=b+1`. Satellite removal separately extends to `a>=b/2`. The threshold `a>=b+1` is sharp for the universal edge-by-edge completion lemma used here, as the example `a=b` shows. It is not claimed to be a necessary threshold for the 31/8 inequality itself, nor a maximal true family theorem. This branch leaves the full family below that threshold open.

The current proof has no reduction from arbitrary graphs to this family, and no stronger all-graph lower obstruction is claimed. Literature priority and external human verification remain separate from the displayed algebra.

## Validation and numerical budget receipt

Only this note was written. No earlier report, core file, script, commit, publication, or subagent state was changed. The endpoint loss, scalar endpoint, rational counterexamples, and satellite derivative ranges were checked analytically with all divided quantities positive on their stated domains. Exact-artifact independent review is pending.

A new deterministic numerical/search pool of at most 30 seconds was reserved. Actual numerical/search diagnostic usage: **0 seconds**. No numerical process, solver, enumeration, or random seed was invoked. Seed: none. Exact arithmetic displayed in this note was derived algebraically; no finite diagnostic is substituted for a general proof.
