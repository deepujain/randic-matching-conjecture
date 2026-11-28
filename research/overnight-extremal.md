# Overnight extremal and inequality-slack branch

Date: 28 November 2026. Role: extremal/asymptotic analyst. Scope: symbolic work on the current graph constructions and inequalities; one deterministic exploratory numerical calculation lasting 0.0027 seconds. No graph search, random seed, paid compute, core edits, or publication. New deductions below require independent mathematical review and a separate novelty audit. The complementary-weight argument in Section 2 was proposed by the research lead and independently audited here; this branch supplied its polynomial reduction and positivity certificate.

## 1. The existing family is already asymptotically optimized

Let G(a,b) be K_{a,b} with a perfect matching inside each part, where a,b are positive even integers. The manuscript certifies rank r=a+b and

    R = a/[2(b+1)] + b/[2(a+1)] + ab/sqrt((a+1)(b+1)).

Within this entire two-parameter family,

    liminf_{a+b -> infinity} R/(a+b)^(2/3) = 3/2.

Proof: assume a>=b. If b/a stays bounded below on a subsequence, the cross-edge term is order a+b, so its normalized ratio diverges. If b stays bounded, the first term is order a, with the same conclusion. Thus a bounded normalized ratio requires b->infinity and b=o(a). Uniformly along any such sequence,

    R = (1+o(1)) [a/(2b) + sqrt(ab)] + nonnegative remainder.

Put x=b/a^(1/3). The normalized leading expression is g(x)=1/(2x)+sqrt(x). It diverges as x tends to zero or infinity and has unique minimum 3/2 at x=1. For example, putting u=sqrt(x),

    g(x)-3/2 = (u-1)^2(2u+1)/(2u^2) >= 0.

Consequently the manuscript's a=t^3-1,b=t-1 sequence is already leading-order optimal in this construction class. Merely adjusting its parameters cannot improve the leading constant. The family operation itself is prior art, as the revised manuscript acknowledges.

For the bipartite double cover, both R and r double. Therefore this construction gives the asymptotic ratio

    R/r^(2/3) -> 3/2^(2/3) = approximately 1.88988.

These are upper bounds on the relevant extremal infima, not universal lower bounds.

More generally, replacing the matching in the large part by a fixed positive delta-regular graph gives leading expression

    delta/(2x) + sqrt(x),

minimized at x=delta^(2/3), with value (3/2)delta^(1/3). Thus fixed-degree regular substitutions cannot improve the matching case delta=1. A rank deficiency in the substituted graph cannot improve R/r^(2/3) relative to R/(a+b)^(2/3). This does not cover arbitrary irregular graphs or arbitrary edge patterns.

## 2. Complementary fractional weights repair a major source of slack

Let z be any fractional matching: 0<=z_e<=1 and sum_{e incident v}z_e<=1. Put

    F=sum z_e, T=sum z_e sqrt(d_u d_v),
    S=sum sqrt(d_u d_v), m=|E|.

The existing AM-GM step gives T<=m; the spectral step gives S<=m*rho<=m*sqrt(2m). Applying weighted Cauchy separately to z and 1-z gives

    R >= F^2/T + (m-F)^2/(S-T).                         (1)

The old proof dropped the entire second term. This prevents its equality conditions from reflecting the large number of edges needed to support the degrees of a large matching.

Take F>=1. If m>2F^2, the classical R>=sqrt(m/2) gives R>F>=F^(2/3). Otherwise m<=2F^2. Replace S by B=m*sqrt(2m) in (1). For fixed B the derivative of

    f(T)=F^2/T+(m-F)^2/(B-T)

is nonpositive until T=F*B/m=F*sqrt(2m), which is at least m. Hence, for 0<T<=m,

    R >= F^2/m + (m-F)^2/[m(sqrt(2m)-1)].               (2)

The case m=F is immediate directly: every positive edge has z_e=1, so the graph is a matching, R=F>=F^(2/3). This avoids any zero-denominator interpretation in (1).

## 3. Candidate exact theorem: R >= (nu*)^(2/3)

Here nu* is the maximum fractional matching mass. A nonempty graph has nu*>=1. I find the following proof valid, pending independent review.

For 1<=F<=3, let n_+ be the number of nonisolated vertices. Since n_+>=2F, the classical minimum-index theorem gives

    R >= sqrt(n_+-1) >= sqrt(2F-1) >= F^(2/3).

The last inequality follows because 2F-1-F^(4/3) is concave on [1,3] and is nonnegative at both endpoints. The classical minimum-index theorem is the existing Bollobas-Erdos result, not a new ingredient; its hypotheses must be cited accurately for disconnected graphs without isolated vertices too.

For F>=3 it remains to analyze (2). Put y=F^(1/3), x=sqrt(2m), u=x/y^2. The difference between the right side of (2) and F^(2/3), multiplied by its positive denominator 2x(x-1), is

    x^3 - 2y^2 x^2 + (2y^2-4y^3)x + 4y^6
      = y^6 [u^3-2u^2-c(y)u+4],
    c(y)=4/y-2/y^2.

For y>=3^(1/3)>sqrt(2), c is decreasing and

    c(y) <= 2sqrt(2)-1 < 11/6.

The last strict inequality follows from sqrt(2)<17/12. The exact identity

    u^3-2u^2-(11/6)u+4
      = u(u-5/3)^2 + (4/3)(u-83/48)^2 + 23/1728

is positive for every u>=0. Therefore the bracket above is positive as well. This proves the desired inequality for F>=3, and thus for every feasible fractional mass F>=1.

Choosing F=nu* would establish

    R >= (nu*)^(2/3) >= nu^(2/3),
    r <= 2nu* <= 2R^(3/2).

The coefficient 1 in the matching statement is uniformly sharp by K2. The rank coefficient 2 is uniformly sharp by K2 as well. Uniform finite sharpness does not establish the optimal large-r constant. This deduction would prove the stronger c=1 suggestion following the 2024 Conjecture 9 if its proof and novelty both survive separate audits. It is not yet a publication-priority claim.

## 4. A stronger large-parameter refinement

Even without the one-variable positivity argument, (1) yields a useful closed-form asymptotic improvement. Retaining S<=m*sqrt(2m) and dropping T from the second denominator gives

    R >= F^2/m + (m-F)^2/[m sqrt(2m)]
      >= F^2/m + sqrt(m/2) - sqrt(2)F/sqrt(m).

The first two terms are at least (3/2)F^(2/3), by minimization or AM-GM. The existing F^2<=Rm gives F/sqrt(m)<=sqrt(R). Consequently

    R + sqrt(2R) >= (3/2)F^(2/3),                       (3)
    R >= 1+(3/2)F^(2/3)-sqrt(1+3F^(2/3)).              (4)

Thus R>=(3/2-o(1))F^(2/3) as F->infinity, for arbitrary graphs. In rank language, using F>=r/2,

    R >= [3/2^(5/3)-o(1)] r^(2/3).

This has the same leading matching constant as the 2024 theorem restricted to nearly-perfect matchings, now without that restriction if the argument is valid. It still leaves a factor 2^(2/3) between the lower constant and the existing family.

For triangle-free graphs, the classical spectral bound rho<=sqrt(m) permits the analogous calculation

    R + 2sqrt(R) >= [3/2^(2/3)] F^(2/3),
    R >= (sqrt(1+[3/2^(2/3)]F^(2/3))-1)^2.

Hence the triangle-free rank lower coefficient is asymptotically 3/2^(4/3), approximately 1.19055. The displayed bipartite double-cover family has coefficient approximately 1.88988, again a gap of 2^(2/3). These derived refinements need independent review; the triangle-free spectral premise is prior art.

## 5. What equality and near-equality actually require

The old chain F^2<=Rm and m<=2R^2 cannot be asymptotically saturated by the current extremal examples. For a=t^3+o(t^3),b=t+o(t), matching mass F~t^3/2,

    R~(3/2)t^2, m~t^4,
    F^2/(Rm)->1/6, and m/R^2->4/9.

Most Randić mass outside the matching was discarded by the old proof. Restoring it is substantive; it explains why an improved coefficient is possible without finding a new graph.

In the refined asymptotic argument the remaining factor comes from replacing rho by sqrt(2m). Dense cliques nearly saturate this spectral bound, whereas the unbalanced matched complete-bipartite family has rho~sqrt(m). However, simply replacing sqrt(2m) by sqrt(m) for arbitrary graphs is false. One must quantify the incompatibility between clique-like spectral concentration and the fractional-matching weight distribution before claiming the family constant 3/2 is universally optimal for rank.

A natural extremal target is therefore liminf R/r^(2/3)=3/2 for general graphs, and 3/2^(2/3) for triangle-free graphs. These are conjectural targets motivated by existing families, not newly established theorems or independently established novel conjectures. The corresponding large-matching target is (3/2)2^(2/3) in general and 3 in the double-cover bipartite class. The finite c=1 question is a separate question, controlled by K2.

## 6. Exploration record

One deterministic Python loop evaluated the right side of (2) for integer F=1,...,30 and integer m=F,...,2F^2. It ran for 0.002620125 seconds according to perf_counter. No seed applies. The purpose was conjecture diagnosis, not proof. It found the one-variable lower bound alone below F^(2/3) at F=2,m=4 (approximately 1.546918 versus 1.587401), motivating the separate small-F argument. At every integer F>=3 in that range its minimum exceeded F^(2/3). The polynomial identity in Section 3 replaces this finite check with an analytical proof for all real F>=3.

Reproduction command, run from the repository root:

```sh
python3 - <<'PY'
import math,time
start=time.perf_counter()
for k in range(1,31):
    vals=[(k*k/m+(m-k)**2/(m*(math.sqrt(2*m)-1)),m)
          for m in range(k,2*k*k+1)]
    v,m=min(vals)
    print(k,m,round(v,8),round(k**(2/3),8),round(v/k**(2/3),8))
print('seconds',time.perf_counter()-start)
PY
```

## 7. Disposition

The family optimization is complete within its stated class. More parameter enumeration is not justified. The complementary-weight inequality, exact c=1 argument and finite refinements should now receive adversarial mathematical review. If validated and not superseded in the literature, they are a more substantial contribution than additional finite registry counterexamples. No manuscript or public claim should be promoted on this report alone.
