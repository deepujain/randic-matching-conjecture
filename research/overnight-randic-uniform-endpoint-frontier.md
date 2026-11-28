# Quantitative outer constants give an explicit subpolynomial correction

Written 2026-11-28. **Candidate quantitative continuation, pending independent exact-source audit.** The explicit fixed-round proof permits more than an unspecified constant for each epsilon. A conservative bound on every propagated constant and every threshold yields an absolute C with

    R>=K_*F^(2/3)
          -F^(1/3) exp(C [log(2+F)]^alpha),
    alpha=log(16)/log(24)<1,
    K_*=3/2^(1/3).                                  (1)

This is not a uniform `O(F^(1/3))` remainder. Its correction multiplier grows without bound. No endpoint, polylogarithmic correction, optimal rate, or historical novelty is established here. The exponent alpha is a deliberately conservative artifact of the constant envelope.

The argument first proves a bound uniform in the **integer number of outer rounds** and only then chooses a finite number depending on F. It never takes a limit in stage-dependent constants.

## Exact dependency and scope

The source analyzed is `overnight-randic-repeated-hub-improvement.md`, SHA-256 `dcdd21484a71d04bb85c956bb7cd7c978dd55a5ed8fe40f9f60d11d01bb1284d`. Its independent exact-source audit is `d2f5349b3343210d3619b38c3ad1a1650cd29bc2805bbb9232e7e9d27410dc15`. That proof starts from the accepted four-ninths structural interface and applies the accepted reciprocal and reserved-index inputs, whose exact hashes and separate audits are recorded there. This note changes no source, proof input, matching, graph index or ledger. It bounds the explicit choices already permitted by that finite proof.

Only this owned symbolic note is written. No numerical processes, numerical/search diagnostics, literature queries, seeds, delegates, manuscript/core/source edits, compilation, contacts, commits or publication. Algebraic inequalities for constants are proved below rather than estimated by a numerical script.

## 1. Track large-F interface constants, not an unnecessary bounded-mass enlargement

At outer round j, write

    delta_j=(2/3)^j/9.

The old-interface exponent is `1/3+delta_j`; its hub threshold exponent is `1/3+2delta_j`. Let S_j be a finite mass threshold above which the interface and its terminal deficit bound hold. Its positive interface constants are `t_j,d_j,c_j,k_j,z_j,h_j`, in the exact source's notation. Here `c_j>0` is the coefficient in `c>=c_jF^(4/3)`, not a cross count. Let C_j be the **large-F terminal component-cost coefficient** of the deficit and slack.

Normalize the choices harmlessly so `t_j,d_j,k_j,z_j,h_j,C_j>=1`, `0<c_j<=1` and `S_j>=1`. Increasing upper constants or decreasing a lower constant preserves the interface. At the initial accepted four-ninths state all these constants and a sufficiently large S_0 are fixed and finite.

We track the terminal coefficient before adding the source's optional `3S_j^(1/3-delta_j)` to make its numerical inequality cover bounded masses. That addition is never required for the next large-F interface, whose regenerated K/Z/h constants follow from the actual terminal slack and component costs. The fixed-round source explicitly supplies both facts separately. Propagating that optional all-mass enlargement would artificially worsen the recursion and is not done here. Bounded masses will be handled once, at the end of this note.

Choose a fixed `W_0>=1000` such that

    log max{t_0,d_0,k_0,z_0,h_0,C_0,1/c_0}<=W_0,
    delta_0 log S_0<=W_0,
    1/delta_1<=W_0.

Such W_0 is an absolute finite constant from the accepted base proof. We prove that the envelopes

    W_j=16^j W_0                                  (2)

satisfy, simultaneously,

    log max{t_j,d_j,k_j,z_j,h_j,C_j,1/c_j}<=W_j,
    delta_j log S_j<=W_j,
    1/delta_(j+1)<=W_j.                            (3)

The last requirement pays explicitly for the number of preliminary restrictions, which tends to infinity as the exponent approaches one-third.

## 2. One-step growth of all core constants

Suppose (3) holds at one round. Write `W=W_j`, `delta=delta_j`, and `d=delta_(j+1)=2delta/3`. Then `0<d<=2/27`, `W>=1000`, and `1/d<=W`. Choose the **smallest allowed** multiplier in the exact fixed-round proof:

    T=max{64,2d_j,4h_j,(128z_j sqrt(t_j))^(2/3)}.

This choice is permitted; an arbitrary larger multiplier need not satisfy a useful upper bound. Define H, c', p, C_D, C_L, C_E, J_*, G, A and the preliminary/final loss constants exactly as in that source. In particular `c'=c_j/2`, `G=10^6(1+C_E)`, `A=G^4`, and

    N=ceil((1/3-3d)/d)<=1/(3d),
    L_pre=2^N(36+J_*),
    L_final=3(L_pre+3).

The following loose bounds follow by elementary products and sums; logarithms are natural:

| Quantity | Upper bound |
| --- | --- |
| `T`, `H`, `1/c'` | `exp(1.1 W)` |
| `C_E` | `exp(3 W)` |
| `G`, `J_*` | `exp(3.1 W)` |
| `A` | `exp(12.4 W)` |
| `L_pre` | `exp(3.6 W)` |
| `L_final` | `exp(3.7 W)` |
| core `C_new=3L_final+C_Esqrt(A)` | `exp(9.3 W)` |
| `C_rest` | `exp(0.6 W)` |
| every regenerated interface constant and its `1/c'` | `exp(13 W)` |

Here are explicit checks for the largest or least automatic entries. The T term involving z and t is at most `128^(2/3)exp(W)`; all its fixed factors fit within the 0.1W margin. Because `H<=T/2` and `p=H^2/(2sqrt(c'))`, we have `p<=exp(2.75W)`. Together with the fixed C_D and `4sqrt(T)`, this gives `C_E<=exp(3W)`. Fixed factors `10^6`, `279936`, and sums fit in the next 0.1W margin, so `G,J_*<=exp(3.1W)` and `A<=exp(12.4W)`.

Since `N<=1/(3d)<=W/3` and `log 2<1`, `2^N<=exp(W/3)`. Also `36+J_*<=exp(3.2W)`. Hence `L_pre<=exp(3.6W)` and `L_final<=exp(3.7W)`. The term `C_Esqrt(A)` is at most `exp(9.2W)`; adding `3L_final` gives the stated core coefficient bound.

The general reserved-index coefficient is at most `1+11664/sqrt(c')+4sqrt(2)`, bounded by `exp(0.6W)`. The regenerated h coefficient is `A+2C_rest C_new<=exp(12.5W)`. The regenerated z coefficient is `4C_new+16sqrt(AT)<=exp(9.4W)`, and its k coefficient is `5832C_new<=exp(9.4W)`. The support multiplier is A, the threshold multiplier is T and the new cross coefficient is exactly c'. Thus `exp(13W)` covers them all. No constant 120000 with a fixed lower-cross hypothesis is reused after c_j changes.

These margins can also be read as exact rational exponents `11/10`, `31/10`, `62/5`, etc.; they are inequalities, not numerical measurements. For W at least 1000, the fixed multipliers are far below every stated spare exponential margin.

## 3. One-step growth of every finite threshold gate

The new mass threshold S_new is chosen to be the maximum of S_j and the inverse powers of the exact source's explicit gates. We now bound `d log S_new`; this is essential before allowing the number of rounds to depend on F.

| Gate from the exact finite proof | Upper bound for its contribution to `d log S_new` |
| --- | --- |
| old threshold S_j | `(2/3)W` |
| `F^d>=T/t_j` | `1.1W` |
| `F^(1/3-delta)>=4k_j/c_j` | `W` |
| `F^(1/3-delta+d)>=4h_j(T+64)/c_j` | `W` |
| `F^d>=9216` | `0.1W` |
| `F^(2d)>=839808` | `0.1W` |
| `F^d>=A` | `12.4W` |
| `F^(1/3-d)>=2L_final` | `2W` |
| `F^(2/3-4d)>=H^2/c'` | `W` |

For example, `d/(1/3-delta)<=1/3`, `d/(1/3-delta+d)<=1/4`, `d/(1/3-d)<=2/7`, and `d/(2/3-4d)<=1/5` throughout `0<delta<=1/9`, `d=2delta/3`. The corresponding right-side logarithms are at most `2.1W`, `3.3W`, `3.8W` and `3.3W`, respectively. These prove the displayed bounds. If a gate has right side below one, its threshold contribution may simply be replaced by one.

No further mass gate is hidden here. `D_old<B_low` and the old-hub ratio follow from the chosen T and F at least one. The finite preliminary ladder's tail requirements are implied by `F^(2d)>=839808`. Its potentially large `2^N` has already been included in L_pre and L_final. The late schedule's initial range is exactly `F^d>=A`. The current matching support, eta and positive gap coefficient follow from `B(D)>=64D`; the r/rho condition is the displayed `F^d>=9216`. Adaptive cross volume, including B above the old threshold, is handled by the two displayed cross gates. The last lambda gate licenses the regenerated reserved-index all-hub application. Every original-mass prefix is covered by the displayed final-loss gate and the exact finite induction.

It follows that we may choose

    d log S_new<=13W.                              (4)

Combining the constant table with (4), `W_new=16W` covers both new envelope bounds. Finally `1/delta_(j+2)=3/(2d)<=1.5W<=W_new`, so the inverse-exponent requirement is preserved as well. This proves (2)-(3) by induction, uniformly in the integer j.

## 4. A finite graph-dependent number of rounds is now justified

From the proved envelope and `delta_j=(2/3)^j/9`,

    C_j<=exp(W_0 16^j),
    log S_j<=W_j/delta_j=9W_0 24^j.                (5)

These are actual uniform inequalities on the finite proof constants and thresholds, not informal asymptotic estimates with an unspecified j-dependent factor. They concern the large-F core proof, so no optional bounded-mass enlargement feeds back into them.

Let `F>=exp(9W_0)` and put

    X=log(F)/(9W_0)>=1,
    k=floor(log(X)/log(24)),
    alpha=log(16)/log(24),
    gamma=1-alpha=log(3/2)/log(24)>0.

This k is finite for each graph, and `24^k<=X`. Equation (5) proves `F>=S_k`, including every inherited earlier threshold. The actual k-th finite proof is therefore valid for this graph.

Since `16^k<=X^alpha` and `24^k>X/24`,

    (2/3)^k<=(3/2)X^(-gamma).

The logarithm of its correction multiplier above `F^(1/3)` is consequently bounded by

    log C_k+delta_k log F
      <=W_0 X^alpha+(3/2)W_0 X^alpha
       =(5/2)W_0 X^alpha.                          (6)

Thus the new quantitative conclusion follows with a fixed absolute coefficient in front of `[log F]^alpha` in the exponent. The varying k is legitimate only because (5) was proved first.

For a simple all-mass choice, take `C=10W_0` in (1). Above the threshold, (6) is smaller than `C[log(2+F)]^alpha`. For `0<F<exp(9W_0)`, use `R>=0`: the logarithm of `K_*F^(1/3)` is at most `log 3+3W_0`, whereas `C[log(2+F)]^alpha>=5W_0`, since `log 2>=1/2` and `0<alpha<1`. This proves (1) on the bounded interval as well. Above-leading graphs and F=0 are immediate. The coefficient is deliberately enormous; no practical numerical guarantee is asserted.

## 5. What the result does and does not say

Equation (1) has correction `F^(1/3+O((log F)^(-gamma)))` as F tends to infinity, with explicit positive `gamma=log(3/2)/log(24)`. In particular it implies every fixed positive-epsilon remainder, now with one quantitative rate rather than merely separate uncontrolled constants. It is a consequence of the same finite proof with a controlled choice of rounds, not a new graph construction or an additional paid index term.

The multiplier `exp(C(log F)^alpha)` is unbounded and grows faster than every fixed power of log F. Nothing here proves `O(F^(1/3))`, `F^(1/3)` times a polylogarithm, or that this quantitative rate is optimal. The choice of 16 is conservative; improving that envelope alone would change alpha but would still leave an unbounded factor by this calculation. A uniform endpoint invariant would need additional control beyond the present reproduced recurrences. No such invariant is claimed, and no limit in their constants is taken.

## Work, timing and validation receipt

The exact source was read again, its accepted audit boundary was confirmed with the independent reviewer, and all old interface, cross, preliminary-count, prefix-loss and lambda gates were checked against the envelope. Only this assigned file was written. Timing is recorded from explicit UTC clock samples, not inferred from the 25-minute budget. The first sampled check in this continuation was 14:37:04 UTC; a second was 14:38:09 UTC. The latest explicit sample before delivery was 14:40:16 UTC, giving an observed sample span of 3 minutes 12 seconds from the first sample. Reasoning began before the first sample, so a total task wall duration is not claimed. Numerical/search diagnostic time is zero; there were no literature queries or mathematical computation scripts. Metadata hashing and receipt validation are not numerical experiments.

Canonical shared guidance and quality contract apply; no graph-research adapter is available. Applied principles were bounding actual finite constants before selecting rounds, separating interface constants from an unnecessary bounded-mass extension, preserving every dependency threshold, and reporting an explicit non-endpoint limitation. Independent exact-source audit is required before promotion or manuscript integration.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "uniform outer-constant envelope and explicit subpolynomial correction",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["All propagated core constants and every finite threshold gate bounded by one explicit envelope before choosing finitely many graph-dependent rounds."],"limits":["Self-reviewed candidate; independent exact-source audit pending."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned symbolic frontier note written; source under audit untouched."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Exact source and independent-audit hashes, envelope induction, threshold table and finite round choice recorded."],"limits":["No endpoint or optimal-rate finding."]},
    "policy_compliance": {"status":"pass","evidence":["No queries, numerical processes, mathematical scripts, delegates, shared edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Unique owned output; fixed-round source and manuscript read only."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Explicit quantitative candidate and precise remaining endpoint boundary delivered with timing limitations."],"limits":["Independent acceptance and integration remain separate."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed proof or repair action arose."]},
    "learning_quality": {"status":"pass","evidence":["Optional bounded-mass coefficient must not be fed back into large-F interface; explicit envelope permits a justified finite round choice."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and artifact identifiers only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Controlled near-endpoint rate separated from endpoint, polylogarithmic, optimality and novelty claims; only observed timing reported."],"limits":[]}
  },
  "decision": "ready"
}
```
