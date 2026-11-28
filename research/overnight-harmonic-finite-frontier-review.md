# Independent audit of the explicit finite harmonic frontier

Written 2026-11-28. **Verdict: PASS for the stated eventual finite theorem.** I found no gap in the exact source audited here. This is a symbolic mathematical audit, not formal verification, human peer review, or a literature novelty assessment.

Audited source: `overnight-harmonic-finite-frontier.md`, SHA-256

`8183cf5456e5bbbdb4dd4a14c0174b9b582143a2fcb3255f1cdd849d61ff1b46`.

The hash was checked directly. The finite greedy input `overnight-harmonic-degree-dichotomy.md`, SHA-256 `971d8b129aa54c7f9319c8b77f197ea5e9fab5c554f76e67df56a84d23997059`, was read and independently reconstructed in my preceding audit. I checked the present finite argument directly; the quantitative-stability note and the asymptotic theorem were not treated as black-box justifications for a finite claim.

The exact accepted statement is: every finite simple graph with maximum fractional matching mass `F>=16*10000^4` satisfies

    H>sqrt(8F)-31/8.

The interval below that threshold remains unresolved by this proof. Bounded matching mass does not imply finitely many graph isomorphism types.

## Audit plan and scope

The audit checks the finite stability constants, the reciprocal-square estimate and kernel sum, positivity of the two defect derivatives over the entire required paths, the scalar comparison including strictness, and the threshold conversion. Only this review artifact is written. No numerical process, enumeration, script, literature query, source change, publication, or delegation was performed. Numerical/search diagnostic usage: **0 seconds**; seed: none.

## 1. Finite inputs and stability region

The greedy minimum original degree `L=b^2-6b+6`, the inequalities `F-b<=P<=F`, and the used/unused and external certificates (2)-(4) hold with arbitrary fractional matching support. Their derivations use only endpoint loads at most one; no integral or perfect matching support is inserted.

For `b>=100`, `L>=(47/50)b^2` and `4b/L^2<=5/b^3`. Consequently `b alpha<=1`, and

    b alpha>=b/(b+1)-5/b^2>=1-2/b.

The final comparison is equivalent to `b^2-3b-5>=0`. Also `K<4` is equivalent to `b^2-45b+48>0`, true throughout this range. Thus the displayed quadratic condition on `x=sqrt(F)/b` follows from the greedy certificate and `H<=sqrt(8F)`.

The quadratic excludes `x>=4`: at `x=4` its left side minus the right side is at least `18-37/100-4sqrt(8)>0`, and its derivative is positive for `x>=4`. Rearrangement then gives

    (x-sqrt(2))^2<37/b.

Because `0<=F-P<=b`, and `x+sqrt(2)<11/2`, this implies

    |P/b^2-2|<43/sqrt(b).

The constant is conservative: `(11/2)sqrt(37)+1<43`. At `b>=10000` this puts `p=P/b^2` in `[3/2,5/2]`; also `x<=sqrt(2)+sqrt(37/b)` gives `H<=sqrt(8)xb<5b`. In particular `P>0` has been established before introducing normalized excess variables.

The unused term gives `E<=H(b+Delta)<=5b^3`. Adding `P<=5b^2/2` gives `m<=6b^3`. The external certificate loses at most

    K+4bm/L^2<4+24/(47/50)^2<34,

so `H_ext>=2b-34`. Next `sqrt(8)x-2<=x^2<=p+1/b` yields `H_B<=pb+35`, whence

    H_B/(pb)<=1+35/(pb)<=1+24/b.

For `v=w/b`, `e=E/(Pb)`, and `z=1/b`, the used/unused certificate therefore implies

    1/(v+e+z)+e<=1+24/b.

Initially `e<=10/3`, by the preceding bounds on `E` and `P`. Since `v<=1`, subtraction of one from the displayed left side gives the lower bound `(e^2+ez-z)/(1+e+z)`. It follows that `e^2/(1+e+z)<=25/b`. The initial denominator is less than six, giving `e<13/sqrt(b)`; for `b>=10000`, this improves it to less than `6/5`. Hence `e^2<=30/b` and `e<=6/sqrt(b)`.

The further lower bound

    1/(v+e+z)+e>=1-z+(1-v)/(1+e+z)^2

is valid: decrease `v` from one and use the minimum reciprocal derivative on that interval, and use `1/(1+e+z)+e>=1-z`. Therefore `(25/36)(1-v)<=25/b`, giving `a=b(1-v)<=36`. Finally `E=ePb<=15b^(5/2)` and `P<=b^(5/2)` give `m<=16b^(5/2)`.

Every assertion of the finite region (5) is thus independently supported. These are explicit inequalities at `b>=10000`, not asymptotic substitutions.

## 2. Reciprocal-square and kernel charges

With `t=2P`, retained load gives `0<=c_u<=min(1,d_u/t)` and `sum c_u=w`. If `d_u>=t`, both reciprocal excesses over `1/t` and `1/t^2` are nonpositive. If `L<=d_u<t`, then

    1/d_u-1/t=(1-d_u/t)/d_u<=(1-c_u)/L=h_u.

Multiplication by the positive factor `1/d_u+1/t<=1/L+1/t` proves the square-reciprocal inequality. This verifies both parts of (7), including their directions.

For reciprocal variables, `k(r,s)=2r+2s-2rs/(r+s)` has partial derivative `2-2s^2/(r+s)^2` in `r`, and the symmetric expression in `s`. Both belong to `[0,2]`. Monotonicity followed by these derivative bounds proves

    K_0(d_u,d_v)<=3/t+2h_u+2h_v.

The constant and incidence factors check as follows. The first loss is at most `2b(b/t+a/L)`. The kernel contributes at most `3b(b-1)/(2t)+2(b-1)a/L`. Their sum is

    (7b^2-3b)/(2t)+(4b-2)a/L
       <=7b^2/(4P)+4ba/L.

The square-reciprocal contribution is at most

    4m[b/t^2+(a/L)(1/L+1/t)]
      =bm/P^2+4ma/L^2+2ma/(LP).

Together with the core certificate these are exactly the displayed `Q(a,E)`. No selected hub or internal edge is omitted.

## 3. Monotonicity on the required finite paths

The variables are varied in the stated order while holding actual `P` fixed. First keep actual `E` fixed and vary `a` down to zero. Throughout this interval,

    b+1-a+E/P>=b+1-36>0,
    b+1-a+E/P<=b+1+6sqrt(b)<(11/10)b.

The derivative in `a` has positive term at least `150/121`. Its three losses are bounded respectively by `5/b`, `80/b^(3/2)`, and `24/b^(3/2)`, using `L>=(47/50)b^2`, `m<=16b^(5/2)`, and `P>=(3/2)b^2`. Thus the stated larger bound `5/b+110/b^(3/2)` is valid and is less than one for `b>=10000`. The first derivative is strictly positive throughout, so `Q(a,E)>=Q(0,E)`.

At `a=0`, for every intermediate nonnegative `E`,

    partial_E Q=-1/(b+1+E/P)^2+1/(b^2-3b)-b/P^2.

The first term is at least `-1/(b+1)^2>=-1/b^2`; the second is at least `1/b^2+3/b^3`; the final loss is at most `4/(9b^3)`. Thus the derivative is strictly positive on the entire second interval, not only at its actual endpoint. Terms that depend on `a` have vanished identically, so none was missed when differentiating. This proves

    H>=P/(b+1)+2b-b(7b+4)/(4P).

No assumption that an intermediate parameter tuple is realized by a graph is needed; this is minimization of a lower certificate.

## 4. Scalar gap and strictness

For `P_0=2b^2+3b+2` and `delta=P_0-P`, direct expansion verifies

    R=G+7/8+1/(b+1)-b(7b+4)/(4P),
    G=[sqrt(P+b)-sqrt(2)(b+1)]^2/(b+1).

If the last loss is at most `7/8`, the positive term `1/(b+1)` proves `R>0`. Otherwise its excess is exactly `(7delta-13b-14)/(8P)>0`, in particular `delta>0`. Rationalization gives the exact denominator expression for `G` in (13).

The three elementary bounds on that denominator hold throughout the finite region: `P+b<=5b^2/2+b<(8b/5)^2`, `sqrt(2)(b+1)<3b/2`, and `b+1<=101b/100`. Their resulting product is less than `10b^3`. Therefore `G>=delta^2/(10b^3)`.

Only after establishing positivity of the excess numerator does the proof replace its denominator `8P` by the smaller `12b^2`. This correctly gives an upper bound on the loss being subtracted. With `k=delta/b`, the resulting lower bound on `R` is

    [k^2/10-7k/12+13/12]/b+14/(12b^2)+1/(b+1).

The completed square is exact:

    k^2/10-7k/12+13/12
      =(k-35/12)^2/10+67/288>0.

Hence `R>0` also in this case. This proves the strict finite comparison to `sqrt(8(P+b))-31/8`. Since `F<=P+b`, its conversion to the desired comparison with `sqrt(8F)` has the correct direction and preserves strictness.

## 5. Threshold conversion and final disposition

Put `M=10000`. If `F>=16M^4` and deficit is negative, the theorem already holds. Otherwise, terminal `b<=M` would give

    H>=(F-M)/M^2,    H<=sqrt(8F).

For `y=sqrt(F)>=4M^2`, these imply `y^2-M<=sqrt(8)M^2y<3M^2y`. But `y(y-3M^2)>=4M^4>M`, a contradiction. Thus `b>M`, where all the preceding finite estimates apply. Very small graphs cannot have matching mass above the threshold.

**No blocking correction is requested.** The result is stronger than the preceding asymptotic statement in the specific respect claimed: the error term is removed above an explicit threshold, with strict inequality. It is not a universal finite `31/8` theorem over all matching masses. No finite enumeration of the remaining range, novelty claim, or publication-readiness verdict follows. The integrator retains responsibility for those separate boundaries and for any promotion.
