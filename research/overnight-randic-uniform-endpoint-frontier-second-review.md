# Second independent audit of the quantitative outer-constant envelope

Reviewed 2026-11-28. Verdict: **PASS for the stated explicit subpolynomial correction**.

Exact reviewed source: `overnight-randic-uniform-endpoint-frontier.md`, SHA-256 `acc00534841a76054250b9d26b07f70d3c4fe6ec15bc7a9e68108771f7629768`.

No mathematical correction is required. The source proves an absolute C such that

    R>=K_*F^(2/3)-F^(1/3)exp(C[log(2+F)]^alpha),
    alpha=log(16)/log(24) in (0,1).

The multiplier is unbounded. This verdict does not establish a uniform one-third remainder, a polylogarithmic multiplier, optimality, historical novelty, or external expert refereeing.

## Independence, scope and finite input

This reviewer did not author the quantitative source or its repeated-improvement input. The input is the exact fixed-round source `dcdd21484a71d04bb85c956bb7cd7c978dd55a5ed8fe40f9f60d11d01bb1284d`, independently audited in `d2f5349b3343210d3619b38c3ad1a1650cd29bc2805bbb9232e7e9d27410dc15`. The present audit reconstructs the uniform constant and threshold envelope, rather than treating the earlier fixed-epsilon verdict as permission to choose rounds depending on F.

The reviewer authored an earlier all-hub input; its separate independent acceptance remains the boundary recorded in the fixed-round source. This is not counted as another independent audit of that authored input.

Only this assigned second review is written. Symbolic checking only: numerical/search diagnostic time zero, queries zero, seed none, no delegates, shared source or manuscript edits, compilation, commit, publication or contact. Metadata hashes and whitespace checks are not mathematical experiments.

## 1. Envelope state and permissible choices

The base four-ninths structural interface and its large-F terminal component coefficient have fixed finite constants and threshold. Hence a fixed W_0>=1000 can bound all initial logarithms, delta_0 log S_0 and 1/delta_1 as stated. The source carries the actual large-F coefficient for deficit and slack, not an all-mass coefficient enlarged by a power of S_j. The latter is unnecessary for the next structural interface. Keeping those coefficients separate is valid because the accepted finite proof separately establishes the terminal slack and the numerical all-mass extension.

The normalizations t_j,d_j>=1 do not require changing an existing graph partition: in this actual chain, the generated threshold multiplier is already at least 64 and the support multiplier is A>=1, including at the base. The remaining normalizations can be achieved by increasing upper bounds, decreasing c_j, or increasing S_j before W_0 is fixed. In particular 0<c_j<=1 is preserved when it halves. A hypothetical arbitrary increase of an already fixed t_j would change its partition; no such change is needed here.

For the one-step estimates, the multiplier T is explicitly chosen to be the smallest permitted maximum. This is an authorized choice in the fixed-round proof. The envelope would not apply to arbitrary additional enlargements of T, and the source does not make that assertion.

## 2. Reconstructing every propagated constant

Suppose the old envelope holds at W>=1000, with d=2delta/3 and 1/d<=W. For the z,t term in T,

    log[(128z_j sqrt(t_j))^(2/3)]
      <=W+(2/3)log(128).

The other choices are bounded by exp(W) times fixed factors. Thus T<=exp(1.1W). Since H<=T/2 and 1/c'=2/c_j, the same bound holds for H and 1/c'.

The paired allowance coefficient p=H^2/(2sqrt(c')) consequently has log at most 2.75W. The fixed C_D, the term 4sqrt(T), and their sums fit below exp(3W), proving C_E<=exp(3W). Fixed multipliers 10^6 and 279936, and the factor from 1+C_E, fit within the next 0.1W margin. Therefore G,J_*<=exp(3.1W) and A=G^4<=exp(12.4W).

The preliminary count is

    N=ceil(1/(3d)-3)<=1/(3d)<=W/3.

This inequality includes the ceiling and final clipped exponent step; it is not an asymptotic replacement of N. Thus log(2^N)<=W/3 because log 2<1. Also 36+J_*<=exp(3.2W), giving L_pre<=exp(3.6W). The fixed factor and sum in L_final=3(L_pre+3) give exp(3.7W).

The term C_Esqrt(A) is at most exp(9.2W), and adding 3L_final gives C_new<=exp(9.3W). This is the actual large-F component coefficient needed by the next interface.

For the general row coefficient,

    C_rest<=1+11664/sqrt(c')+4sqrt(2).

The nonconstant part has log at most 0.55W plus log(11664). The remaining fixed terms fit in the spare 0.05W margin, so C_rest<=exp(0.6W). Consequently:

- A+2C_rest C_new<=exp(12.5W);
- 4C_new+16sqrt(AT)<=exp(9.4W);
- 5832C_new<=exp(9.4W).

The new support multiplier is A, threshold multiplier T, reciprocal cross coefficient 1/c', and core coefficient C_new. They and the three bounds above are all at most exp(13W). Thus the table covers every regenerated interface constant and the actual terminal core coefficient. In particular the changing lower-cross coefficient is never reset to its base value.

These estimates use only elementary inequalities, fixed factors and W>=1000. The decimal exponents are exact rational margins, not fitted numerical data.

## 3. Reconstructing every threshold contribution

The new threshold can be chosen as the maximum of the old threshold, one, and the inverse positive powers of all gates in the accepted fixed-round proof. Taking a maximum means normalized logarithms are maximized, not summed. The audit confirms the following entries.

The inherited threshold contributes

    d log S_j=(2/3)delta log S_j<=(2/3)W.

The gate F^d>=T/t_j contributes at most 1.1W because t_j>=1. The current positivity gate F^d>=9216 contributes log(9216)<0.1W. The preliminary multiplier and tail gate F^(2d)>=839808 contributes half log(839808)<0.1W. The late starting-range gate F^d>=A contributes at most 12.4W.

For the other gates, monotonicity on the stated delta interval gives the exact ratio bounds

    d/(1/3-delta)<=1/3,
    d/(1/3-delta+d)<=1/4,
    d/(1/3-d)<=2/7,
    d/(2/3-4d)<=1/5.

Their respective right-hand logarithms are bounded by:

- log(4k_j/c_j)<=2.1W;
- log(4h_j(T+64)/c_j)<=3.3W;
- log(2L_final)<=3.8W;
- log(H^2/c')<=3.3W.

Multiplying gives the source's contributions at most W, W, 2W and W. These are loose valid bounds, including the endpoint delta=1/9. If a gate's right side is below one, replacing its threshold by one is valid.

No omitted additional large-F gate was found. In particular:

- D_old<B_low and B_low>=4h_old follow from the chosen T and F>=1;
- B_low<=B_old is precisely the displayed T/t_j gate;
- both above- and below-old-threshold cross counts are covered by the two cross gates;
- every preliminary step and its clipped last decrease are covered by N, the paid 2^N factor and F^(2d)>=839808;
- the current eta coefficient follows directly from B(D)>=64D;
- current r/rho positivity is F^d>=9216;
- every original-mass prefix is licensed by the final-loss gate;
- the regenerated lambda and all-hub application are licensed by the final h^2/c gate.

The old threshold includes all requirements of its own previously constructed interface. All current threshold exponents are strictly positive. Therefore d log S_new<=13W is a legitimate finite threshold choice, rather than a statement with an unspecified round-dependent constant.

Both this and the constant envelope are preserved by W_new=16W. The inverse-exponent condition is also preserved because 1/delta_(j+2)=3/(2d)<=1.5W<16W. Induction proves all three envelope assertions simultaneously for every finite integer j.

## 4. Uniform round bounds before selecting k(F)

Using delta_j=(2/3)^j/9, the proved induction gives the actual uniform inequalities

    C_j<=exp(W_0 16^j),
    log S_j<=W_j/delta_j=9W_0 24^j.

These concern the large-F proof's constants and thresholds. No optional bounded-mass extension is propagated through the interface. The inequalities hold for every integer j before any graph-dependent round count is selected.

For F>=exp(9W_0), define X=log(F)/(9W_0)>=1 and k=floor(log(X)/log(24)). Then 24^k<=X, so log S_k<=log F. Thus the actual k-th finite proof, including every inherited earlier threshold, applies to this graph.

Let alpha=log(16)/log(24) and gamma=1-alpha=log(3/2)/log(24). Both lie strictly between zero and one. From the floor choice,

    16^k<=X^alpha,
    24^k>X/24,
    (2/3)^k=(24^k)^(-gamma)
                       <=(3/2)X^(-gamma).

Consequently

    log C_k+delta_k log F
      <=W_0X^alpha+(3/2)W_0X^(1-gamma)
       =(5/2)W_0X^alpha.

This is exactly the logarithm of the correction multiplier above F^(1/3). The choice k(F) is now justified by an already proved uniform envelope, rather than by taking a limit in constants from a fixed-epsilon theorem.

## 5. Bounded masses and interpretation

Taking C=10W_0 dominates the large-F logarithmic multiplier with [log(2+F)]^alpha. For 0<F<exp(9W_0),

    log(K_*F^(1/3))<log 3+3W_0,

whereas

    C[log(2+F)]^alpha>=5W_0.

The latter follows from log 2>=1/2 and 0<alpha<1. Since W_0>=1000, the comparison is strict and R>=0 covers this entire interval. F=0 and above-leading graphs are immediate. Thus bounded masses do not require feedback of any large all-mass coefficient into the interface.

The resulting error is F^(1/3+O((log F)^(-gamma))) and implies every fixed positive-epsilon estimate. Because alpha is positive, its multiplier grows faster than any fixed power of log F; because alpha<1, it remains subpolynomial in F. Neither observation gives a bounded multiplier or a polylogarithmic endpoint. The source states these limits correctly and makes no optimality or priority assertion.

## Delivery receipt

Correctness, scope discipline, evidence strength, policy compliance, collision avoidance, privacy and truthful reporting pass for this bounded exact-source audit. Only the assigned review is written. Numerical/search diagnostic time and literature queries are zero; no delegates, shared edits, compilation, commit or publication occurred. Current canonical guidance and shared engineering/quality references were reread; no matching graph-research adapter is present. Runtime validation and recovery are not exercised.

The PASS applies to the exact controlled-constant quantitative continuation and its stated independently accepted finite inputs. It does not certify an endpoint or historical novelty. Any source change requires renewed exact-artifact review.
