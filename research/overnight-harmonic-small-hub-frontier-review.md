# Independent audit: the b=51 harmonic frontier

Written 2026-11-28. **PASS at the exact source hash below.** The smaller greedy cutoff, finite defect cancellation, scalar alternative, exact bounded-count exclusion, and stated algebraic obstruction at `b=50` reconstruct without correction.

Reviewed source:

    research/overnight-harmonic-small-hub-frontier.md
    SHA-256 4b73bc8f5e4b87dbd0935466604b77ca16c7a6e45dab7002bf083d6acdc40ae0

Accepted result at this hash:

    F>=44,180,100  implies  H>sqrt(8F)-31/8

for every finite simple graph, together with the sufficient greedy terminal cutoff `b>=51`. The universal finite conjecture below this mass threshold remains unresolved. No optimality of the graph-theoretic cutoff is accepted.

## Scope

Only this review is written. The source and shared core are unchanged. No numerical processes, searches, literature queries, scripts, compilation, publication, or new delegates were performed. Numerical/search usage **0 seconds**, queries **0**, seed none. The project adapter is absent; no replacement instructions are created. The parent owns integration and publication.

The audit independently checked the new rational inequalities against the previously accepted original-degree `Q` certificate. The author's preliminary summary was not used as mathematical evidence; the complete stable source was read before this verdict.

## 1. Exact greedy absorption at b>=51

Multiplying the excess coefficient by its stated positive denominator gives

    (5b+1)L^2-4b^2(b-3)(b+1)^2
      =b^5-55b^4+248b^3-300b^2+108b+36.

The polynomial expansion is correct. The bracket `b(b-55)+248` is increasing for `b>=51`, equals 44 at 51, and gives the positive lower bound `44b^3-300b^2+108b+36`. Thus `delta_b>0` really holds throughout the required range, without inheriting the old cutoff 100.

The inequalities `L>=(7/8)b^2`, `4b/L^2<6/b^3`, `1-2/b<=b alpha<=1`, and `K<4` are valid there. The cleared comparisons `b^2-48b+48>0`, `b^2-4b-6>0`, and `b^2-45b+48>0` have the stated signs. In particular replacing retained mass by `F-b` uses positive `alpha`.

## 2. Positive retained mass and its scale

For `g_b(x)=(1-2/b)x^2-sqrt(8)x+2-5/b`, the endpoint test at 2 gives `g_b(2)>1/3-13/b>=4/51>0`; its derivative is positive for `x>=2`. Thus `x<2` follows from `g_b(x)<=0`.

For `x_0=sqrt(1+1/b)`, the derivative of `g_b` is negative on `[0,x_0]`. Substitution and the tangent inequality yield exactly

    g_b(x_0)>1/6-89/(12b)-2/b^2.

Its cleared numerator `2b^2-89b-24` is positive for `b>=51`. Hence `x>x_0`, and `p>=x^2-1/b>1`. This proves `P>0` before the weighted volume or its normalized quantities are defined. Both `1<p<4` and `H<6b` are valid.

## 3. Excess-dependent argument e<1/2

Normalizing the coarse external charge while retaining `m=P(1+eb)` gives

    H_B/(pb)<=1+A+gamma e,
    A=(K+1)/(pb)+4b^2/L^2,
    gamma=4b^3/L^2.

This algebra is correct. The full core split gives the lower expression `1/(1+e+z)+e`, after only weakening `v<=1` and `e/(1-3/b)>=e`.

At `b>=51`, all bounds in source (9) hold. In particular the two tight comparisons are indeed

    256*400<49*51^2,
    256*19<2*49*51.

For `phi(e)=1/(1+e+z)+(1-gamma)e`, its derivative is positive on `e>=1/2` because `1-2/19-4/9>0`. The bound `z<1/50` gives

    1/(3/2+z)+1/2>22/19.

Subtracting `gamma/2<1/19` gives `phi(1/2)>21/19`, while `1+A<441/400<21/19`. Therefore the contradiction for every `e>=1/2` is valid. It yields `E/P<b/2` and `m<(21/10)b^3` without any unproved load saturation assumption.

## 4. Q certificate, paths, and scalar comparison

The imported `Q` formula was derived from finite used/unused weights, reciprocal and reciprocal-square estimates at `2P`, and the hub-kernel derivative bounds. It does not require the old cutoff 100 or 10000. At `b>=51`, its denominators are positive and the accepted derivation applies.

Throughout the full artificial path `a in [0,b]`, `b+1-a+E/P>=1+E/P>0`. Its upper bound `(38/25)b` follows from `E/P<b/2` and `1/b<=1/51`; the tight rational comparison is `3/2+1/51<38/25`. With `P>b^2`, the positive derivative term exceeds `625/1444>3/7`.

The three negative derivative terms are bounded by `5/b`, `11/b`, and `2/b` respectively. The middle constant is `2688/245<11`, as stated. Thus `partial_a Q>3/7-18/b>0` at every required point. At `a=0`, the derivative in `E` is greater than `(3-1)/b^3>0`, since `P>b^2`. Both scalar monotonicity steps are valid without graph realization of intermediate tuples.

For the final scalar bound, `sqrt(P+b)<(41/20)b` holds on the entire interval `b^2<=P<=4b^2`, `b>=51`. Also `sqrt(2)<17/12` and `b+1<=(52/51)b` give the displayed bound `sqrt(2)(b+1)<(221/153)b<(29/20)b`. Hence the rationalized AMGM denominator is less than `(637/51)b^3<13b^3`.

The positive-numerator condition is established before weakening the rational loss denominator. Retaining `1/(b+1)>=9/(10b)` then leads to the exact identity

    k^2/13-7k/8+101/40
      =(k-91/16)^2/13+47/1280>0.

Thus the scalar gap is strictly positive. The direction `F<=P+b` is correct and preserves the final lower bound for the original fractional matching mass.

## 5. Exact small-count exclusion and endpoint strictness

For terminal `b<=50`, the original degrees on the remaining side are at most `b^2-3b<=2350`. The retained fractional matching therefore gives `H>=(F-50)/2350`.

The threshold arithmetic is exact:

    8*2350^2+100=44,180,100,
    (F-50)^2-8*2350^2 F
      =F[F-44,180,100]+2500.

At and above the proposed threshold the last expression is strictly positive, including the equality endpoint. Both quantities being compared before squaring are positive. Hence `(F-50)/2350>sqrt(8F)`, contradicting nonnegative deficit in the bounded-count branch. Negative-deficit graphs already satisfy the desired strict inequality. Graphs with fewer than five vertices have bounded mass and are outside this range.

Finally the stated `b=50` obstruction is accurate: its exact numerator is `-2*50^3-300*50^2+108*50+36<0`. This blocks dropping the excess term as nonnegative in the specific absorption step. It does not prove the failure of another certificate at 50 or the existence of a graph counterexample, and the source correctly limits its claim.

## Disposition

**PASS**, no blocking correction requested. The strict all-graph theorem above `F=44,180,100` and the sufficient terminal cutoff 51 are accepted at the reviewed source hash. The finite conjecture below that mass, optimality, enumeration, and novelty remain outside the result. No numerical verification or public artifact was produced by this audit.
