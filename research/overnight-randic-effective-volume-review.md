# Independent audit of original-volume Randić localization

Reviewed source: `research/overnight-randic-effective-volume.md`.

Accepted SHA-256:
`43a033869b9c10eb0ad81481c261bf2bb591dc4ed8a09115dfee726f7f99296b`.

**PASS for the stated universal asymptotic theorem and power error:**

    R >= sqrt(3)*2^(1/3) F^(2/3)-O(F^(5/9)),

with an absolute implicit constant. The necessary internal-hub fraction
for a sequence saturating this coefficient also follows as stated.
Neither sharpness, existence of such a saturating sequence, the target
coefficient 3/2^(1/3), nor literature novelty is established.

This audit reconstructs the inequalities directly. No induced-subgraph
index comparison, soft existence theorem, or deletion monotonicity is
used. All degree-dependent quantities remain original-graph quantities.
No numerical process, query, diagnostic, source/core edit or publication
was performed; only this report was written. This is an AI mathematical
audit, not external human peer review or formal verification.

## 1. Signed original volume and low-degree localization

Zeroing matching weights meeting H loses at most |H| mass by summing
their feasible vertex loads. The degree-volume inequality gives
|H|<=2m/D, establishing f>=F-2m/D. Retained load exists only in L
and is at most one at each vertex. AM-GM therefore gives

    T=sum z_uv sqrt(d_u d_v)
       <=(1/2)sum_(v in L) d_v
       =l+c/2=(m+l-k)/2.

The negative k term is correct: H-H edges contribute zero to the
L degree volume, whereas L-L edges contribute twice. The formula
does not replace original degrees by induced L degrees. Positive
retained mass implies T>0 and hence alpha>0. Also alpha<=1.
Every L-L edge has sqrt(d_u d_v)<=D, so its original Randić
weight is at least 1/D and l<=RD follows without a transfer step.

## 2. The block spectral bound and its linked parameter

Splitting an arbitrary real unit Rayleigh vector into H,L lengths u,v
gives the stated upper bound a u^2+2sqrt(c)uv for the H-plus-cross
matrix. Its maximum is the larger eigenvalue of the displayed 2-by-2
matrix; replacing a by sqrt(2k) only increases it. The L block has
operator norm at most sqrt(2l), so adding that norm gives (5).
This also holds for empty blocks.

The square of the first term in (5) is

    k+c+sqrt(k^2+2kc).

Dividing by m and using c/m<=1-h gives the valid upper bound
1+sqrt(h(2-h)). Thus beta_0(h) is correctly linked to the same
h=k/m that lowers alpha. Adding sqrt(2q) and then imposing the
independent cap rho^2<=2m yields the finite beta in [1,2]. The
perturbation term is at most 4sqrt(q)+2q, since beta_0<=2.
No equality or compatible graph realization of these relaxations
is assumed.

## 3. Complementary coefficients and the parameter constant

Every retained matching coefficient satisfies 0<=z_e<=1. Applying
Cauchy separately to z_e and 1-z_e therefore gives used contribution
at least f^2/T and unused contribution at least (m-f)^2/(S-T).
Replacing the latter denominator by the larger S is conservative.
When unused mass is zero the weakened bound contributes zero and
requires no division by S-T.

The vector sqrt(d_v), including zero coordinates at isolates, has
squared norm 2m and adjacency quadratic form 2S. Hence
S<=m rho<=m sqrt(beta m). Substituting T<=alpha m and expanding
(m-f)^2 gives the asserted lower bound with error
2f/(sqrt(beta)sqrt(m)); the omitted f^2 term is nonnegative.

Minimizing f^2/(alpha m)+sqrt(m/beta) over m>0 gives exactly

    3 f^(2/3)/[2^(2/3)(alpha beta)^(1/3)].

Finally f^2<=R T<=alpha Rm bounds the error above by
2sqrt(alpha/beta)sqrt(R). Moving it to the left proves the finite
certificate (9) with the stated constant and sign. Dependence of
the actual alpha,beta on the graph does not prevent applying the
scalar minimum: they are fixed positive parameters for that graph.

## 4. Coupled scalar maximum

Write alpha=(1-h)/2+q/2. Expanding alpha beta with the spectral
perturbation bound, using alpha<=1 and beta_0<=2, gives

    alpha beta <=[(1-h)/2] beta_0(h)+4sqrt(q)+3q.

The q coefficient is correct: q beta_0/2<=q and the remaining
perturbation contributes at most 4sqrt(q)+2q. With y=1-h,
the leading expression is J(y)=y(1+sqrt(1-y^2))/2.
Its interior derivative equation reduces to
2s^2+s-1=0, s=sqrt(1-y^2) in (0,1), giving uniquely
s=1/2 and y=sqrt(3)/2. The endpoint values are 0 and 1/2,
both below A=3sqrt(3)/8. This proves the claimed unique global
maximum, not just a local critical value.

The resulting coefficient simplifies exactly to

    3/[2^(2/3)A^(1/3)]=(6sqrt(3))^(1/3)
                          =sqrt(3)*2^(1/3).

The stated comparison with the smaller prior coefficients and with
the larger target is consistent with these exact expressions.

## 5. Uniform power error and absolute constant

The original-graph inequalities F^2<=Rm and m<=2R^2 give the
two-sided edge scale under R<=C F^(2/3). With D=F^(4/9),
the matching loss is at most 4C^2 F^(8/9), while

    q<=RD/m<=C^2 F^(-2/9).

Thus the relative retained-mass error and sqrt(q) perturbation are
both O_C(F^(-1/9)). In particular retained mass is positive
eventually before it is inserted into the finite parameter lemma.
The displayed finite certificate (16) is valid under the stated
bounded-ratio hypothesis and positivity of its retained-mass lower
bound. Since alpha<=1 and beta>=1, enlarging the left correction
to 2sqrt(R) is conservative.

For fixed C, bounding derivatives of the relevant powers on a compact
positive neighborhood gives coefficient error O_C(F^(-1/9));
multiplication by F^(2/3) gives O_C(F^(5/9)). The moved square-root
term is O_C(F^(1/3)), of smaller order. This justifies the error
exponent without a formal expansion outside its domain.

Taking C=3 makes the constants and sufficiently-large-F threshold
absolute. Graphs outside that bounded-ratio class already satisfy
a stronger lower bound because 3>sqrt(3)*2^(1/3). If an all-F
version of the O notation is desired, enlarging the absolute constant
covers the remaining bounded F range using R>=0; F=0 is immediate.
This establishes the uniform universal interpretation and its liminf
consequence, not merely one particular bounded-ratio sequence.

## 6. Conditional saturation necessity and its limits

If a sequence has R/F^(2/3) tending exactly to the new coefficient,
it is eventually bounded in ratio. On its threshold partition,
q tends to zero, f/F tends to one, and the correction in (9)
is negligible relative to F^(2/3). For any convergent subsequence
of h, if its limiting J value were strictly below A, the certificate
would force a strictly larger limiting coefficient. A zero limiting
J likewise cannot escape the argument: alpha beta then tends to
zero and the normalized right side of (9) diverges. Hence the unique
maximizer forces h->1-sqrt(3)/2.

This is only a necessary condition under the stated hypothetical
saturation. It neither constructs saturating graphs nor proves that
the simultaneous matching, spectral and complementary inequalities
can approach equality there. The result could be vacuous if a stronger
universal coefficient holds. For the known target family, the chosen
threshold separates the hubs from the peripheral part and h->0;
the same argument then recovers 3/2^(1/3) for that regime. This is
not a proof that every bounded-ratio graph has h->0.

No blocking issue was found at the accepted source hash, checked
again after this audit. The new coefficient and its necessity claim
can be used with precisely the mathematical and novelty boundaries
stated above.
