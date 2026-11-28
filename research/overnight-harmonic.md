# Harmonic-index branch: useful strengthening and a rejected exponent

Date: 27 November 2026. Scope: one bounded research branch, using inherited model settings, public primary sources, pencil-and-paper arguments and three exact finite graph checks. No novelty is certified here. No core manuscript changes, publishing, contacts, paid compute or new credentials were used.

## Decision

Keep the harmonic strengthening `nu_f^2 <= mH` as a short, proved lemma whose priority still needs checking. Reject the proposed general `H >= c nu_f^(2/3)` target: it is false for every positive constant `c`, even on connected graphs with perfect matchings. A specialization of an already published family proves this, so a new search campaign is unnecessary.

The optimal power of a harmonic lower bound on graphs with a fractional perfect matching is **1/2**, in the sense of matching upper and lower orders of growth. The best multiplier is not determined. The analogous general-graph square-root lower bound is not proved in this report.

## 1. A sharp coefficient in the edge-dependent inequality

For a finite simple graph with edge count `m`, put

```text
H = sum_{uv in E} 2/(d(u)+d(v)).
```

Let `z_e >= 0` have incident sum at most one at each vertex; let `F = sum z_e`. Put `h_uv = 2/(d(u)+d(v))`. Weighted Cauchy-Schwarz gives

```text
F^2 <= (sum z_e h_e) (sum z_e/h_e),
sum z_e h_e <= H,
sum z_uv/h_uv
  = (1/2) sum_v d(v) sum_{e incident to v} z_e
  <= (1/2) sum_v d(v) = m.
```

Consequently

```text
F^2 <= mH,
nu_f^2 <= mH,
nu^2 <= mH <= mR.
```

Using the known rank bridge `r <= 2 nu_f` also gives `r^2 <= 4mH`, strengthening the earlier edge-dependent Randić statement. This is a theorem about the original graph's degrees; it does not assert monotonicity of `H` under taking subgraphs.

The coefficient one in `nu_f^2 <= mH` is best possible: the disjoint union of `k` edges has `nu_f = m = H = k`. Indeed these, together with isolated vertices, are exactly the nonempty equality graphs. Equality in `sum z_e h_e <= H` requires `z_e=1` on every edge, so feasibility forces maximum degree at most one. This is finite equality, not an asymptotically optimal coefficient on connected large graphs.

## 2. Published family rules out every power above 1/2

Let `a,b` be positive even integers. Take a disjoint union of `a/2` edges on a set `A` of size `a`, an independent set `B` of size `b`, and all `ab` cross edges. Degrees are `b+1` on `A` and `a` on `B`. Hence

```text
m = ab + a/2,
H = a/[2(b+1)] + 2ab/(a+b+1).
```

This is the same one-side-matched complete-bipartite join used by Bıyıkoğlu, not a new graph construction. When `b <= a`, choose `b/2` original pairs in `A`, cross-match their `b` endpoints to the `b` vertices of `B`, and keep the remaining original pairs. This is a perfect matching. Therefore

```text
nu = nu_f = (a+b)/2.
```

Now take `b=2t` and `a=4b^2=16t^2`. As `t` tends to infinity,

```text
nu_f = 2b^2 + b/2,
H = 4b + O(1),
H/sqrt(nu_f) -> 2 sqrt(2),
H/nu_f^p -> 0 for every p > 1/2.
```

Thus **no positive universal multiplier works for power 2/3**, or for any power exceeding 1/2. All members are connected and have perfect matchings. This also proves that no linear upper bound on matching number in terms of harmonic index exists, which must not be confused with the Randić exponent problem.

### Exact finite checks

Actual edges were built for the three rows below. Degrees and `H` were recomputed from those edges with Python `fractions.Fraction`, compared with the formula, and an explicit perfect matching was checked for vertex coverage and edge membership. Since a perfect matching attains the vertex-capacity upper bound, the stated fractional matching number is exact without running an LP. These are deterministic verification runs; no random seed applies and no graph search was performed.

| `t` | `a` | `b` | Vertices | Edges | `nu_f` | Exact `H` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 16 | 2 | 18 | 40 | 9 | `344/57` |
| 2 | 64 | 4 | 68 | 288 | 34 | `4768/345` |
| 4 | 256 | 8 | 264 | 2176 | 132 | `70784/2385` |

Edge-list hashes, for the command below's ordering and encoding:

```text
t=1 36f8ab41ccaf837c8a23ce8a770491eb89b152f364d6efdaee0458ba995270f7
t=2 aaa330ad481cb192f7ef441dc784cd277272799f59879cd97a8a28998f0970a4
t=4 50f8f4c859c1a8d661be6ceb9a6df8d80606a8971e9dce7190a1519b1d0d5d54
```

Reproduction command (executed with Python 3):

```sh
python3 - <<'PY'
from fractions import Fraction
import hashlib
for t in [1, 2, 4]:
    b = 2*t
    a = 4*b*b
    E = [(i, a+j) for i in range(a) for j in range(b)]
    E += [(i, i+1) for i in range(0, a, 2)]
    d = [0]*(a+b)
    for u, v in E:
        d[u] += 1
        d[v] += 1
    H = sum((Fraction(2, d[u]+d[v]) for u,v in E), Fraction())
    assert H == Fraction(a, 2*(b+1)) + Fraction(2*a*b, a+b+1)
    M = [(i, a+i) for i in range(b)]
    M += [(i, i+1) for i in range(b, a, 2)]
    assert len(M) == (a+b)//2
    assert len({v for e in M for v in e}) == a+b
    assert set(M) <= set(E)
    assert len(M)**2 <= len(E)*H
    s = ''.join(f'{u} {v}\n' for u,v in E)
    print(t, len(E), len(M), H, hashlib.sha256(s.encode()).hexdigest())
PY
```

A separate formula-only illustration, not proof, gave `H/nu_f^(2/3)` approximately `0.893, 0.429, 0.200, 0.0928` at `t=10,100,1000,10000`. The exponent obstruction follows analytically above.

## 3. Matching lower order on the fractional-perfect-matching class

Suppose the graph has `n>=2` vertices and a fractional perfect matching, so `nu_f=n/2`. For each edge, `d(u)+d(v)<=2(n-1)`, whence `H>=m/(n-1)`. Combining this elementary bound with Section 1 gives

```text
nu_f^2 <= mH <= (2nu_f-1)H^2,
H >= nu_f/sqrt(2nu_f-1).
```

Together with Section 2, this establishes square-root order on this class. The lower asymptotic multiplier `1/sqrt(2)` and the displayed family's upper multiplier `2sqrt(2)` differ by a factor four. Neither is claimed to be the optimal asymptotic multiplier. It would be incorrect to infer this class-restricted lower bound for arbitrary graphs by substituting `n=2nu_f` when that equality is unavailable.

## 4. Prior art and source comparison

- **Primary construction:** Türker Bıyıkoğlu, *A Note on the TxGraffiti Conjecture about Harmonic Index and Minimum Maximal Matching Number*, MATCH 96 (2026), 1097-1099, [DOI](https://doi.org/10.46793/match.96-3.28425), [journal PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf). Its Theorem 1 uses the join of disjoint edges and an independent set and gives its harmonic-index formula. It proves an unbounded ratio involving the **minimum maximal** matching number. Our choice of the parameters and explicit perfect matching above gives the power obstruction for the maximum and fractional matching numbers. This is a consequence of that published family, not a construction-priority claim.
- **Later related primary preprint:** Chakshu Gupta, *Sharp bounds between the saturation number and the harmonic index*, [arXiv:2606.15761v3](https://arxiv.org/html/2606.15761v3). Its introduction acknowledges Bıyıkoğlu. Its all-graph bound `H<4 mu*` is an upper bound on `H` in terms of the minimum maximal matching number `mu*`; it does not give our desired lower bound on `H` in terms of maximum matching. Tree bounds and exact small counterexamples concern restricted classes or the different parameter.
- **Survey checked:** Ali, Zhong and Gutman, *Harmonic Index and its Generalizations: Extremal Results and Bounds*, MATCH 81 (2019), 249-311, [journal PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match81/n2/match81n2_249-311.pdf). The general-bound and matching-related sections were consulted; its text contains no occurrence of “fractional.” It records classical Cauchy bounds involving the first Zagreb index and restricted matching extrema. No explicit `nu_f^2<=mH` statement was located. This is not exhaustive proof of absence.
- **Restricted matching prior art:** Lv and Li, *On the harmonic index and the matching number of a tree*, Ars Combinatoria 116 (2014), 407-416, [primary PDF](https://combinatorialpress.com/article/ars/Volume%20116/volume-116-paper-33.pdf), concerns sharp extrema for trees. Lv, Li and Shiu's 2014 unicyclic paper and Jamil and Tomescu's 2017 general sum-connectivity paper similarly concern restricted graph classes. These titles cannot establish the priority of a general fractional-matching inequality.

Focused web searches included `"harmonic index" "fractional matching"`, `"fractional matching" "sum-connectivity"`, and harmonic-index queries with matching number, square root, squared, quadratic, `mH`, Cauchy-Schwarz and vertex cover. They did not locate a direct earlier fractional theorem. The searches are bounded and do not cover every book, language, unindexed source or mathematical equivalence.

## 5. What to promote and what to discard

1. The proof of `nu_f^2<=mH` is complete and its coefficient is sharp. It deserves independent mathematical review and citation checking before adding it to the core paper.
2. The harmonic power-2/3 target is rigorously falsified. Discard that target now.
3. The square-root exponent is established on the fractional-perfect-matching class, but not for all graphs here. A general result would need a new proof or a located source.
4. The displayed family and the saturation-conjecture refutation have explicit prior art. Repackaging either as a new breakthrough would be misleading.
