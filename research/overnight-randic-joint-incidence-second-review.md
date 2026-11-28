# Second independent audit: joint loaded incidences and hub normalization

Written 2026-11-28. **PASS at the exact source hash below.** The new
finite debt, rectangle, all-hub and conditional absorption statements
are supported by the original paid inputs. No blocking mathematical
gap was found. This audit does not establish a new universal remainder
exponent, which the source explicitly leaves to a further argument.

Reviewed source:

    research/overnight-randic-joint-incidence.md
    SHA-256 65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17

Only this assigned review was written. Symbolic reconstruction only;
queries zero, numerical/search experiment time zero, seeds none. No
numerics, delegates, core edits, source edits, publication or commit.
The first review was not used as a proof input. The 25-minute limit
is a bound, not a claimed duration. Historical novelty and external
human peer review remain separate.

## Inputs independently reopened

- Paid ledger, `overnight-randic-hub-credit.md`, SHA-256
  `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`.
- Positive surplus, `overnight-randic-remainder-frontier.md`, SHA-256
  `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.
- Binary rectangle rounding, `overnight-randic-rectangle-stability.md`,
  SHA-256
  `dcbbd6548eb74870721965f505653522caee5bbcbcac1179d7bf5de7d331e359`.
- The relative used-credit formula in
  `overnight-randic-sharp-stability.md` was checked against its direct
  edgewise derivation below.

The target hash and the first three input hashes were checked directly
in this audit. The qualitative rectangle side-size claim is unnecessary
for every accepted deduction below.

## 1. Stronger paid inequality and the cross-load debt

Use the source's original-degree partition H={d>B}, N=V minus H,
loaded set L={d<=D}, and retained matching supported in L, with
1<=D<B, f>0, delta=h/B<1. Write A=1-sqrt(D/B)>0 and
kappa=sqrt(1-delta)>0.

The original used/unused identity is

    R=U+V+X+R_HH.

The surplus input proves V-Gamma>=Z-epsilon_match, where
X_tilde=X+Gamma. Regrouping the endpoint exception by retained
edges gives the exact formula

    epsilon_match
      =sum_e [z_e/sqrt(d_ud_v)]
                        (sqrt(d_u)+sqrt(d_v))/(2sqrt(B))
      <=sqrt(D/B) U.

For each cross row u, its contribution to X_tilde equals
sqrt(a_u/d_u) times its ordinary bipartite contribution, and
a_u/d_u>=1-h/B. Thus X_tilde>=kappa R_B before replacing R_B
by any spectral minimum. Dropping only R_HH>=0 proves

    R>=A U+kappa R_B+Z.                           (A)

This is the source's stronger finite ledger. Its used contribution
is not offered twice as payment, and no edited graph's index is
substituted for R. The positive surplus estimate is
Z>=S^2/(8sqrt(DB)Y).

Loaded cross incidences satisfy C_load<=c because every load is at
most one. Therefore K=c-C_load>=0, W=C_load+S, and with
J=W-2T>=0,

    Y-(J+K)=2T>0.

This is exact, including zero cross-degree vertices. Writing
g=U-f^2/T>=0 yields

    U=g+2f^2/[Y-(J+K)]
      >=g+2f^2/Y+2f^2(J+K)/Y^2.

Retain kappa(R_B-sqrt(c))>=0 in (A), complete the same surplus
square, and minimize 2Af^2/Y+kappa sqrt(Y). All discarded terms
are nonnegative. Consequently the specified E_0 satisfies

    E_0>=A g+2Af^2(J+K)/Y^2+kappa(R_B-sqrt(c)).

Both inequalities in source (4) follow by discarding nonnegative
terms. Positive f guarantees Y,T>0; the later spectral division
is made only once c>0 has been supplied.

## 2. Spectral gap, finite rounding, and loaded columns

For a nonzero cross matrix with c ones and norm sigma, let
S_B=sum_cross sqrt(a_u c_v). The degree vectors each have norm
sqrt(c), so S_B<=sigma c. Cauchy gives R_B>=c^2/S_B>=c/sigma.
Hence sigma^2>=c^2/R_B^2 and

    c-sigma^2<=c(1-c/R_B^2)
       <=2sqrt(c)(R_B-sqrt(c))<=2sqrt(c)E_0/kappa.

The middle scalar inequality follows by writing R_B=sqrt(c)(1+t)
and using 1-(1+t)^(-2)<=2t for t>=0. All inequality directions
are correct. Applying the finite binary rounding lemma gives a
rectangle I x J_0 with Delta<=8sqrt(c)E_0/kappa.

The restriction J=J_0 intersect L costs at most K, rather than an
uncontrolled count of deleted rectangle entries. On removed columns,
an actual rectangle edge becomes an error and a missing rectangle
edge ceases to be an error. The net increase is at most the actual
cross-edge count entering N minus L. Loads are zero there, so this
edge count is bounded by K. Thus source (6) holds:

    epsilon<=[8sqrt(c)/kappa+Y^2/(2Af^2)]E_0.

An empty restricted rectangle would have error c, so epsilon<c
guarantees nonemptiness before its side lengths are divided by.

## 3. The count includes all threshold hubs

Let i=|I|, j=|J|. Every loaded column has at most D actual cross
neighbors. Its missing incidences in the rectangle give
(i-D)j<=epsilon, and cardinality difference gives ij>=c-epsilon.
When i>D and epsilon<c/2, division and rearrangement yield

    1-D/i<=epsilon/(c-epsilon),
    i<=D(c-epsilon)/(c-2epsilon).

When i<=D, the same final bound is immediate. Thus epsilon<=c/3
implies i<=2D.

For every hub, including those outside I, d_u>B and d_H(u)<=h-1
give a_u>B-h+1. All cross edges in an outside row are rectangle
errors. If B-h+1>0, their sum yields

    (h-i)(B-h+1)<=epsilon.

With h<=B/2 this proves h<=2D+2epsilon/B. No outside row is
discarded, and no assertion that the rectangle itself preserves F
is needed. Rowwise,

    0<=R_B-X_tilde<=delta R_B,

because 1-sqrt(1-p_u/d_u)<=p_u/d_u<=h/B. The preceding all-hub
bound therefore proves source (10). The conditional endpoint-scale
corollary has exponents epsilon=O(F^(6/5)), h=O(F^(7/15)), and
normalization loss O(F^(2/5)); these exponent calculations are
consistent with every hypothesis explicitly listed there.

## 4. Section 5: c is positive before rounding is invoked

Set M=10^8. Assume exactly the source's conditions
F>=M^30, R<=K_*F^(2/3), D=F^(1/3)s with
1<=s<=F^(1/6), B=MF^(2/3), and ell=F-f<=F/M^2.
These imply D<B and f>=F/2. The accepted elementary edge estimate
gives m<=18F^(4/3), whence Y<=54F^(4/3).

Since U<=R and U T>=f^2,

    Y>=2T>=2f^2/R>=F^(4/3)/6.

Coarse counting alone gives delta<=36/M^2<1/2. Also
eta<=M^(-1/2)F^(-1/12)<=M^(-3), so A>=1/2 and
kappa>=1/sqrt(2). Ledger (A) implies Z<=R. Since
sqrt(DB)<=sqrt(M)F^(7/12),

    S^2<=8sqrt(DB) ZY
       <=1296sqrt(M)F^(31/12).

Thus S<=36M^(1/4)F^(31/24)<=F^(4/3)/12: the final comparison
requires 432M^(1/4)<=F^(1/24), which follows from F>=M^30 and
M>=432. Therefore

    c=Y-S>=F^(4/3)/12>0.

This derivation uses no spectral rectangle and no improved hub count.
It removes the main potential circularity in the argument.

## 5. Smallness and absorption constants checked separately

With c<=18F^(4/3), the two coefficients in the finite epsilon bound
are at most

    8sqrt(18)sqrt(2)F^(2/3)=48F^(2/3),
    Y^2/(2Af^2)<=11664F^(2/3).

Their sum is C_inc=11712. Before using the improved hub count,
the product-loss inequality gives

    E_0<=3ell F^(-1/3)+3F^(2/3)(eta+delta)+2sqrt(DB).

After division by F^(2/3), the four terms are bounded by
3/M^2, 3/M^3, 108/M^2, and 2/M^2. Their sum is at most
114/M^2. Hence

    epsilon/c<=12*11712*114/M^2<1/3,

since 4104*11712<M^2. This establishes the needed rectangle
smallness using coarse bounds only. The coarse delta already gave
h<=B/2. The all-hub estimate is therefore valid, and becomes

    h<=2D+(2C_inc/M)E_0.

Substitute it into the same slack upper bound. Its hub-error term
is now

    3F^(2/3)delta=3h/M
       <=6D/M+(6C_inc/M^2)E_0.

The coefficient of E_0 is at most 1/2. Absorption consequently gives

    E_0<=6ell F^(-1/3)+6F^(2/3)eta
                       +4sqrt(DB)+12D/M.

Here F^(2/3)eta=F^(1/2)sqrt(s/M),
sqrt(DB)=sqrt(M)F^(1/2)sqrt(s), and
D/M<=F^(1/2)sqrt(s)/M on the stated s range. Their total
coefficient is at most 10sqrt(M), proving source (13). No
improved bound was used before its hypotheses had been checked.

## Verdict and remaining boundary

**PASS**, with no blocking revisions requested, for the finite claims
(3), (6)-(10), and conditional (11)-(13) at source hash
`65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`.

The important new information is a joint incidence constraint, rather
than a better constant in the old scalar projection. It validly
ties the whole hub set to loaded-column degrees and paid slack.
The source still assumes a retained matching with its stated mass
loss. It has not proved a uniform finite continuation maintaining
O(F^(5/6)) total loss, so this audit promotes no universal O(F^(1/2))
remainder or other new exponent. The suggested s_next=s^(2/3)
schedule remains a separate proof obligation. No full-graph editing
theorem, external peer review, or historical novelty is certified.
