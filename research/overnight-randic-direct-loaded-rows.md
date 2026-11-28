# Direct loaded-row payment bounds every hub without rectangle rounding

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite
lemmas, pending independent exact-artifact audit.** The proposed direct
loaded-row argument is valid. Using actual partial matching loads gives
an exact cross-volume defect, rather than merely an upper bound through
the unweighted loaded set. The resulting absorption avoids a spectral
rectangle, a positive lower bound on c, and the stronger preliminary
mass-loss hypothesis of the earlier joint-incidence specialization.

Only this assigned note was written. Numerical/search experiment time
zero, queries zero, seeds none. No numerics, scripts, delegates, core
edits, source edits, publication or commit. The 20-minute limit is a
bound, not a claimed duration. No new universal exponent is asserted
without a separately reviewed continuation. Historical novelty is
unassessed.

## Sources and exact finite inputs

The accepted joint source was reread and its hash checked:

    overnight-randic-joint-incidence.md
    65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17

The positive-surplus input was also hash-checked:

    overnight-randic-remainder-frontier.md
    e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f

Use original degrees throughout. Let 1<=D<B, H={d>B},
N=V minus H, h=|H|, L={d<=D}, and c=e(H,N). A retained
feasible fractional matching supported in L has mass f>0 and loads
ell_v in [0,1], with loads zero outside L. Define

    delta=h/B<1, eta=sqrt(D/B)<1,
    A_0=1-eta, kappa=sqrt(1-delta), L_0=sqrt(DB),
    U=sum_e z_e/sqrt(d_ud_v), T=sum_e z_e sqrt(d_ud_v),
    S=sum_v ell_v d_N(v), W=sum_v ell_v d_v, Y=c+S,
    C_load=sum_v ell_v d_H(v), K=c-C_load>=0,
    J=W-2T>=0, g=U-f^2/T>=0.

Let R_B be the ordinary Randić index of the bipartite cross graph.
The original paid inputs give

    R>=A_0U+kappa R_B+Z,
    Z>=S^2/(8L_0Y),
    Y-(J+K)=2T>0.

Consequently, for

    E_0=R+2kappa^2L_0
          -K_* A_0^(1/3)kappa^(2/3)f^(2/3),
    K_*=3/2^(1/3),

the retained-debt inequality gives

    E_0>=0,
    K<=E_0Y^2/(2A_0f^2),
    R_B<=R/kappa.                                  (1)

For clarity, the K estimate follows by retaining J+K rather than
J in U>=g+2f^2/[Y-(J+K)]. The same scalar square completion
as in the accepted input then gives
E_0>=A_0g+2A_0f^2(J+K)/Y^2. Its proof uses the classical
bipartite estimate R_B>=sqrt(c), with the empty c=0 case allowed.
No spectral-gap or rectangle-rounding statement is needed in (1).

## 1. Every-row inequality with actual partial loads

For a hub u write a_u=d_N(u). Define its loaded cross incidence
with the actual loads, rather than a zero-one surrogate:

    C_u=sum_(v in N(u) intersect N) ell_v,
    k_u=a_u-C_u>=0.

Then sum_u C_u=C_load and sum_u k_u=K exactly. Every cross edge
whose nonhub endpoint has positive load has d_H(v)<=d_v<=D.
Since ell_v<=1, the entire cross index therefore satisfies

    R_B>=sum_cross ell_v/sqrt(a_u d_H(v))
       >=sum_(u in H) C_u/sqrt(a_u D).             (2)

Edges at zero load contribute zero in the first sum. On an actual
cross edge its cross degrees are positive, so no zero denominator
is introduced. Suppose a>0 is a lower bound on every a_u. For
h>0, (2) gives

    R_B>=D^(-1/2) sum_u [sqrt(a_u)-k_u/sqrt(a_u)]
       >=h sqrt(a/D)-K/sqrt(aD).

Rearranging proves the finite all-row lemma

    h<=R_B sqrt(D/a)+K/a.                          (3)

If h=0 the conclusion is trivial, with R_B=K=0. In particular
every threshold hub has

    a_u=d_u-d_H(u)>B-h+1.

Whenever h<=B/2, one may take a=B/2 in (3), obtaining

    h<=R_B sqrt(2D/B)+2K/B
      <=(R/kappa)sqrt(2D/B)
                              +E_0Y^2/(A_0f^2B). (4)

All hubs are counted, including rows with no loaded neighbors.
For such a row C_u=0 and k_u=a_u: its whole cross incidence is
paid by K. There is no need to discard it or locate a rectangle.

The unweighted proposal also works: if r_u=e({u},L), then
sum_u(a_u-r_u)<=K, because each loaded vertex has load at most
one. Using C_u instead pays partial loads exactly and proves (3)
directly without first replacing them by that weaker inequality.

## 2. Explicit absorption under weaker finite hypotheses

Let M>=400 be any fixed real constant; in particular the earlier
choice M_0=10^8 is allowed. Assume

    F>=1, R<=K_*F^(2/3),
    D=F^(1/3)s, 1<=s<=F^(1/6), B=MF^(2/3),
    f>=F/2, ell=F-f.                              (5)

The retained matching must exist; this finite lemma does not supply
it for free. Unlike the rectangle specialization, it requires neither
F>=M^30 nor ell<=F/M^2.

The elementary bound m<=2R^2 implies m<=18F^(4/3). Thus

    delta=h/B<=2m/B^2<=36/M^2<1/2,
    eta=M^(-1/2)F^(-1/6)sqrt(s)
        <=M^(-1/2)F^(-1/12)<=M^(-1/2)<1/2.

Hence h<=B/2, kappa>=1/sqrt(2), A_0>=1/2, and D<B.
Also Y<=3m<=54F^(4/3), so (1) yields

    K<=11664F^(2/3)E_0.

Using R_B<=R/kappa<=3sqrt(2)F^(2/3) in (4) proves

    h<=6F^(1/2)sqrt(s/M)+(23328/M)E_0.             (6)

The number 23328 is 2*11664. The estimate does not require c>0;
if c=0, coarse delta<1/2 forces h=0, consistently with (3)-(6).

Put T_s=F^(1/2)sqrt(s) just for the next scalar displays. The exact
E_0 definition and the usual positive-factor loss inequality give,
using R<=K_*F^(2/3),

    E_0<=3ell F^(-1/3)
                +3F^(2/3)(eta+delta)+2L_0.

Since B=MF^(2/3), substituting (6) gives

    3F^(2/3)delta=3h/M
       <=18M^(-3/2)T_s+(69984/M^2)E_0.

Consequently the precise finite absorbed estimate is

    (1-69984/M^2)E_0
      <=3ell F^(-1/3)
             +(3/sqrt(M)+2sqrt(M)+18/M^(3/2))T_s. (7)

For M>=400, 69984/M^2<1/2. Moreover
3/sqrt(M)+2sqrt(M)+18/M^(3/2)<=5sqrt(M): after division
by sqrt(M), this is 3/M+18/M^2<=3, valid for M>=3.
It follows that

    0<=E_0<=6ell F^(-1/3)
                           +10sqrt(M)T_s.         (8)

Thus the same coarse absorption estimate as the earlier
joint-incidence source holds with fewer preliminary hypotheses
and without spectral rectangle rounding.

## 3. Direct finite estimate for the actual deficit

The upper slack bound (8) alone is not a deficit bound. Define
Def=K_*F^(2/3)-R>=0 under (5). Rearranging the exact slack
definition, and bounding its positive-factor loss, gives

    Def<=3ell F^(-1/3)
               +3F^(2/3)(eta+delta)+2L_0-E_0.

Use (6) again but retain the negative slack. The result is

    Def<=3ell F^(-1/3)
       +(3/sqrt(M)+2sqrt(M)+18/M^(3/2))T_s
                              -(1-69984/M^2)E_0.

The last term is nonpositive, since E_0>=0 and M>=400.
Therefore the finite conclusion is

    Def<=3ell F^(-1/3)+5sqrt(M)F^(1/2)sqrt(s).     (9)

This is conditional on the actual retained matching and its cutoff;
no accumulated-loss schedule is silently added to its hypotheses.

## 4. Comparison with the earlier joint-incidence proof

At B=M_0F^(2/3), source 65234899 bounds

    h<=2D+(23424/M_0)E_0,

after spectral rounding and an initial epsilon/c smallness check.
Its resulting slack-feedback coefficient is 70272/M_0^2. The
direct row argument instead gives (6), with feedback coefficient
69984/M_0^2. It avoids the extra 48 in the earlier rectangle-error
coefficient 11712=11664+48.

The direct first term 6F^(1/2)sqrt(s/M_0) need not be smaller
than 2D; thus (6) does not pointwise dominate that structural hub
bound. It nevertheless has exactly the right scale to be absorbed
with L_0=sqrt(M_0)F^(1/2)sqrt(s), as (7) shows. The older
rectangle lemmas retain separate structural information and are
not disproved or replaced in that role.

The simplification for remainder payment is substantial: no c lower
bound, no edit-error ratio, no rectangle, no large-F preliminary
smallness, and no ell<=F/M_0^2 preliminary loss condition is used.
The classical bipartite estimate and the original positive-surplus
and cross-load debts remain genuine inputs. This is not a proof
that those ingredients are novel.

## Validation and stopping boundary

Self-review checked the actual weighted partial loads, all rows
including unloaded ones, every inequality direction in (2)-(4),
the h=0 and c=0 conventions, the coarse delta and eta hypotheses,
the coefficients 11664, 23328 and 69984, the weaker M>=400 and
F>=1 conditions, and retention of the net negative slack in (9).

New finite deliverables are (3)-(4) and the conditional absorption
(6)-(9). They require independent exact-artifact audit before use.
A multiple-restriction continuation can consider these as a simpler
replacement input, but this note does not reprove such a schedule,
promote a new universal exponent, or infer a universal one-third
correction. No full-graph classification or historical novelty is
claimed. The bounded exploration stops at the explicit finite lemma.
