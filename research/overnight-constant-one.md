# Overnight analytical branch: the constant-one bound

Date: 27 November 2026. This branch independently checks the research lead's proposed split-weight argument. Only this report was edited. No graph search, random trials, or long numerical computations were used. The split-weight idea and the final sum-of-squares identity were supplied by the lead. This branch independently verified their algebra and conditions, and previously supplied a separate piecewise cubic positivity proof. This is an analytical result awaiting the lead's separate review and a fresh novelty audit, not a claim of publication priority.

## Result

For every finite simple graph, let `R` be its ordinary Randić index, `nu_f` its fractional matching number, `nu` its integral matching number, and `r` its real adjacency rank. Then the argument below proves

    R >= nu_f^(2/3),
    R >= nu^(2/3),
    r <= 2 R^(3/2).

The uniform coefficient one in the first two inequalities and two in the third is sharp because `K2` gives equality. This does not assert sharp asymptotic constants. The result uses classical ingredients, including the published rank bound `r <= 2 nu_f` and the classical lower bound `R >= sqrt(n-1)` for a graph with `n` nonisolated vertices. It is stronger than the previous general coefficient `2^(-1/3)` for the matching lower bound.

## 1. Classical inputs and notation

Remove isolated vertices. If the graph has no edges the assertions are immediate. Otherwise let `n >= 2`, `m >= 1`, and, for each edge `e=uv`, set

    a_e = sqrt(d(u)d(v)),    R = sum_e 1/a_e.

For any fractional matching `z`, define

    F = sum_e z_e,
    T = sum_e z_e a_e,
    S = sum_e a_e.

The incident-weight constraints give

    T <= (1/2) sum_v d(v) sum_{e incident to v} z_e <= m.

With `x_v=sqrt(d(v))`, the Rayleigh principle gives `S <= m rho`, where `rho` is the adjacency spectral radius. The trace identity `sum lambda_i^2=2m` implies `rho <= sqrt(2m)`, hence

    S <= U := m sqrt(2m).

Cauchy-Schwarz also gives `m^2 <= R S`, so `R >= sqrt(m/2)`. These statements are already used in the earlier proof.

We also use the classical bound `R >= sqrt(n-1)` for graphs without isolated vertices, with equality at a star. This is stated in the introduction of [Akbari et al., arXiv:2402.12884v2](https://arxiv.org/html/2402.12884v2), attributing it to Bollobás and Erdős, *Graphs of extremal weights*, Ars Combinatoria 50 (1998), 225-233. This report checked the statement in that primary 2024 paper; the lead should retain its direct inspection of the original 1998 theorem for the final source audit. Disconnected graphs cause no issue: apply the connected bound to each nontrivial component, then sum; the sum of `sqrt(n_i-1)` is at least `sqrt(sum n_i-1)` since each `n_i >= 2`.

## 2. Split the Randić sum by the fractional matching

Suppose first that `m>F>0`. Weighted Cauchy-Schwarz separately on `z` and `1-z` yields

    R >= F^2/T + (m-F)^2/(S-T)
      >= F^2/T + (m-F)^2/(U-T).

Both denominators in the first expression are positive: `T>0`, and `S-T>0` because `m-F>0`. Replacing `S` by its upper bound increases the second denominator and therefore weakens the lower bound in the correct direction.

As a function of `T` in `(0,U)`, the last expression is convex and has its minimum at

    T_0 = F U/m = F sqrt(2m).

If `m <= 2F^2`, then `T_0 >= m`. Consequently the expression is decreasing on `(0,m]`; using `T <= m` gives

    R >= B(F,m)
      := F^2/m + (m-F)^2/[m(sqrt(2m)-1)].                 (1)

If instead `m>2F^2` and `F>=1`, the classical edge estimate already gives

    R >= sqrt(m/2) > F >= F^(2/3).

Thus only (1) needs analysis. If `m=F`, then every `z_e=1`, the fractional matching constraints force the graph to be a union of isolated edges, and `R=m=F`; for `F>=1` the conclusion is immediate. This also disposes of the zero-complement denominator.

## 3. Exact positivity calculation for F >= 3

Use the lead's unified notation

    t = F^(1/3),    s = sqrt(2m),
    u = s/t^2,      c = 4/t - 2/t^2.

Clearing the positive denominator `m(s-1)` in `B(F,m)-F^(2/3)` gives

    F^2(s-1)+(m-F)^2-t^2 m(s-1)
      = (s t^6/4) [u^3-2u^2-c u+4].                    (2)

All factors outside the brackets are positive. Since `F>=3`, we have `t>10/7` because `(10/7)^3<3`. The function `4/t-2/t^2` is decreasing for `t>=1`, so

    c < 91/50 < 11/6.

For `u>=0`, reducing the magnitude of the negative linear coefficient gives

    u^3-2u^2-c u+4 >= u^3-2u^2-(11/6)u+4
      = u(u-5/3)^2 + (4/3)(u-83/48)^2 + 23/1728
      > 0.                                             (3)

The identity in (3) is exact, with rational coefficients. Every squared term has a nonnegative multiplier on `u>=0`; the final rational constant is strictly positive. Thus (2) proves `B(F,m)>F^(2/3)` for `F>=3`.

No numerical minimization or approximate root calculation is used. The bound (1) alone does not establish the result at every small `F`: for example `F=2,m=4` gives `B=1+1/(sqrt(8)-1)<2^(2/3)`. The next section is necessary.

## 4. Small fractional matching mass

Every fractional matching has `2F<=n`. For `1<=F<=3`, the classical vertex-count bound therefore gives

    R >= sqrt(n-1) >= sqrt(2F-1) >= F^(2/3).

For the last step, the function `g(F)=2F-1-F^(4/3)` is concave on `[1,3]`. At the endpoints `g(1)=0`, while `g(3)=5-3^(4/3)>0` because `81<125`. Concavity places the function above the chord connecting these endpoint values. Thus `g(F)>=0` throughout this interval.

For `0<=F<1`, the graph is nonempty and `R>=sqrt(n-1)>=1>=F^(2/3)`. Thus the inequality holds for every fractional matching mass, in particular its maximum `nu_f`.

## 5. Integral matching and adjacency rank

Since `nu<=nu_f`, the integral matching assertion follows. The published Chen-Guo bound `r<=2nu_f` gives

    r/2 <= nu_f <= R^(3/2).

Hence `r<=2R^(3/2)`. The rank bridge is not a new ingredient; a self-contained determinant/cycle proof is available in `FRACTIONAL-BOUND.md` and its 2022 prior source is documented in `research/audit-classical-equivalents.md`.

## Assessment

This branch found a complete symbolic proof of the requested constant-one inequalities, contingent on the explicitly identified classical vertex-count theorem. The lead must independently check every algebraic substitution and boundary case before incorporating it. The result is not justified by graph enumeration or consensus among agents. Its relationship to the 2024 suggested constant and to earlier fractional matching literature needs a separate novelty check. No external expert review or formal proof assistant verification has occurred.

## Independent PASS/FAIL audit of the canonical variant

| Check | Verdict | Reason |
| --- | --- | --- |
| Fractional matching constraint implies `T<=m` | PASS | AM-GM followed by incident mass at most one. |
| `S<=m sqrt(2m)` | PASS | Rayleigh bound for the vector of square-root degrees, then the adjacency trace identity. |
| Separate Cauchy bounds for `z` and `1-z` | PASS | Both use nonnegative edge weights and the full original degrees. |
| Replacing `S` by its upper bound | PASS | Increases a positive denominator and weakens the lower bound. |
| Minimization over `0<T<=m` | PASS | Unconstrained minimizer is `F sqrt(2m)`; it is at least `m` exactly when `m<=2F^2`. |
| Case `m>2F^2` | PASS | `R>=sqrt(m/2)>F>=F^(2/3)` for `F>=1`. |
| Case `m=F` | PASS | All edge weights are one, so the graph is a union of isolated edges. |
| Clearing denominators and substitution in (2) | PASS | Direct expansion gives both sides identically. Denominator is positive for `m>=F>=1`. |
| Bound `c<91/50<11/6` | PASS | `F>=3` implies `t>10/7`; the displayed function decreases for `t>=1`. |
| Sum-of-squares identity in (3) | PASS | Rational coefficient expansion gives `[4,-11/6,-2,1]` in increasing powers of `u`. |
| Small `F` interval | PASS | Classical vertex-count bound and exact concavity/endpoints argument; `81<125`. |
| Rank consequence | PASS | Uses the published inequality `r<=2nu_f`, explicitly identified as inherited. |
| Novelty or publication priority | NOT ESTABLISHED | Correct symbolic algebra does not resolve the literature question. |
| Human expert review or formal proof assistant verification | NOT PERFORMED | Agent review and exact rational checks are described without overstating their independence. |

Exact verification used only Python's standard-library `fractions.Fraction`, with no random seed or external numerical solver. It checked the sum-of-squares polynomial identity, the coefficient comparison, and `(10/7)^3<3`. No core repository files were changed by this branch.
