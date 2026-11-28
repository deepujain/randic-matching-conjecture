# Weighted row concentration without rectangle rounding

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite
lemmas pending independent exact-artifact review.** Actual partial
loaded incidences yield a weighted top-row estimate: all loaded cross
volume outside at most k rows is paid by the spectral gap itself,
where k is the largest cross degree of a positively loaded column.
All cross volume outside those rows is paid by that gap plus K.
This avoids a binary rectangle and sharpens its all-hub estimate.

Only this assigned note was written. Queries zero; numerical/search
experiment time zero; seeds none. No numerics, scripts, delegates,
core edits, source edits, publication or commit. The 25-minute limit
is a bound, not a claimed duration. No universal improved exponent
or historical novelty is asserted.

## Inputs and scope

The accepted paid input is
`overnight-randic-joint-incidence.md`, exact SHA-256
`65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`.
The direct loaded-row comparison is
`overnight-randic-direct-loaded-rows.md`, SHA-256
`9c459555ea3b28c82031cf80913cb55662fb0b68f15f79b3e4a0456b6eb12caf`;
the latter was under separate audit when this task began. The new
weighted matrix argument below is reconstructed directly rather
than assuming a new conclusion from that source.

Use original degrees, H={d>B}, N=V minus H, L={d<=D},
1<=D<B, and h=|H|. A retained feasible matching of mass f>0
is supported inside L, with actual loads ell_v in [0,1]. Put

    a_u=d_N(u), c_v=d_H(v), c=e(H,N),
    C_u=sum_(v adjacent u)ell_v,
    K=sum_u(a_u-C_u)=c-sum_u C_u>=0,
    Y=c+sum_v ell_v d_N(v),
    A_0=1-sqrt(D/B)>0, kappa=sqrt(1-h/B)>0,
    L_0=sqrt(DB),
    E_0=R+2kappa^2L_0
          -K_*A_0^(1/3)kappa^(2/3)f^(2/3).

The original paid and cross-load debts give

    E_0>=0, R_B<=R/kappa,
    K<=E_0Y^2/(2A_0f^2),
    R_B-sqrt(c)<=E_0/kappa.                       (1)

Here R_B is the ordinary index of the auxiliary bipartite cross
graph. These inequalities keep the retained matching contribution
separate from unused payment. No graph is edited below.

## 1. A finite weighted top-row lemma

Let M be the cross zero-one matrix, with rows H and columns N.
Write sigma=||M||_2 and g_sp=c-sigma^2>=0. Let

    k=max_{v:ell_v>0} c_v,

with k=0 when all positively loaded columns have zero cross degree.
Then k is an integer between zero and h. It satisfies k<=floor(D).
In fact the retained matching is inside N, so every positive-load
vertex has at least one internal neighbor. Therefore

    k<=max(0,floor(D)-1).                         (2)

Choose I to be k rows with largest C_u, including arbitrary ties;
if k=0 choose I empty. Then

    sum_(u outside I) C_u<=g_sp,
    sum_(u outside I) a_u<=g_sp+K.                (3)

Proof: form the weighted matrix V=M diag(sqrt(ell_v)). On the
positive-load columns, use the positive test vector t_v=sqrt(ell_v)
for V^T V. Direct multiplication gives

    [(V^T V)t]_v/t_v
       =sum_(u adjacent v) C_u
       <=sum_(u in I) C_u,

because that column has at most k neighbors. The nonnegative-matrix
weighted row-sum bound therefore gives

    ||V||_2^2<=sum_(u in I) C_u.                  (4)

Zero-load columns are zero columns of V and may be omitted; if V
is zero, (4) is immediate. The weighted row-sum bound follows by
diagonal similarity to a matrix with row sums bounded by the stated
constant, so does not require irreducibility or a positive Perron
eigenvector.

The complementary matrix

    M M^T-V V^T=M diag(1-ell_v)M^T

is positive semidefinite and has trace K exactly. Its largest
eigenvalue is consequently at most K. Thus

    sigma^2<=||V||_2^2+K<=sum_(u in I)C_u+K.

Subtract from c=K+sum_u C_u to prove the first line of (3).
Adding the nonnegative unloaded row deficits outside I, whose sum
is at most K, proves the second line. All partial loads are kept
exactly; no rounding of a vertex load or matrix entry occurs.

This is quantitative concentration of weighted row volume. It is
not a complete-bipartite rectangle, does not identify its columns,
and does not classify the entire graph.

## 2. All hubs and actual normalization

If every row degree is at least a>0, the second line of (3) gives

    h<=k+(g_sp+K)/a.                              (5)

The empty-hub case is immediate. For the original threshold hubs,
a_u>B-h+1. Hence if h<=B/2, one may use a=B/2 and obtain

    h<=k+2(g_sp+K)/B.                            (6)

This counts all rows outside I rather than silently discarding
them. It is sharper than first rounding a rectangle and bounding
its row side by 2D.

For c>0, the usual degree-vector estimate gives R_B>=c/sigma.
Together with (1), it implies

    g_sp<=2sqrt(c)(R_B-sqrt(c))
         <=2sqrt(c)E_0/kappa.                    (7)

For c=0, g_sp=0 and the same displayed weak inequality holds
directly. Combining (1), (6), and (7),

    h<=k+[4sqrt(c)/kappa+Y^2/(A_0f^2)]E_0/B.     (8)

Now retain the actual original hub degrees d_u=a_u+p_u, where
p_u=d_H(u), and write q_u for row u's contribution to R_B.
The normalization loss is exactly

    Gamma_H=R_B-X_tilde
       =sum_u q_u[1-sqrt(a_u/(a_u+p_u))].

It is nonnegative. Two finite upper bounds are

    Gamma_H<=(1/2)sum_u q_u p_u/a_u,
    Gamma_H<=(h/B)R_B.                           (9)

The first follows from 1-(1+x)^(-1/2)<=x/2; it retains the
actual original hub-volume distribution. The second follows from
p_u/d_u<=h/B and 1-sqrt(1-t)<=t. Substituting (5) into the
second gives the useful projected payment

    Gamma_H<=(k/B)R_B+(g_sp+K)R_B/(aB).          (10)

Thus only k rows are paid unconditionally. Remaining hub effects
are tied to the same paid gap and unloaded volume; the uniform
minimum a enters only when converting their actual volume to a
count. No useful uniform improvement of the first bound in (9)
from these data alone was established in this task.

## 3. Explicit fixed-threshold constants

For comparison with the earlier absorption, suppose

    M>=400, F>=1, R<=K_*F^(2/3),
    D=F^(1/3)s, 1<=s<=F^(1/6), B=MF^(2/3),
    f>=F/2, ell=F-f.

Then m<=18F^(4/3), delta=h/B<=36/M^2<1/2,
A_0>=1/2, kappa>=1/sqrt(2), c<=18F^(4/3), and
Y<=54F^(4/3). In particular the two debts satisfy

    g_sp<=12F^(2/3)E_0,
    K<=11664F^(2/3)E_0.

Equation (6) therefore becomes

    h<=k+(23352/M)E_0.                            (11)

By comparison, source 65234899 gives
h<=2D+(23424/M)E_0 after rectangle rounding. The new estimate
replaces 2D by the actual k<=D-1 and slightly reduces its feedback
coefficient. The direct-row estimate from the previous task has a
slightly smaller feedback coefficient 23328/M, but its unconditional
term is 6F^(1/2)sqrt(s/M), which need not be smaller than k.
Neither estimate pointwise dominates the other in every regime.

Since R_B<=3sqrt(2)F^(2/3), (10) also gives explicitly

    Gamma_H<=(3sqrt(2)/M)k
                     +(70056sqrt(2)/M^2)E_0.     (12)

At constant s, the first term is O(F^(1/3)/M), rather than the
O(F^(1/2)/M^(3/2)) unconditional term obtained by the earlier
direct-row count. The rest is an absorbable E_0 debt; it is not
claimed to be a smaller power of F as a standalone positive bound.

To see the absorption explicitly, the product-loss upper bound and
(11) give

    (1-70056/M^2)E_0
      <=3ell F^(-1/3)+3F^(2/3)eta+2L_0+3k/M.     (13)

Here 70056=3*23352 and is less than M^2/2 for M>=400.
Because k<=D, the right side is at most

    3ell F^(-1/3)
       +(3/sqrt(M)+2sqrt(M)+3/M)F^(1/2)sqrt(s).

This again implies the coarse finite estimate
E_0<=6ell F^(-1/3)+10sqrt(M)F^(1/2)sqrt(s).
For the actual deficit, retaining its original -E_0 term instead
gives

    Def<=3ell F^(-1/3)+3F^(2/3)eta+2L_0+3k/M
                                     -(1-70056/M^2)E_0.

The net slack term is nonpositive and may be discarded. The hub
normalization's nondebt payment is therefore of order k/M in this
finite certificate. The surviving square-root surplus cost L_0
has not been improved. No new universal exponent follows merely
by rewriting (13).

## 4. A sharp boundary for the weighted matrix projection

The coefficient one in the first inequality of (3) is sharp even
for loaded incidence matrices. Take two disjoint complete bipartite
blocks, each with k rows and a columns, and set every column load
to one. Then every C_u=a, c=2ka, sigma^2=ka, and K=0.
Any choice of the top k rows leaves loaded row volume ka outside,
equal to g_sp. Thus no uniform coefficient smaller than one can
replace g_sp in that statement.

This matrix example can be given the required internal matching
loads: choose a even, add a perfect matching within the columns
of each block, and let its weights be one. Each loaded column
then has original degree k+1, so take D=k+1. Choose a much
larger than k and a threshold D<B<a; all rows are then threshold
hubs. The equality above still concerns the same auxiliary matrix.
This full core matching need not be a restriction of a global
optimum; the exact equality claim is for the weighted matrix
projection. It establishes no sharp global remainder.

The coefficient also cannot be reduced uniformly when the loads
must come from such a restriction. Choose k and a even. In each
block, match its k hubs to k column vertices forming complete
internal pairs, then match all remaining column pairs. This gives
a perfect matching of the whole graph. Restrict it to original
degrees at most D=k+1<a. Exactly a-k columns in each block keep
load one. Thus every C_u=a-k, K=2k^2, g_sp=ka, and the
top-k loaded tail is k(a-k). Its ratio to g_sp tends to one as
a/k tends to infinity. This is an asymptotic sharpness check of
the projection coefficient, not a near-leading graph construction.

The K term cannot simply be omitted from the second inequality of
(3). A complete bipartite cross block whose columns have load zero,
alongside a disjoint retained matching elsewhere, has k=0,
g_sp=0, K=c, and outside cross volume c. This is an exact
projection obstruction; it does not satisfy an additional promise
of small relative K and is not presented as a near-sharp family.

## Validation and stopping boundary

Self-review checked the weighted Schur test including zero columns,
the complementary positive-semidefinite trace K, the top-k tail,
the positive-load internal-neighbor improvement (2), every outside
row, c=0 and h=0 cases, the original hub-volume expression (9),
and coefficients 12, 11664, 23352 and 70056. The two examples
only certify projection limits; neither is promoted as a universal
remainder obstruction.

The finite weighted lemma and its conditional normalization payment
require independent exact-source audit. The result removes binary
rounding from this part of the argument and gives a smaller explicit
nondebt hub payment. It leaves the positive-surplus square-root
cost intact and does not establish a new exponent or a full graph
classification. This bounded exploration stops at that precise
finite frontier.
