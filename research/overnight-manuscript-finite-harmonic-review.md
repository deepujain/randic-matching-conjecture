# Independent manuscript audit: complete eventual finite harmonic proof

Reviewed 2026-11-28. Verdict: **PASS** for the revised harmonic proof and associated abstract claims.

Exact manuscript: `manuscript.tex`, SHA-256
`cb3833634b3c5ae272e3ad06b93fbf405155362a9ec6bd3cceb56813ba9b4abb`.

Accepted comparison source: `overnight-harmonic-stopping-schedule.md`, SHA-256
`f5e8ead43989956d4cd0c16b0b222e556933b27eb4a30221c679ce97cec168c4`.
Both hashes were checked stable. A formatting-only refresh moved the Randić tail-bound equality and harmonic `c_u` definition into displays (with associated punctuation). Reversing precisely those two formatting changes reproduces the previously audited manuscript hash `aba10d2845619290e2e353e70c0bc3e7f25ef335d7b734105166d3ebc0ec8acd` exactly. The final refresh adds only a `\clearpage` before the bibliography: removing that one line exactly reproduces intermediate manuscript hash `d65a49f54b2bafdcc41cc5d495fd7dbc97657fc83f2042804ed84af33ae3f341`. No mathematical change is present. This audit checks the compressed proof itself, rather than importing the earlier note's verdict without reconstruction.

## Plan and review boundary

1. Reconstruct the internal used/unused and individual external charges.
2. Reconstruct the individual-reciprocal derivation of the complete `Q` certificate.
3. Compare the stopping rule, contradiction region, surplus bound, scalar variation, and small branch against the accepted source.
4. Verify strictness, the rank corollary, the sharp asymptotic additive conclusion, and abstract scope.

All four steps pass. Only this assigned review file is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**. No mathematical computation process, manuscript edit, core edit, commit, publication, or delegate is used. The parent reports native compilation passed; this mathematical audit does not independently certify compilation or PDF rendering. The project adapter is absent. Parent orchestration, the unchanged Randić arguments, and manuscript publication are outside this bounded review.

## Core charge reconstructed

For the retained feasible fractional matching, its internal loaded degree volume is at most `2m`, since every load is at most one. Its loaded cross degree volume is exactly `2Pw`. Therefore

    sum_(uv in E(Y)) z_uv(d_u+d_v)/2 <=m+Pw.

Weighted Cauchy yields the used lower bound `P^2/(m+Pw)=P/(1+w+E/P)`. Every original degree on `Y` is at most `b+Delta`, so every internal harmonic edge weight is at least `1/(b+Delta)`; summing complementary coefficients gives the unused contribution `E/(b+Delta)`. This proves the manuscript's complete core certificate.

The linearized bound follows from the reciprocal tangent at `b+1`, after using `w<=b`. If `P=0`, the direct edge-count bound given in the manuscript applies and avoids normalization. All later quantities divided by `P` are introduced only after the proof establishes `P>b^2`.

## External charge and full Q derivation reconstructed

For a selected vertex `u`, summing the reciprocal expansion over its cross neighbors uses

    sum_(v in N(u) intersect Y) d_v <= b d_u+2m.

The leading cross term is `2-2d_X(u)/d_u`. After summing selected vertices and crediting each actual internal-`X` harmonic edge once, the internal loss is exactly the kernel `K_0` displayed in the manuscript. The remaining losses are `2b sum 1/d_u` and `4m sum 1/d_u^2`. No internal edge or cross incidence is counted in the wrong multiplicity.

With `t=2P`, the loaded cross fractions satisfy `c_u<=min(1,d_u/t)` and sum to `w`. Writing `h_u=(1-c_u)/L` gives `sum h_u=a/L`. For `d_u<t`, the first reciprocal estimate follows from

    1/d_u-1/t=(1-d_u/t)/d_u <=(1-c_u)/L.

Multiplication by `1/d_u+1/t<=1/L+1/t` proves the square-reciprocal estimate. For `d_u>=t`, both left-side excesses are nonpositive, proving that case too.

In reciprocal variables the kernel is increasing in both coordinates and has each partial derivative between zero and two. Its value at `(1/t,1/t)` is `3/t`, so the individual estimate is `3/t+2h_u+2h_v`. This also justifies the earlier coarse bound `K_0<=3/L`.

Summing over at most `b(b-1)/2` selected internal edges and at most `b-1` incidences per selected vertex, the first two external losses total at most

    (7b^2-3b)/(2t)+(4b-2)sum h_u
       <=7b^2/(4P)+4ba/L.

The reciprocal-square loss totals at most

    4m[b/t^2+(a/L)(1/L+1/t)]
       =bm/P^2+4ma/L^2+2ma/(LP).

Together with `m=P+E` and the core bound this gives every term and coefficient of the manuscript's `Q(a,E)`, including the full square-reciprocal losses. The compressed derivation has not silently discarded a required hypothesis or error term.

## Changed stopping rule and finite contradiction region

Seven forced selections ensure the stopping rule can be applied with nonnegative threshold. For terminal `b>=8`, the preceding test failed. Integrality of the last selected current degree gives `L=b^2-8b+8`; earlier current maxima and their original degrees are no smaller. At `b>=35`, `9L-7b^2=2b^2-72b+72>0`.

The manuscript consistently uses the changed unused denominator `b^2-5b`. The rational comparison establishing positive `delta_b`, the bounds on `alpha` and `K`, and the retained failure constant `31/8` agree with the accepted source. Both quadratic endpoint tests locate `b^2<P<4b^2` before normalization.

The normalized upper bound retains the entire failure constant and handles a possibly negative first numerator of `A` correctly. At `e=1/3`, the tangent calculation gives the displayed numerator `196b^2-6409b-15552`, equal to 233 at 35 and increasing thereafter. Together with strict monotonicity of `phi` on that interval, this excludes equality and proves `e<1/3`.

For fixed actual `P,E`, the `Q` denominator is at least `1+E/P` throughout `0<=a<=b`. Its upper bound and the three derivative-loss bounds give `Q_a>1/2-17/b>0`. At `a=0`, the lower estimate for `Q_E` is positive for every intermediate nonnegative `E`, not just the actual value. Thus both scalar variation paths are legitimate; graph realizability along them is unnecessary.

## Scalar gap, small branch, and strictness

The AM-GM decomposition of the final gap is exact. In the nontrivial branch the rational excess numerator is positive before replacing `P` by its lower bound. It also ensures the rationalized square has nonzero numerator, so the strict denominator estimate gives the claimed strict lower bound. The two square-root bounds at 35 make that denominator less than `13b^3`.

The completed square

    k^2/13-7k/8+101/40=(k-91/16)^2/13+47/1280

is exact and positive. Since `F<=P+b`, the final square-root comparison has the correct direction. The argument rules out failure by equality as well as strict failure.

For terminal `7<=b<=34`, the original degree cap is `b^2-5b<=986`. The retained mass is at least `F-34`, giving `H>=(F-34)/986`. The manuscript squares positive quantities, and the remaining `34^2` term makes its comparison strict even at `F=8(986)^2+68=7,777,636`. Graphs with order below seven have `F<=3` and cannot occur in the theorem's mass range. No case from the forced phase is omitted.

## Rank, sharp asymptotic conclusion, and abstract

From `r<=2F`, the threshold `r>=15,555,272` guarantees the mass threshold; `sqrt(8F)>=2sqrt(r)` then proves the stated strict rank inequality.

The private-leaf construction already displayed in the manuscript has `F=2b^2+b`, `H=4b-23/8+O(1/b)`, and `sqrt(8F)=4b+1+O(1/b)`. Its kernel argument proves full rank `r=2F`. It therefore attains limiting deficit `31/8` for both parameters. The eventual strict upper bound and this sequence justify the stated sharp uniform asymptotic additive constant. This conclusion is compatible with the unresolved best universal finite constant and does not assert the smaller-mass inequality.

The abstract explicitly states the finite threshold and the asymptotic scope. The theorem and concluding paragraph preserve the unresolved finite range and novelty boundary. The rectangle side-size result has not been inserted or used. No mathematical correction to the reviewed artifact is required; any later manuscript change requires a fresh hash-bound check.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "finite harmonic manuscript audit, cb3833634b3c5ae272e3ad06b93fbf405155362a9ec6bd3cceb56813ba9b4abb",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Complete new harmonic charge and finite contradiction proof reconstructed."], "limits": ["Unchanged Randić proofs outside this assignment."]},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned review file written."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Stable source hashes and explicit symbolic reconstruction."], "limits": ["Compilation and rendering not independently checked."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read; symbolic-only review contract respected."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Manuscript and mathematical source left untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Hash-bound local review delivered for parent integration."], "limits": ["No publication or commit authorized in this subtask."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof step or recovery action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Explicit incidence calculation records why all compressed Q coefficients are valid."], "limits": ["No shared guidance modified."]},
    "privacy_safety": {"status": "pass", "evidence": ["Review records mathematical content and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Eventual finite, asymptotic, unresolved finite, and compilation scopes distinguished."], "limits": []}
  },
  "decision": "ready"
}
```
