#!/usr/bin/env python3
"""Exact finite diagnostics for the constant-one proof; not a universal proof."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import isqrt
from pathlib import Path
import argparse
import json
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Q(0)) + v
    return {k: v for k, v in out.items() if v}


def mul(a, b):
    out = {}
    for i, u in a.items():
        for j, v in b.items():
            out[i+j] = out.get(i+j, Q(0)) + u*v
    return {k: v for k, v in out.items() if v}


def rank_exact(adj):
    a = [[Q(int(bool(row & (1 << j)))) for j in range(len(adj))]
         for row in adj]
    r = 0
    for c in range(len(a)):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][c]
        a[r] = [v/p for v in a[r]]
        for i in range(r+1, len(a)):
            if a[i][c]:
                f = a[i][c]
                a[i] = [u-f*v for u, v in zip(a[i], a[r])]
        r += 1
    return r


def twice_fractional_matching(adj):
    """Bipartite double-cover matching equals twice fractional matching."""
    matched = [-1]*len(adj)

    def augment(u, seen):
        for v in range(len(adj)):
            if adj[u] & (1 << v) and v not in seen:
                seen.add(v)
                if matched[v] < 0 or augment(matched[v], seen):
                    matched[v] = u
                    return True
        return False

    return sum(augment(u, set()) for u in range(len(adj)))


def verify(max_n):
    started = time.monotonic()
    # Independent exact expansion of the sum-of-squares certificate.
    first = mul({1: Q(1)}, mul({1: Q(1), 0: -Q(5, 3)},
                             {1: Q(1), 0: -Q(5, 3)}))
    second = mul({0: Q(4, 3)}, mul({1: Q(1), 0: -Q(83, 48)},
                                  {1: Q(1), 0: -Q(83, 48)}))
    total = add(add(first, second), {0: Q(23, 1728)})
    require(total == {3: Q(1), 2: -Q(2), 1: -Q(11, 6), 0: Q(4)},
            'SOS expansion failed')
    require(Q(91, 50) < Q(11, 6), 'coefficient comparison failed')
    require(Q(10, 7)**3 < 3 and 3**4 < 5**3, 'endpoint comparison failed')
    # Rational interval lower endpoints for each reciprocal square root.
    scale = 1 << 80
    lows = {p: isqrt(scale*scale//p) for p in range(1, max(2, max_n**2))}
    counts = {}
    stream = sha256()
    equalities = 0
    for n in range(max_n+1):
        pairs = list(combinations(range(n), 2))
        count = 0
        for mask in range(1 << len(pairs)):
            adj = [0]*n
            edges = []
            for i, (u, v) in enumerate(pairs):
                if mask & (1 << i):
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
                    edges.append((u, v))
            degrees = [row.bit_count() for row in adj]
            lower = sum(lows[degrees[u]*degrees[v]] for u, v in edges)
            twice_f = twice_fractional_matching(adj)
            rank = rank_exact(adj)
            require(rank <= twice_f, f'rank bridge failed {n=} {mask=}')
            require(4*lower**3 >= twice_f**2*scale**3,
                    f'constant-one interval inconclusive or false {n=} {mask=}')
            require(4*lower**3 >= rank**2*scale**3,
                    f'rank bound inconclusive or false {n=} {mask=}')
            require(twice_f**2*scale <= 4*len(edges)*lower,
                    f'mixed bound inconclusive or false {n=} {mask=}')
            equalities += bool(edges) and 4*lower**3 == twice_f**2*scale**3
            stream.update(f'{n},{mask},{twice_f},{rank},{lower}\n'.encode())
            count += 1
        counts[str(n)] = count
    return {
        'kind': 'finite_exact_diagnostic_not_universal_proof',
        'max_order': max_n, 'counts_by_order': counts,
        'total_labeled_graphs': sum(counts.values()),
        'randic_lower_endpoint_denominator': str(scale),
        'fractional_matching_method': 'exact bipartite-double-cover augmentation',
        'rank_method': 'rational Gaussian elimination',
        'radical_method': 'integer-square-root rational lower intervals',
        'nonempty_lower_endpoint_equalities': equalities,
        'sos_identity': 'exact_fraction_expansion_passed',
        'enumeration_sha256': stream.hexdigest(),
        'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'seed': None, 'deterministic': True,
        'elapsed_process_wall_seconds': time.monotonic()-started,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-n', type=int, default=6)
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).resolve().parent / 'data/constant-one-verification.json')
    args = parser.parse_args()
    require(0 <= args.max_n <= 6, 'bounded verifier supports orders zero through six')
    result = verify(args.max_n)
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
