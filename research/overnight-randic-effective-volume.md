# Original-degree volume localization improves the unrestricted Randić coefficient

Written 2026-11-28. Symbolic candidate theorem, pending independent exact-artifact review:

> For every sequence of finite simple graphs with maximum fractional matching mass `F->infinity`,
>
>     liminf R/F^(2/3)>=sqrt(3)*2^(1/3).

This coefficient is larger than `3/2` and `3/2^(2/3)`, but smaller than the target `3/2^(1/3)`. It is not claimed sharp. The proof uses original degrees throughout and deletes fractional matching weights only. No induced-index comparison, hard selection payment rule, or soft structural-existence assumption is used.

The same proof gives the universal error form

    R>=sqrt(3)*2^(1/3) F^(2/3)-O(F^(5/9)).          (1)

Here the big-O constant can be absolute, by the bounded-ratio dichotomy below. The bound is asymptotic; the previously proved finite coefficient-one theorem remains separate.

## Scope, plan, and read inputs

Only this report is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical processes, core changes, commits, publication, contacts, or delegates were used. The plan was to transfer the harmonic proof's principle of retaining actual weighted volume into the original-degree Randić certificate, rather than transfer an induced graph's index.

Inputs read:

- `overnight-harmonic-effective-cross-volume.md`, SHA-256 `5ebd4063ecac0518df8eda10cd4bbf308abca2349e673250beb58acd626ea215`.
- `overnight-extremal.md`, SHA-256 `03f8e2179d49c9b114f2593ca05209946aa67aebafa7a964fbea38f108c5bd39`, for complementary fractional weights and the unrestricted `3/2` baseline.
- `overnight-asymptotic-next.md`, SHA-256 `d3d24c6a02f6dfb5ebbcc6566f6ab087d8899cfe5f39f8a8c94c34252a8017ee`, for its general `(alpha,beta)` certificate.
- `overnight-extremal-reduction.md`, SHA-256 `883ad49344e1974f70359d0f4aa37d29d21668660669903d1597442405cab1f9`, for original-degree localization and the unproved induced-index payment boundary.
- `overnight-randic-three-scale.md`, SHA-256 `330a09ac77eb49b2c6d380f7a2db20005b03fc425b782a53919cea154d44a313`, and its deletion review, for the false general deletion/independent-cut shortcuts.

All five displayed source hashes were checked directly. The argument below reconstructs its needed inequalities, so the improvement can be checked without treating any unproved reduction as input. No novelty claim is made.

## 1. A finite low/high volume certificate

Let `D>0`, and partition the original vertices as

    L={v:d_v<=D},   H={v:d_v>D}.

Write

    l=e(L),  k=e(H),  c=e(H,L),  m=l+k+c,
    q=l/m,   h=k/m,

for a nonempty graph. Start with an optimal fractional matching of mass `F`, and zero all its weights meeting `H`. Its retained mass `f` satisfies

    f>=F-|H|>=F-2m/D.                              (2)

Assume the final right side is positive whenever a formula uses positive `f`. Its support lies inside `L`. For retained weights `z_e`, define

    T=sum_e z_e sqrt(d_u d_v),
    S=sum_e sqrt(d_u d_v).

The important retained-volume identity is

    T<=(1/2)sum_{v in L}d_v
      =(2l+c)/2=(m+l-k)/2=alpha m,
    alpha=(1+q-h)/2.                               (3)

The first inequality is AM-GM followed by the fractional load constraints. The identity counts each original edge inside `L` twice, each cross edge once, and edges inside `H` zero times. In particular it retains the beneficial **negative** contribution of `k`. Every degree here is original. Since `f>0`, `alpha>0`, and `alpha<=1` always.

For every edge inside `L`, its original Randić weight is at least `1/D`. Thus

    l<=RD.                                        (4)

Already (2)-(4) improve the matching reciprocal factor from `m` to `(1/2+o(1))m` whenever `l=o(m)` and the lost matching mass is negligible. This implication does not require the much stronger good-set localization or any deletion of vertices.

## 2. Coupling the spectral bound to the same internal-hub volume

Decompose the original adjacency matrix into the `H` block, cross block, and `L` block. Put `a=||A_H||<=sqrt(2k)` and let `B` be the `H,L` biadjacency matrix, so `||B||<=sqrt(c)`. For a real unit vector split into lengths `u` on `H` and `v` on `L`, its Rayleigh value for the `H`-plus-cross matrix is at most

    a u^2+2sqrt(c)uv,    u^2+v^2=1.

Taking the maximum is the largest eigenvalue of a two-by-two matrix. Adding the `L` block by its norm therefore gives

    rho<= [sqrt(2k)+sqrt(2k+4c)]/2+sqrt(2l).        (5)

This holds also when a block is empty. Since `c<=m-k`, the square of the first term, divided by `m`, is at most

    beta_0(h)=1+sqrt(h(2-h)),    0<=h<=1.           (6)

Consequently a valid finite spectral factor is

    beta=min{2,[sqrt(beta_0(h))+sqrt(2q)]^2},
    rho^2<=beta m,    1<=beta<=2.                  (7)

The cap two is the elementary global spectral bound. In particular,

    beta<=beta_0(h)+4sqrt(q)+2q,                   (8)

because `beta_0<=2`. The two-by-two estimate is stronger than summing the separate cross and internal-block norms, and it uses the same `h` that reduces the matching factor in (3).

## 3. Complementary original-degree weights

For completeness, weighted Cauchy on used coefficients gives contribution at least `f^2/T`. On unused coefficients it gives at least `(m-f)^2/S`; replacing the exact unused reciprocal factor `S-T` by the larger `S` only weakens that bound. This latter form remains valid if unused mass is zero.

The vector with coordinates `sqrt(d_v)` has squared norm `2m`, so its Rayleigh quotient gives `S<=m rho<=m sqrt(beta m)`. Therefore (3) and (7) imply

    R>=f^2/(alpha m)+(m-f)^2/[m sqrt(beta m)]
      >=f^2/(alpha m)+sqrt(m/beta)-2f/[sqrt(beta)sqrt(m)].

Minimizing the first two terms over positive `m` gives

    f^2/(alpha m)+sqrt(m/beta)
       >=3 f^(2/3)/[2^(2/3)(alpha beta)^(1/3)].

Also weighted Cauchy gives `f^2<=R T<=alpha Rm`. Thus the finite parameter certificate is

    R+2sqrt(alpha/beta)sqrt(R)
       >=3 f^(2/3)/[2^(2/3)(alpha beta)^(1/3)].     (9)

This is the existing parameter lemma, now with a new universally available linked pair of parameters. No assertion that `R` is monotone under vertex deletion appears.

## 4. The coupled scalar optimization

Using (3), (8), `alpha<=1`, and `beta_0<=2`,

    alpha beta
      <=[(1-h)/2] beta_0(h)+4sqrt(q)+3q.            (10)

Put `y=1-h` in `[0,1]`. The leading expression is

    J(y)=(y/2)(1+sqrt(1-y^2)).

Its maximum is exactly

    A=3sqrt(3)/8, attained uniquely at y=sqrt(3)/2. (11)

One direct calculus check is to set `s=sqrt(1-y^2)` for an interior critical point. Then the derivative vanishes exactly when `2s^2+s-1=0`, hence `s=1/2`, `y=sqrt(3)/2`. Its value is `3sqrt(3)/8`; the endpoint values are zero and one-half, both smaller. This establishes the global maximum, not merely a stationary value.

Therefore

    alpha beta<=A+4sqrt(q)+3q.                     (12)

Substituting its limiting value into (9) yields coefficient

    3/[2^(2/3) A^(1/3)]
      =(6sqrt(3))^(1/3)=sqrt(3)*2^(1/3).          (13)

The previous uncoupled universal estimate used `alpha beta<=2`. Simple low-degree support localization gives `alpha beta<=1+o(1)`. The linked two-by-two argument reduces this further to `A+o(1)`.

## 5. Universal asymptotics with an explicit power error

Fix a constant `C>0`, and consider graphs with

    R<=C F^(2/3),    F->infinity.

The original estimates `F^2<=Rm` and `m<=2R^2` imply

    C^(-1)F^(4/3)<=m<=2C^2F^(4/3).                (14)

Choose `D=F^(4/9)`. Equations (2), (4), and (14) give

    f>=F-4C^2F^(8/9),
    q=l/m<=C^2 F^(-2/9).                          (15)

Hence `f>0` eventually, `f/F->1`, and `q->0`, all without altering the original graph. By (12),

    alpha beta<=A+4C F^(-1/9)+3C^2F^(-2/9).

Since `alpha<=1` and `beta>=1`, the left correction in (9) is at most `2sqrt(R)`. The following explicit finite lower certificate therefore holds whenever the retained-mass lower bound is positive:

    R+2sqrt(R)
      >= 3 [F-4C^2F^(8/9)]^(2/3)
        /{2^(2/3)[A+4C F^(-1/9)+3C^2F^(-2/9)]^(1/3)}.  (16)

Expanding fixed positive powers at their positive limiting values, or bounding their derivatives on a fixed compact neighborhood, yields

    R>=sqrt(3)*2^(1/3) F^(2/3)-O_C(F^(5/9)).       (17)

The square-root correction is `O_C(F^(1/3))`, smaller than the displayed error. The threshold exponent `4/9` balances the retained-mass relative error `F^(-1/9)` against the spectral perturbation `sqrt(q)=O_C(F^(-1/9))`; its use is an analytic choice, not a numerical optimization.

To make the result universal with an absolute implicit constant, take `C=3`. Graphs with `R>3F^(2/3)` already satisfy (1), while the remaining graphs obey (17) with this fixed `C`. This proves the stated universal asymptotic theorem and error form. The argument applies to disconnected graphs and isolated vertices without change; all sums involving reciprocal degrees are over actual edges.

## 6. A necessary stability condition at this new lower coefficient

Although sharpness of (13) is not claimed, the scalar argument gives a precise conditional stability statement. Suppose a graph sequence actually satisfies

    R/F^(2/3)->sqrt(3)*2^(1/3).

For the threshold partition `D=F^(4/9)`, necessarily

    e(H)/m -> 1-sqrt(3)/2.                         (18)

Indeed any convergent subsequence of `h` has `q->0` and `f/F->1`. If its limit were not the unique maximizer in (11), equation (9), with (10), would give a strictly larger limiting coefficient than (13), a contradiction. Thus all subsequential limits equal the value in (18).

This is a necessary condition for saturation of the new bound, not evidence that any graph sequence realizes it. It identifies the residual relaxation: a positive internal-hub edge fraction can worsen the block spectral bound while simultaneously reducing matching-support volume. Their optimum lies at the positive value (18). The known target family instead has `e(H)/m->0`, where the argument recovers the desired coefficient `3/2^(1/3)`.

## Remaining boundary and handoff

The candidate advances the unrestricted coefficient using a finite original-degree certificate. It does not prove `3/2^(1/3)`, settle whether (18) is realizable near equality, or establish a new literature priority. Closing the remaining gap would require exploiting further incompatibility in the block spectral relaxation or additional Randić contribution from the internal-hub edges. It does not require assuming the false general induced-index transfer refuted in the earlier reports.

Self-review checked: the exact signed volume identity in (3); negligible mass loss before dividing by `f`; the low-low edge budget using original weights; the two-by-two Rayleigh bound and its monotonic replacements; the cap and lower bound on beta; unused zero mass; the general parameter constant; the global scalar maximum and endpoints; the power errors in (15)-(17); and the bounded-ratio dichotomy for universal quantifiers. Independent exact-artifact review is required before promoting (1), (13), or (18). Numerical/search diagnostic usage remains **0 seconds**, literature queries **0**.
