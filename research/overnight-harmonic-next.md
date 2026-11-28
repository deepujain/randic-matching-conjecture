# General harmonic square-root bound by ordering degrees

Date: 27 November 2026. This continues the harmonic branch with a bounded analytical argument, not a numerical search. The Research Lead independently checked the main charging argument after receiving it. It has not been checked by an outside human referee or proof assistant, and publication priority is unverified.

## Outcome

For every finite simple graph, let `H` be its ordinary harmonic index and `F=nu_f` its maximum fractional matching number. Then

```text
F <= ceil(H)[ceil(H)+1]/2.
```

In particular every nonempty graph satisfies the convenient uniform estimate

```text
H >= sqrt(F/3),
```

and, more strongly,

```text
H > [sqrt(1+8F)-3]/2.
```

Thus the harmonic lower-bound exponent is **1/2 for all graphs**, not only the fractional-perfect-matching class from the first report. The published-family specialization in `overnight-harmonic.md` rules out every larger exponent, even for connected graphs with perfect matchings. The lower asymptotic multiplier proved here is `sqrt(2)`; the exhibited family's multiplier is `2sqrt(2)`. The optimal multiplier is unresolved.

## 1. A degree-prefix charging lemma

Remove isolated vertices, which change none of the quantities. Write the remaining vertices in nonincreasing order of their **original** degrees:

```text
d_1 >= d_2 >= ... >= d_n >= 1.
```

Choose an integer `k` with `1<=k<n`. Let `A` consist of the first `k` vertices, let `B` be the rest, and put `D=d_(k+1)>=1`. Let `H_A` be the total harmonic contribution of edges with at least one endpoint in `A`; let `H_B` be the contribution of edges with both endpoints in `B`. Thus `H=H_A+H_B`, with no double counting.

For a cross edge `uv` with `u in A,v in B`, degree ordering gives `d_u>=d_v`, and hence

```text
2/(d_u+d_v) >= 1/d_u.
```

For an internal edge `uv` of `A`, assume `d_u>=d_v` for this calculation. Its deficit relative to the two endpoint charges is

```text
1/d_u + 1/d_v - 2/(d_u+d_v)
 <= 1/d_v <= 1/D.
```

The first inequality follows from `1/d_u<=2/(d_u+d_v)`. Summing the endpoint charges `1/d_u` over every incident edge of each `u in A` gives exactly `k`, since `d_u` is the full original degree. Cross edges provide at least their charges; each internal edge loses at most `1/D` from the pair of charges. Therefore

```text
H_A >= k - e(A)/D
    >= k - k(k-1)/(2D).                         (1)
```

The right side may be negative for some choices of `k,D`; that does not invalidate the inequality. No degree in this argument is replaced by an induced-subgraph degree.

## 2. Fractional matching mass outside the prefix

Take any fractional matching `z`, of mass `F`, not necessarily extreme or optimal. Its total mass on edges touching `A` is at most `k`: summing the vertex capacity constraints over `A` counts each internal edge twice and each cross edge once, so it bounds this mass from above.

For an edge wholly in `B`, both original degrees are at most `D`, so its harmonic weight is at least `1/D`. Since `z_e<=1`,

```text
F_B <= e(B) <= D H_B.
```

Consequently, using (1),

```text
F <= k + D H_B
  = k + D(H-H_A)
  <= D(H-k) + k(k+1)/2.                       (2)
```

This is the central degree-prefix bound. It applies to every fractional matching, so it applies to the maximum fractional matching number.

## 3. Choose the prefix and handle boundary cases

For a nonempty graph, put `k=ceil(H)`. Here `H>=1`; a self-contained verification is given below. If `k<n`, all hypotheses above hold and `H-k<=0`, so (2) proves

```text
F <= k(k+1)/2.
```

If `k>=n`, the universal vertex-capacity bound gives `F<=n/2<=k/2<=k(k+1)/2`, so the same conclusion holds directly.

If isolated vertices were retained and the chosen boundary degree were zero, all remaining vertices of `B` would be isolated. Then `F<=k/2` directly; division by `D=0` must not be performed. Removing isolates at the outset avoids this case entirely.

For an edgeless graph, `H=F=0` and the ceiling bound is equality with `k=0`. If the graph has edges but the particular fractional matching has `F=0`, the theorem is immediate; none of the displayed divisions involve `F`, so no hidden positive-mass assumption is needed.

## 4. Consequences and exponent optimality

For every edge `uv`, its incident edges form a set of size `d_u+d_v-1<=m`, so `d_u+d_v<=m+1`. Therefore, for `m>=1`,

```text
H >= 2m/(m+1) >= 1.
```

Because `ceil(H)<H+1`, the main theorem implies

```text
F < (H+1)(H+2)/2 <= 3H^2,       H>=1.
```

The last comparison is equivalent to `5H^2-3H-2=(H-1)(5H+2)>=0`. This proves the stated uniform constant `1/sqrt(3)`; it is not claimed optimal. Solving the strict quadratic inequality gives

```text
H > [sqrt(1+8F)-3]/2.
```

For any sequence with `F` tending to infinity, this yields

```text
liminf H/sqrt(F) >= sqrt(2).
```

The previously checked join family with `b=2t,a=4b^2` has a perfect matching, `F=(a+b)/2`, and `H/sqrt(F)->2sqrt(2)`. Hence no power above `1/2` can hold uniformly with a positive multiplier. This combines a general lower bound and an explicit obstruction to larger powers; it does **not** identify the optimal asymptotic multiplier.

The published bridge `r<=2nu_f` also gives the corollary `r<=ceil(H)[ceil(H)+1]<=6H^2`. This is a consequence, not a newly invented rank-to-matching relation. Connected nonsingular examples from the both-parts-matched family show that a rank power below two cannot hold in terms of `H`; this corollary's multiplier is not claimed sharp.

## 5. Relation to the previous report and prior art

The earlier report correctly rejected the harmonic exponent `2/3`, but left the all-graph square-root lower bound unproved. The argument above closes that mathematical gap. The earlier class-restricted estimate remains correct but is no longer the strongest scope established in this repository.

The family providing the upper obstruction comes from Bıyıkoğlu's published join construction, [MATCH 96 (2026), 1097-1099](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf). That construction is explicitly attributed; it is not a contribution of this branch.

Focused follow-up searches used harmonic-index queries with fractional matching, square root, ceiling and triangular bounds, plus modified-Randić-index queries with matching number and fractional matching. They located restricted tree/unicyclic results and the already documented saturation-number papers, but no direct equivalent of the degree-prefix bound above. These are incomplete searches, and the degree-order charging method itself is elementary. **No novelty conclusion follows from failure to find a duplicate.**

No numerical search or experiment budget was used. This is an analytical theorem candidate with a complete written proof and a lead review, pending further independent review and a focused literature audit.
