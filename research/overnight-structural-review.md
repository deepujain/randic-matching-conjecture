# Independent review of the structural asymptotic branch

Date: 28 November 2026. Reviewed artifact: `research/overnight-asymptotic-next.md`, SHA-256 `4a1cab2aa1905dd2a6f2328c31e1c1aa8f899b08f3c6eb8f5d3a58635c0c82cc`. This review used direct source inspection and symbolic calculations. No numerical enumeration, random trials, external services, core edits, or publication were performed.

## Verdict

**PASS for the finite partition inequality, its sharp structural asymptotics, the clique-number and neighborhood refinements, and the connected full-rank obstruction.** No blocking mathematical issue was found in the inspected artifact.

The conclusion is restricted to the stated sequence hypotheses. The report correctly does not assert that every global extremizer has that structure, and does not claim a new graph construction, established priority, external human refereeing, or formal proof-assistant verification.

## 1. General parameter lemma

The lemma concerns a feasible fractional matching of mass `f`, not necessarily a maximum one. The original degrees are retained throughout. Its assumptions imply `m>0`, `T>0`, `alpha>0`, and `beta>0`.

Separate Cauchy inequalities give the asserted lower bounds for the two parts of the Randić sum. If the complementary mass is positive, replacing `T` by `alpha m` and `S-T` by `m sqrt(beta m)` weakens each term in the correct direction. The latter denominator is strictly positive. If `m=f`, apply the first Cauchy bound and use a zero lower bound for the zero complementary part; the resulting weakened expression is still valid. The report explicitly addresses this boundary, so the displayed intermediate `0/0` need never be evaluated.

Expanding the square in the complementary term gives

    R >= f^2/(alpha m) + sqrt(m/beta)
                              - 2f/(sqrt(beta) sqrt(m)).

The omitted term is nonnegative. The mixed estimate `f^2<=R T<=alpha Rm` gives the error bound in the correct direction. The minimizer and value are exactly

    m_0=(2 sqrt(beta)/alpha)^(2/3) f^(4/3),
    minimum = [3/(2^(2/3)(alpha beta)^(1/3))] f^(2/3).

This confirms both the additive-square-root inequality and its explicit solved-root expression. No unstated assumption about the size of `m/f` is needed for this finite lemma.

## 2. Partition and retained mass

Removing fractional weights on edges incident to `H` costs at most `h=|H|`: the sum of all fractional vertex loads over `H` counts each removed edge at least once and is at most `h`. Thus the retained mass satisfies

    F-h <= f <= F.

Its support lies entirely in `E(L)`, so the additional support-count fact

    f <= e(L) <= q

also holds. The weighted mass estimate follows using original degrees:

    T <= (1/2) sum_{v in L} d(v) = e(L)+e(H,L)/2.

Thus `alpha=(e(L)+c/2)/m` is correct and belongs to `(0,1]` when `F>h`. In particular, the theorem does not invoke monotonicity of `R` under deletion of vertices or edges.

For the adjacency split, the norm of the cross graph is at most `sqrt(c)` by the Frobenius norm of its biadjacency block. The internal adjacency matrix has norm at most `sqrt(2q)`. The operator-norm triangle inequality and the independent trace bound give precisely the stated positive `beta`. Calling the off-diagonal block an incidence block in the report is a minor terminology issue; the norm calculation clearly uses the correct biadjacency matrix and is unaffected.

Applying the general lemma to the retained feasible weights, then using `f>=F-h`, proves the finite partition theorem with all coefficients in the displayed directions.

## 3. Uniform asymptotic control

The report's solved-root route is valid. Under `h/F->0` and `q/m->0`,

    alpha -> 1/2,    beta -> 1,
    f/F -> 1.

The coefficients in the root formula therefore stay in a compact positive range. Its correction to `C(alpha,beta) f^(2/3)` is uniformly `O(F^(1/3))`, which is negligible relative to `F^(2/3)`. This reasoning does not assume an upper bound on `R` or silently discard `sqrt(R)` before solving the inequality.

A second, direct derivation verifies the support and complementary-mass aspects independently. Write `epsilon=h/F` and `delta=q/m`. Since `F-h<=f<=q`,

    F/m <= delta/(1-epsilon) -> 0.

Thus the complementary mass really is asymptotic to the entire edge count. Applying the two independent denominator bounds yields, eventually,

    R >= A F^2/m + B sqrt(m),
    A=(1-epsilon)^2/alpha -> 2,
    B=(1-F/m)^2/sqrt(beta) -> 1.

The coefficient limits are uniform in the graph sequence. Minimization over `m>0` gives

    R >= [3 A^(1/3) B^(2/3)/2^(2/3)] F^(2/3)
      = [(3/2)2^(2/3)-o(1)] F^(2/3).

This also demonstrates why the sparse internal edges are not absent: `q>=F-h`, even though `q=o(m)`. A purely bipartite graph with the smaller side `H` cannot satisfy `F>h`; the hypotheses and finite lemma do not accidentally assert otherwise.

## 4. Rank and sharpness

The same proof applies to the classical fractional matching certificate of mass `r/2`, without assuming that mass is maximum. When `h=o(r)`, it yields the stated rank coefficient

    [(3/2)2^(2/3)] (r/2)^(2/3) = (3/2) r^(2/3).

In the both-parts-matched `K_(a,b)` family, `b~a^(1/3)` gives `h=b=o(F)`, `q=(a+b)/2=o(m)`, `F=(a+b)/2`, `r=a+b`, and `R~(3/2)a^(2/3)`. Thus both leading coefficients are attained under the actual hypotheses. The single-sided windmill gives the same matching leading coefficient, since its matching mass lies between `a/2` and `(a+b)/2`, whose ratio tends to one. The report correctly separates the known constructions from the structural deduction.

## 5. Additional refinements

| Claim | Verdict | Check |
| --- | --- | --- |
| Clique spectral premise | PASS | For a unit Perron vector, Cauchy followed by the standard Motzkin-Straus inequality gives `rho^2<=2m(1-1/omega)`. Nonempty graphs have `omega>=2`. |
| Clique finite coefficient | PASS | Substitution `alpha=1`, `beta=2(1-1/omega)` gives the exact displayed coefficient and error term. |
| Clique-three rank conversion | PASS | Dividing the matching leading coefficient by `2^(2/3)` gives `3^(4/3)/4`. |
| Neighborhood spectral premise | PASS | The maximum row sum of `A^2` is `max_v sum_{u adjacent v}d(u)`. Counting edges across the neighborhood partition gives `m+e(N(v))-e(V\\N(v))`. |
| Sparse neighborhoods | PASS | `max_v e(N(v))=o(m)` implies `rho^2<=(1+o(1))m`, hence the displayed coefficient with `alpha=1`. |

These are deductions from explicit classical premises. This review checks their mathematics; it is not a primary-source priority audit of Motzkin-Straus or of the resulting graph-index inequalities.

## 6. Obstruction to an unrestricted shortcut

For the clique with attached two-edge arms, the written parameter counts and limiting claims are correct:

- A matching takes the outer edge of each arm and a perfect matching of the clique, giving `F=t^3+t^2` by the order bound.
- The edge count is `binom(2t^2,2)+2t^3~2t^4`.
- The arm adjacency perturbation has Frobenius norm `2t^(3/2)=o(t^2)`, so the clique enforces `rho^2/m->2`.
- All but one clique matching edge contribute degree product square root `2t^2-1`; their total is asymptotic to `2t^4`. The exceptional clique edge contributes only order `t^(5/2)` and arm matching edges order `t^3`. Thus the exhibited matching has `T/m->1`.
- `F/sqrt(m)->infinity`, while the outer arm edges alone contribute `t^3/sqrt(2)` to `R`. The remaining edge contributions are lower order, so this sequence is far from minimizing `R/F^(2/3)`.
- Each arm's invertible two-vertex block has zero diagonal in its inverse. Its Schur contribution at the attachment vertex vanishes; the clique block remains nonsingular. Thus the full-rank statement is valid.

The obstruction correctly refutes the claimed structural inference from a large matching alone. It does not refute the desired unrestricted asymptotic bound, which the report leaves open.

## Disposition

The inspected branch is mathematically sound and provides a precise restricted theorem with sharp examples. The unresolved work is a general structural reduction or a different unrestricted argument, plus a separate novelty assessment. No global asymptotic optimum, publication priority, or formal verification follows from this review.
