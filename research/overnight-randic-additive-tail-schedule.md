# An additive-exception finite schedule gives a conditional four-ninths remainder

Written 2026-11-28. **Candidate conditional theorem, pending independent exact-artifact audits of this note and the new reciprocal-moment input:** there is an absolute constant C such that

    R>=[3/2^(1/3)]F^(2/3)-C F^(4/9)                    (1)

for every finite simple graph.

The old natural-cutoff matching is used only as an independent structural witness for the hub partition. A separate restriction of an original optimum starts at the larger cutoff `F^(5/9)`, losing only order `F^(7/9)` mass. No previously deleted mass is restored or renamed. A finite two-thirds-power schedule keeps all losses from this new original optimum within that budget at every prefix.

This is not promoted before the reciprocal-moment source and this continuation pass independent exact-source review. Historical novelty and optimality are unassessed. The known necessary correction order remains one-third.

## Inputs, scope and work

Exact input sources:

- NEW CONDITIONAL reciprocal-moment certificate, `overnight-randic-reciprocal-moments.md`, SHA-256 `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`.
- Accepted old finite schedule and witness, `overnight-randic-half-remainder.md`, SHA-256 `17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`.
- Accepted old joint bounds, `overnight-randic-joint-incidence.md`, SHA-256 `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`.
- Old explicit-surplus downward count, `overnight-randic-lower-hub-threshold.md`, SHA-256 `beb32da75e23fc2ad51016a2e98c820977024bb273476bf8154f10ae2588da95`, independently audited in the immediately preceding campaign work.
- Original hub paired credit, `overnight-randic-top-hub-payment.md`, SHA-256 `6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8`.

The reciprocal-moment source was directly read and hash-checked before writing. Its precise finite debt is restated below. Accepted earlier sources were directly read and audited in this agent's preceding assignments. No qualitative stability rate is used.

Plan: establish a fixed graph partition from an independent old witness; initialize a fresh cumulative-loss schedule; verify the conditional finite exception input uniformly; sum the recurrence over finite prefixes; bootstrap before every use; derive the actual deficit and extend one constant to all masses. All these symbolic steps are supplied below. Only this assigned note was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, parameter search, source/core edit, compilation, publication, commit, contact or delegate was used. Parent integration and external priority checks remain separate.

## 1. An old witness controls the graph, not the new retained mass

Put `K_*=3/2^(1/3)`. Restrict to `R<=K_*F^(2/3)`; the complement already exceeds the leading term. Then `m<=18F^(4/3)`.

Use the old fixed constants

    M=10^8, d_w=10^48, F_w=10^576, C_inc=11712.

For `F>=F_w`, the accepted old schedule supplies a retained matching at `D_w=d_wF^(1/3)` with loss at most `117F^(5/6)`. This witness may come from a different original optimum than the new schedule below. At `B_0=MF^(2/3)`, the accepted old joint/slack and surplus estimates give

    c_0>=F^(4/3)/12,
    K_0<=C_KF^(7/6), h_0<=C_HF^(1/2), Z_0<=C_ZF^(1/2), (2)

where one may take the explicit fixed constants

    C_Ew=702+10sqrt(M d_w),
    C_K=11664C_Ew,
    C_H=2d_w+(2C_inc/M)C_Ew,
    C_Z=2C_Ew+4sqrt(M d_w).

Here K_0 is the exact unloaded cross-volume defect for the OLD witness, and Z_0 is its old explicit surplus vertex sum. The conditions of the old joint input hold at `F_w`: its matching loss is below `F/M^2`, its cutoff multiplier is below `F^(1/6)`, and `F>=M^30`.

Choose a fixed real multiplier

    T>=max{64,2d_w,4C_H,(128C_Zsqrt(M))^(2/3)},
    B=TF^(5/9),
    H_*=C_H+32C_Zsqrt(M/T).

Then `H_*<=T/2`. Initially also require

    F^(1/9)>=2T/M,       F^(1/6)>=24C_K.               (3)

These ensure `D_w<B<=B_0/2` and `B>=2h_0`. The old surplus count charges every newly admitted hub, giving

    h(B)<=h_0+32Z_0sqrt(B_0/B)
         <=H_*F^(5/9)<=B/2.                           (4)

To preserve cross volume, keep the OLD witness's loads only for this argument. Its loaded vertices remain nonhubs, and their incidences to hubs can only increase as the threshold falls. Thus, with c the NEW graph cross count,

    c>=C_load,new>=C_load,old=c_0-K_0
       >=F^(4/3)/24>0.                                (5)

Edges becoming hub-internal have therefore been accounted for; c is not assumed equal to c_0. Also `c<=m<=18F^(4/3)`.

The actual original-hub paired allowance at this new threshold obeys

    P=(e(H)/sqrt(c)-R_HH)_+
      <=h(B)^2/(2sqrt(c))
      <=sqrt(6)H_*^2F^(4/9)<=3H_*^2F^(4/9).            (6)

This structural bound is independent of every matching in the new schedule. Old Z_0 has only bounded a graph parameter; it is never added to the new partition's surplus as an extra credit. No quadratic branch or threshold-continuity assumption is used.

## 2. Conditional full-leading finite input for any current matching

From now on keep this new partition at the fixed B. Start with an original optimum of mass F, possibly different from the old witness's optimum, and always restrict this same optimum by original endpoint degree. Let f be its current retained mass and `ell=F-f` its total original loss.

At a current cutoff use

    D=F^(1/3)s,       1<=s<=F^(2/9),       Q=4,
    eta=sqrt(D/B),    tau=T_m/f,
    T_m=sum_e z_e sqrt(d_ud_v),
    r=tau^2/(8D),     rho=8/r+1/4,
    epsilon_0=R_X/(2r)+4f/[sqrt(B)r^(3/2)].

R_X is the actual original cross index. Let Z be the NEW partition's positive surplus, and define its loaded volume Y, AM-GM debt J, unloaded cross defect K, Cauchy gap g and cross spectral gap g_sp as in the conditional source. Its exact adjusted slack is

    E=R+epsilon_0+P+2sqrt(DB)/(1-rho)-K_*f^(2/3).

The new input asserts, under `4eta<=1`, `rho<1` and `c>0`,

    E>=(1-4eta)g+2f^2(J+K)/Y^2
                           +lambda_H g_sp/(2sqrt(c))>=0. (7)

It consumes the declared rho fraction of this same Z, leaves coefficient one on the retained leading term, and spends R_HH only through P. These properties are mathematical inputs requiring independent acceptance, not newly assumed raw exception bounds.

## 3. Uniform positivity, additive costs and weighted tail

Assume for the current step only `f>=F/2`. Since `U<=R` and weighted Cauchy gives `T_m>=f^2/U`,

    tau>=f/R>=F^(1/3)/6,
    r>=F^(1/3)/(288s)>=F^(1/9)/288.

Require `F^(1/9)>=9216`. Then r is at least 32 and rho at most one-half. Across the whole cutoff range,

    eta=T^(-1/2)F^(-1/9)sqrt(s)<=T^(-1/2)<=1/8.

Here `sqrt(D/B)=T^(-1/2)F^(-1/9)sqrt(s)` uses `B=TF^(5/9)`. Thus `a=1-4eta>=1/2`, D is strictly below B, and the new finite certificate has every positivity hypothesis. In particular (5) supplies c positivity before use.

Bounding `R_X<=R<3F^(2/3)` and `f<=F` gives

    epsilon_0<=432sF^(1/3)
               +4(288s)^(3/2)T^(-1/2)F^(2/9).

Both terms are at most their displayed constant times `F^(4/9)sqrt(s)` because `s<=F^(2/9)`. Also `2sqrt(DB)/(1-rho)<=4sqrt(T)F^(4/9)sqrt(s)`. Together with (6), the definition of E gives

    0<=E<=3ell F^(-1/3)+C_EF^(4/9)sqrt(s),             (8)
    C_E=432+4*288^(3/2)/sqrt(T)+4sqrt(T)+3H_*^2.

The relative leading-factor estimate uses only `f<=F`; it does not discard any previously lost mass.

The exact matching moment identities remain `sum z b_e=J` and `sum z(a_e-tau)^2/a_e=tau^2g`. From (7), `E>=a[g+2f^2J/Y^2]`, since `a<=1`. The accepted finite tail split therefore gives retained mass above endpoint threshold M_next at most

    12EY^2/[a f^2 M_next],   provided M_next>=8tau.

This explicitly rederives compatibility with the NEW slack. With `Y<=3m<=54F^(4/3)`, `f>=F/2` and `a>=1/2`, its coefficient before division by M_next is at most `279936F^(2/3)`. Also `tau<=m/f<=36F^(1/3)`. Hence every next cutoff `M_next=F^(1/3)s_next` with `s_next>=288` is valid.

## 4. A fresh initialization and finite cumulative-loss recurrence

Initialize the NEW schedule directly from its original optimum at

    D_0=F^(5/9)=F^(1/3)s_0,       s_0=F^(2/9).

Counting original high-degree vertices removes mass at most

    ell_0<=2m/D_0<=36F^(7/9).                           (9)

This is a new restriction, not the old natural-cutoff matching with its larger loss relabeled. The old witness is no longer used to assert any value of f.

The current tail bound and (8) bound additional mass removed at the next cutoff by

    839808ell/s_next
       +279936C_E F^(7/9)sqrt(s)/s_next.

Set the fixed constants

    G=10^6(1+C_E),       A=G^4,
    L_loss=ell/F^(7/9).

Both recurrence coefficients are below G. Adding all earlier removed mass proves

    L_loss,next<=(1+G/s_next)L_loss+G sqrt(s)/s_next.     (10)

No previous restriction loss is reset or restored.

## 5. Finite schedule, uniform prefix bounds and bootstrap

Require `F>=A^9`, so `s_0>=A^2`. Repeatedly replace s by `s^(2/3)` while `s>A^(3/2)`, then append the final multiplier A. The number of steps is finite; the last intermediate value lies in `(A,A^(3/2)]`. Every current cutoff remains in `[1,F^(2/9)]` and every next multiplier exceeds 288.

For intermediate steps, `sqrt(s)/s_next=s_next^(-1/4)`. Reading backward gives exponents `(3/2)^j>=1+j/2`. Thus

    sum_intermediate 1/s_next<=1/(A-sqrt(A)),
    sum_intermediate sqrt(s)/s_next<=1/(G-sqrt(G)).

The final step contributes `1/A` and at most `1/G`. Consequently the whole schedule and every finite prefix satisfy

    sum 1/s_next<3/A,       G sum sqrt(s)/s_next<3.

Amplification of (10) is below `exp(3G/A)=exp(3/G^3)<3`. Starting from (9), each valid finite prefix therefore has

    L_loss<3(36+3)=117.                                (11)

Initialization has f at least F/2 because `F^(2/9)>=A^2>234`. Assuming that property before one step validates (7)-(10), and (11) then gives `ell_next<117F^(7/9)<F/2`. This finite induction justifies the property before every later invocation, including the terminal application. The same uniformly established r, rho, eta and tail conditions hold throughout. No final retained mass is assumed to justify an earlier step.

## 6. Actual deficit, finite threshold and all-mass extension

Rearranging the exact definition retains the negative slack:

    K_*F^(2/3)-R
      <=3ell F^(-1/3)+epsilon_0+P
                              +2sqrt(DB)/(1-rho)-E.

Drop only `-E<=0` and use the same finite cost bound. At final s=A, (11) proves

    R>=K_*F^(2/3)-[351+C_Esqrt(A)]F^(4/9).               (12)

A single explicit sufficient threshold for the above construction is

    F_* = max{F_w,1,A^9,(2T/M)^9,(24C_K)^6,9216^9}.

All constants and this threshold are absolute and finite. In particular every old-witness requirement, old-to-new count, c positivity, new cutoff range and prefix condition has been verified before use. If desired one may further enlarge F_* to obtain any extra uniform lambda_H lower bound, but the proof only needs its positivity and does not divide by it.

For `0<F<F_*`, `K_*F^(2/3)/F^(4/9)<3F_*^(2/9)`. Thus the absolute coefficient

    C=351+C_Esqrt(A)+3F_*^(2/9)

covers the bounded interval using `R>=0`, and also preserves (12) above it. The above-leading class already satisfies the inequality, and `F=0` is immediate. This completes the conditional all-graph assertion (1), without treating bounded mass as finitely many graph orders.

## 7. What changed and what remains unproved

The old relative matching-exception allowance and surplus had product `F^(2/3)D`, yielding a one-half separate-payment barrier. The new finite input changes that accounting: it charges an additive exception to the exact matching Cauchy gap and a stated fraction of the SAME surplus, preserving coefficient one on `f^(2/3)`. This does not contradict the earlier projection barrier.

The lower threshold here is chosen by the independently paid graph allowance P and the new surplus cost: `P=O(F^(1-beta))` and `sqrt(DB)=O(F^(1/6+beta/2))` balance at beta five-ninths, giving four-ninths. Neither P nor these envelope costs are graph-theoretic necessary lower remainders. No optimality of four-ninths or universal one-third result follows.

The old cutoff witness only bounds graph structure and does not provide free matching mass to the new schedule. This distinction is essential: its loss order five-sixths is too large for the new four-ninths conclusion. Fresh initialization, the cumulative-loss recurrence and the all-prefix induction supply the needed seven-ninths mass-loss bound separately.

Independent acceptance of the reciprocal-moment source and this exact continuation is still required. No novelty, external human refereeing, optimal constants, zero-error finite coefficient or full graph classification is claimed. Only this assigned note is delivered.
