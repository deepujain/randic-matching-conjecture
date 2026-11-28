# Independent audit of literal certificate growth and local schedule alternatives

Reviewed 2026-11-28. Verdict: **PASS for the stated literal-proof-constant obstruction and all three local modifications**.

Exact reviewed source: `overnight-randic-endpoint-next-obstruction.md`, SHA-256 `c6e7a221f44aadf68f4cfeb790484a3083b659642395132c7c9d3b39f32eaaf8`.

No mathematical correction is required. The negative conclusion is a limitation of the specified family of certified expressions, not a lower bound on actual graph deficits. The local schedule and coefficient changes are not, in this note, a globally integrated new universal theorem. The later independently accepted strict-slack proof uses a further full interface and is not contradicted by this historical artifact.

## Scope and exact boundary

The fixed-round source `dcdd21484a71d04bb85c956bb7cd7c978dd55a5ed8fe40f9f60d11d01bb1284d` supplies the literal constants and accepted finite tail recurrence. The quantitative source `acc00534841a76054250b9d26b07f70d3c4fe6ec15bc7a9e68108771f7629768` is context, not a new proof input for the local algebra. This review independently checks the eighth-power and fourth-power recurrences, minimization over round counts, half-drop prefix bound, halving schedule and local old-hub coefficient normalization.

Only this assigned review is written. Symbolic verification only: zero numerical/search diagnostic time, literature queries, seeds, mathematical experiment scripts, delegates, shared source or manuscript edits, compilation, commits or publication. Hashing and whitespace checking are metadata work. Current canonical guidance was reread; no matching graph-research adapter is present.

## 1. Literal eighth-power growth and the minimum certified expression

With h_*>1, c'<=1 and the literal fixed-round choices, H_*>=h_* gives p_*>=h_*^2/2 and hence C_E>=h_*^2/2. Therefore

    A=G^4>=10^24 C_E^4>=10^24 h_*^8/16,
    C_new>=C_Esqrt(A)>=10^12 C_E^3
                                  >=10^12 h_*^6/8.

The fixed prefactors exceed one, so both relaxed power inequalities are valid. They are statements about the chosen upper-bound coefficients themselves; no true graph hub count is asserted to grow by these powers.

Induction gives h_j>=h_0^(8^j). For j>=1,

    log C_j>=6log h_(j-1)
             >=6*8^(j-1)log h_0
              =(3/4)8^j log h_0.

Let a=log(8)/log(12). Then 0<a<1 and 1-a=log(3/2)/log(12). For L=log F>=1 and j>=1, if 8^j>=L^a, the coefficient term gives the claimed lower bound. Otherwise j<log L/log12, so (2/3)^j>L^(-(1-a)) and delta_j L>L^a/9. At j=0, L/9>=L^a/9 and C_0>=1. Thus c=min((3/4)log h_0,1/9)>0 proves the inequality for every nonnegative integer j.

Taking an infimum over this literal family of certified correction expressions cannot remove that lower bound. Since exp(c(log F)^a) eventually exceeds every fixed power of log F, merely optimizing the round count in these unchanged constants cannot certify a polylogarithmic or bounded multiplier. This does not say the graph deficit is at least that large, or exclude a sharper analysis, new coefficient choices, or the later strict-slack interface.

## 2. Half-drop preliminary lemma

At current exponent a_i>=b, the original cost is at most 3ell F^(-1/3)+C_EF^a_i. A decrease at most d/2, including the last clipped step, gives normalized forcing exponent at most -d/2. Also every next exponent is at least b=1/3+2d, so its multiplier increment is at most u=839808F^(-2d).

The two new gates give N'u<=1 and N'F^(-d/2)<=1. Thus every valid preliminary prefix has amplification at most exp(1)<3 and total unamplified forcing at most J_*. Starting from L<=36 gives exactly L<3(36+J_*), independent of N'. The stated final-mass gate is still needed to turn these valid-prefix estimates into a chronological retained-mass induction; the source retains that obligation.

The second gate also licenses the next tail cutoffs, since their multipliers above the natural one-third scale are at least F^(2d). Both added powers are positive for fixed d. The argument does not insert d=0 or obtain an endpoint by taking a limit. It removes the rough 2^N coefficient but does not alter the literal graph-payment lower bounds in Section 1.

## 3. Geometric late schedule

With A=(100G)^2, halving while s>2A leaves every intermediate next multiplier above A. The final appended step, if needed, also lands at A; the case of no step is immediate. All changes decrease the cutoff, and A exceeds 288 for the inherited G>=10^6.

The reverse halving series has reciprocal sum at most 2/A, with the appended step contributing at most 1/A. On each halving step the forcing ratio is sqrt(2)/sqrt(s_next); its reverse series contributes at most sqrt(2)/[(1-1/sqrt(2))sqrt(A)]. The final step contributes at most sqrt(2)/sqrt(A). Their exact combined coefficient is

    sqrt(2)/(1-1/sqrt(2))+sqrt(2)=2+3sqrt(2)<7.

Thus total weighted forcing is below 7G/sqrt(A)=7/100<1, and amplification is at most exp(3G/A)<3. Every valid late prefix consequently satisfies L<3(L_pre+1). The entry condition F^(2d)>=A is exactly the requirement that its initial multiplier be at least A; the original stronger entry gate need not be retained for this local alternative. The separately required mass induction still uses the new finite prefix constant.

If the old literal graph-payment coefficients remain, C_E>=h_*^2/2 and G>=10^6C_E imply

    A=(100G)^2>=10^16 h_*^4/4,
    C_new>=C_Esqrt(A)>=10^8 h_*^4/4.

Both dominate h_*^4. Therefore the analogous certificate-expression minimization uses growth 4^j and exponent decay (2/3)^j, giving a=log(4)/log(6). This is again a limitation of those literal coefficient choices, not a graph-theoretic lower bound or globally integrated theorem.

## 4. Local removal of direct old-hub coefficient feedback

In the original two-thirds outer setup, the new count exponent is b=1/3+4delta/3 and the old hub exponent is 1/3+delta. Their difference is delta/3=d/2. The added gate F^(delta/3)>=h_* therefore bounds the old-hub contribution by F^b. It is exactly equivalent to F^(d/2)>=h_*.

With the modified T choice, T^(3/2)>=128z_o sqrt(t_o), so 32z_o sqrt(t_o/T)<=T/4. Since T>=64, H_*=1+32z_o sqrt(t_o/T)<=T/2. The same distinct-vertex surplus count then proves the stated h(B_low)<=H_*F^b. Also B_low=TF^b>=64h_old, which is stronger than the required factor four. T>=2d_o retains the old loaded-support separation.

Consequently H_* need no longer dominate the old h_*, so the premises of the earlier power-feedback obstruction fail for these modified constants. This is a legitimate shift into an explicit finite mass condition, not deletion of an actual graph contribution. The adaptive cross-volume gate still depends on the old hub coefficient and is explicitly retained. Normalizing its added gate gives d log F>=2log h_*, as stated.

No complete uniform recurrence for the remaining old surplus/threshold/support coefficients is proved in this local note. Its refusal to infer a logarithmic or bounded endpoint from these observations alone is correct. The later full strict-slack proof supplies additional gates and a changed exponent ratio; its acceptance does not make the historical local limitation false.

## Receipt and preserved meaning

All claims pass in their stated local or literal-certificate scope. No graph lower bound, global optimality statement, universal endpoint obstruction, or new all-graph theorem is inferred. The useful negative evidence is precisely that unchanged literal coefficient choices obstruct a better certificate even after round optimization, while specific schedule and coefficient losses can be removed by separately paid finite gates.

Only this owned review was written; exact source was rehashed unchanged and whitespace validation completed. Runtime testing and recovery are not exercised. Independent acceptance applies to this exact artifact, and any source change requires renewed review.
