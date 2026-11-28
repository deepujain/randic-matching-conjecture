# Exact constant-growth obstruction and two local schedule improvements

Written 2026-11-28. **Candidate symbolic boundary analysis, requiring independent audit.** The present literal constant choices cannot yield a logarithmic or bounded multiplier above `F^(1/3)`: they force a power recurrence in the **proof constants themselves**. Two scheduling losses are removable without a new graph theorem, and a further harmless old-hub normalization removes that particular power recurrence. A complete endpoint invariant is not established.

This is a limitation of specified certificate choices, not a graph-theoretic lower bound and not a claim that every proof using the accepted lemmas must fail.

Exact dependencies read: fixed-round source `overnight-randic-repeated-hub-improvement.md`, SHA-256 `dcdd21484a71d04bb85c956bb7cd7c978dd55a5ed8fe40f9f60d11d01bb1284d`, independently audited at `d2f5349b3343210d3619b38c3ad1a1650cd29bc2805bbb9232e7e9d27410dc15`; quantitative candidate `overnight-randic-uniform-endpoint-frontier.md`, SHA-256 `acc00534841a76054250b9d26b07f70d3c4fe6ec15bc7a9e68108771f7629768`, frozen under separate audit. Neither source was edited.

## 1. The literal graph-payment constants force at least an eighth-power recurrence

Normalize the old lower-cross coefficient so `0<c_*<=1`, and its hub upper coefficient so `h_*>1`; these choices weaken no actual interface. In the fixed-round source the literal chosen constants satisfy

    H_*=h_*+32z_*sqrt(t_*/T)>=h_*,
    c'=c_*/2<=1,
    p_*=H_*^2/(2sqrt(c'))>=h_*^2/2,
    C_E>=p_*, G=10^6(1+C_E)>=10^6C_E,
    A=G^4,
    h_new=A+2C_rest C_new>=A,
    C_new=3L_final+C_Esqrt(A)>=C_Esqrt(A).

Therefore, for these very constants,

    h_new>=10^24 h_*^8/16>=h_*^8,
    C_new>=10^12 h_*^6/8>=h_*^6.                 (1)

The inequalities use no upper-envelope slack and no numerical graph experiment. Their origin is the squared hub allowance in P, followed by the fourth power defining the terminal support multiplier. They persist if the preliminary loss estimate is improved while those graph and late-cutoff constants are left unchanged.

Let h_j and C_j be these literal large-F interface and error constants after j rounds. With `delta_j=(2/3)^j/9`, (1) gives

    h_j>=h_0^(8^j),
    log C_j>=(3/4)(log h_0)8^j,  j>=1.          (2)

Consider the actual correction expression certified by that j-th proof, `C_j F^(1/3+delta_j)`, and put `L=log F>=1`. There is a fixed c>0 such that for every integer j>=0,

    log C_j+delta_j L>=c L^a,
    a=log(8)/log(12)>0.                          (3)

To verify this, set `c=min{(3/4)log h_0,1/9}`. For j>=1, either `8^j>=L^a` and the first term gives the bound, or `8^j<L^a`. In the latter case `(2/3)^j>L^(-(1-a))`, so the second term gives the bound. For j=0, `delta_0 L>=L^a/9` and C_0 may be normalized at least one.

Thus even minimizing this **literal family of certified expressions** over the number of rounds leaves a multiplier at least `exp(c(log F)^a)`. In particular that family cannot certify an `F^(1/3)` correction times a fixed power of log F or a bounded multiplier. This is not a lower bound on the true deficit, nor does it rule out replacing the certificate constants by better ones. The quantitative upper envelope in acc005 is conservative, but merely choosing a sharper round number in those unchanged constants cannot remove (3).

## 2. The preliminary `2^N` loss is avoidable

Use the same one-step exponents as the fixed-round proof: new gap d, `a_0=2/3-d`, target `b=1/3+2d` and total-loss exponent `m=2/3+d`. Change only the preliminary ladder to half-sized exponent drops:

    N'=ceil(2(a_0-b)/d),
    a_i=max{b,a_0-i d/2}.

Every next exponent remains at least b and every drop is at most d/2. The exact same current-certificate cost bound is at most `3ell F^(-1/3)+C_EF^a_i`. Its tail recurrence for `L=ell/F^m` becomes

    L_next<=(1+u)L+J_* F^(-d/2),
    u=839808F^(-2d), J_*=279936C_E.              (4)

Indeed the forcing exponent is now at most `2/3+d/2=m-d/2`. If

    F^(d/2)>=N',
    F^(2d)>=839808N',                            (5)

then total multiplicative amplification over all N' steps is at most e<3 and total unamplified forcing at most J_*. Starting at L<=36, every valid preliminary prefix consequently satisfies

    L<3(36+J_*).                                (6)

This is independent of N'. The usual mass condition with this new finite loss constant closes the same prefix induction. Both gates in (5) have positive powers for fixed d and preserve the existing support, tail and graph-partition requirements. They add no new graph theorem or paid credit. Thus the old `2^N` is a rough proof choice, not an intrinsic endpoint obstruction.

This improvement by itself does not remove (1). Also its sufficient gate `d log F>=2log N'` becomes severe as d tends to zero. No endpoint statement follows from putting d=0 in this finite construction.

## 3. A geometric late schedule reduces `A~G^4` to `A~G^2`

The late recurrence is

    L_next<=(1+G/s_next)L+Gsqrt(s)/s_next.        (7)

Keep this recurrence and all graph inequalities unchanged. Instead of the power schedule, fix `A=(100G)^2`, assume the current multiplier is at least A, halve s repeatedly while `s>2A`, then append A if needed. Every cutoff decreases; the number of steps is finite for each graph. All next cutoffs are at least A and hence exceed 288.

On each halving step `sqrt(s)/s_next=sqrt(2)/sqrt(s_next)`. Reverse geometric series, including the appended last step, give

    sum 1/s_next<=3/A,
    sum sqrt(s)/s_next
      <=[sqrt(2)/(1-1/sqrt(2))+sqrt(2)]/sqrt(A)
       =(2+3sqrt(2))/sqrt(A)<7/sqrt(A).          (8)

Consequently `G sum sqrt(s)/s_next<1`, while amplification is at most `exp(3G/A)<3`. Every valid prefix satisfies `L<3(L_pre+1)`. The late initialization now only requires `F^(2d)>=A` in the fixed-round setup. This proves a uniform finite alternative to the original fourth-power support choice, without any new mathematical input about graphs.

If the old graph-payment constants are still kept literally, however, `C_E>=h_*^2/2` remains. The modified choices then imply

    h_new>=A>=10^16h_*^4/4>=h_*^4,
    C_new>=C_Esqrt(A)>=10^8h_*^4/4>=h_*^4.       (9)

The analogue of (3) now has `a=log(4)/log(6)`. It is an improved constant-growth regime but still cannot certify a polylogarithmic or bounded multiplier using those literal coefficients. These calculations are local schedule lemmas, not a fully re-audited replacement of the global source chain or a newly promoted quantitative theorem.

## 4. A local normalization removes the specific old-hub squaring, but closure remains open

The power feedback in (1) and (9) uses the choice to carry the old hub coefficient h_* directly into H_*. That is also avoidable locally. Old hubs have count `h_*F^(1/3+delta)`, while the new threshold count scale is `F^(1/3+4delta/3)`. Impose the additional finite condition

    F^(delta/3)>=h_*  (equivalently F^(d/2)>=h_*).

Then the old-hub contribution is at most one times the new count scale. Choose

    T>=max{64,2d_o,(128z_o sqrt(t_o))^(2/3)},
    H_*=1+32z_o sqrt(t_o/T)<=T/2.                 (10)

The same surplus vertex charge proves `h(B_low)<=H_*F^b`. The new gate also gives `B_low>=4h_o`, because T>=64. Thus the previous direct dependence `H_*>=h_*` disappears, and (1) or (9) cannot be asserted for these modified constants. The adaptive cross-volume gate still contains h_o and must be kept; it has not been deleted or made into free credit.

Equation (10) is a valid coefficient normalization within the already accepted counting argument. It shifts a large coefficient into an explicit mass threshold rather than claiming that its actual graph contribution vanished. In the acc005 envelope its extra normalized threshold is `d log F>=2log h_*`, so it fits the same type of finite bookkeeping. It does not by itself control the remaining feedback through z_o, t_o, terminal slack, support and all threshold gates.

A complete simultaneous invariant for those modified quantities has not been proved here. Therefore it would be wrong to promote either a logarithmic correction or a true one-third bound from these observations. The precise next issue is the **joint** growth of graph and slack constants after choosing (10), not merely another optimization of the number of rounds. No new theorem is logically necessary to implement the two local schedule changes, but this note supplies no claim that such changes suffice for the endpoint.

## Work and timing receipt

Only this owned note was written. The exact repeated source and frozen quantitative source hashes were checked. No numerical process, numerical/search diagnostic, mathematical computation script, literature query, seed, delegate, shared/source or manuscript edit, compilation, commit or publication was used. The explicit UTC clock sample during this task was 14:42:54; the final sampled time is recorded at handoff. Task start was not instrumented, so no exact total wall duration or use of the full 15-minute budget is claimed.

The output is a rigorous obstruction for literal proof constants, two concrete finite schedule improvements, and a local normalization whose full invariant is still open. It leaves the audited theorem chain and frozen quantitative source unchanged. Independent exact-source review is needed before using any modified recurrence in a public theorem.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "literal endpoint certificate obstruction and local schedule alternatives",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Literal eighth-power and modified fourth-power constant recurrences, minimum certificate barrier, improved preliminary tail budget, geometric late sums and old-hub coefficient normalization derived."],"limits":["No complete endpoint invariant or globally integrated alternative theorem."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned concise symbolic boundary note written; acc005 and other sources untouched."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Exact recurrences and finite extra gates supplied; certificate limitations separated from true graph deficit."],"limits":["Independent audit pending."]},
    "policy_compliance": {"status":"pass","evidence":["No queries, numerics, delegates, shared edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Unique owned output; frozen source read only."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Concrete obstruction, local improvements and remaining closure question delivered with honest timing limitation."],"limits":["Integrator owns any further proof or publication."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed execution or repair operation arose."]},
    "learning_quality": {"status":"pass","evidence":["Large 2^N and G^4 choices are avoidable; raw hub coefficient feedback is a separate bottleneck and can be moved into a threshold locally."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and exact artifact identifiers only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Negative result confined to literal certificate choices; no universal impossibility, endpoint or novelty claim."],"limits":[]}
  },
  "decision": "ready"
}
```
