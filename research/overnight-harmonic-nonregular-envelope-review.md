# Independent audit of the nonregular core envelope

Reviewed source: `research/overnight-harmonic-nonregular-envelope.md`.

Accepted SHA-256:
`79dd478083deb7884407b56a805f07051ce77117f9449b9266eb6804b43a7539`.

**PASS for the nonlinear certificate, its sufficient-condition family
theorems, and the exact tight-support obstruction.** The certificate
works for arbitrary fractional-perfect cores with complete incidence
to the designated hubs. The regular size condition a>=b+K alone
does not imply its virtual degree-one envelope for nonregular cores.
No universal reduction or finite all-graph 31/8 theorem follows.

The source and the accepted parity-free regular-envelope algebra were
read directly. All new calculations were reconstructed symbolically.
No numerical process, query, diagnostic, source/core edit or publication
was performed; only this report was written. This is an AI mathematical
audit, not formal verification, external human peer review or a novelty
determination.

## 1. Exact used/unused factor and Jensen certificate

A fractional-perfect core matching has all loads exactly one, mass
P=a/2, and edge coefficients in [0,1]. Consequently its harmonic
reciprocal factor is exactly

    T=(1/2)sum_(v in Q)(b+k_v)=bP+m_Q.

Weighted Cauchy gives P^2/T=P/(b+1+s). Unused coefficients have
total mass E=m_Q-P and each original harmonic edge weight is at
least 1/(b+K). This proves (2), including the correct original-degree
normalization. Fractional perfection also forces every k_v>=1, so
all its parameters and denominators have the stated domains.

For each hub, x->1/(D_i+b+x) is convex on the positive range.
Its unweighted core-degree mean is 2m_Q/a=1+s, regardless of
the matching coefficients or degree irregularity. Jensen thus gives
the stated lower bound 2a/(A_i+s). No regularity or independent
degree assumption enters.

Subtracting the virtual degree-one terms gives exactly

    P/(b+1+s)-P/(b+1)
       =-E/[(b+1)(b+1+s)],
    2a/(A_i+s)-2a/A_i=-4E/[A_i(A_i+s)].

Together with E/(b+K), these prove H>=Phi_1+E Lambda(s) with
the coefficient and factor four stated in (5). The E=0 case needs
no division by E and is valid directly. Holding the finite parameters
b,K,A_i fixed, Lambda is nondecreasing in s>=0. The sufficient
conditions at the actual s, at zero, and after replacing D_i by a
therefore all have the correct implication directions.

These conditions are sufficient only: failure of Lambda>=0 does
not imply H<Phi_1, and failure of that envelope does not imply
failure of the final 31/8 inequality.

## 2. Finite nonregular family and explicit subclass

Once H>=Phi_1 is established, the prior parity-free scalar comparison
applies exactly as stated under a>=b+1. The virtual expression depends
only on a,b and the actual hub/satellite parameters, so it does not
require that the original irregular core be degree one or regular.
The independent cover assigning one half to core vertices, one to
hubs and zero to satellites gives F<=a/2+b. Combining these facts
proves the claimed strict inequality when Lambda(s)>=0.

For K<=b^2,

    1/(b+K)-1/(b+1)^2>=1/[b(b+1)^2].

For a>=2b^2+b-1, the denominator a+b+1 is at least 2b(b+1),
so 4b/(a+b+1)^2 is at most that same quantity. Thus condition
(7) holds, including equality cases. The size condition also implies
a>=b+1 for every integer b>=1. At b=1 the possible core has
K<=1 and a>=2; there is no excluded boundary or zero denominator.

The sharp private-leaf sequence has K=1 and a=4b^2 and lies in
this subclass. Its known deficit tending to 31/8 therefore prevents
any smaller uniform additive constant for the enlarged class. This
is sharpness over a class allowing nonregular cores; it does not
assert that the sharp sequence itself is nonregular.

## 3. Tight protected obstruction and exact edge accounting

For Q=(nK_2) join K_2, the 2n blade degrees are three internally,
the two internal hub degrees are 2n+1, and a=2n+2. The protected
core pairs give an ordinary perfect matching. After adding the
external hub and private leaf, b=1, K=2n+1 and a=b+K exactly.
The displayed protected matching has n+2 edges and saturates every
vertex. The stated cover also has value n+2 and covers all edges,
so F=n+2 is certified exactly by both bounds.

The six harmonic terms respectively count blade pairs, blade-to-internal
hub edges, the internal hub pair, external-hub-to-blade edges,
external-hub-to-internal-hub edges, and the private leaf edge. Their
weights and multiplicities give exactly the source formula. Substituting
b=1, a=2n+2 and D_external=2n+3 into Phi_1 gives its displayed
formula independently. Expanding the elementary rational terms yields

    H=n/4+6+O(1/n),
    Phi_1=n/2+5/2+O(1/n),

so their difference tends to minus infinity at rate n/4. Thus even
a bounded additive repair to that designated envelope fails along
this family; neither matching saturation nor cover tightness fixes it.

At n=20 the exact values in the source are correct. The five strict
rational upper bounds sum with the initial 5 to 83/8<12, while
Phi_1>21/2+3/2=12. This proves H<Phi_1 without a numerical
approximation or a diagnostic substituting for the family argument.

The obstruction is not a counterexample to the desired 31/8 bound.
As an additional scope check, for n>=2 one may designate its three
mutually adjacent hubs together, leaving the 2n blade vertices as a
matching core and the leaf as an allowed satellite. The accepted
matching-core theorem applies since 2n>=3+1; its cover bound for
this new partition need not remain tight. For n=1 the original
formula already exceeds 11/6, whereas sqrt(8F)-31/8<9/8.
This observation confirms the stated distinction; it does not provide
an automatic repartitioning procedure for arbitrary nonregular cores.

## 4. Boundary of acceptance

The proof requires fractional perfection of the core, complete
core-to-hub adjacency, independent hub-only satellites, and either
the explicit nonlinear criterion or one of its stronger sufficient
conditions. It does not regularize an arbitrary protected support or
establish the criterion for every compressed graph. The exact obstruction
shows why blindly importing the regular size condition would fail.
An optimal nonregular criterion, universal finite 31/8, classification
and literature priority remain open.

No blocking issue was found at the accepted source hash, checked again
after completion of this audit.
