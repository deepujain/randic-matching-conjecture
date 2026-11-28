# Independent audit of the manuscript's sharp asymptotic harmonic theorem

Reviewed artifact: `manuscript.tex`.

Accepted SHA-256:
`5382e4f0a07bb1060ddf61e66c5b3692166fe2c1c07065d1760d5bacc219be62`.

**PASS for mathematical integration.** The manuscript faithfully imports
the accepted sharp universal asymptotic bound

    limsup_(F->infinity) [sqrt(8F)-H] <=31/8

and its rank consequence. The private-leaf sequence proves optimality
of this asymptotic constant for both parameters. This does not establish
the finite universal inequality with error 31/8, a convergence rate,
an extremal classification, or historical novelty.

Comparison source: `overnight-harmonic-effective-cross-volume.md`,
SHA-256 `5ebd4063ecac0518df8eda10cd4bbf308abca2349e673250beb58acd626ea215`.
Its independent source review has SHA-256
`c99e57898c08c94b04c328d636c7d4cf3054ac5412c38c71261ff6d7e97f9c33`.
The preceding manuscript checkpoint was
`fd39d1d2f4af36efa2baae5fffb13a0372532395304b198e66a14ddb1db52fb6`.
The mathematical diff was read directly. The final display was subsequently
reformatted into an aligned chain without changing its mathematics;
retained loads and T were defined locally with P>0, and the preceding
subsection was explicitly described as preliminary. The refreshed diff
was read and the accepted hash above includes those improvements.

This is a symbolic AI artifact audit, not external human peer review,
proof-assistant verification, PDF inspection, or a literature-priority
determination. No numerical run, query, source/core edit, or publication
was performed by this reviewer; only this review report was written.

## Leading scale and normalized split

The sharp proof uses the prior count-dependent certificate rather than
assuming the conditional 31/8 theorem's stronger degree floor. For any
nonnegative-deficit sequence, the bounded-count estimate forces b to tend
to infinity. The positive quadratic coefficient first bounds
x=sqrt(F)/b; every possible limit must be sqrt(2). Thus F/b^2 and
P/b^2 tend to 2, H/b tends to 4, and P is positive eventually.

The used/unused estimate retains the unused contribution E/(b+Delta).
Before normalizing, that term gives E=O(b^3), hence m=O(b^3).
The external lower bound then gives limsup H_Y/b<=2. In the normalized
inequality the first denominator is exactly 1/b+v+e, with v=w/b and
e=E/(Pb); replacing b+Delta by its upper bound b^2-3b gives the
valid lower bound in the second term. Boundedness precedes selection
of subsequential limits. A zero limiting v+e is explicitly excluded.
The inequality 1/(v+e)+e<=1, together with v<=1, forces precisely
(v,e)=(1,0). Consequently w/b tends to 1 and m=o(b^3).
There is no circular use of the final constant in these steps.

## Exceptional hubs and limit order

The coefficients c_u are at most both 1 and d_u/(2P). For every fixed
eta in (0,1), the number of vertices below degree (1-eta)2P is at most
(b-w)/eta=o(b). Their original degrees still have the independently
proved lower bound L_b~b^2. This is sufficient for their reciprocal
and internal-kernel contributions to be o(1); the argument does not
claim that every selected vertex has degree at least 4b^2.

For fixed eta, the good vertices give reciprocal loss limsup at most
1/[2(1-eta)] and kernel loss limsup at most 3/[8(1-eta)]. There
are at most o(b^2) edges meeting bad vertices, each with kernel at
most 3/L_b. The residual term is bounded by 4mb/L_b^2=o(1).
The manuscript explicitly takes the graph limit first and eta down
to zero afterward. The resulting external loss 1/2+3/8=7/8 is valid.

## Constant collection, uniformity, rank, and sharpness

The aligned AM-GM chain preserves the exact identity

    (F-b)/(b+1)+2b-7/8
      =F/(b+1)+2(b+1)-31/8+1/(b+1).

AM-GM bounds its first two terms below by sqrt(8F), yielding the
claimed sequence bound. If uniformity failed, graphs with arbitrarily
large F and deficit above 31/8 plus a fixed positive tolerance would
give a nonnegative-deficit sequence contradicting that bound. Thus
the conclusion has the required uniform all-graph quantifier; it
is not merely a result for one chosen construction.

For any sequence with r tending to infinity, r<=2F implies F tends
to infinity and 2sqrt(r)-H<=sqrt(8F)-H. This proves the separate
rank limsup claim. The verified private-leaf sequence has r=2F
and deficit tending to 31/8, so it supplies both lower obstructions.
No finite attainment claim is needed.

The abstract, theorem and final discussion correctly separate the
sharp asymptotic result from the finite universal interval
[31/8,185/6]. Novelty remains expressly unconfirmed. The preceding
13/2 subsection's interval [31/8,13/2] is correctly described as a
preliminary bound superseded by the next theorem. The refreshed local
definition of T also resolves the prior optional exposition concern.

No blocking mathematical integration issue was found at the accepted
hash. This acceptance applies only to that artifact and these claims.
