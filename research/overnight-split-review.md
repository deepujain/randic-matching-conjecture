# Independent adversarial review of the split proof

Date: 27 November 2026. Reviewer role: fresh mathematical check of the Research Lead's split argument, its scalar optimization, and its subsequent finite-range repair. This is agent review, not outside expert refereeing or proof-assistant verification. No priority claim is made.

## Verdict

**The repaired proof is valid under the stated finite-simple-graph hypotheses.** For every fractional matching of total mass `F>=1`, it proves

```text
R >= F^(2/3).
```

In particular it proves `R>=nu_f^(2/3)` and `R>=nu^(2/3)`, and the known rank bridge gives `r<=2R^(3/2)`. The universal assertion is analytical; no finite enumeration is used to establish it.

The initially proposed scalar bound **does not prove this alone**: `F=2,m=4` is a counterexample to the proposed scalar implication. The classical order bound repairs the missing small range. That distinction should be preserved in the research record.

The split argument also proves the stronger asymptotic lower multiplier `3/2`, with an explicit error below. This does not establish that `3/2` is the optimal asymptotic multiplier or that this result has publication priority.

## 1. Definitions and singular cases

Remove isolated vertices when counting `n`; they affect none of `m,R,F`. Let `w_e=1/sqrt(d(u)d(v))`, `a_e=1/w_e`,

```text
F = sum z_e,
T = sum z_e a_e,
S = sum a_e,
0<=z_e,  sum_{e incident to v}z_e<=1.
```

Then `z_e<=1`, `m>=F`, `T<=m`, and `n>=2F`. Because `F>=1`, both `T` and `m` are positive. The bound `T<=m` follows from AM-GM and the vertex capacity constraints. Cauchy and the adjacency spectral bound give `S<=m sqrt(2m)`.

If `m=F`, every edge has `z_e=1`, so feasibility forces the graph to be a disjoint union of edges and isolated vertices. Then `R=F=m>=F^(2/3)` directly. This is also exactly when `S-T=0`: every `a_e` is positive, so `sum(1-z_e)a_e=0` forces `z_e=1` on all edges. The corresponding empty-complement Cauchy term must be treated as zero, not evaluated as `0/0`.

For `m>F`, `S-T>0`; both weighted Cauchy steps are legal:

```text
R = sum z_e w_e + sum(1-z_e)w_e
  >= F^2/T + (m-F)^2/(S-T).
```

## 2. The constrained optimization is correct

Replacing `S` by `S0=m sqrt(2m)` decreases the right side, since its second denominator increases. For fixed `S0`, the unconstrained minimum of

```text
F^2/T + (m-F)^2/(S0-T)
```

occurs at `T*=F S0/m=F sqrt(2m)`. When `m<=2F^2`, this is at least `m`; thus the objective is decreasing throughout `0<T<=m` and its constrained minimum is at `T=m`. Consequently

```text
B(F,m) = F^2/m + (m-F)^2/[m(sqrt(2m)-1)]
```

is a valid lower bound. The relaxed denominator is positive because `m>=F>=1` gives `sqrt(2m)>1`.

When `m>2F^2`, the ordinary edge-count bound yields

```text
R >= sqrt(m/2) > F >= F^(2/3).
```

The endpoint `m=2F^2` belongs to the first case; no gap occurs at the boundary.

### The scalar implication alone fails

For `F=2,m=4`,

```text
B = 1 + 1/(2sqrt(2)-1)
  = (8+2sqrt(2))/7
  approximately 1.546918,
F^(2/3) approximately 1.587401.
```

Indeed `B^3=(704+400sqrt(2))/343<4`. This is a feasible graph-parameter pair: `C4` has fractional matching number 2 and four edges. Its actual index is 2, so this is not a counterexample to the graph theorem. It shows information was lost when `S` was replaced by its coarse upper bound.

## 3. The finite-range repair closes the proof

Use the classical Bollobás-Erdős order bound `R>=sqrt(n-1)` for the graph with its isolated vertices removed. Since `n>=2F`,

```text
R >= sqrt(2F-1).
```

For `1<=F<=3`, set `g(F)=2F-1-F^(4/3)`. It is concave, `g(1)=0`, and `g(3)=5-3^(4/3)>0`, the last inequality following from `81<125`. Thus `g(F)>=0` on this whole interval and `R>=F^(2/3)`.

For `F>=3` and `F<m<=2F^2`, write

```text
x = sqrt(2m),
t = F^(1/3),
u = x/F^(2/3),
c = 4/t - 2/t^2.
```

Direct algebra gives

```text
B - F^(2/3)
 = F^2 [u^3-2u^2-cu+4]/[2x(x-1)].
```

The factor and denominator were checked independently. For `t>=cube_root(3)>10/7`, the function `4/t-2/t^2` is decreasing, and therefore

```text
c < 91/50 < 11/6.
```

The canonical sum-of-squares identity is exactly

```text
u^3-2u^2-(11/6)u+4
 = u(u-5/3)^2 + (4/3)(u-83/48)^2 + 23/1728.
```

All terms on the right are nonnegative for `u>=0`, and the constant is positive. Since `u>0` and `c<11/6`, the required numerator is positive. Thus `B>F^(2/3)` in this range. Combined with the cases above this proves the theorem for all `F>=1`.

The only equality graphs for `R=nu_f^(2/3)` are a single edge with any isolated vertices: the large range is strict; for `1<F<=3`, the small-range comparison is strict; and at `F=1`, equality in the order argument forces the nonisolated order to be two. No stronger asymptotic equality claim follows.

Source for the classical ingredient: Bollobás and Erdős, *Graphs of extremal weights*, Ars Combinatoria 50 (1998), 225-233, [primary PDF](https://combinatorialpress.com/article/ars/Volume%20050/volume-50-paper-18.pdf). The no-isolated-vertex statement is also explicitly used in the introduction of [Liu et al., arXiv:2607.23918v2](https://arxiv.org/html/2607.23918v2). The classical ingredient must remain attributed.

## 4. Explicit asymptotic strengthening from the same split

The stronger statement

```text
R >= (3/2)F^(2/3) - sqrt(3)F^(1/3)
```

also follows. Here is a separate check, avoiding any uniform-asymptotic minimization gap.

In the constrained case, replacing `sqrt(2m)-1` by the larger `sqrt(2m)` gives

```text
R >= F^2/m + (m-F)^2/[m sqrt(2m)]
  >= v^2 + F/(sqrt(2)v) - sqrt(2)v,
v = F/sqrt(m)>0.
```

For `0<epsilon<1`, Young's inequality gives `sqrt(2)v<=epsilon v^2+1/(2epsilon)`. Minimizing `a v^2+F/(sqrt(2)v)` for `a=1-epsilon` gives `(3/2)a^(1/3)F^(2/3)`. Since `(1-epsilon)^(1/3)>=1-epsilon`, choose `epsilon=1/(sqrt(3)F^(1/3))`, which lies strictly between zero and one for `F>=1`. The result is the displayed bound.

For `m>2F^2`, or `m=F`, it follows already from `R>=F`: writing `s=F^(1/3)>0`,

```text
F-(3/2)F^(2/3)+sqrt(3)F^(1/3)
 = s[s^2-(3/2)s+sqrt(3)] > 0.
```

The quadratic is positive because its discriminant is negative. Hence for any sequence with fractional matching number tending to infinity,

```text
liminf R/nu_f^(2/3) >= 3/2.
```

This does not require connectedness or a perfect matching, and does not establish optimality of `3/2`.

## 5. Support-bound variant and its scope

The proposed alternative

```text
R >= F^2/m + (m-2F)_+^2/[m sqrt(2m)]
```

is also valid **when the selected fractional matching has support of size at most `2F`**. An optimal extreme fractional matching may be chosen half-integral with support consisting of edges and odd cycles, so it satisfies that condition. The determinant cycle certificate for adjacency rank also satisfies it. An arbitrary fractional matching need not: uniform weights on every edge of a complete graph can have far larger support.

For the supported certificate, apply weighted Cauchy on its support, and ordinary Cauchy on the edges outside it. The former contributes at least `F^2/m`; the latter has at least `(m-2F)_+` edges and total reciprocal weight at most `S<=m sqrt(2m)`, proving the displayed variant. Its leading minimization gives the same `3/2` asymptotic coefficient, but Section 4 is stronger and applies directly to every fractional matching without a half-integrality appeal.

## Verification record and limits

The scalar counterexample was checked numerically and algebraically. Exact rational polynomial expansion with Python `fractions.Fraction` returned canonical SOS coefficients `[4,-11/6,-2,1]` in ascending order and checked `91/50<11/6`, `1000/343<3`, and `81<125`. No random seed was used. An exploratory scalar grid suggested the small-range defect; it was not used as mathematical evidence for the universal result.

This report checks the proof, not novelty, external acceptance, or practical usefulness. Before promoting a new resolution claim, retain the independent literature audit and an additional independent proof review. The result's suggested constant-one consequence and its asymptotic refinement should not be described as first-ever on the strength of this verification alone.

## Follow-up: canonical root refinement and equality review

**PASS.** Section 5 of `CONSTANT-ONE.md` was independently checked after integration. Independently weakening the two denominators in (1), rather than constraining the same `T` in both simultaneously, gives the valid all-`m` inequality

```text
R >= F^2/m + (m-F)^2/[m sqrt(2m)]
  >= F^2/m + sqrt(m/2) - sqrt(2)F/sqrt(m).
```

It also holds at `m=F` directly, since its first line is then `R>=F` and the complementary term is defined as zero without applying a `0/0` expression. Thus this follow-up does not require the restriction `m<=2F^2` needed for the stronger constrained bound B.

The mixed bound gives `F/sqrt(m)<=sqrt(R)`. The last negative term can therefore be replaced by the smaller `-sqrt(2R)`. Minimizing the remaining two terms over all positive `m` gives `(3/2)F^(2/3)`. Put `A=(3/2)F^(2/3)` to obtain

```text
R+sqrt(2R)>=A.
```

The left side is strictly increasing on `R>=0`. Solving its equality with `y=sqrt(R)` gives `y=(sqrt(2+4A)-sqrt(2))/2>=0`, hence

```text
R >= 1+(3/2)F^(2/3)-sqrt(1+3F^(2/3)).
```

There is no sign ambiguity from squaring: the nonnegative root was selected before squaring. This root expression is a cleaner finite refinement than the weaker explicit error bound in Section 4 above and has the same leading coefficient `3/2`. At `F=1` it is `1/2`, so it must be combined with, rather than substituted for, the constant-one theorem when stating the strongest available bound.

**Equality claim also passes.** For nonempty graphs the only equality case in `R>=nu_f^(2/3)` is `K2` with arbitrary isolated vertices. If `m=F`, equality `F=F^(2/3)` forces `F=1`; if `m>2F^2` the proof is strict; if `F>=3` the polynomial proof is strict; and if `1<F<=3` the order comparison is strict. At `F=1`, `R=1` and `R>=sqrt(n-1)` force the nonisolated order `n=2`, yielding `K2`. The same family is consequently the only nonempty equality case of the matching constant-one and rank constant-two consequences. None of these finite equality statements identifies an optimal asymptotic coefficient.
