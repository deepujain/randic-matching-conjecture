#!/usr/bin/env python3
"""Exact certificates for matched bipartite joins and a nonsingular corona.

All arithmetic is integer or rational. Matrix certificates are checked against
explicit edge lists, not accepted solely from family formulas.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parent
if not __debug__:
    sys.exit("Verification requires assertions enabled; run without -O.")


def construct(a, b, kind):
    if kind == "corona":
        k = a + b
        edges = [(i, a + j) for i in range(a) for j in range(b)]
        edges += [(i, k + i) for i in range(k)]
        n = 2 * k
    else:
        assert a % 2 == 0
        edges = [(i, a + j) for i in range(a) for j in range(b)]
        edges += [(i, i + 1) for i in range(0, a, 2)]
        if kind == "both_matched":
            assert b % 2 == 0
            edges += [(a + j, a + j + 1) for j in range(0, b, 2)]
        else:
            assert kind == "windmill"
        n = a + b
    edges = sorted(edges)
    return {"kind": kind, "a": a, "b": b, "n": n, "edges": edges}


def inspect_graph(w):
    n = w["n"]
    adj = [set() for _ in range(n)]
    for u, v in w["edges"]:
        assert 0 <= u < v < n and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    reached, stack = {0}, [0]
    while stack:
        for v in adj[stack.pop()]:
            if v not in reached:
                reached.add(v)
                stack.append(v)
    assert len(reached) == n
    matrix = [[int(j in adj[i]) for j in range(n)] for i in range(n)]
    R = Fraction(0)
    for u, v in w["edges"]:
        q = len(adj[u]) * len(adj[v])
        d = isqrt(q)
        assert d * d == q
        R += Fraction(1, d)
    return matrix, adj, R


def modular_rank(w, p=101):
    n = w["n"]
    # Rebuild from edge records, independently of inspect_graph's matrix.
    m = [[0] * n for _ in range(n)]
    for u, v in w["edges"]:
        m[u][v] = m[v][u] = 1
    r = 0
    for j in range(n):
        row = next((i for i in range(r, n) if m[i][j] % p), None)
        if row is None:
            continue
        m[r], m[row] = m[row], m[r]
        inv = pow(m[r][j], -1, p)
        m[r] = [(x * inv) % p for x in m[r]]
        for i in range(r + 1, n):
            f = m[i][j]
            if f:
                m[i] = [(x - f * y) % p for x, y in zip(m[i], m[r])]
        r += 1
    return r


def bareiss_determinant(matrix):
    """Fraction-free integer determinant with exact-divisibility assertions."""
    m = [row[:] for row in matrix]
    n, prev, sign = len(m), 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if m[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            m[k], m[pivot] = m[pivot], m[k]
            sign = -sign
        value = m[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = m[i][j] * value - m[i][k] * m[k][j]
                assert num % prev == 0
                m[i][j] = num // prev
            m[i][k] = 0
        prev = value
    return sign * m[-1][-1]


def check_scaled_inverse(adj, c, scale):
    for i, neighbors in enumerate(adj):
        for j in range(len(adj)):
            assert sum(c[t][j] for t in neighbors) == (scale if i == j else 0)


def certify(w):
    m, adj, R = inspect_graph(w)
    a, b, n, kind = w["a"], w["b"], w["n"], w["kind"]
    certificate = {}
    if kind == "windmill":
        expected_rank = a + 1
        # Actual repeated hub rows establish rank <= a+1.
        assert all(m[a + j] == m[a] for j in range(b))
        # Nonzero integer principal minor establishes rank >= a+1.
        minor = [row[:a + 1] for row in m[:a + 1]]
        determinant = bareiss_determinant(minor)
        assert determinant == (-1) ** (a // 2 + 1) * a != 0
        expected_R = Fraction(a, 2 * (b + 1)) + Fraction(a * b, isqrt(a * (b + 1)))
        certificate = {"procedure_1": "Bareiss determinant plus repeated-row upper bound",
                       "principal_minor_determinant": determinant}
    elif kind == "both_matched":
        expected_rank = n
        d = a * b - 1
        assert d > 0
        c = [[0] * n for _ in range(n)]
        # C = d*A^{-1}; verify A*C=d*I using actual graph edges.
        for i in range(n):
            for j in range(n):
                if i < a and j < a:
                    c[i][j] = d * m[i][j] - b
                elif i >= a and j >= a:
                    c[i][j] = d * m[i][j] - a
                else:
                    c[i][j] = 1
        check_scaled_inverse(adj, c, d)
        expected_R = (Fraction(a, 2 * (b + 1)) + Fraction(b, 2 * (a + 1))
                      + Fraction(a * b, isqrt((a + 1) * (b + 1))))
        certificate = {"procedure_1": "Scaled integer inverse A*C=(ab-1)*I", "inverse_scale": d}
    else:
        expected_rank = n
        k = a + b
        c = [[0] * n for _ in range(n)]
        for i in range(k):
            c[i][k + i] = c[k + i][i] = 1
            for j in range(k):
                c[k + i][k + j] = -m[i][j]
        check_scaled_inverse(adj, c, 1)
        expected_R = (Fraction(a * b, isqrt((a + 1) * (b + 1)))
                      + Fraction(a, isqrt(b + 1)) + Fraction(b, isqrt(a + 1)))
        certificate = {"procedure_1": "Integer inverse A*C=I"}
    assert R == expected_R
    rank2 = modular_rank(w)
    assert rank2 == expected_rank
    gap = expected_rank - 4 * R
    assert gap > 0
    payload = json.dumps(w, separators=(",", ":")).encode() + b"\n"
    file_name = f"witness-{kind}-{a}-{b}.json"
    (ROOT / "data" / file_name).write_bytes(payload)
    return {"kind": kind, "a": a, "b": b, "vertices": n,
            "edges": len(w["edges"]), "rank_exact": expected_rank,
            "rank_mod_101": rank2, "randic_exact": str(R),
            "rank_minus_4R": str(gap), "certificate": certificate,
            "witness_file": file_name,
            "witness_sha256": hashlib.sha256(payload).hexdigest()}


def main():
    rows = {r["id"]: r for r in json.loads((ROOT / "data/source-rows.json").read_text())}
    source_formulas = {
        "881": "<= rank Adj * 2 * 2 IndRand Adj",
        "1140": "<= rank Adj * IndRand Adj + 2 2",
        "7778": "<= rank Adj ^ * 2 sqrt IndRand Adj 2",
    }
    for key, formula in source_formulas.items():
        assert rows[key]["statut"] == "ouverte"
        assert rows[key]["formule_prefixe"] == formula
    results = [certify(construct(144, 3, "windmill")),
               certify(construct(168, 8, "both_matched")),
               certify(construct(8, 224, "corona"))]
    out = {"arithmetic": "exact integer, rational, and finite-field arithmetic",
           "scope": "Coefficient 4 counterexamples; all smaller positive coefficients also fail",
           "witnesses": results}
    (ROOT / "data/extensions-verification.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
