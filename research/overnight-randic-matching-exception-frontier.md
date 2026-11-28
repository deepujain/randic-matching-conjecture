# An actual-neighbor matching exception retaining the old positive surplus

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite
identity and inequalities pending independent exact-artifact review.**
The coarse matching exception can be reduced using actual reciprocal
hub degrees while retaining the same positive surplus used in the
current remainder proof. The missing amount is paid by explicitly
nonnegative unused coefficients; no used coefficient is spent twice.
On the attributed sharp matching-core family the new exception has
order F^(1/3), whereas the old B-based exception has order F^(1/2).
No uniform improved exponent is proved here.

Only this assigned note was written. Queries zero; numerical/search
experiment time zero; seeds none. No numerics, scripts, delegates,
source/core edits, publication or commit. The 25-minute limit is a
bound, not a claimed duration. Historical novelty is unassessed.

## Inputs and conventions

The original used/unused ledger is in
`overnight-randic-hub-credit.md`, SHA-256
`0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`.
The retained positive surplus is in
`overnight-randic-remainder-frontier.md`, SHA-256
`e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.
The preceding hub-payment frontier only motivates the question;
its provisional new inequalities are not inputs to the identity below.

Let H={d>B}, N=V minus H, and let z be any feasible fractional
matching supported inside L={d<=D}, where 1<=D<B. Its mass is
f>0 and its endpoint loads are ell_v. For v in N put

    c_v=d_H(v), q_v=d_N(v), d_v=c_v+q_v,
    ell_v=sum_(w in N(v) intersect N)z_vw<=1.

Every q_v-ell_v is nonnegative. All degrees are original. Isolates
are omitted from reciprocal sums. At c_v=0 define the auxiliary
averages below to be zero. Define

    alpha_v=2sqrt(c_v)/(sqrt(d_v)+sqrt(c_v)),
    lambda_v=(1/c_v)sum_(u in H adjacent v)1/sqrt(d_u),
    chi_v=(1-alpha_v)/sqrt(B)+alpha_v lambda_v.     (1)

At positive d_v and c_v=0, alpha_v=lambda_v=0 and
chi_v=1/sqrt(B). In all cases

    0<=alpha_v<=1, 0<=lambda_v<=1/sqrt(B),
    0<=chi_v<=1/sqrt(B).                         (2)

The lambda inequality follows solely from the threshold d_u>B;
no hub degree is assumed comparable to F.

Write U,V,X,R_HH for the original used nonhub, unused nonhub,
cross, and internal-hub Randić contributions. Thus
R=U+V+X+R_HH. Let X_tilde use original hub degrees and nonhub
cross degrees, and let Gamma=X_tilde-X>=0.

## 1. Exact cross inflation and exact unused endpoint weights

For c_v>0, elementary reciprocal manipulation gives

    Gamma_v
       =[sum_(u in H adjacent v)1/sqrt(d_u)]
                              [1/sqrt(c_v)-1/sqrt(d_v)]
       =q_v alpha_v lambda_v/(2sqrt(d_v)).        (3)

At c_v=0 or q_v=0, both sides are zero with the conventions
above. Unlike the older estimate, (3) retains the actual reciprocal
hub average lambda_v.

Define the nonnegative internal reciprocal excess

    Xi=(1/2)sum_(v in N,d_v>0)sum_(w in N(v) intersect N)
          (1-z_vw)/sqrt(d_v)
                           [1/sqrt(d_w)-1/sqrt(B)]>=0.

Every internal neighbor has original degree at most B, and every
coefficient 1-z_vw is nonnegative. Exact endpoint counting gives

    V=(1/2)sum_v(q_v-ell_v)/sqrt(Bd_v)+Xi.         (4)

Thus this proof does not silently replace actual unused weights
by their threshold floor without recording the difference.

## 2. Preserve the old surplus and improve the matching exception

Let Z_old be exactly the surplus retained in the earlier source:

    Z_old=sum_v q_v^2/
           [2sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))^2]
         =sum_v q_v(1-alpha_v)/(2sqrt(Bd_v)).      (5)

The second equality uses
1-alpha_v=q_v/(sqrt(d_v)+sqrt(c_v))^2. Set

    epsilon_new=(1/2)sum_v ell_v chi_v/sqrt(d_v),

    G_unused=(1/2)sum_v (q_v-ell_v)alpha_v/sqrt(d_v)
                                  [1/sqrt(B)-lambda_v]>=0.

Then the following is an exact identity:

    V-Gamma=Z_old-epsilon_new+G_unused+Xi.         (6)

To check it at one vertex, multiply by 2sqrt(d_v). Its non-Xi
right side simplifies to

    q_v(1-alpha_v)/sqrt(B)
      -ell_v[(1-alpha_v)/sqrt(B)+alpha_v lambda_v]
      +(q_v-ell_v)alpha_v[1/sqrt(B)-lambda_v]
       =(q_v-ell_v)/sqrt(B)-q_v alpha_v lambda_v,

which is exactly (4) minus (3). This also checks the c_v=0 case:
Gamma_v=0, alpha_v=0, and (6) reduces to unused endpoint counting.

Consequently the original graph satisfies the exact paid identity

    R=U+X_tilde+R_HH+Z_old-epsilon_new
                                             +G_unused+Xi,

and hence the finite inequality

    R>=U+X_tilde+R_HH+Z_old-epsilon_new.           (7)

The same Z_old is retained, rather than a second independently
claimed surplus. G_unused involves only unused coefficients, while
epsilon_new protects the used matching part. R_HH is untouched
and may later be retained or paid exactly once by a separate lemma.

## 3. Relation to the previous exception and an effective factor

The old exception was

    epsilon_old=(1/2)sum_v ell_v/sqrt(Bd_v).

Equations (1)-(2) give the exact nonnegative improvement

    epsilon_old-epsilon_new
       =(1/2)sum_v ell_v alpha_v/sqrt(d_v)
                                  [1/sqrt(B)-lambda_v]>=0. (8)

Regrouping the new exception by used matching edges yields

    epsilon_new=sum_(uv in E(N)) z_uv/sqrt(d_ud_v)
                    *[sqrt(d_v)chi_u+sqrt(d_u)chi_v]/2.

Since both retained endpoint degrees are at most D,

    theta=epsilon_new/U in [0,sqrt(D/B)]<1.        (9)

Positive f implies U>0, so this effective factor is well-defined.
For this actual retained matching, (7) becomes

    R>=(1-theta)U+X_tilde+R_HH+Z_old.             (10)

The existing surplus estimate Z_old>=S^2/[8sqrt(DB)(c+S)]
is therefore still available with the sharper actual factor theta
in place of sqrt(D/B). This is a finite matching-specific statement;
it does not assert a universal upper rate for theta along a cutoff
schedule. A continuation must prove that new rate before using it.

## 4. Explicit mixed moments identifying the remaining task

From (1), alpha_v<=1 and
1-alpha_v=q_v/(sqrt(d_v)+sqrt(c_v))^2<=q_v/d_v give

    epsilon_new<=epsilon_H+epsilon_Q,
    epsilon_H=(1/2)sum_v ell_v lambda_v/sqrt(d_v),
    epsilon_Q=(1/(2sqrt(B)))sum_v ell_v q_v/d_v^(3/2). (11)

These are upper bounds on the single exception in (7), not further
payment from Z_old. One possible aggregate control of the first
term, retaining actual neighbor degrees, is

    epsilon_H^2<=(1/4)P_1 Q_H,
    P_1=sum_v ell_v/d_v,
    Q_H=sum_(v:c_v>0)(ell_v/c_v)
                            sum_(u in H adjacent v)1/d_u. (12)

This follows by weighted Cauchy and then
lambda_v^2<=(1/c_v)sum_(u adjacent v)1/d_u. No minimum
loaded degree or nearly uniform hub degree is inserted. Equation
(12) exhibits a concrete joint matching/cross reciprocal moment
that a stronger uniform argument could control. Such a bound is
not proved here. Absorbing epsilon_Q into a portion of Z_old
would also require explicitly reducing the surplus left for other
uses; this note performs no such double payment.

## 5. The sharp family removes the artificial one-half exception scale

Take even t>=2, the attributed matching core on t^3 vertices
joined to t independent hubs. Let B=t^2 and D=t+1. On each
core vertex,

    d_v=t+1, c_v=t, q_v=1,
    lambda_v=t^(-3/2),
    alpha_v=2sqrt(t)/(sqrt(t+1)+sqrt(t)).

First use the feasible full core matching, whose loads are all one
and whose mass is t^3/2. It need not be a restriction of a global
optimum; (6)-(10) are valid for any feasible supported matching.
Here G_unused=Xi=0, so (6) says exactly

    epsilon_new=Gamma+Z_old.

The direct formulas are

    epsilon_old=t^2/[2sqrt(t+1)]~t^(3/2)/2,
    Gamma=t^2-t^(5/2)/sqrt(t+1)=t/2+O(1),
    Z_old=t^3/[2t sqrt(t+1)(sqrt(t+1)+sqrt(t))^2]
          =sqrt(t)/8+O(t^(-1/2)).

Thus

    epsilon_new=t/2+O(sqrt(t)),
    theta~1/t,

whereas the old relative factor sqrt(D/B) is of order t^(-1/2).
Since F=(t^3+t)/2, the new exception has order F^(1/3), rather
than the old order F^(1/2) at B=t^2. The same surplus Z_old
remains present in both comparisons.

If a restriction of an original optimum is required, match the
t hubs to core vertices forming complete original pairs and keep
all other core pairs. Restriction to D removes those cross edges,
leaving t core vertices with zero load and all others with load
one. The two exception scales above are unchanged: every core
vertex has the same chi_v, and only t out of t^3 loads change.
This confirms the improvement within the actual restriction model
without pretending all core loads remain one there.

## 6. Limits and stopping boundary

The identity does not imply that lambda_v is uniformly of order
F^(-1/2) or that theta is uniformly O(F^(-1/3)). Actual hubs
can have degrees only slightly above B. For instance, take a
hub of degree m+1 adjacent to u and m leaves, add the edge uv,
and use B=m>2, D=2 and matching weight one on uv. Then
lambda_u=1/sqrt(m+1), arbitrarily close to the threshold value
1/sqrt(B), while lambda_v=0. This is a pointwise obstruction to
replacing actual neighbor averages by a stronger universal degree
scale. It is not a near-sharp aggregate exception obstruction.

The concrete advance is the exact identity (6), preserving the old
positive surplus with a smaller actual matching exception, together
with (9)-(12) and its sharp-family scale check. What remains is a
uniform joint bound on the actual reciprocal moments or on theta
using the paid debts and the retained mass. This note supplies no
such rate, does not complete a new restriction schedule, and does
not promote a new universal exponent.

Self-review checked endpoint factors, exact unused-edge remainder,
both zero-degree conventions, positivity of every retained remainder,
the regrouped used-edge formula, the mixed-moment inequality, and
the distinction between a feasible full-core matching and a literal
restriction of an original optimum. All new claims require independent
exact-source audit before promotion. No novelty or full-graph
classification is claimed.
