# Audit of classical equivalents

Date: 27 November 2026. Scope: a bounded independent audit of the weighted matching lemma and the rank-to-fractional-matching step in `FRACTIONAL-BOUND.md`. This is an AI literature audit, not an external referee report. No experiments, paid services, contacts, or submissions were used.

## Decision

**The rank-to-fractional-matching step is published prior art. The central weighted lemma remains an unconfirmed novelty candidate.** This audit does not justify either a novelty announcement or discarding the entire matching result as a duplicate. It does justify removing any invention claim for the rank bridge and broadening the novelty search to the harmonic index.

The mathematical argument reviewed here is valid. Its shortness is no evidence of priority. The absence of a duplicate in the searches below is no evidence of exhaustive coverage.

## A definite inherited ingredient

Qian-Qian Chen and Ji-Ming Guo, *The nullity of a graph with fractional matching number*, Discrete Mathematics 345(8) (2022), 112919, DOI [10.1016/j.disc.2022.112919](https://doi.org/10.1016/j.disc.2022.112919), is a concrete prior source for

    rank(G) <= 2 nu_f(G),

where `nu_f` is the maximum fractional matching mass. The publisher's indexed abstract also states that a nonsingular graph has a fractional perfect matching. Direct opening of its full publisher page was blocked by HTTP 403 during this audit, so the exact 2022 theorem number was not checked.

The formula and attribution are independently explicit in the primary paper of Qi Wu and Yong Lu, [arXiv:2507.04728v1](https://arxiv.org/html/2507.04728v1), introduction immediately before its definition of mixed graphs. Their own Theorem 1.2 establishes the same upper bound for Hermitian adjacency rank of mixed graphs, hence covers ordinary graphs as a special case. Their references [6] and [7] identify the two Chen-Guo 2022 papers on ordinary and signed graph rank.

Consequently the manuscript's determinant-cycle argument is a self-contained reproof of an existing bridge. Combining it with a separately established `nu_f^2 <= mR` gives the stated rank estimate; the combination's priority still depends on the matching lemma's history. A generic reference to Sachs theory is less precise than the concrete 2022 citation now available.

## A stronger equivalent channel that needs checking

Let

    H(G) = sum_{uv in E} 2/(d(u)+d(v))

be the ordinary harmonic index. For any fractional matching `z`, write `F=sum z_e`. Cauchy-Schwarz gives

    F^2 <= (sum_e 2 z_e/(d(u)+d(v)))
           (sum_e z_e (d(u)+d(v))/2).

The first factor is at most `H(G)` because `0 <= z_e <= 1`. The second is at most

    (1/2) sum_v d(v) sum_{e incident to v} z_e <= m.

Therefore the elementary argument actually proves

    nu_f(G)^2 <= m H(G) <= m R(G).

The last inequality is AM-GM applied separately to each edge. This is a deduction made during this audit, **not a novelty claim**. It shows that a published harmonic-index inequality could subsume the proposed Randić lemma even if searches for its exact Randić wording fail. The matching indicator gives the corresponding integral statement immediately. No linear harmonic-index matching bound is asserted.

Targeted harmonic-index searches found studies restricted to trees, unicyclic graphs, or the different minimum-maximal-matching parameter, but no checked primary source containing the general squared inequality above. In particular [Gupta, arXiv:2606.15761v3](https://arxiv.org/html/2606.15761v3), concerns the saturation number, the minimum size of a maximal matching, rather than the maximum matching number or fractional matching number. Its introduction explicitly distinguishes these parameters. It is not a direct duplicate of our inequality. Its citation trail may help find older harmonic-index bounds, but this audit did not exhaust that trail.

## Other channels inspected

[Yan, Liu, Pan and Li, MATCH 86 (2021), 539-542](https://match.pmf.kg.ac.rs/electronic_versions/Match86/n3/match86n3_539-542.pdf), Theorem 2, proves an upper energy bound `E(G) <= 2 sqrt(Delta(G)) R(G)`. The degree dependence differs from `2 sqrt(mR)`, and this statement alone does not imply the proposed matching lemma. Ordinary graph energy, Randić energy, and the ordinary Randić index must remain separate parameters.

[Akbari et al., arXiv:2402.12884v2](https://arxiv.org/html/2402.12884v2), introduction and Section 5, distinguishes a proved order-of-growth result for nearly-perfect matchings from the general conjecture. That is consistent with the importance of a general matching extension, but it cannot establish its later priority. Its introduction also quotes the older Bollobás-Erdős edge bound explicitly. Those classical edge bounds should not be counted as contributions of this project.

The LP-duality/fractional-cover wording and Sachs/permanental-rank wording searches found no direct published counterpart to `nu_f^2 <= mR`. Finding the precise rank bridge nevertheless narrows what could be original to the degree-weighted inequality and its matching consequences, rather than a new matrix-rank principle.

The lead separately reports direct image inspection of Favaron, Mahéo and Saclé, [*The Randić index and other Graffiti parameters of graphs*, MATCH 47 (2003), 7-23](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf). According to that inspection, printed page 14 already uses `K_(3q,2q)` with perfect matchings added inside both classes as a counterexample to Conjecture 678. Thus the both-parts-matched construction itself also has prior art, beyond the one-part windmill already cited. This paragraph records evidence from another agent's primary-page inspection, not my independent inspection of those images. The specific parameter choices and nonsingularity calculations should be assessed separately from the construction's origin.

## Search record and limitations

Thirty-three fresh query strings were used, including:

```text
"Randić" "fractional matching" inequality
"Randic" "matching" "squared"
"Randić" "matching" "m" "Cauchy"
graph rank fractional matching number Sachs theorem
"Randić index" "matching number" "m" lower bound
"Randić" "fractional" "index" matching inequality
"Randic" "rank" "energy" lower bound
"Randić" "matching" "sqrt"
graph energy "Randić" "4m"
graph energy "Randić" "sqrt" upper bound
"rank" "fractional matching number" upper bound graph
"matching number" "Randić" "Cauchy" lower
Chen Guo "The nullity of a graph with fractional matching number" pdf
"Randić index" "fractional vertex"
"Randić" "matching" "mR"
"Randic" "matching" "mu" "m" inequality lower
"connectivity index" "fractional matching"
"Randić" "matching" "2/3" -site:researchgate.net -site:scirate.com -site:arxiv.symmetricfunctions.com
"harmonic index" "matching number" lower bound
"harmonic index" "fractional matching"
"matching number" "harmonic" "m" inequality
"Randić" "vertex cover" lower bound
"harmonic index" "matching" "Cauchy"
"harmonic index" "matching" "squared"
"harmonic index" "matching" "size" general graphs
"112919" "2" "fractional" Chen Guo nullity pdf
"Randić" "matching" "ν" "m" inequality
"harmonic index" "matching" "ν" "m"
"fractional matching" "harmonic index" -site:researchgate.net
"Randić" "matching" "square root of" edges
"Randić" "matching" "product" number edges lower bound
"fractional matching number" "Randić" -site:scirate.com -site:arxiv.symmetricfunctions.com
"harmonic index" "matching number" inequality general
```

Exact statements were checked in accessible primary papers where described above. Search snippets were used as leads, not proof that a theorem exists in a specified form. Publisher access limitations are recorded explicitly. MathSciNet, zbMATH, every book, non-English literature, and all forward/backward citations were not exhaustively covered. No probability of novelty can responsibly be assigned from this bounded search.

## Recommendation to the lead

1. Cite Chen-Guo 2022 for the rank bridge, with the self-contained proof retained if helpful.
2. Check the general harmonic-index squared matching bound before presenting the weighted lemma as new.
3. Treat the literal existence-constant matching consequence as the only plausible main contribution under current evidence; rank counterexamples and classical ingredients are supporting exposition.
4. Keep the paper on hold for submission. A direct published equivalent would force a rediscovery label unless a substantive stronger theorem survives. This audit found one definite inherited ingredient, not a duplicate of the full central result.
