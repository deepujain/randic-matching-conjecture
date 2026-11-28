#!/usr/bin/env python3
"""Two exact checks of explicit clique-corona counterexamples. Standard library only."""
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not __debug__:
    sys.exit("Verification requires assertions enabled; run python3 verify.py without -O.")


def witness(k):
    return {
        "family": "complete graph K_k with one private leaf at each vertex",
        "k": k,
        "n": 2 * k,
        "edges": [[i, j] for i in range(k) for j in range(i + 1, k)]
        + [[i, k + i] for i in range(k)],
    }


def matrix_and_neighbors(w):
    n = w["n"]
    neighbors = [set() for _ in range(n)]
    seen = set()
    for u, v in w["edges"]:
        assert 0 <= u < v < n and (u, v) not in seen
        seen.add((u, v))
        neighbors[u].add(v)
        neighbors[v].add(u)
    visited, pending = {0}, [0]
    while pending:
        for v in neighbors[pending.pop()]:
            if v not in visited:
                visited.add(v)
                pending.append(v)
    assert len(visited) == n
    return [[int(j in neighbors[i]) for j in range(n)] for i in range(n)], neighbors


def check_integer_inverse(a, neighbors, k):
    """Check A*C=I over Z, without computing eigenvalues or a numerical rank."""
    n = len(a)
    c = [[0] * n for _ in range(n)]
    for i in range(k):
        c[i][k + i] = c[k + i][i] = 1
        for j in range(k):
            c[k + i][k + j] = -a[i][j]
    # Multiplication uses all actual edges, including any unintended ones.
    for i in range(n):
        for j in range(n):
            assert sum(c[t][j] for t in neighbors[i]) == int(i == j)
    return n


def check_modular_rank(w, prime=101):
    """Rebuild independently from edges and perform Gaussian elimination over F_101.

    Full modular rank implies full rank over Q and R for this integer matrix.
    """
    n = w["n"]
    b = [[0] * n for _ in range(n)]
    for u, v in w["edges"]:
        b[u][v] = b[v][u] = 1
    r = 0
    for col in range(n):
        pivot = next((i for i in range(r, n) if b[i][col] % prime), None)
        if pivot is None:
            continue
        b[r], b[pivot] = b[pivot], b[r]
        inv = pow(b[r][col], -1, prime)
        b[r] = [(x * inv) % prime for x in b[r]]
        for i in range(r + 1, n):
            scale = b[i][col]
            if scale:
                b[i] = [(x - scale * y) % prime for x, y in zip(b[i], b[r])]
        r += 1
    assert r == n
    return r


def check(w):
    a, neighbors = matrix_and_neighbors(w)
    k, n = w["k"], w["n"]
    assert n == 2 * k
    rank1 = check_integer_inverse(a, neighbors, k)
    rank2 = check_modular_rank(w)
    degrees = [len(x) for x in neighbors]
    assert Counter(degrees) == Counter({1: k, k: k})
    # Sum R from every edge, independently of the closed family formula.
    randic = Fraction(0)
    for u, v in w["edges"]:
        product = degrees[u] * degrees[v]
        square = isqrt(product)
        assert square * square == product
        randic += Fraction(1, square)
    assert randic == Fraction(k - 1, 2) + isqrt(k)
    margin = n - 3 * randic
    assert margin > 0
    result = {
        "k": k, "vertices": n, "edges": len(w["edges"]),
        "integer_inverse_rank": rank1, "mod_101_rank": rank2,
        "randic_exact": str(randic), "three_randic_exact": str(3 * randic),
        "rank_minus_three_randic": str(margin),
        "refutes_1128_and_equivalent_6055": True,
    }
    if k == 144:
        # n > (2+sqrt(2))*R iff (n-2R)/R > sqrt(2).
        q = (n - 2 * randic) / randic
        assert q > 0 and q * q > 2
        result.update(refutes_6072=True, sqrt2_comparison_rational=str(q),
                      sqrt2_comparison_squared=str(q * q))
    payload = json.dumps(w, separators=(",", ":")).encode() + b"\n"
    result["witness_sha256"] = hashlib.sha256(payload).hexdigest()
    (ROOT / "data" / f"witness-{k}.json").write_bytes(payload)
    return result


def main():
    source_rows = json.loads((ROOT / "data/source-rows.json").read_text())
    indexed = {r["id"]: r for r in source_rows}
    assert indexed["1128"]["formule_prefixe"] == "<= rank Adj * IndRand Adj + 1 2"
    assert indexed["6055"]["formule_prefixe"] == "<= rank Adj + IndRand Adj * 2 IndRand Adj"
    assert indexed["6072"]["formule_prefixe"] == "<= rank Adj * IndRand Adj + 2 sqrt 2"
    for key in ("1128", "6055", "6072"):
        assert indexed[key]["statut"] == "ouverte"
    results = {"arithmetic": "exact integers, fractions, and F_101; no floating point",
               "review_status": "Two algorithms in one authored program; no independent human or proof-assistant review claimed",
               "witnesses": [check(witness(k)) for k in (36, 144)]}
    (ROOT / "data/verification.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
