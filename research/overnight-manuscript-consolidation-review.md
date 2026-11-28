# Independent audit of the consolidated harmonic manuscript changes

Reviewed artifact: `manuscript.tex`.

Accepted SHA-256:
`225874e54e93555585d2954e4ee515eb9d10a51aa7697391efa6e74a31ae50dc`.

**PASS for the consolidated mathematical changes.** The manuscript
correctly replaces the conservative harmonic error 285 by 185/6,
includes the finite envelope with its full domain split, and proves
the private-leaf 31/8 lower obstruction simultaneously for fractional
matching and adjacency rank. It preserves the distinction between a
family theorem and an all-graph statement. No correction is requested.

This is a symbolic artifact audit, not a new numerical verification,
LaTeX compilation or PDF layout inspection. No numerical process,
query, source/core edit, or publication was run. Independent agent
review does not certify historical novelty or external peer review.

## Source cross-checks

The universal finite proof was compared directly with
`overnight-harmonic-finite-envelope.md`, accepted SHA-256
`472ef2b424312967e926d5895e162987839d81f883f307bd5a277a77836d914c`,
and its independent review. The private-leaf formula and rank argument
were compared with `overnight-harmonic-extremal-family.md`, accepted
SHA-256 `32274437efa192e84674917e3526575d11b8f4b6237873a2b551112fb7c9cee3`,
and its current review. The closing family-scope sentence was compared
with the independently accepted linear extension
`overnight-harmonic-family-extension.md`, SHA-256
`852649324bf825fed45c084439d96facee1f84e2af9faf4385d8b0880bb813ce`,
and `overnight-harmonic-family-extension-review.md`.

The current source and its Git diff were read in full. The Randić
proof sections have no changes in that diff; the mathematical changes
are confined to the harmonic theorem, its finite proof, the explicit
rank consequence, and the new additive-obstruction subsection.

## 1. Prefix cutoff and retained mass

The prefix lemma still uses original graph degrees and has the correct
endpoint-charge subtraction. Its resulting mass estimate is

    F <= D(H-k)+k(k+1)/2.

Taking k=ceil(H) has the correct sign for dropping its first term.
The k>=n and edgeless alternatives are explicitly retained.

For Q=5H/3, K=Q+1 and D=25H/12+5/4, the manuscript correctly
uses j=ceil(Q), j-H>=2H/3, j<=Q+1 and j-1<=Q to bound the
next degree by D. The case j>=n covers a missing next degree.
Thus the hub count is at most K, and each particular hub has at most
K-1=Q hub neighbors. This justifies the later statement about Q
neighbors outside Y even though Q and K are real numbers.

Zeroing matching weights on edges meeting the hubs loses at most K
mass. For P>0, there is a positively weighted edge inside Y, so its
full harmonic contribution y is positive. The manuscript's divisions
by P and y therefore have nonzero denominators on their stated domain.
The internal-neighbor part of T is at most e(Y), while each hub
contributes at most min(d_u,2P)/2. Consequently

    P^2 <= yT <= Dy^2+Pwy

and the rearranged lower bound on w are valid. No induced degree
has been substituted for an original degree in this calculation.

## 2. Scalar charge and finite envelope

Under P>=4D, Q<=4D/5 makes the cross-edge lower bound c(d)
positive and ensures 0<alpha<2. The derivative sign polynomial
in the manuscript changes from positive to negative at its positive
root, so the ratio has no interior minimum on [D,2P].

At D the required scalar difference decreases in q=Q/D; evaluating
at q=4/5 gives exactly (2x-1)(x-4)/5>=0 for x=P/D>=4.
The d>=2P branch uses an increasing c(d). Thus the scalar charge
is correct, including P=4D.

Summing cross edges counts each once and keeps them disjoint from
E(Y). The substitution into H is in the correct direction because
alpha>0. Moreover 1-alpha D/P>1/2, so the AM-GM step and its
nonnegative squaring are legitimate. The subsequent bounds give

    H^2 >= 8P-4Q-20D.

The split F>=10H+6=K+4D supplies P>=4D, hence every prior
denominator and scalar hypothesis. Substitution gives exactly

    8F <= H^2+(185/3)H+33 < (H+185/6)^2.

The strict last inequality follows from 33<(185/6)^2; the linear
coefficient is unchanged by that completion of the square.

The complementary branch F<10H+6 yields 8F<80H+48, and the
displayed identity

    (H+21)^2-(80H+48)=(H-19)^2+32>0

is exact. Since 21<185/6, this branch has the claimed bound too.
It includes P=0 and all cases P<4D, so no finite case is dropped.
The edgeless case is handled separately. The rank consequence follows
in the correct direction from r<=2F.

## 3. Private-leaf lower obstruction and exact rank

For a=4b^2, the core matching and all b private hub-leaf edges form
a perfect matching on a+2b vertices. Hence F=(a+2b)/2 exactly.
The core, hub and leaf degrees are respectively b+1, a+b and 1.
Counting the four edge classes gives precisely the manuscript's
harmonic formula.

Its four asymptotic contributions are

    2b-2+O(1/b), 2b-1+O(1/b), 1/8+O(1/b), O(1/b).

Thus H=4b-23/8+O(1/b), while sqrt(8F)=4b+1+O(1/b), and
the deficit tends to 31/8. No finite equality or exact extremal
classification is inferred from this limit.

The adjacency-kernel proof is complete: leaves force hub coordinates
to vanish; the invertible matching block forces core coordinates to
vanish; hub equations then force leaf coordinates to vanish. Thus
r=a+2b=2F exactly, so the rank deficit has the same limit. The
universal lower bound on either optimal additive constant and the
proved upper bound therefore give the stated interval
[31/8,185/6]. The manuscript correctly leaves the exact all-graph
constant unresolved.

The final repository-family statement matches the reviewed extension:
even a>=b+1, arbitrary hub graph, independent satellites adjacent
only to hubs, and the matching core fully joined to the hubs. Its
31/8 best-constant statement is explicitly class restricted. The
manuscript does not promote it to an all-graph reduction.

## 4. Randić proof and claim boundaries

The complementary-weight proof of R>=F^(2/3), the weaker general
asymptotic refinement, and their sharpness/rank arguments are unchanged
by these edits. The harmonic changes introduce no new premise into
those arguments. The shared rank certificate r<=2F also remains
unchanged and is used correctly for the sharper harmonic consequence.

The manuscript continues to distinguish uniform constants from
asymptotic coefficients, finite diagnostics from proof, maximum
fractional matching from minimum maximal matching, and an independent
agent audit from external refereeing. The construction is attributed
as a variant of published joins, with no priority claim. This artifact
audit accepts the stated mathematics; it does not resolve the remaining
specific literature-access and citation-coverage questions.

No mathematical correction is requested at the recorded manuscript
hash. Compilation success, PDF appearance, historical priority and
the optimal all-graph additive constant remain separate checks.
