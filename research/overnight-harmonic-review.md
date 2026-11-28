# Independent review of the general harmonic square-root bound

Date: 28 November 2026. Inspected source: `research/overnight-harmonic-next.md`, SHA-256 `dbad06a3b22e27bd3a0a3bacdff61bc3244621b5e502450d046e03fc3536e5e0`. I also read `research/overnight-harmonic.md` to check the explicitly invoked family and its matching parameters. This review used symbolic arguments only; no numerical experiment, enumeration, random trial, core edit, or publication was performed.

## Verdict

**PASS.** The degree-prefix inequality proves

    nu_f <= ceil(H)(ceil(H)+1)/2

for every finite simple graph. The uniform square-root lower bound, stricter quadratic-root consequence, asymptotic lower multiplier `sqrt(2)`, and optimality of exponent `1/2` all follow as stated. No counterexample or algebraic flaw was found.

The rank exponent-two obstruction is also valid. Its parameter specialization should be made explicit if promoted: use `a=4b^2` in the both-parts-matched family, rather than relying on the earlier `a~b^3` specialization used for the Randić exponent. This is an explanatory omission, not a false theorem; the exact calculation appears below.

This verdict concerns correctness, not novelty. The proof is elementary, the extremal construction is credited prior art, and a failed literature search does not certify originality. No external human or proof-assistant review is implied.

## 1. Definitions and charging argument

The assumptions of finite, simple, undirected graphs are sufficient and are used: simplicity bounds the number of internal prefix edges by `k(k-1)/2`, and avoids loops and parallel-edge overlap issues in the later edge-count estimate. All harmonic weights are computed using full original degrees. Removing isolated vertices preserves `H`, fractional matching number, and rank.

For the sorted original degrees, every vertex of the prefix `A` has degree at least every vertex in `B`. For a cross edge, assigning the prefix endpoint its charge `1/d_u` is valid because

    2/(d_u+d_v) >= 1/d_u  when d_u>=d_v.

For an internal prefix edge, label its endpoints so `d_u>=d_v>=D`. Its two endpoint charges exceed its harmonic weight by at most

    1/d_u+1/d_v-2/(d_u+d_v) <= 1/d_v <= 1/D.

This direction is correct, including equal-degree edges, where the first inequality is equality. Each prefix vertex contributes its charge on all its incident edges; these sum to one because the denominator is its original degree. Internal edges receive two charges and cross edges one. Subtracting at most `1/D` per internal edge therefore proves exactly

    H_A >= k-e(A)/D >= k-k(k-1)/(2D).

The proof does not assume the right-hand side is positive.

## 2. Fractional mass and the prefix bound

The mass touching `A` is at most `k`: the sum of fractional vertex loads over `A` is at most `k` and counts every such edge at least once. This is an upper bound on the touching mass, with no assumption about maximality or half-integrality.

For edges in `B`, both original degrees are at most `D`, so each harmonic contribution is at least `1/D`. Also a feasible fractional edge weight is at most one. Thus

    F_B <= e(B) <= D H_B.

Combining the two estimates and the correct partition `H=H_A+H_B` gives

    F <= k+D H_B
      <= D(H-k)+k+k(k-1)/2
      = D(H-k)+k(k+1)/2.

No edge weight is counted twice in `H_A+H_B`. No induced degree is substituted for an original degree. The argument works for every feasible fractional matching, so passage to the maximum is justified.

## 3. Explicit boundary checks

| Boundary | Verdict | Reason |
| --- | --- | --- |
| Edgeless graph | PASS | `H=F=0`, and `ceil(H)=0` gives equality. |
| Nonempty graph with selected feasible mass zero | PASS | The conclusion is immediate and no division by `F` occurs. |
| Original isolated vertices | PASS | Removed initially without changing any quantity. The alternative zero-boundary-degree argument in the source is also correct. |
| `D=0` | PASS | Excluded after removing isolates whenever `k<n`; the proof does not divide by zero. |
| `k=1` | PASS | The prefix has no internal edge and its total harmonic contribution is at least one. |
| Degree ties | PASS | All comparisons are non-strict and remain valid. |
| Integral `H` | PASS | `k=ceil(H)=H` gives `D(H-k)=0` exactly. |
| Nonintegral `H` | PASS | `H-k<0` and `D>0`, so discarding the term weakens the upper bound correctly. |
| `k>=n` | PASS | Vertex capacity gives `F<=n/2<=k/2<=k(k+1)/2`. |
| Fractional optimum existence | PASS | The finite feasible polytope is compact; alternatively every feasible mass already satisfies the estimate. |

The proof of `H>=1` is self-contained. For an edge, the union of edges incident to its endpoints has exactly `d_u+d_v-1` members, hence at most `m`. Therefore each harmonic term is at least `2/(m+1)` and `H>=2m/(m+1)>=1` for `m>=1`.

## 4. Constants and limiting consequence

For `H>=1`, the ceiling bound and `ceil(H)<H+1` yield

    F < (H+1)(H+2)/2 <= 3H^2.

The second comparison is exactly `(H-1)(5H+2)>=0`. Hence the stated non-strict uniform estimate `H>=sqrt(F/3)` is valid; the derivation actually gives strictness for a nonempty graph. No optimality claim is made for this uniform coefficient.

Solving the strict quadratic inequality with its increasing positive branch gives

    H > (sqrt(1+8F)-3)/2.

Dividing by `sqrt(F)` as `F` tends to infinity gives `liminf H/sqrt(F)>=sqrt(2)`. This is a lower asymptotic multiplier, not a determination of its optimal value. The finite ceiling result is stronger information than the convenient uniform estimate alone.

## 5. Family, exponent optimality, and rank

For the one-side-matched `K_(a,b)` construction, the original endpoint degrees are `b+1` on the matched `a`-side and `a` on the independent `b`-side. Direct edge counting gives exactly

    H=a/[2(b+1)]+2ab/(a+b+1).

With positive even `b<=a`, match `b` vertices from `b/2` original pairs to the `b` opposite-side vertices, then retain all other original pairs. This is a perfect matching, so `F=(a+b)/2` is exact by vertex capacity.

Taking even `b=2t` and `a=4b^2` gives

    F=2b^2+b/2,    H=4b+O(1),
    H/sqrt(F) -> 2sqrt(2).

Consequently `H/F^p->0` for every `p>1/2`. The graphs are connected and have perfect matchings. Together with the newly proved all-graph lower bound this establishes optimal exponent `1/2`, while leaving the factor-two gap between the lower and displayed upper asymptotic multipliers. It does not establish a new family or its publication priority.

For adjacency rank, the published bridge `r<=2nu_f` gives the asserted ceiling and uniform quadratic bounds, including the edgeless case.

To verify the stronger nonsingular rank obstruction explicitly, add perfect matchings inside both parts and use the same even `a=4b^2`. The block inverse already proved elsewhere in the repository gives `r=a+b`. Its harmonic index is

    H=a/[2(b+1)]+b/[2(a+1)]+2ab/(a+b+2)
      =4b+O(1).

Thus `r~4b^2` and `H/sqrt(r)->2`. Every exponent below two in an upper bound `r<=C H^p` fails on these connected nonsingular graphs. Using the earlier `a~b^3` specialization alone would not establish this particular exponent; the two-parameter family permits the required choice and confirms the assertion.

## Disposition

The complete charging proof survives this independent check. It supports promotion as a proved repository result after normal integration review, with the exact definitions and boundary cases retained. A separate targeted novelty audit is still required before describing the inequality as previously unknown or suitable for submission.
