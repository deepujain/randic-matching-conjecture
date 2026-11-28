# Independent audit of the manuscript's asymptotic harmonic addition

Reviewed artifact: `manuscript.tex`.

Accepted SHA-256:
`fd39d1d2f4af36efa2baae5fffb13a0372532395304b198e66a14ddb1db52fb6`.

**PASS for mathematical integration.** The new theorem, proof, abstract
statement and concluding intervals faithfully import the accepted
uniform asymptotic result

    limsup_(F->infinity) [sqrt(8F)-H] <=13/2.

The rank consequence is valid with its own r->infinity quantifier.
The finite all-graph constant 185/6 remains a distinct proved result.
No finite universal 13/2 or 7 statement is asserted.

Comparison source: `overnight-harmonic-degree-dichotomy.md`, accepted
SHA-256 `971d8b129aa54c7f9319c8b77f197ea5e9fab5c554f76e67df56a84d23997059`,
with independent review SHA-256
`8f75f8ae5d985e9a2b2a51ff694791a6bfd7a42a7c2ae1a9aecd10cc89319364`.

The current manuscript and its Git diff were read directly. This is a
symbolic artifact audit, not compilation or PDF visual inspection.
No numerical process, query, diagnostic, source/core edit, or publication
was performed. Historical priority and external human review remain
separate matters.

## 1. Greedy and original-degree premises

The new proof preserves the exact stopping rule b>=5 and
Delta(G-X)<=b^2-4b. For b>=6, failure at the preceding step and
integrality give the last chosen current degree at least
L_b=b^2-6b+6. Monotonicity of remaining maximum degrees then
bounds every selected **original** degree from below by L_b.
The manuscript does not mistakenly interpret this as a lower bound
on degrees inside the final X. The b=5 endpoint is covered by
the bounded-count branch, without invoking L_b there.

## 2. Compressed weighted and external estimates

The retained mass bound P>=F-b, excess E=m-P>=0, and original
Y-degree bound b+Delta are preserved. The used/unused split retains
the term E/(b+Delta), which is necessary to cancel the negative
external excess coefficient. The P>0 displayed estimate is correct;
the explicit P=0 branch avoids dividing by retained mass.

For clarity, the reciprocal Cauchy factor here is
T=(1/2)sum_(v in Y) ell_v d_v for retained loads ell_v; this is
the same factor already defined in the earlier harmonic proof. Its
internal part is at most m and its cross part at most bP. The
manuscript uses it correctly. Defining that T again immediately in
the new paragraph, and placing P>0 before its first P^2/T mention,
would make the appended proof more explicitly standalone; this is
an optional exposition improvement, not a missing mathematical premise.

The external reciprocal expansion and actual hub-internal credit give
the stated loss 3/L per internal edge. Using e(X)<=b(b-1)/2 and
the greedy Delta cap produces exactly alpha_b, delta_b and K_b.
Their explicit positivity check for every b>=100 is retained with
unchanged valid constants. Consequently the count-dependent finite
bound C_b and its limit 13/2 are correctly derived.

## 3. Uniformity and the rank quantifier

The proof does not equate an unbounded count sequence with a count
sequence tending to infinity. Instead it chooses a single M>=100
controlling all b>=M, and treats all smaller counts using

    H >= (F-M)/M^2.

With fixed M the right side grows linearly, so the deficit tends
uniformly to minus infinity in that branch. This establishes the
claimed bound for all graphs once F is sufficiently large, and
therefore for every sequence with F->infinity. Graphs of order less
than five have bounded F and introduce no asymptotic exception.

For the new rank conclusion, take any graph sequence with r->infinity.
The established bridge r<=2F implies F>=r/2->infinity. Moreover

    2sqrt(r)-H <=sqrt(8F)-H.

Applying the uniform F-result proves the stated rank limsup bound.
This argument does not require r=2F or any additional structural
hypothesis. Equality r=2F is used only for the existing private-leaf
lower-obstruction sequence.

## 4. Finite, asymptotic and conditional claims remain distinct

The original finite theorem H>=sqrt(8F)-185/6 and its proof are
unchanged in the diff. The new theorem explicitly disclaims a finite
universal 13/2 constant. Its convergence argument supplies no finite
threshold-free 7 bound, and none is asserted in the manuscript.

The private-leaf sequence still has F->infinity, r=2F, and both
deficits tending to 31/8. It therefore gives the lower endpoint of
the optimal **asymptotic** error interval [31/8,13/2], separately
from the finite universal interval [31/8,185/6]. The wording leaves
the exact optimum undetermined and claims neither attainment of
13/2 nor an all-graph 31/8 theorem. The class-restricted result
remains separately scoped.

The abstract accurately reports the new asymptotic conclusion and
the existing lower sequence. Randić proof sections and their premises
are untouched by this addition. No blocking mathematical correction
is requested at the accepted hash. The optional T-definition wording,
compilation/PDF checks, and literature priority are separate from this
mathematical acceptance.
