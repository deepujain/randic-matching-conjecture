# Independent audit of the quantitative harmonic stability bound

Reviewed source: `research/overnight-harmonic-quantitative-stability.md`.

Accepted SHA-256:
`a5c39a7b5fb4db1e8c0703d9194fbba82dbd4ceeb2a41a1460a7a13f90ae4b94`.

**PASS for the stated explicit theorem:** every finite simple graph with
maximum fractional matching mass F>=16*10000^4 satisfies

    H >= sqrt(8F)-31/8-200 F^(-1/4).

The proof actually obtains 165 in place of 200 after the same coarse
threshold reduction. This is an explicit error-rate result, not the
finite universal inequality with additive error 31/8. No assertion for
all graphs below the threshold, historical novelty, or optimal rate
follows from this acceptance.

The accepted finite greedy certificate is the input; the sharp
asymptotic conclusion is not used as a premise. This audit reconstructs
the explicit inequalities and their rounding symbolically. No numerical
process, search, query, diagnostic, core/source edit, or publication was
performed. Only this report was written. This is an AI mathematical
audit, not formal verification or external human peer review.

## 1. Greedy inputs and leading scale

For b>=100, L>=47b^2/50 and 4b/L^2<=5/b^3 follow from
L=b^2-6b+6. The bounds 1-2/b<=b alpha<=1 and K<175/47<4
are valid. Combining them with the nonnegative-deficit premise gives

    (1-2/b)x^2+2-5/b <=sqrt(8)x,

with the constant term justified by K+b alpha<5. The quadratic
contradicts x>=4, since its quadratic term alone is at least
(49/50)*4x>sqrt(8)x and the remaining term is positive.
Rearrangement gives (x-sqrt(2))^2<37/b, so the rounded 7/sqrt(b)
bound is valid. Since x+sqrt(2)<6, the claimed 42/sqrt(b) bound
on |q-2| follows. Retention loses at most b mass; hence
|p-2|<=43/sqrt(b). For b>=10000 these imply

    3/2<=p<=5/2,    q<=2+42/100<5/2.

The stated H<=5b follows from H/b<=4+21/sqrt(b). In particular,
P is positive before the weighted normalization is used.

The unused term gives E<=5b^3. Together with P<=5b^2/2 this
gives m<=6b^3. The coarse external loss is less than
4+5m/b^3<=34, yielding H_ext>=2b-34. The cancellation

    sqrt(8)x-2 <= x^2=q <=p+1/b

is exact, as the first difference is (x-sqrt(2))^2. Thus
H_B/(pb)<=1+35/(pb)<=1+24/b. It introduces no square-root
error at this step.

## 2. Weighted stability and all explicit constants

The normalized used/unused inequality has the correct denominator
directions: replacing b+Delta by its upper bound b^2-3b lowers
the unused contribution. Dropping its factor 1/(1-3/b)>=1 gives
f=1/(v+e+z)+e<=1+24/b. Initially e<=5/p<=10/3.
With Q=1+e+z, the base expression is

    1/Q+e =1+(e^2+ez-z)/Q.

Consequently e^2/Q<=24/b+z/Q<=25/b. Initially Q<6, giving
e<13/sqrt(b). As b>=10000 this gives Q<6/5. Substitution
then gives e^2<=30/b and the valid rounded bound e<=6/sqrt(b).

For a=1-v, the exact reciprocal difference is
a/[(v+e+z)(1+e+z)]>=a/Q^2>=25a/36.
The base expression is at least 1-z, since Q>=1 and
e^2+ez>=0. Hence 25a/36<=25/b, giving a<=36/b and
b-w<=36 without an exceptional-set argument.

Finally E=ePb<=15b^(5/2); adding P<=5b^2/2 gives
m<=16b^(5/2), since 5/(2sqrt(b))<=1/40<1 at this threshold.
All these are finite bounds under the stated hypotheses.

## 3. Reciprocal and kernel charge

The inequality 1/d_u<=1/t+(1-c_u)/L is correct in both
d_u>=t and d_u<t cases, using d_u>=L and c_u<=d_u/t.
The reciprocal-variable kernel k(r,s)=2r+2s-2rs/(r+s)
has both partial derivatives in [0,2] on the positive quadrant.
Monotonicity followed by its coordinatewise Lipschitz bound therefore
gives K_0(d_u,d_v)<=3/t+2h_u+2h_v.

Counting hub-edge incidences gives exactly

    (7b^2-3b)/(2t)+(4b-2)sum h_u.

Using t=2P and b-w<=36 bounds this by
7/(4p)+154/b, because 144*(50/47)=7200/47<154.
The correction to 7/8 is at most

    7|2-p|/(8p) <= [301/12]/sqrt(b)<26/sqrt(b).

The final external term is at most
64*(50/47)^2/sqrt(b)<80/sqrt(b), where the strict comparison
is the integer inequality 160000<176720. Also
154/b<=154/(100sqrt(b)). Therefore the total error coefficient
is at most 26+80+154/100=10754/100<110. The asserted

    H_ext >=2b-7/8-110/sqrt(b)

is valid with room in its rounding. Every vertex and internal hub edge
is accounted for; no unquantified limiting estimate enters this step.

## 4. AM-GM, parameter conversion, and uniform threshold

The exact collection of constants is

    (F-b)/(b+1)+2b-7/8
      =F/(b+1)+2(b+1)-31/8+1/(b+1).

AM-GM bounds the first two terms below by sqrt(8F). Since q<=5/2,
b^(-1/2)=q^(1/4)F^(-1/4)<(3/2)F^(-1/4), using
5/2<(3/2)^4. The error coefficient 110 therefore becomes 165,
which is below the stated rounded 200.

To remove the b hypothesis, set M=10000 and F>=16M^4.
Negative deficit already implies the result. If nonnegative deficit
had b<=M, all original B degrees would be at most M^2 and the
retained-mass bound gives H>=(F-M)/M^2. With y=sqrt(F)>=4M^2,
combining this with H<=sqrt(8F) gives

    y^2-M <3M^2 y.

But y(y-3M^2)>=4M^4>M, a contradiction. Thus b>M and
all earlier estimates apply. The argument also handles the possibility
of very few vertices: their fractional matching mass cannot reach
the stated threshold.

It follows that the final theorem has an all-graph quantifier above
the explicit threshold, rather than applying only to one sequence or
one family. The sufficient epsilon threshold stated in the source
is valid for every positive epsilon. This review does not establish
the error-free eventual or finite 31/8 inequality.

No blocking issue was found at the accepted hash. The source and its
hash were checked again after completing this audit.
