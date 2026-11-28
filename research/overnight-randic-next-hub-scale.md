# All-hub control from reserved original cross index

Written 2026-11-28. Candidate finite lemmas requiring independent exact-source audit. The new conclusion is an all-hub count bounded by the actual full-leading slack, without a factor F^(2/3)/B. A separate mixed K/Z count admits lower thresholds without assuming the new threshold exceeds twice the old hub count. These are finite symbolic results; no new universal remainder exponent or historical novelty is claimed here.

## Dependencies and notation

The reciprocal-moment source is `overnight-randic-reciprocal-moments.md`, SHA-256 `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`. The weighted row source is `overnight-randic-weighted-row-frontier.md`, SHA-256 `f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`. The original hub payment source is `overnight-randic-top-hub-payment.md`, SHA-256 `6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8`. Their separate audit status is maintained by the integrator.

Use original degrees and the sources' definitions: H={d>B}, N=V minus H, h=|H|, c=e(H,N)>0, e=e(H), a_u=d_N(u), p_u=d_H(u), c_v=d_H(v), q_v=d_N(v). A feasible matching of mass f>0 supported on original degrees at most 1<=D<B gives loads ell_v in [0,1]. Write

    C_u=sum_(v adjacent u)ell_v,
    K=c-sum_u C_u,
    X_tilde=sum_cross 1/sqrt(d_u c_v),
    lambda=sqrt(c/(c+2e)), g_sp=c-||M||_2^2,
    P=(e/sqrt(c)-R_HH)_+,
    Y=c+sum_v ell_v q_v, L=sqrt(DB),
    beta=1-rho>0, a=1-4eta>=0,
    E=R+epsilon_0+P+2L/beta-K_*f^(2/3).

The reciprocal source supplies both the precompletion paid ledger

    R+epsilon_0>=f^2/T_m+a g+X_tilde+R_HH+beta Z,       (1)

and the full-leading debt estimate

    E>=a g+2f^2(J+K)/Y^2+lambda g_sp/(2sqrt(c))>=0.    (2)

In particular K<=E Y^2/(2f^2) and g_sp<=2sqrt(c)E/lambda. No retained relative leading-factor loss is introduced below.

## 1. Reserve all cross index outside the loaded top rows

Let k be the largest cross degree of a positive-load column, taking k=0 when there is no loaded cross column. Select I to be k rows with greatest C_u. Then k<=max(0,floor(D)-1), and the weighted row lemma gives

    sum_(u outside I)C_u<=g_sp.

Put C_I=sum_(u in I)C_u and Q_I=c-C_I. Thus

    0<=Q_I=K+sum_(u outside I)C_u<=K+g_sp.          (3)

Define the original-degree, loaded cross payment only on I by

    X_IL=sum_(u in I,v adjacent u)ell_v/sqrt(d_u c_v),
    X_rest=X_tilde-X_IL>=0.

The remainder includes the entire modified cross contribution of every row outside I, as well as the unloaded fractions on I. No hub degree is replaced by its cross degree.

Weighted reciprocal Cauchy gives

    X_IL >= C_I^2 / sum_(u in I,v adjacent u)ell_v sqrt(d_u c_v).

For C_I=0 the ensuing lower bound X_IL>=0 is immediate, so the displayed quotient is used only when its denominator is positive. To bound that denominator, take x_u=1_I(u)sqrt(d_u) and y_v=ell_v sqrt(c_v). The cross matrix M has operator norm at most sqrt(c), while

    ||x||^2<=c+2e, ||y||^2=sum_v ell_v^2 c_v<=c.

It follows that

    x^T M y<=c sqrt(c+2e),
    X_IL>=lambda sqrt(c)(C_I/c)^2
         >=lambda sqrt(c)-2lambda Q_I/sqrt(c).    (4)

The last inequality uses (1-t)^2>=1-2t for 0<=t<=1. Because 1-lambda<=e/c, the original hub credit satisfies

    lambda sqrt(c)+R_HH>=sqrt(c)-P.

Hence, weakening lambda<=1 only in the subtraction,

    X_IL+R_HH>=sqrt(c)-P-2Q_I/sqrt(c).            (5)

Insert (5), with X_rest retained, into (1). Repeat exactly the reciprocal source's surplus completion and scalar minimization. This yields

    E>=a g+2f^2(J+K)/Y^2+X_rest-2Q_I/sqrt(c).

Dropping its other nonnegative debts, and then using (2)-(3), proves

    X_rest<=E+2(K+g_sp)/sqrt(c)
           <=C_rest E,
    C_rest=1+Y^2/(f^2 sqrt(c))+4/lambda.           (6)

Equations (2) and (6) are simultaneous inequalities about the same actual slack. Applying the upper bounds for K and g_sp as allowances in (6) does not retain either as an additional positive credit. R_HH is used once in (5); Z is used with its already reduced coefficient beta once in the square completion.

## 2. All-hub count

Assume h<=B/2. For each threshold hub, simplicity and d_u>B imply

    a_u=d_u-p_u>B-h+1>=B/2>=h,
    d_u=a_u+p_u<=a_u+h<=2a_u.

Since c_v<=h for every cross column, each row's entire modified cross contribution satisfies

    X_tilde,u>=a_u/sqrt(d_u h)
              >=sqrt(a_u/(2h))
              >=(1/2)sqrt(B/h).

Here c>0 ensures h>0. Every row outside I is included wholly in X_rest, so

    h-k<=2sqrt(h/B)X_rest
         <=sqrt(2) C_rest E.                     (7)

No minimum-row-volume conversion of K is needed in this step. This is stronger than the earlier volume conversion h<=k+2(K+g_sp)/B when sqrt(c)/B is large.

For an explicit finite version, suppose additionally

    F>=1, f>=F/2, Y<=54F^(4/3),
    c>=F^(4/3)/24, lambda>=1/sqrt(2).

Then

    C_rest<=1+11664sqrt(24)+4sqrt(2)<60000,
    h<=k+120000E<=D+120000E.                     (8)

All hypotheses, especially h<=B/2 and c's lower bound, must already be established. The lemma does not supply them by circular bootstrap.

The independently audited four-ninths schedule at exact source SHA-256 `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12` ends with D=O(F^(1/3)), B=Theta(F^(5/9)), E=O(F^(4/9)) and the required graph bounds. Conditional on those audited inputs, (8) sharpens its terminal graph count to h=O(F^(4/9)), from the earlier O(F^(5/9)). This consequence improves an intermediate structural estimate; it does not by itself change the universal four-ninths deficit theorem.

## 3. A mixed K/Z threshold transfer with no new B>=2h assumption

Take old B_0 and a lower B_1 with D_old<B_1<=B_0, retaining the old witness. Every newly admitted hub v with B_1<d_v<=B_0 has old load zero. Let c_0(v), q_0(v), K_0, Z_0 refer to the old partition. Divide new vertices into two disjoint classes.

If c_0(v)>d_v/2, its individual old K_0 contribution is c_0(v)>B_1/2. Their number is at most 2K_0/B_1.

Otherwise q_0(v)>=d_v/2. The exact old surplus summand is

    Z_0,v=q_0(v)^2/[2sqrt(B_0 d_v)(sqrt(d_v)+sqrt(c_0(v)))^2]
          >=sqrt(d_v)/(32sqrt(B_0))
          >sqrt(B_1)/(32sqrt(B_0)).

Their number is at most 32Z_0 sqrt(B_0/B_1). Consequently

    h_1<=h_0+2K_0/B_1+32Z_0 sqrt(B_0/B_1).        (9)

This requires neither B_1>=2h_0 nor h_1<=B_1/2. Such a relation, if needed later, must be proved from (9) or another argument. The count charges disjoint classes to existing K_0 and Z_0; it introduces no new paid surplus credit.

For scale bookkeeping, the reciprocal ledger also gives a useful Z bound. Its same completion uses S<=sqrt(8LYZ), so

    E>=beta Z+2L/beta-sqrt(8LZ)
      =(sqrt(beta Z)-sqrt(2L/beta))^2.

Therefore

    Z<=2E/beta+4L/beta^2,

and if beta>=1/2, Z<=4E+16L. This only upper-bounds the same old Z; it does not restore the fraction rho Z already spent.

At a terminal four-ninths state, E_0,L_0=O(F^(4/9)) and K_0=O(F^(10/9)). For a proposed B_1=Theta(F^b), (9) gives terms with powers

    h_0: 4/9,
    K_0/B_1: 10/9-b,
    Z_0 sqrt(B_0/B_1): 13/18-b/2.

The crude K term still fails to prove h_1=o(B_1) below b=5/9. The improved old-hub count alone therefore does not justify a lower threshold or a new exponent. More control of the newly admitted high-cross-degree zero-load columns, or another threshold-transfer argument, is needed.

## Work receipt and delivery boundary

Only this assigned note was written. Symbolic derivations only: numerical/search diagnostic time zero, literature queries zero, no seed, no delegates, no stable source edits, no manuscript edits, no compilation, no commit and no publication. Exact-source independent review is required before promoting (6)-(9). The integrator owns all theorem and manuscript changes. The useful output is the finite all-hub improvement (8), the unconditional threshold-transfer count (9), and the explicit remaining K obstruction. No new universal exponent or literature priority follows from this note.
