# Independent review of the constant-one finite diagnostic

Date: 27 November 2026. Scope: source inspection of `verify_constant_one.py` and one bounded execution. No core files were changed. This is a review of an exact finite diagnostic, not a formal proof assistant verification of the universal theorem.

## Verdict

**PASS for the finite inequalities and advertised diagnostic scope.** There is no mismatch between the original graph's fractional matching number and the maximum matching computed in its bipartite double cover. Rational elimination and radical lower endpoints are exact. The stream digest is deterministic and the script digest identifies the inspected bytes.

Two qualifications should remain visible: the program does not output an independently checkable minimum vertex cover to certify the computed bipartite optimum, and its field named `nonempty_constant_one_equalities` directly counts equalities at the rational lower endpoint. That field should be described accordingly unless equality is separately justified. Neither qualification invalidates the passing inequality checks or the analytical proof.

## Fractional matching and the double cover

Write `B` for the bipartite double cover, with vertices `v_L,v_R`, and edges `u_L v_R` and `v_L u_R` for each original edge `uv`.

If `f` is a fractional matching in the original graph, assign weight `f(uv)` to both lifted edges. This gives a feasible bipartite fractional matching of mass `2 sum f`. Integrality of the bipartite matching polytope therefore gives `nu(B)>=2nu_f(G)`.

Conversely, from any matching `M` in `B`, assign to the original edge `uv` half the number of its two lifted edges present in `M`. The incident sum at `v` is half the total of the matching incidences at `v_L` and `v_R`, hence at most one. Its mass is `|M|/2`. Thus `2nu_f(G)>=nu(B)`.

Together these prove exactly

    nu(B) = 2 nu_f(G).

This differs from the integral matching number of the original graph. The triangle illustrates the distinction: `nu(G)=1`, `nu_f(G)=3/2`, and `nu(B)=3`. The script's variable `twice_f` uses the correct quantity.

The recursive augmenting-path routine is a standard exact Kuhn implementation. It visits right-side vertices at most once during each augmentation, rematches previously assigned left vertices, and tries every left vertex. Its returned augmentation count is the bipartite maximum matching cardinality. The routine does not retain a minimum vertex cover or output the final matching as a separate certificate. Adding those would strengthen auditability, but their absence is not an algorithmic error.

## Arithmetic and interpretation

| Item | Verdict | Assessment |
| --- | --- | --- |
| Adjacency generation | PASS | Every subset of the unordered vertex pairs gives a finite simple undirected graph with zero diagonal. Isolated and empty graphs are included. |
| Enumeration count | PASS | Order `n` contains exactly `2^(n(n-1)/2)` labeled graphs. No claim of enumeration up to isomorphism is made. |
| Rank | PASS | `Fraction` Gaussian elimination uses exact nonzero pivots and row operations. Counting pivots gives the real/rational rank of this integer adjacency matrix. |
| Reciprocal radical endpoint | PASS | `isqrt(scale^2 // p)` is exactly `floor(scale/sqrt(p))`. Degrees are positive on each edge, so `p>=1`. The lookup covers all possible degree products. |
| Randić lower sum | PASS | `L=lower/scale <= R`; each edge loses less than `1/scale`, so `R-L < m/scale`. |
| Fractional matching bound | PASS | `4 lower^3 >= twice_f^2 scale^3` proves `R^3>=nu_f^2`. |
| Rank bridge | PASS | `rank<=twice_f` checks the correct published rank-to-fractional-matching inequality. |
| Rank bound | PASS | `4 lower^3 >= rank^2 scale^3` proves `rank<=2R^(3/2)`. |
| Mixed bound | PASS | `twice_f^2 scale <= 4m lower` proves `nu_f^2<=mR`. |
| Interval failures | PASS | A failure is explicitly reported as either inconclusive or false; a lower-endpoint failure is not misrepresented as a counterexample. |
| SOS identity | PASS | Exact polynomial dictionaries with rational coefficients reproduce the intended cubic. Endpoint comparisons also use exact arithmetic. |
| Optimization mode | PASS | Checks use `require`, not assertions; Python `-O` does not disable them. |
| SHA-256 stream | PASS | Includes the order, graph mask, twice fractional matching, rank, and lower numerator in deterministic enumeration order. |
| Script SHA-256 | PASS | Hashes the actual script bytes read from its path. This identifies source contents, not the execution environment or the universal theorem. |

The equality counter needs narrower wording: equality of a lower endpoint with the target need not by itself imply equality of the actual radical sum with the target. In the executed small-order set, its value 20 matches the number of one-edge graphs with arbitrary isolated vertices, which are genuine equality examples. A direct exact classification or rational upper endpoints would make this claim independently explicit. The passing universal analytical argument and the finite inequality checks do not rely on that counter.

## Actual bounded execution

Command:

```text
python3 verify_constant_one.py --max-n 5 --output constant-one-review-verification.json
```

The output path is a local temporary review artifact, not part of the public repository. The execution was limited to three seconds and completed successfully; its internally measured process wall time was `0.029839042021194473` seconds. There were no random trials and the seed was `null`.

- Graph counts for orders zero through five: `1,1,2,8,64,1024`.
- Total: `1100` labeled graphs.
- Reported nonempty lower-endpoint equalities: `20`.
- Every rank, fractional matching, mixed-bound, constant-one, and exact SOS check passed.
- Enumeration SHA-256: `842d457bea7dcd31ba15ff8be909f98fca3eef3d8b1dcd8770dc550c88aa18cd`.
- Inspected script SHA-256: `d9b975bf3d4d800fbba2d0b621d2aa6354e794cc3efcb0fbf162ccad34711867`.

This branch did not rerun order six, inspect any later edited script bytes, install a proof assistant, or establish novelty. The universal conclusion rests on the written analytical argument; this execution is a finite consistency check with exact arithmetic.
