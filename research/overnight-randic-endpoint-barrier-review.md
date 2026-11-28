# Independent audit of the endpoint-certificate barrier

Written 2026-11-28. **Verdict: PASS for the exact source below.** The scalar loss bounds, zero-debt projected tuple, actual sharp-family cutoff obstruction, and nonpower envelope optimization reconstruct correctly. No mathematical correction is requested.

This is a symbolic audit, not formal verification, external human peer review, or a literature-priority assessment. Its verdict preserves the source's distinction between projected scalar feasibility, actual graph constructions and limitations of a chosen upper-bound accounting scheme. It does not establish a graph-theoretic `F^(8/15)` lower obstruction.

## Artifact and inputs

Audited `overnight-randic-endpoint-barrier.md`, SHA-256:

`04f5dc8dd3183045ee8063df32b3c239c69d1ff6e300ea51abab0d2520f690c8`.

The complete source was read. The endpoint and adaptive finite ledgers were directly read in this agent's preceding audits, at hashes `93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4` and `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`. The required finite inequalities are correctly restated here; the new scalar and envelope calculations below were independently reconstructed.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Exact scalar payment

After putting `s=S/Y` and `epsilon=kappa L/sqrt(Y)`, the expression in the maximization is exactly

    kappa sqrt(Y)[1-sqrt(1-s)-s^2/(8epsilon)].

For `epsilon<=1/2`, `s=2epsilon` belongs to `[0,1]`. The inequality `1-sqrt(1-s)>=s/2` then gives loss at least `kappa^2 L/2`: the linear gain is at least `kappa^2 L`, and the quadratic payment is exactly half that amount. Thus the lower bound remains valid without replacing the exact square root by the older linear relaxation.

For `0<epsilon<1/8`, `rho=sqrt(8epsilon)<1`. On `s>=rho`, the normalized expression is at most `1-s^2/(8epsilon)<=0`. On `0<=s<=rho`, its reciprocal identity gives

    1-sqrt(1-s)<=s/(2-rho).

The maximum over the real line of `s/(2-rho)-s^2/(8epsilon)` is `2epsilon/(2-rho)^2`. Multiplication by `kappa sqrt(Y)` gives precisely the upper bound in equation (4). It tends to the lower bound's coefficient one-half as `epsilon` tends to zero.

The global payment is also checked. The general inequality `sqrt(Y)-sqrt(Y-S)<=S/sqrt(Y)` bounds the loss by `kappa t-t^2/(8L)` with `t=S/sqrt(Y)`, whose maximum is `2kappa^2L`. At `Y=S=16kappa^2L^2`, this maximum is attained by the actual scalar expression. The source correctly excludes this example from the small-epsilon regime; its epsilon equals one-quarter.

## 2. Zero matching debts do not repair the projected loss

For the stated `Y_0`, `mu`, `T`, `U` and `W`, direct substitution gives

    U=f^2/T,       W=2T=Y_0,
    g=0,          J=0.

The condition `kappa L/sqrt(Y_0)<=1/2` ensures the specified `S` lies in `[0,Y_0]`, so `c>=0`, and the choice of `Z` is exactly its lower envelope. Defining `R_0` by the first ledger equality then satisfies every displayed constraint in (1). The scalar optimizer is indeed `Y_0=(4Af^2/kappa)^(2/3)`; its minimum has coefficient `K_*=3/2^(1/3)`.

At that same `Y_0`, the chosen `S` incurs loss at least `kappa^2L/2` from this minimum. Equation (7) follows. With, for example, fixed positive `A,kappa` and `L=o(f^(2/3))`, the small-epsilon condition eventually holds while the loss remains a fixed positive multiple of `L`. Thus an `o(L)` payment cannot follow from precisely these projected constraints even after adding `g=J=0`.

This is a scalar feasibility witness. It need not satisfy graph incidences, integer degrees, simultaneous original support constraints, hub-volume relations or parameter relations omitted by the projection. Consequently the audit does not interpret it as a graph, a counterexample to another graph inequality, or evidence that every feasible scalar tuple can occur asymptotically. The source states these limits explicitly.

At the endpoint scales, `L/sqrt(Y)` has exponent `8/15-2/3=-2/15`, so the small-epsilon calculation is relevant to that conversion's scale, while preserving its order `L`.

## 3. Actual graph obstruction to a sub-natural cutoff

For the matched `K_(t^3,t)` construction with even `t>=2`, the stated perfect matching covers all vertices: use `t/2` core pairs to supply the `t` vertices matched to hubs and preserve the other core pairs. Hence `F=(t^3+t)/2` exactly. Its core degrees are `t+1`, and hub degrees are `t^3>=t+1`. The displayed index counts core matching and cross edges with their original degrees and has the asserted sharp leading asymptotic.

Every edge therefore has endpoint degrees exceeding any `D<t+1`. Such a restriction retains zero mass from any matching, not merely from a particular optimum. Since `F^(1/3)~t/2^(1/3)`, a universal final cutoff `D=o(F^(1/3))` cannot retain an asymptotically full matching on this family. This obstruction uses actual graph degrees and is independent of the sufficient constant eight in the tail lemma. It does not require or imply realizability of the Section 2 scalar tuple.

## 4. Nonpower envelope optimization

For the separate positive envelopes `P=F^2/B^2` and `Q=sqrt(DB)`, the product identity is exact:

    P Q^4=D^2F^2.

Therefore `max(P,Q)^5>=P Q^4`, proving the source's unweighted maximum bound. Replacing the factors by `aP,bQ` gives its weighted version with product `a b^4D^2F^2`.

Differentiating the positive sum `aF^2/B^2+b sqrt(DB)` yields the unique stationary condition `bQ=4aP`, at

    B=(4a/b)^(2/5)F^(4/5)D^(-1/5).

The sum tends to infinity at each endpoint `B->0` and `B->infinity`, so this is the global minimum. Substitution gives exactly `5/4^(4/5)` times `a^(1/5)b^(4/5)D^(2/5)F^(2/5)`. No power-law hypothesis on a chosen `B` is needed.

For `D>=d_0F^(1/3)` with fixed `d_0>0`, either minimized expression has order at least `F^(8/15)`. This is a limitation of certifying an error through those separate envelope terms. The input `P` is a worst-case upper allowance for actual hub loss, and is not a positive lower bound on that loss in any graph. The sharp family need not simultaneously incur both allowances. Restricting to a terminal cutoff on that family does not change this logical distinction.

## Disposition

PASS. The source identifies three different boundaries accurately: unavoidable scalar payment inside the stated projection, an actual graph obstruction to a sub-natural almost-full matching cutoff, and a nonpower optimization barrier for the two separate error envelopes. Their combination does not prove optimality of the `8/15` graph remainder. A different joint graph estimate, extra incidence information, or a proof avoiding this restriction/conversion scheme remains possible. No improved remainder or novelty claim is certified. Source rehash and whitespace validation accompany handoff.
