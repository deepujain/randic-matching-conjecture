#!/usr/bin/env python3
"""Check a fixed harmonic counterexample by its full edge list and matching."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify():
    started = time.monotonic()
    hubs = list(range(4))
    paired = list(range(4, 64))
    singles = list(range(64, 68))
    matching = list(zip(paired[::2], paired[1::2]))
    edges = sorted(set(combinations(hubs, 2)) | set(matching)
                   | {(u, v) for u in hubs for v in paired + singles})
    degrees = [0] * 68
    adjacency = [set() for _ in degrees]
    for u, v in edges:
        require(0 <= u < v < 68, 'non-simple edge')
        degrees[u] += 1
        degrees[v] += 1
        adjacency[u].add(v)
        adjacency[v].add(u)
    seen = {0}
    frontier = [0]
    while frontier:
        for v in adjacency[frontier.pop()]:
            if v not in seen:
                seen.add(v)
                frontier.append(v)
    require(len(seen) == 68, 'disconnected witness')
    require(len(edges) == 292, 'edge count')
    require(Counter(degrees) == {67: 4, 5: 60, 4: 4}, 'degree histogram')
    perfect = matching + list(zip(hubs, singles))
    endpoints = [v for edge in perfect for v in edge]
    require(Counter(endpoints) == Counter(range(68)), 'not a perfect matching')
    require(all(tuple(sorted(e)) in edges for e in perfect), 'missing matching edge')
    # Feasible matching size 34 meets the vertex-capacity upper bound 68/2.
    fractional_mass = Q(len(perfect))
    require(fractional_mass == Q(len(degrees), 2), 'fractional optimality certificate')
    harmonic = sum((Q(2, degrees[u] + degrees[v]) for u, v in edges), Q(0))
    # A separate four-class formula, already independently checked symbolically.
    formula = Q(60, 10) + Q(480, 72) + Q(32, 71) + Q(12, 134)
    require(harmonic == formula == Q(188476, 14271), 'harmonic exact sum')
    gap = 8 * fractional_mass - (harmonic + 3) ** 2
    require(gap == Q(1901310431, 203661441) and gap > 0,
            'constant-three counterexample certificate')
    graph = {'order': 68, 'edges': edges, 'perfect_matching': perfect}
    canonical_graph = json.dumps(graph, sort_keys=True, separators=(',', ':')).encode()
    return {
        'kind': 'fixed_graph_exact_certificate_not_universal_proof',
        'graph': graph,
        'degree_histogram': dict(sorted(Counter(degrees).items())),
        'connected': True,
        'fractional_matching_mass': str(fractional_mass),
        'matching_optimality': 'explicit perfect matching and summed vertex capacities',
        'harmonic_index': str(harmonic),
        'positive_squared_gap_8F_minus_Hplus3_squared': str(gap),
        'independent_procedures': ['full edge-list degree and harmonic summation',
                                   'four edge-class rational formula and symbolic integer certificate'],
        'graph_sha256': sha256(canonical_graph).hexdigest(),
        'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'command': 'python3 verify_harmonic_witness.py',
        'deterministic': True, 'seed': None,
        'internal_verification_wall_seconds': time.monotonic() - started,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).resolve().parent / 'data/harmonic-witness-verification.json')
    args = parser.parse_args()
    result = verify()
    target = args.output
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'graph'}, indent=2))
