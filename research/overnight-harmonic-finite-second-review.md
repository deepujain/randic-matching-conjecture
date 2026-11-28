# Independent second audit of the eventual strict harmonic bound

Reviewed source: `research/overnight-harmonic-finite-frontier.md`.

Accepted SHA-256:
`8183cf5456e5bbbdb4dd4a14c0174b9b582143a2fcb3255f1cdd849d61ff1b46`.

**PASS for the eventual finite theorem:** every finite simple graph with
maximum fractional matching mass F>=16*10000^4 satisfies

    H>sqrt(8F)-31/8.

The proof is a finite argument throughout; it does not infer an eventual
strict inequality from the previously proved limsup. This audit does not
establish the universal inequality below that threshold, historical
novelty, an extremal classification, or finite enumerability of the
remaining bounded-matching-mass range.

I reconstructed the proof directly without relying on the first
reviewer's verdict. The quantitative stability source at SHA-256
`a5c39a7b5fb4db1e8c0703d9194fbba82dbd4ceeb2a41a1460a7a13f90ae4b94`
was previously independently audited; the relevant finite estimates
are also explicitly reconstructed in the present source. No numerical
process, query, diagnostic, core/source edit, or publication was
performed. Only this report was written. This is an AI mathematical
audit, not external human peer review or proof-assistant verification.

## 1. Finite stability and sharper squared reciprocals

Under D>=0 and b>=10000, the source reproduces the valid leading-scale
and weighted-stability chain from the audited quantitative source.
It establishes P>0 before defining normalized matching quantities and
gives the finite region

    3b^2/2<=P<=5b^2/2,  0<=a<=36,
    0<=E/P<=6sqrt(b),   m=P+E<=16b^(5/2).

The derivation uses the exact count-dependent certificate, the unused
edge contribution and the cancellation sqrt(8)x-2<=x^2; it does not
presume the asymptotic sharp theorem or the present strict conclusion.

For t=2P, d_u>=L and c_u<=min(1,d_u/t), the first reciprocal
bound 1/d_u<=1/t+h_u follows in the two d_u versus t cases.
When d_u<t its positive excess can be multiplied by
1/d_u+1/t<=1/L+1/t, giving exactly the stated squared-reciprocal
bound. When d_u>=t both excesses are nonpositive, so both inequalities
remain valid without that multiplication argument.

The reciprocal-variable kernel has derivatives in [0,2], giving the
stated edgewise upper bound. The incidence sum is
(7b^2-3b)/(2t)+(4b-2)sum h_u. Substituting sum h_u=a/L,
and bounding the squared-reciprocal contribution separately, produces

    7b^2/(4P)+4ba/L,
    bm/P^2+4ma/L^2+2ma/(LP).

These are upper bounds on losses and therefore give the correct lower
certificate Q(a,E) after m=P+E. The used-edge denominator is
b+1-a+E/P, and the unused denominator b^2-3b is positive.

## 2. Monotonicity holds on the full comparison paths

First fix the actual P,E and hence m=P+E. For every a' between zero
and the actual a, the used denominator is at least b+1-36=b-35>0
and at most b+1+6sqrt(b)<11b/10. Thus differentiating Q throughout
that full interval is legitimate and gives

    Q_a=P/(b+1-a'+E/P)^2-4b/L-4m/L^2-2m/(LP).

The first term is at least 150/121. The losses are respectively at
most 5/b, 80/b^(3/2), and 24/b^(3/2), using only the fixed
actual tuple's stability bounds. Rounding their last two coefficients
to 110 is safe. At b>=10000 the losses are less than one, whereas
150/121>1. Therefore Q_a>0 on the entire a' interval, and
Q(actual a,E)>=Q(0,E). No realizability or graph-stability assertion
about the intermediate a' tuples is required.

Only after setting a=0 does the second path vary E' from the actual
E down to zero. Its denominator is always b+1+E'/P>0, and

    Q_E(0,E')=-1/(b+1+E'/P)^2
                +1/(b^2-3b)-b/P^2.

For every E'>=0 the negative reciprocal term is at least -1/b^2;
1/(b^2-3b)>=1/b^2+3/b^3; and b/P^2<=4/(9b^3).
The derivative is therefore at least (3-4/9)/b^3>0 throughout
this full path. This step needs no stability condition for the
intermediate E' values. Consequently

    H>=Q(a,E)>=Q(0,0)
       =P/(b+1)+2b-b(7b+4)/(4P).

Dropping the negative linear-in-b part of the internal edge count
earlier is conservative, not an equality assumption about a graph.
The relaxed scalar endpoint need not be graph-realizable.

## 3. Scalar inequality, signs, and strict margin

Writing R for the final scalar excess over sqrt(8(P+b))-31/8,
direct expansion gives

    R=G+7/8+1/(b+1)-b(7b+4)/(4P),
    G=(sqrt(P+b)-sqrt(2)(b+1))^2/(b+1).

If b(7b+4)/(4P)<=7/8, nonnegativity of G already gives
R>=1/(b+1)>0. In the other case, P_0=2b^2+3b+2 and
delta=P_0-P give the exact identity

    b(7b+4)/(4P)-7/8=(7delta-13b-14)/(8P)>0.

In particular delta>0 and its displayed numerator is positive.
This sign is necessary before using P>=3b^2/2 to bound that
subtracted quantity above by (7delta-13b-14)/(12b^2).
The source observes the sign before changing the denominator.

Rationalizing the square gives exactly

    G=delta^2/[(b+1)(sqrt(P+b)+sqrt(2)(b+1))^2].

At the stated range, sqrt(P+b)<8b/5,
sqrt(2)(b+1)<3b/2, and b+1<=101b/100. The denominator
is therefore less than (97061/10000)b^3<10b^3. Hence the
claimed weaker lower bound G>=delta^2/(10b^3) is valid.

Putting k=delta/b now yields precisely

    R>=[k^2/10-7k/12+13/12]/b
          +14/(12b^2)+1/(b+1).

The completed square is exact:

    k^2/10-7k/12+13/12
       =(k-35/12)^2/10+67/288.

Since 67/288 is strictly positive, the scalar excess R is strictly
positive in this second case as well. Strictness is supplied by this
finite margin (and by 1/(b+1) in the first case), not by a limit or
an unproved nonattainment assertion. Finally F<=P+b makes
sqrt(8(P+b))>=sqrt(8F), preserving the strict final bound.

## 4. Explicit threshold and remaining range

Set M=10000 and F>=16M^4. If D<0, the desired strict inequality
is immediate. Otherwise, if terminal b<=M, every original B degree
is at most M^2. Retaining mass at least F-M therefore yields
H>=(F-M)/M^2. With y=sqrt(F)>=4M^2 this and D>=0 imply
y^2-M<3M^2y, whereas y(y-3M^2)>=4M^4>M. This is impossible.
Thus b>M and the finite argument above applies. Graphs too small
for the greedy construction cannot have the threshold matching mass.

The threshold includes its equality endpoint. No finite or asymptotic
premise is silently extended to b<10000. The remaining F range
is bounded in matching mass but not in vertex count, so this result
does not authorize claiming that a finite graph enumeration settles
the universal conjecture. The source correctly preserves that boundary.

No blocking issue was found at the accepted hash, which was checked
again after completing the audit.
