# Clique-corona counterexamples

**First result:** an explicit graph refutes rank(A) ≤ 3R, and a larger member of the same family refutes rank(A) ≤ (2+√2)R. Both inequalities are marked open in the inspected Duhamel–Cazenave registry snapshot. Their novelty is not established.

Open [index.html](index.html) for the visual explanation, or read the complete [proof](PROOF.md).

| Registry entry | Exact witness | Result |
| --- | --- | --- |
| #1128; equivalent #6055 | K₃₆ with one private leaf per core vertex; 72 vertices | rank = 72 > 3R = 70.5 |
| #6072 | K₁₄₄ with one private leaf per core vertex; 288 vertices | 288 > (2+√2)·83.5, certified by 242² > 2·167² |

These are **two distinct inequalities**, not three discoveries. The family also shows that any universal coefficient in rank(A) ≤ cR must satisfy c≥4. It does not prove the coefficient-4 inequality.

## Reproduce

Python 3, standard library only:

```sh
python3 verify.py
```

The output includes exact values, full rank certificates, explicit labeled edge lists, and SHA-256 hashes. Both witnesses pass integer inverse multiplication and independent-algorithm elimination over F₁₀₁. These two algorithms were authored in the same session; independent researcher review and proof-assistant verification are not claimed.

## How this was selected

The initial screen checked the source paper's setting and headline list. A Laplacian-rank candidate was rejected after finding an existing claimed resolution. The actual registry then exposed a simpler target: preserve full rank with private leaves while reducing the degree-weighted edge sum relative to the order. The complete calculation came before building a search harness.

The inspected CSV has 305,755 entries, including 14,150 marked open. This was a structural screen of selected statements, **not** an exhaustive mathematical assessment of all 14,150 open entries. [Source provenance](data/provenance.json) preserves the complete CSV's digest; [selected source rows](data/source-rows.json) preserve exact statements and statuses. [Literature and selection notes](research/selection.md) record exclusions and the limits of the novelty search.

## Output contract and current status

This directory contains the requested output in concrete form: a one-screen explanation, full argument, executable verification, witnesses, source records, and selection notes. The mathematical counterexamples are established by the displayed construction and exact checks. External review and a conclusive prior-art assessment remain outstanding. No claim of solving a famous longstanding conjecture or of publication priority is made.

This checkpoint is local. It has not been published, submitted, or sent to the original authors. No background search or schedule is running.
