# Independent audit: finite quadratic-branch selector

Reviewed 2026-11-28. **PASS for the finite conditional selector and the stated sharp-family failure of its small-branch promise.** This verdict applies only to `overnight-randic-quadratic-branch.md`, SHA-256 `0c59f57b8e003de486c25207ef1c38aa17383ec562e72263cfc253cb7678dc99`. It does not establish historical novelty, external peer review, or an improved universal remainder exponent.

The source owner confirmed this stable hash. I reread the mathematical sources directly and independently reconstructed the inequalities below. Accepted dependencies are the top-hub payment source `6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8` and its weighted-row input `f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`. The moderate-row charge was checked directly against lower-threshold source `beb32da75e23fc2ad51016a2e98c820977024bb273476bf8154f10ae2588da95` and the original surplus formula. Acceptance of dependencies remains distinct from this audit of their application.

## Finite hypotheses and repartition

All powers in the finite conditions are positive and all constants are chosen before the graph. The following checks precede use of the quadratic feedback.

- `F^(1/15)>=2T/M` gives `B_1<=B_0/2`.
- `F^(1/10)>=2C_H/T` gives `B_1>=2h_0`.
- `T>=4d_0`, `F>=1` give `D/B_1<=1/4`, so `D<B_1` and `A_1>=1/2`.
- For every newly admitted hub, `q_v>d_v/2`. Its old surplus summand is greater than `sqrt(B_1)/(32sqrt(B_0))`. Summing distinct vertex terms therefore counts the entire new hub set and yields `h_1<=H_*F^(8/15)`.
- Original matching loads remain supported in the nonhub side because `D<B_1`. For each positively loaded vertex its hub-neighbor count increases under the repartition. Therefore `c_1>=C_load,1>=c_0-K_0`. The first finite condition yields `c_1>=(c_*/2)F^(4/3)`.
- Crucially, this exact source requires **`c_*>=1/6`**. Hence the imported constant version really has `c_1>=F^(4/3)/12`. An arbitrary positive `c_*` would not justify that constant. The source's optional derivation of availability is also valid: `Y_0>=2f^2/R>=3F^(4/3)/8` when `f>=3F/4`, and the stated surplus bound gives `S_0<=C_SF^(7/6)`, eventually at most `F^(4/3)/8`.
- `F^(1/15)>=2H_*/T` yields `h_1<=B_1/2`. Also `F^(4/15)>=2H_*^2/c_*` yields `h_1^2<=c_1`. Thus `2e(H_1)<=h_1^2<=c_1` and `lambda_1>=1/sqrt(2)`.
- The original bounded-index edge estimate supplies `c_1<=18F^(4/3)` and `Y_1<=54F^(4/3)`. Matching mass `f>=F/2` and original index `R<=K_*F^(2/3)` are explicit hypotheses.

Thus every finite hypothesis of the accepted constant quadratic bound is present. No edited graph, transfer of matching mass, continuity of thresholds, or unchanged-surplus assertion is used. Old surplus is used to constrain a graph parameter, not spent again in the new ledger.

## Independent branch selection

The elementary payment bound gives `P_1<=P_*F^(2/5)` before the new slack is estimated. The upper estimate

    E_1<=3L F^(1/2)+3sqrt(d_0/T)F^(8/15)
          +2sqrt(d_0T)F^(7/15)+P_*F^(2/5)

has no self-dependence. The positive-factor estimate behind it is valid: for `f>=F/2`, the mass contribution `K_*(F^(2/3)-f^(2/3))` is at most `2ell F^(-1/3)`, hence certainly at most the displayed coefficient `3`; and `1-(1-eta)^(1/3)<=eta`.

Divide each term by `F^(8/15)`. The multiplier condition `T^(5/2)>=24C_q sqrt(d_0)` controls the eta term by `T^2/(8C_q)`. The other three allocations respectively require

    F^(1/30)>=24C_q L/T^2,
    F^(1/15)>=16C_q sqrt(d_0T)/T^2,
    F^(2/15)>=8C_q P_*/T^2.

These are precisely included in the source. Adding four valid allocations proves independently

    0<=E_1<=T^2 F^(8/15)/(2C_q)
            =B_1^2/(2C_q F^(2/3)).

Only now does `E_1<=A_base+b_quad E_1^2` imply `E_1<=2A_base`. There is no selection of a quadratic root from the quadratic inequality alone.

## Sharp-family rejection below three-fifths

For even t, the matched core has `n=t^3` vertices of degree `t+1`, and the independent t hubs each have degree `t^3`. An original perfect matching exists by using the hubs on endpoints of `t/2` core matching edges; consequently

    F=(t^3+t)/2, f=(t^3-t)/2, ell=t,
    R=t^3/[2(t+1)]+t^(5/2)/sqrt(t+1)
      =(3/2)t^2-t+O(1).

Meanwhile `K_*F^(2/3)=(3/2)t^2+O(1)`, so the one-sided bounded-index class holds eventually. For fixed `1/3<beta<3/5`, `B=TF^beta` lies strictly between the core and hub degrees eventually. The assumption `d_0>2^(1/3)` ensures `D=d_0F^(1/3)>t+1` eventually, so the claimed retained matching is genuinely supported at the stated cutoff.

Here `c=t^4`, `P=0`, `lambda=1`, `h=t`, and all other finite top-hub hypotheses hold for sufficiently large t. With `eta=sqrt(d_0/T)F^(1/6-beta/2)`, expansion of the actual slack gives

    E~(K_*/3)sqrt(d_0/T)F^(5/6-beta/2).

The relative error `eta` tends to zero. Its quadratic term is lower order. Original deficit is `O(F^(1/3))`; mass-loss contribution is `O(1)`; and the surplus allowance has exponent `1/6+beta/2`, smaller than `5/6-beta/2` because `beta<2/3`. Thus no leading cancellation has been omitted. Multiplication by `b_quad=C_q F^(2/3)/B^2` gives the positive exponent `3/2-5beta/2`, hence `b_quad E` diverges below three-fifths. The promise `E<=1/(2b_quad)` fails on actual admissible graphs, rather than merely escaping the proof.

The same sequence satisfies the old coarse hypotheses with fixed constants: at old `B_0=MF^(2/3)` only its t hubs are high, `K_0=t^2`, and the actual old surplus is `O(t^(1/2))`. In particular the old-state restrictions do not remove this obstruction.

## Significance and scope verdict

The result is a conditional finite selector at exponent three-fifths and a limit of that particular promise below three-fifths. It does not improve the accepted one-half universal remainder: the independent matching-exception allowance has exponent `8/15`, already larger than one-half. The separate-envelope product `F^(2/3)D` remains exact. Neither its proof-method barrier nor the sharp-family selector obstruction is a lower bound against all graph arguments.

No blocking mathematical defect was found in the exact reviewed source. Keep this as a bounded auxiliary lemma and obstruction, with the existing explicit caveats. Do not promote it to a new universal exponent, a classification, a novelty claim, or a standalone substantial breakthrough on the strength of this audit.

Work receipt: independent symbolic reconstruction; zero numerical search, zero literature queries, no delegates, no core or manuscript edit, no publication. Only this owned review was written. Source hash was checked again at handoff. Embedded quality JSON passed the shared validator after correcting its initial filesystem path. Canonical live shared guidance and quality contracts were reread; no graph-research project adapter exists in the current catalog. Applied principles were explicit input contracts, independent acceptance/rejection checks, and a replayable exact-source verdict.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "quadratic-branch exact-source audit 0c59f57b8e003de486c25207ef1c38aa17383ec562e72263cfc253cb7678dc99",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Reconstructed all finite hypotheses, independent branch allocation and sharp-family rejection."],"limits":["Accepted dependency lemmas remain inputs."]},
    "scope_discipline": {"status":"pass","evidence":["Only owned review edited."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Stable source SHA-256 and explicit symbolic calculations recorded."],"limits":["No historical priority search."]},
    "policy_compliance": {"status":"pass","evidence":["No numerics, queries, delegates, core edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Stable artifact confirmed with owner; isolated review output."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Exact-source verdict and owned review delivered to integrator."],"limits":["Integration and publication belong to parent."]},
    "recovery_quality": {"status":"pass","evidence":["Corrected initial shared-validator path and reran successfully."],"limits":[]},
    "learning_quality": {"status":"pass","evidence":["Explicitly retained required c_*>=1/6 constant gate and separated selector failure from graph impossibility."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and artifact hashes only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["No improved exponent, novelty, external peer review or breakthrough claimed."],"limits":[]}
  },
  "decision": "ready"
}
```
