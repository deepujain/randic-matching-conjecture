#!/usr/bin/env python3
"""Bounded exact-arithmetic exploration; candidates remain unpromoted."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import random
import shlex
import sys
from time import monotonic


class DeadlineReached(Exception):
    pass


class Search:
    def __init__(self, deadline):
        self.deadline = deadline
        self.evaluations = 0
        self.full_checks = 0

    def check_time(self):
        if monotonic() >= self.deadline:
            raise DeadlineReached

    def exact_index(self, n, edges, matching):
        self.check_time()
        degrees = [0] * n
        for number, (u, v) in enumerate(edges):
            if number % 32 == 0:
                self.check_time()
            if not 0 <= u < v < n:
                raise ValueError('non-simple edge')
            degrees[u] += 1
            degrees[v] += 1
        if sorted(v for e in matching for v in e) != list(range(n)):
            raise ValueError('matching is not perfect')
        if not set(matching) <= edges:
            raise ValueError('matching edge missing')
        value = Fraction()
        for number, (u, v) in enumerate(edges):
            if number % 32 == 0:
                self.check_time()
            value += Fraction(2, degrees[u] + degrees[v])
        self.full_checks += 1
        return value, degrees

    def proposed_index(self, edges, adjacency, degrees, current, toggles):
        self.check_time()
        changes = {tuple(sorted(e)) for e in toggles}
        if not changes or any(u == v for u, v in changes):
            return None
        removed = changes & edges
        added = changes - edges
        delta = {}
        for sign, group in ((-1, removed), (1, added)):
            for u, v in group:
                delta[u] = delta.get(u, 0) + sign
                delta[v] = delta.get(v, 0) + sign
        affected = set()
        for u in delta:
            affected.update(tuple(sorted((u, v))) for v in adjacency[u])
        value = current
        for number, (u, v) in enumerate(affected):
            if number % 32 == 0:
                self.check_time()
            value -= Fraction(2, degrees[u] + degrees[v])
            if (u, v) not in removed:
                value += Fraction(2, degrees[u] + delta.get(u, 0)
                                  + degrees[v] + delta.get(v, 0))
        for u, v in added:
            value += Fraction(2, degrees[u] + delta.get(u, 0)
                              + degrees[v] + delta.get(v, 0))
        self.evaluations += 1
        return value, removed, added, delta

    def run_case(self, b, a, seed, attempts, slice_end):
        self.check_time()
        rng = random.Random(seed)
        n = a + 2 * b
        hubs = list(range(b))
        core = list(range(b, b + a))
        leaves = list(range(b + a, n))
        matching = [(core[i], core[i + 1]) for i in range(0, a, 2)]
        matching += list(zip(hubs, leaves))
        protected = set(matching)
        edges = set(matching)
        edges.update((u, v) for u in hubs for v in core)
        edges.update((u, v) for u in hubs for v in hubs if u < v)
        adjacency = [set() for _ in range(n)]
        for u, v in edges:
            adjacency[u].add(v)
            adjacency[v].add(u)
        current, degrees = self.exact_index(n, edges, matching)
        baseline = best = current
        proposal_rounds = completed = accepted = improvements = 0
        stopped = 'attempt_cap'
        candidate = None
        for step in range(attempts):
            if monotonic() >= min(slice_end, self.deadline):
                stopped = 'time_slice'
                break
            proposal_rounds += 1
            mode = step % 6
            if mode == 0:
                toggles = [(rng.choice(hubs), rng.choice(core))]
            elif mode == 1:
                pair = rng.randrange(a // 2)
                h = rng.choice(hubs)
                toggles = [(h, core[2 * pair]), (h, core[2 * pair + 1])]
            elif mode == 2:
                toggles = [(rng.choice(hubs), rng.choice(leaves))]
            elif mode == 3:
                toggles = [(rng.choice(core), rng.choice(leaves))]
            elif mode == 4:
                u, v = rng.sample(core, 2)
                toggles = [(u, v)]
            else:
                h = rng.choice(hubs)
                u, v = rng.sample(core, 2)
                toggles = [(h, u), (u, v)]
            toggles = {tuple(sorted(e)) for e in toggles}
            if toggles & protected:
                continue
            try:
                proposal = self.proposed_index(edges, adjacency, degrees,
                                               current, toggles)
            except DeadlineReached:
                stopped = 'global_deadline'
                break
            if proposal is None:
                continue
            value, removed, added, delta = proposal
            completed += 1
            # Exact bounded uphill allowance; no floating point score/acceptance.
            slack = Fraction(1, 4 * b * b * (1 + step // 64))
            if value > current and not (value - current <= slack
                                         and rng.randrange(8) == 0):
                continue
            edges.difference_update(removed)
            edges.update(added)
            for u, v in removed:
                adjacency[u].remove(v)
                adjacency[v].remove(u)
            for u, v in added:
                adjacency[u].add(v)
                adjacency[v].add(u)
            for u, change in delta.items():
                degrees[u] += change
            current = value
            accepted += 1
            if current < best:
                try:
                    exact, recomputed = self.exact_index(n, edges, matching)
                except DeadlineReached:
                    stopped = 'global_deadline'
                    break
                if exact != current or recomputed != degrees:
                    raise ValueError('local delta disagrees with full recomputation')
                best = current
                improvements += 1
                gap = 4 * n - (best + Fraction(31, 8)) ** 2
                if gap > 0:
                    graph = {'order': n, 'edges': sorted(edges),
                             'perfect_matching': matching}
                    canonical = json.dumps(graph, sort_keys=True,
                                           separators=(',', ':')).encode()
                    candidate = {
                        'verification_status': 'unpromoted_pending_two_exact_checks',
                        'graph': graph, 'graph_sha256': sha256(canonical).hexdigest(),
                        'F': str(Fraction(n, 2)), 'harmonic': str(best),
                        'positive_gap_4n_minus_Hplus31over8_squared': str(gap),
                        'b': b, 'a': a, 'seed': seed, 'step': step,
                        'claim_scope': 'candidate universal-bound counterexample only',
                    }
                    stopped = 'unpromoted_candidate'
                    break
        return {
            'b': b, 'a': a, 'order': n, 'seed': seed,
            'baseline_H': str(baseline), 'best_fully_recomputed_H': str(best),
            'best_gap_4n_minus_Hplus31over8_squared': str(
                4 * n - (best + Fraction(31, 8)) ** 2),
            'proposal_rounds': proposal_rounds,
            'evaluated': completed, 'accepted': accepted,
            'verified_improvements': improvements, 'stop': stopped,
        }, candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wall-seconds', type=float, default=38.0)
    parser.add_argument('--attempts-per-case', type=int, default=256)
    parser.add_argument('--seed', type=int, default=20261128)
    parser.add_argument('--output', type=Path,
                        default=Path('research/harmonic-outside-search-run.json'))
    parser.add_argument('--candidate-output', type=Path,
                        default=Path('research/harmonic-outside-candidate.json'))
    args = parser.parse_args()
    if not 0 < args.wall_seconds <= 38 or not 1 <= args.attempts_per_case <= 512:
        parser.error('wall budget must be <=38 seconds and attempts <=512')
    if args.output.exists() or args.candidate_output.exists():
        parser.error('outputs already exist; choose fresh output paths')
    started = monotonic()
    search = Search(started + args.wall_seconds)
    configurations = [(b, 4 * b * b + shift * 2 * b)
                      for b in (2, 4, 6, 8, 12, 16) for shift in (-1, 0, 1)]
    results = []
    candidate = None
    for index, (b, a) in enumerate(configurations):
        remaining = search.deadline - monotonic()
        if remaining <= 0:
            break
        slice_end = monotonic() + remaining / (len(configurations) - index)
        try:
            result, candidate = search.run_case(
                b, a, args.seed + index, args.attempts_per_case, slice_end)
        except DeadlineReached:
            break
        results.append(result)
        if candidate is not None:
            break
    record = {
        'status': 'unpromoted_candidate' if candidate else 'no_candidate_in_bounded_run',
        'universal_claim': 'none', 'base_seed': args.seed,
        'configured_attempts_per_case': args.attempts_per_case,
        'command': shlex.join([sys.executable, *sys.argv]),
        'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'internal_wall_limit_seconds': args.wall_seconds,
        'required_external_process_cap_seconds': 45,
        'internal_search_wall_seconds': monotonic() - started,
        'local_delta_evaluations': search.evaluations,
        'full_exact_checks': search.full_checks, 'cases': results,
        'limitation': 'fixed matching; narrow structured neighborhoods; no proof from failure',
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + '\n')
    if candidate is not None:
        args.candidate_output.parent.mkdir(parents=True, exist_ok=True)
        args.candidate_output.write_text(json.dumps(candidate, indent=2) + '\n')
    print(json.dumps({k: v for k, v in record.items() if k != 'cases'}, indent=2))


if __name__ == '__main__':
    main()
