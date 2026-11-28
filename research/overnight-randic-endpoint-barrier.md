# What the endpoint surplus certificate can and cannot pay

Written 2026-11-28. Bounded symbolic continuation. Candidate finite
calculations below require independent exact-artifact review. This note
does not improve the accepted endpoint remainder exponent 8/15. It
identifies a sharp scalar loss within its surplus ledger, an actual
graph obstruction to a smaller retained-degree cutoff, and a finite
barrier for the current separate error envelopes. These are different
statements: no graph is claimed to realize all the envelope losses
simultaneously, and no graph-theoretic lower bound of order F^(8/15)
is proved.

Only this note was written. Queries zero; numerical/search time zero;
seeds none. No delegate, core edit, publication or commit was used.

## Sources and scope

The endpoint source read directly was
`overnight-randic-endpoint-remainder.md`, SHA-256
`93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.
The Research Lead reported two independent PASS audits of that exact
source before this task. Its dependency ledgers were also read:

- `overnight-randic-adaptive-remainder.md`, SHA-256
  `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`;
- `overnight-randic-iterated-remainder.md`, SHA-256
  `d5d55c401a71b815cf7d726da3b0efd3b436116a3a14ddcb2282007b2f8ae092`.

Use the original-degree notation from those sources:

    A=1-sqrt(D/B)>0,  kappa=sqrt(1-delta)>0,
    L=sqrt(DB),  Y=c+S>0,
    T=sum_e z_e sqrt(d_ud_v),
    U=sum_e z_e/sqrt(d_ud_v),  f=sum_e z_e,
    W=sum_v ell_v d_v,  g=U-f^2/T,  J=W-2T.

The retained surplus ledger implies

    R>=A U+kappa sqrt(c)+Z,
    Z>=S^2/(8LY),  2T<=W<=Y,
    g>=0, J>=0.                                  (1)

The analysis below preserves the exact sqrt(c)=sqrt(Y-S) term; it
does not merely repeat the earlier linear relaxation of that square
root. No rate is inferred from qualitative rectangle stability.

## 1. Exact scalar loss after keeping the square root

For fixed Y,L,kappa>0, define the loss in replacing the last two
terms of (1) by kappa sqrt(Y):

    Delta(Y,L,kappa)
      =max_(0<=S<=Y) {
          kappa[sqrt(Y)-sqrt(Y-S)]-S^2/(8LY)}.     (2)

This is a maximum over a compact scalar interval, not over graphs.
Put epsilon=kappa L/sqrt(Y). Whenever epsilon<=1/2, the admissible
choice S=2kappa L sqrt(Y) and sqrt(1-x)<=1-x/2 give

    Delta(Y,L,kappa)>=kappa^2 L/2.                (3)

Thus keeping the exact square root cannot make this particular
surplus conversion cost o(L). The loss does not result solely from
the loose inequality sqrt(Y)-sqrt(c)<=S/sqrt(Y).

There is also an explicit matching upper bound for small epsilon.
If 0<epsilon<1/8, put rho=sqrt(8epsilon)<1. Write s=S/Y.
For s>=rho, the expression being maximized in (2) is at most

    kappa sqrt(Y)[1-s^2/(8epsilon)]<=0.

For 0<=s<=rho, the exact reciprocal identity and sqrt(1-s)>=1-s
give

    1-sqrt(1-s)=s/[1+sqrt(1-s)]<=s/(2-rho).

Maximizing the resulting quadratic in s over the entire real line
therefore proves the finite bound

    kappa^2 L/2
      <=Delta(Y,L,kappa)
      <=2kappa^2 L/(2-sqrt(8epsilon))^2.           (4)

In particular, as epsilon tends to zero,

    Delta(Y,L,kappa)=(1/2+o(1))kappa^2 L.         (5)

The existing payment 2kappa^2 L can have its leading constant
improved near the endpoint's natural Y scale, but (3)-(5) rule out
an exponent improvement from this scalar substitution alone.

For completeness, the global payment 2kappa^2 L is actually optimal
if no relation between Y and L is used. Set Y=16kappa^2 L^2 and
S=Y, so c=0. The expression in (2) is exactly 2kappa^2 L. The
existing square completion supplies the converse bound for all
Y,S. This global example is not in the endpoint's relevant regime
L=o(sqrt(Y)); it must not be used as a near-sharp graph example.

## 2. The scalar loss survives zero matching Cauchy and AM-GM debts

The preceding loss can coexist with equality in the matching moment
inequalities retained by the adaptive proof. This is an exact
synthetic tuple for the projected scalar ledger, not a constructed
graph or an assertion of joint realizability of all degree data.

Fix A,kappa,f>0 and put

    Y_0=(4A f^2/kappa)^(2/3),  mu=Y_0/(2f),
    T=f mu=Y_0/2,  U=f/mu=2f^2/Y_0,
    W=Y_0,  g=J=0.

These moments describe matching edges with equal endpoint degree mu
at the level of the two retained moment identities. Choose L>0 with
kappa L/sqrt(Y_0)<=1/2 and set

    S=2kappa L sqrt(Y_0),  c=Y_0-S,
    Z=S^2/(8LY_0)=kappa^2 L/2,
    R_0=A U+kappa sqrt(c)+Z.                      (6)

All scalar inequalities in (1) hold, including Y=c+S and
2T=W=Y. The scalar minimum identity and (3) give

    R_0<=K_* A^(1/3)kappa^(2/3) f^(2/3)
                                    -kappa^2 L/2,
    K_*=3/2^(1/3).                                (7)

Consequently, no assertion with an o(L) subtraction can follow
from the projected constraints (1) and g=J=0 alone, uniformly in
the regime L=o(f^(2/3)), even when A and kappa stay bounded away
from zero. The equal-degree matching moments do not supply a debt
that can cancel this scalar loss. This is stronger than observing
that a chosen square completion has a large constant.

This tuple does not encode the full incidence matrix, the full
original-degree constraints, or every hub-volume relation. Its
purpose is to specify exactly what information a stronger payment
must add. It is not an obstruction to a new graph inequality using
that omitted information. In particular A,kappa,L in this scalar
test are inputs; the test does not purport to construct a single
graph realizing every possible choice of D and B simultaneously.

At the endpoint scales Y proportional to F^(4/3) and
L proportional to F^(8/15), epsilon is proportional to F^(-2/15).
Thus (4)-(7) apply precisely in the small-epsilon regime; the
constant-factor refinement leaves the exponent 8/15 unchanged.

## 3. An actual sharp family forbids a sub-natural retained cutoff

Take the attributed sharp family already used in the accepted
sources: a complete bipartite graph with a core of t^3 vertices and
t hubs, and a perfect matching added inside the core, for even t.
The core degrees are t+1 and hub degrees t^3. A perfect matching
of the whole graph exists: choose t/2 complete core pairs, match
their t vertices bijectively to the t hubs, and use the original
core pairs elsewhere. Hence

    F=(t^3+t)/2,
    R=t^3/[2(t+1)]+t^(5/2)/sqrt(t+1)
      ~K_* F^(2/3).

Every nonisolated vertex has original degree at least t+1. Therefore
restricting *any* matching to edges whose two endpoint degrees are
at most D yields zero retained mass whenever D<t+1. In particular,
no universal original-degree restriction procedure with retained
mass f/F tending to one can finish at D=o(F^(1/3)). This statement
is an actual graph obstruction, independent of the scalar tuple in
Section 2 and of the sufficient condition M>=8T/f used in the
current tail lemma.

The factor 8 in that sufficient condition may be improved, but this
example shows that replacing it by an argument that permits a
uniformly sub-natural final cutoff cannot preserve almost all
matching mass. This does not prevent another proof from working
without such a retained cutoff.

## 4. A finite barrier for the current separate error envelopes

The endpoint proof independently upper-bounds its hub-normalization
and surplus costs by positive multiples of

    P=F^2/B^2,  Q=sqrt(DB).                        (8)

The constants in these envelopes are absolute under its near-sharp
edge bound m=O(F^(4/3)). Their product has the exact identity

    P Q^4=D^2 F^2.

Consequently, for every positive B, without a power-law assumption,

    max(P,Q)>=(D^2F^2)^(1/5).                    (9)

More generally, for positive fixed coefficients a,b,

    max(aP,bQ)>=(a b^4 D^2F^2)^(1/5).

The minimum possible sum is also explicit:

    inf_(B>0) {aF^2/B^2+b sqrt(DB)}
       =[5/4^(4/5)]a^(1/5)b^(4/5)D^(2/5)F^(2/5),

at B=(4a/b)^(2/5)F^(4/5)D^(-1/5). This follows by
differentiation, or the weighted arithmetic-geometric mean
inequality; its stationary condition is bQ=4aP.

Thus once D is at least a positive constant times F^(1/3), the
smallest error bound obtainable by this *separate-envelope*
accounting has scale at least F^(8/15), regardless of whether B
depends on F through powers, logarithms, or an adaptive schedule.
Section 3 prevents a universal almost-full matching restriction from
escaping below the natural cutoff on the sharp family. Sections
1-2 show that simply keeping the exact square root or the zero
matching debts cannot replace Q by a smaller order in the
projected surplus conversion.

The scope of this barrier is deliberately limited. P in (8) is a
worst-case upper envelope, not a lower bound on the graph's actual
hub loss. Even on the sharp family, actual hub losses can be much
smaller. Equations (8)-(9) prove a limitation of certifying an error
by adding those independently bounded costs. They do not show
that a graph must incur both costs, or that 8/15 is an optimal
universal graph remainder. The known necessary correction scale
remains F^(1/3), leaving a gap.

## 5. What a genuine improvement must change

A smaller uniform exponent must exploit information absent from
this projection: for example a joint bound tying actual hub loss
to loaded cross incidences and the unused surplus, or a stronger
surplus estimate using the incidence structure rather than only
S,Y,D,B. Merely refining the square-root comparison improves a
constant; merely extending the cutoff schedule leaves the finite
product barrier unchanged.

There is a concrete structural incompatibility worth investigating,
but no rate is claimed here. Simultaneous equality in the separate
cross-index bounds typically demands an almost rank-one cross
matrix, whereas a retained matching at degree scale F^(1/3)
constrains loaded columns. The full matrix and degree relations
were explicitly omitted by the scalar tuple in Section 2. A finite
weighted estimate using those relations could invalidate that tuple
as a model of near-sharp graphs and beat the present barrier.
Qualitative rectangle edit counts alone do not provide that estimate.

Self-review checked both scalar bounds in (4), the zero-debt tuple,
the global constant example, the perfect matching and minimum degree
in Section 3, the exact product identity, the sum minimizer, and
the distinction between an envelope barrier and an actual graph
obstruction. No sharper remainder, novelty, or full-graph stability
claim was obtained. Independent exact-source review is required
before promoting these new finite calculations.
