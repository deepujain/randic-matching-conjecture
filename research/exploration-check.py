"""One deterministic, exact exploration check; no floating point or dependencies.

Command: python3 research/exploration-check.py
Seed: none (no randomness). Intended wall ceiling: 180 seconds, one process.
"""
import sys

if not __debug__:
    sys.exit("Verification requires assertions enabled; run without -O.")

from fractions import Fraction
from math import isqrt
import json
import time

START = time.monotonic()


def windmill(a, b):
    assert a >= 2 and a % 2 == 0 and b >= 1
    n = a+b
    rows = [dict() for _ in range(n)]
    def edge(i, j):
        assert i != j and j not in rows[i]
        rows[i][j] = rows[j][i] = 1
    for i in range(0, a, 2):
        edge(i, i+1)
    for i in range(a):
        for j in range(a, n):
            edge(i, j)
    assert [len(row) for row in rows] == [b+1]*a+[a]*b
    assert sum(map(len, rows))//2 == a//2+a*b
    # Integer row and column operations explicitly give diag(M,-a J_b).
    reduced = [[rows[i].get(j, 0) for j in range(n)] for i in range(n)]
    core_row_sum = [sum(reduced[i][j] for i in range(a)) for j in range(n)]
    for i in range(a, n):
        reduced[i] = [x-y for x, y in zip(reduced[i], core_row_sum)]
    core_column_sum = [sum(reduced[i][j] for j in range(a)) for i in range(n)]
    for j in range(a, n):
        for i in range(n):
            reduced[i][j] -= core_column_sum[i]
    for i in range(n):
        for j in range(n):
            expected = int(j == (i ^ 1)) if i < a and j < a else (-a if i >= a and j >= a else 0)
            assert reduced[i][j] == expected
    # M is a permutation matrix and the nonzero constant block has rank one.
    return rows, a+1


def modular_rank(rows, prime=101):
    matrix = [[row.get(j, 0) % prime for j in range(len(rows))] for row in rows]
    rank = 0
    for column in range(len(rows)):
        pivot = next((i for i in range(rank, len(rows)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        pivot_row = [(x*inverse) % prime for x in matrix[rank]]
        matrix[rank] = pivot_row
        for i in range(rank+1, len(rows)):
            factor = matrix[i][column]
            if factor:
                matrix[i] = [(x-factor*y) % prime for x, y in zip(matrix[i], pivot_row)]
        rank += 1
    return rank


def beats_four(a, b):
    # (a+1)-2a/(b+1) must exceed 4ab/sqrt(a(b+1)).
    left = a*(b-1)+(b+1)
    return left > 0 and left*left > 16*a*b*b*(b+1)


def sparse_identity_product(left, right):
    assert len(left) == len(right)
    for i, row in enumerate(left):
        product = {}
        for k, coefficient in row.items():
            for j, value in right[k].items():
                product[j] = product.get(j, 0)+coefficient*value
        assert {j: value for j, value in product.items() if value} == {i: 1}


def corona_certificate(a, b):
    k = a+b
    core = [dict() for _ in range(k)]
    for i in range(a):
        for j in range(a, k):
            core[i][j] = core[j][i] = 1
    adjacency = [dict(row) for row in core]+[dict() for _ in range(k)]
    inverse = [dict() for _ in range(2*k)]
    for i in range(k):
        adjacency[i][k+i] = adjacency[k+i][i] = 1
        inverse[i][k+i] = inverse[k+i][i] = 1
        inverse[k+i].update({k+j: -value for j, value in core[i].items()})
    sparse_identity_product(adjacency, inverse)
    sparse_identity_product(inverse, adjacency)
    assert [len(row) for row in adjacency] == [b+1]*a+[a+1]*b+[1]*k
    x, y = isqrt(a+1), isqrt(b+1)
    assert x*x == a+1 and y*y == b+1
    randic = Fraction(a*b, x*y)+Fraction(a, y)+Fraction(b, x)
    assert 2*k-4*randic > 0
    return {'a': a, 'b': b, 'vertices': 2*k, 'rank': 2*k,
            'R': str(randic), 'rank_minus_4R': str(2*k-4*randic),
            'integer_inverse_both_products': True}


def main():
    minimum = rational_minimum = None
    tested = 0
    for n in range(3, 501):
        for a in range(2, n, 2):
            b = n-a
            tested += 1
            if beats_four(a, b):
                if minimum is None:
                    minimum = (n, a, b)
                root = isqrt(a*(b+1))
                if root*root == a*(b+1) and rational_minimum is None:
                    rational_minimum = (n, a, b)
    assert minimum == (143, 140, 3)
    assert rational_minimum == (147, 144, 3)
    certificates = []
    for a, b in ((140, 3), (144, 3), (216, 5)):
        rows, rank = windmill(a, b)
        assert modular_rank(rows) == rank
        assert beats_four(a, b)
        certificates.append({'a': a, 'b': b, 'vertices': a+b, 'rank': rank,
                             'integer_block_rank_certificate': True, 'rank_mod_101': rank})
    assert 71*71-12*12*35 == 1
    assert Fraction(144, 2*4)+Fraction(144*3, 24) == 36
    # Rational unbounded subfamily a=s^3,b=s-1 for every positive even s.
    # These substitutions are finite algebra checks only. The universal
    # family identity is proved algebraically in STRONGER-RESULT.md.
    for s in (2, 4, 6, 10, 100):
        a, b = s**3, s-1
        assert isqrt(a*(b+1)) == s*s
        assert Fraction(a, 2*(b+1))+Fraction(a*b, s*s) == Fraction(3*s*s, 2)-s
    result = {'passed': True, 'seed': None, 'floating_point_used_for_mathematics': False,
              'enumerated_parameter_pairs': tested, 'enumeration_n_ceiling': 500,
              'first_windmill_witness': minimum, 'first_rational_windmill_witness': rational_minimum,
              'windmill_certificates': certificates, 'radical_gap_square_margin': 1,
              'rational_witness_R': 36, 'rational_witness_rank_minus_4R': 1,
              'corona': corona_certificate(8, 224),
              'elapsed_seconds': time.monotonic()-START}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
