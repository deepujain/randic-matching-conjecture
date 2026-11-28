# Selection and literature checkpoint, 2026-11-27

## Scope

Find a source-faithful, complete mathematical result with a cheap structural attack. Favor explicit counterexamples over unrestricted numerical record searches. No numerical success probabilities were assigned.

## Sources inspected and decisions

1. [Cazenave, arXiv:2611.03879v1](https://arxiv.org/html/2611.03879v1), Sections 1, 7, 8: source conventions and unrefuted statements. The archive's CSV entry was fully recovered from a partially downloaded ZIP and checked against its local-header CRC. Its digest and the selected source rows are saved under `data/`. The archive itself was not fully downloaded or validated.
2. [Sun, arXiv:2505.02767v4](https://arxiv.org/html/2505.02767v4), Conjecture 1.1: retained only as an alternative direction. Finite positive coefficient tests do not provide a full proof route. No claim that all cases remain open.
3. [LuminaBench graph examples](https://github.com/LuminaBench/solved-conjectures/tree/main/solves/spectral-rank-bounds): excluded #631 and #642, already refuted there. Their scaling construction suggested looking for a structural imbalance rather than brute force.
4. [Existing #239534 resolution claim](https://www.trureturing.org/research/op-cazenave2611c5/): excluded that headline problem from novelty targeting. This is evidence of prior resolution work, not our independent certification of that repository's proof.
5. Graph-energy route to #501193: 2R ≤ E(A) ≤ rank(A)·λ₁. For the first inequality, set N=D^(-1/2)AD^(-1/2). Its operator norm is at most one, trace(AN)=2R, and expanding the trace in an orthonormal eigenbasis of A bounds it by Σ|λᵢ|. The second inequality is immediate from |λᵢ|≤λ₁. This is a useful proof route, but the energy bound has prior art: [Arizmendi–Huerta, 2025](https://www.sciencedirect.com/science/article/abs/pii/S0166218X25002021). It is not the primary claimed contribution of this checkpoint.
6. Chosen: #1128 and #6072 from the actual registry, using the classical family K_k ∘ K_1. #6055 is algebraically equivalent to #1128. Coefficient-4 entries remain outside the refutation.

## Literature searches performed

Queries included `"1128" "Cazenave" graph`, `"1128" "rank" "Randić"`, `"6072" "Randić"`, `"Cazenave" "corona" conjecture`, `"rank(A)" "3R" graph`, and combinations of rank, Randić, corona, three, and four. The returned results did not expose a matching prior resolution of these exact entries. Many numeric-ID queries returned irrelevant material, so absence of a match is weak evidence.

The graph family, its block inverse, and degree-sum calculation are classical elementary facts. No priority or novelty claim follows from these searches. A more complete check should examine subsequent source versions, corpus-related repositories, and literature on adjacency rank versus the ordinary Randić index. In particular, Randić **energy** and ordinary graph energy are different quantities from the index used here.

## Verification review

- Setting: connected, simple, undirected, at least two vertices; explicitly satisfied.
- Matrix: ordinary adjacency, real rank, not normalized adjacency or Laplacian rank.
- Randić index: exponent −1/2, unordered edges counted once.
- Rank: checked by integer inverse and full modular rank; no numerical tolerance.
- Randić values: computed from all actual edges as exact rational sums.
- Irrational inequality: reduced to a positive rational comparison with √2, then squared with positivity checked.
- Family statement: excludes all fixed c<4; does not establish c=4.
- Minimality: no global minimum-order claim.
- Independence: two procedures, one authored session; no external reviewer.

## Execution record

No stochastic search was used, so there is no seed. Parameters are k=36 and k=144, selected as squares to make every edge contribution rational. Reproduction command: `python3 verify.py`. Actual numerical verification results and witness hashes are in `data/verification.json`. Python package probes found no SymPy or NetworkX in the checked runtimes; the delivered verifier needs neither. Initial archive transfers timed out; the complete CSV entry was nevertheless recovered and CRC checked. No incomplete archive was represented as verified.

Visual verification: headless Chrome checked the default and alternate witnesses, the non-counterexample state, all 72 drawn vertices, and a 390-pixel mobile viewport. The screenshot was inspected. The initial sandboxed Chrome launch failed; the permitted host launch passed.
