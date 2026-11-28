# Independent audit: positive unused credit and the Randić remainder frontier

Written 2026-11-28. **PASS at the exact source hash below**, separately for the new finite surplus certificate, its `O(F^(4/7))` specialization, the restricted threshold-bookkeeping barrier, and the necessary one-third remainder scale from the known family. No blocking correction is required.

Reviewed source:

    research/overnight-randic-remainder-frontier.md
    SHA-256 e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f

The accepted paid-credit and sharp-stability sources named in that note provide the original-degree ledger and relative matching exception. The new surplus and its use were checked independently here.

## Scope

Only this review is written; the source and shared core are unchanged. No numerical processes, searches, literature queries, scripts, compilation, publication, or new delegates were performed. Numerical/search usage **0 seconds**, queries **0**, seed none. The parent owns integration and publication. The project adapter is absent; no replacement instructions are created.

This audit does not accept a new universal exponent improvement, an optimal `4/7` error, a universal `O(F^(1/3))` estimate, a zero-error finite sharp coefficient, or novelty. The source expressly excludes those claims.

## 1. Surplus ledger

For a nonhub vertex with cross degree `c_v`, internal degree `q_v`, and original degree `d_v=c_v+q_v`, subtracting the finer accepted bound on cross inflation from the unused endpoint ledger leaves the coefficient

    q_v/(2sqrt(Bd_v))
      *[1-2sqrt(c_v)/(sqrt(d_v)+sqrt(c_v))]
      =q_v^2/[2sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))^2].

The rationalization and factor one-half are correct. At `c_v=0`, this is exactly `q_v/(2sqrt(Bd_v))`, consistent with zero cross inflation. Isolates are omitted, and no loaded endpoint has degree zero. Thus `V-Gamma>=Z-epsilon` has no omitted zero-cross case.

Since `(sqrt(d_v)+sqrt(c_v))^2<=4d_v`,

    Z>=(1/(8sqrt(B)))sum q_v^2/d_v^(3/2).

Combining the accepted `epsilon<=eta U` with this positive surplus gives

    R>=(1-eta)U+sqrt(1-delta)sqrt(c)+Z.

Used matching weight is reduced only by its relative exception and is not also counted as unused payment. The original hub-internal index is discarded only as a nonnegative term.

## 2. Loaded volumes and the closed finite certificate

The source's quantities satisfy `W>0`, `2T<=W`, and `W<=c+S`: the last bound follows by splitting loaded degree into cross and internal parts and bounding loaded cross incidence by all cross edges.

Cauchy gives

    S^2 <=(sum_L q_v^2/d_v^(3/2))
                   (sum_L ell_v^2 d_v^(3/2)).

The first factor is at most `8sqrt(B)Z`, and the second is at most `sqrt(D)W`, because retained endpoints have `d_v<=D` and `ell_v^2<=ell_v`. Hence

    Z>=S^2/[8sqrt(DB)W]
      >=S^2/[8sqrt(DB)(c+S)].

All denominator directions are correct. The quantity `Y=c+S` is positive because `Y>=W>0`; no positive-cross-edge hypothesis is needed.

Writing `kappa=sqrt(1-delta)` and `L_0=sqrt(DB)`, the square-root comparison yields

    kappa sqrt(c)+S^2/(8L_0Y)
       >=kappa sqrt(Y)-kappa t+t^2/(8L_0),
    t=S/sqrt(Y).

Completing the square gives the lower bound `kappa sqrt(Y)-2kappa^2L_0`. Minimizing the remaining `2(1-eta)f^2/Y+kappa sqrt(Y)` gives exactly

    R+2(1-delta)sqrt(DB)
      >=[3/2^(1/3)] [(1-eta)(1-delta)]^(1/3)f^(2/3).

This proves the new certificate, for every feasible retained mass `f>0` with the stated original-degree support, `1<=D<B`, and `delta<1`. It remains valid when `c=0`; the proof never divides by that count.

## 3. Universal specialization and limited barrier claim

With `R<=C F^(2/3)`, the original edge bound gives retained mass loss at most `4C^2F^(4/3)/D` and `delta<=4C^2F^(4/3)/B^2`. Choosing `D=F^(3/7)` and `B=F^(5/7)` under the stated threshold ensures `f>=F/2`, `delta<=1/2`, and `eta<1`. The additive volume cost is at most `2F^(4/7)`. Fixed-power estimates therefore recover the uniform `O_C(F^(4/7))` error. Taking `C=3` makes its implicit constant absolute through the accepted bounded-ratio dichotomy.

For general powers `D=F^d`, `B=F^b`, separately controlling the displayed mass, hub-factor, and additive-volume losses to order `F^r` requires

    r>=1-d,    r>=2-2b,    r>=(d+b)/2.

The first two give `d>=1-r` and `b>=1-r/2`; substitution into the third gives `r>=4/7`. At the exhibited powers equality holds in these three requirements, while the relative-credit exponent is `2/3+(d-b)/2=11/21<4/7`.

This is a valid obstruction to optimizing these separate worst-case estimates by choosing different threshold powers. It is not an obstruction to a joint estimate, a proof that graphs realize all losses simultaneously, or optimality of the actual universal error. The source carefully keeps those distinctions, including that qualitative sharp-sequence concentration does not supply a uniform polynomial rate.

## 4. Necessary one-third scale

For the accepted even-`t` family with a matching inside the large class of `K_(t^3,t)`, expand the two exact index terms:

    t^3/[2(t+1)]=(1/2)t^2-(1/2)t+1/2+O(1/t),
    t^(5/2)/sqrt(t+1)=t^2-(1/2)t+3/8+O(1/t).

Thus `R=(3/2)t^2-t+7/8+O(1/t)`. With `F=(t^3+t)/2` and `K_*=3/2^(1/3)`, the corresponding expansion is `K_*F^(2/3)=(3/2)t^2+1+O(1/t^2)`. Their difference is

    K_*F^(2/3)-R=t+1/8+O(1/t)~(2F)^(1/3).

The constants and signs are correct. This does rule out a universal remainder `o(F^(1/3))` at the sharp leading coefficient. It does not show that a remainder of order `F^(1/3)` is sufficient.

## Disposition

**PASS for all stated scopes.** The new finite certificate is valid without a positive cross-edge scale, but produces no better universal exponent than the accepted `4/7` with the stated separate estimates. The restricted bookkeeping barrier and the known-family one-third lower scale are both sound and correctly limited. No blocking source changes are requested. Numerical/search usage remains **0 seconds**, literature queries **0**.
