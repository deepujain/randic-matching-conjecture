# Half-integral cover structure and an unavoidable nonregular-core obstruction

Written 2026-11-28. Bounded symbolic exploration. **Candidate lemmas, pending independent exact-artifact review.**

The half-integral optimal-cover partition gives an exact mass decomposition and a fractional-perfect core. It does not by itself regularize that core or identify all its high-degree vertices as one-valued cover hubs. More precisely, the known nonregular obstruction has two hidden high-degree core vertices that are forced to have cover value one-half in **every** optimal fractional cover. Choosing an optimal cover with the fewest half-valued vertices cannot expose them.

The additional conclusions below are an explicit dual-rigidity proof and exact costs for forcing either or both hidden hubs to value one. They strengthen the diagnosis of the already known envelope obstruction. They do not prove or disprove the universal finite inequality `H>=sqrt(8F)-31/8`.

## Scope, source receipts, and stopping decision

Plan: derive the exact cover partition using complementary slackness; determine whether an optimal choice of cover forces a tractable harmonic core; test that claim against the existing protected-core obstructions; stop when the route reduces to an exhausted envelope argument.

Directly read sources and checked hashes:

- Current eventual finite harmonic theorem, `overnight-harmonic-stopping-schedule.md`: `f5e8ead43989956d4cd0c16b0b222e556933b27eb4a30221c679ce97cec168c4`.
- Protected-support compression, `overnight-harmonic-bounded-mass.md`: `71582bf893b1d6c5909f8ecb0c8855531bd6fb8954b825af0241bc7b5281d944`.
- Regular-core envelope and failed simplifications, `overnight-harmonic-compressed-envelope.md`: `e31985d5824f59e4ebe56ee256c5a4170ecb57e71634e676c52e917e25c8788a`.
- Nonregular-core certificate and obstruction, `overnight-harmonic-nonregular-envelope.md`: `79dd478083deb7884407b56a805f07051ce77117f9449b9266eb6804b43a7539`.

The accepted finite result already handles `F>=7,777,636`. This branch investigates structural information for the all-mass problem and does not repeat the greedy stopping-coefficient calculations. The cover route reaches the nonregular envelope obstruction in the fourth source; further optimization of that exhausted envelope was stopped. The new rigidity calculation explains why changing the optimal cover does not remove that obstruction.

Actual work: one symbolic structural branch, one explicit family analyzed algebraically, no enumeration, solver, parameter search, literature query, or numerical diagnostic. Numerical/search usage **0 seconds**, queries **0**, seed none. Only this assigned note is written; no core edit, source edit, commit, publication, contact, or delegation. The 25-minute limit is a bound, not a claimed duration. The project adapter is absent. Parent integration and independent review remain separate.

## 1. Exact decomposition supplied by an optimal half-integral cover

Let `y` be an optimal fractional vertex cover taking values in `{0,1/2,1}`. Define

    C={y=1},    Q={y=1/2},    Z={y=0},
    b=|C|,      a=|Q|.

By finite LP duality,

    F=b+a/2.                                           (1)

Feasibility makes `Z` independent and forbids every `Q,Z` edge. Edges within `C`, between `C,Q`, within `Q`, and between `C,Z` may otherwise occur.

Choose any optimal fractional matching `z`, with loads `ell_v`. The exact primal-dual gap identity is

    sum_v y_v-sum_e z_e
      =sum_v y_v(1-ell_v)
          +sum_(uv in E)z_uv(y_u+y_v-1).               (2)

All terms on the right are nonnegative; optimality makes their sum zero. Thus every vertex in `C union Q` is saturated, and a positive matching edge must be tight for the cover. The only possible positive edge types are consequently `C,Z` and `Q,Q`.

It follows that `G[Q]` has a fractional perfect matching, of mass `a/2`, and the `C,Z` part of `z` has mass exactly `b`, saturating every vertex in `C`. These statements are stronger than an upper cover bound alone.

The bipartite graph on `C,Z` has an ordinary matching saturating `C`: for each `S subset C`, its total matching load `|S|` can enter at most `|N_Z(S)|` unit-capacity vertices, giving Hall's condition. Replacing the fractional `C,Z` weights by such an ordinary matching preserves optimal total mass. Thus a support on `a+2b=2F` vertices can be protected. Its `b` witnesses in `Z` are distinct; they need not be private leaves, and may have additional neighbors in `C`.

This is an exact cover decomposition for every graph, with empty parts allowed. It does **not** assert a complete join between `C,Q`, regularity of `G[Q]`, or any ordering of original degrees by cover value. In particular the cover's half-valued part may contain its own hubs.

## 2. A simple rigidity lemma for fractional-perfect cores

**Lemma.** Suppose a connected nonbipartite graph `K` has a fractional perfect matching whose weight is strictly positive on every edge. Its unique optimal fractional vertex cover is the constant cover `y_v=1/2`.

**Proof.** A fractional perfect matching has mass `|V(K)|/2`, attained also by the constant-half cover, so both are optimal. Pair any optimal cover with the stated positive matching in (2). Every edge must satisfy `y_u+y_v=1`. Along an odd cycle these equations force all values to one-half. Connectedness propagates that value to every vertex. This proves uniqueness. No half-integrality assumption on the competing optimal cover is needed. `[]`

The statement uses elementary LP complementarity. No historical novelty is claimed. Its relevance here is that degree imbalance is compatible with complete rigidity of the optimal cover.

## 3. The hidden hubs remain half-valued in every optimal cover

For an integer `n>=1`, let

    Q_n=(n K_2) join K_2.

Call the final `K_2` vertices `p,q` and the `2n` other vertices blades. A blade has internal degree three, while `p,q` have internal degree `2n+1`. There is a strictly positive fractional perfect matching on all edges:

    z_pq=1/2,
    z_(hub,blade)=1/(4n),
    z_(blade-pair)=1-1/(2n).

Each internal hub has load `1/2+2n/(4n)=1`. Each blade has load `1-1/(2n)+2/(4n)=1`. All weights are positive, including `n=1`. The graph is connected and contains a triangle. The rigidity lemma proves that `Q_n` has unique optimal cover identically one-half.

Now form the already studied obstruction `G_n`: add an external hub `h` adjacent to every vertex of `Q_n`, and a leaf `l` adjacent only to `h`. The displayed positive fractional perfect matching on `Q_n`, together with weight one on `hl`, is feasible of mass `n+2`. The cover that is one-half on `Q_n`, one on `h`, and zero on `l` has that same value. Hence

    F(G_n)=n+2.                                        (3)

Take **any** optimal fractional cover of `G_n`, even without half-integral values. Pair it with this fixed optimal matching. Every edge of `Q_n` is tight, so all its vertices are again forced to one-half. The edge `hl` is tight, so `y_h+y_l=1`. Edges from `h` to the core force `y_h>=1/2`, and nonnegativity forces `y_h<=1`. Conversely every assignment

    y_v=1/2 on Q_n,
    y_h=t,    y_l=1-t,    1/2<=t<=1                   (4)

is feasible and has objective `n+2`. Equation (4) describes the entire optimal-cover face exactly.

There are only two half-integral choices on this face: `t=1/2` and `t=1`. Minimizing the number of half-valued vertices chooses `t=1`, leaving all `2n+2` vertices of `Q_n` half-valued and exposing only `h` as a one-valued hub. In particular the two vertices with original degree `2n+2` remain hidden inside the half-valued core for every optimal cover choice.

## 4. Exact cover cost of exposing the hidden hubs

The obstacle is not merely a particular choice of optimum. There is a positive dual cost for changing it.

Force `y_p=1` in a cover of `Q_n`, and write `s=y_q`. For minimum cost one may take `0<=s<=1`. Each blade is adjacent to `q`, so each blade value is at least `1-s`; each blade pair also has sum at least one. The total cover objective is therefore at least

    1+s+n max{1,2(1-s)}.

For `s<=1/2` this decreases with `s`, and for `s>=1/2` it increases with `s`. Its minimum is `n+3/2`, attained by assigning one-half to every other core vertex. Since the unconstrained optimum is `n+1`, exposing either hidden hub at value one costs exactly `1/2` in cover objective.

If both `y_p=y_q=1` are forced, the blade pairs still require total value at least `n`, and assigning one-half to every blade attains it. The constrained core optimum is `n+2`, exactly one above the original core optimum.

For `G_n`, every cover pays at least one on `h,l`. Both core constrained bounds are attained in the full graph by taking `y_h=y_l=1/2`. Thus forcing one hidden hub to value one raises the minimum cover objective from `F` to `F+1/2`; forcing both raises it to `F+1`. The same optima can instead use `y_h=1,y_l=0`.

These are exact constrained-cover costs, not statements that the graph's fractional matching mass changes. A repartition using these more expensive covers loses the tight equality (1) for the original `F`; any later harmonic estimate must account for that slack.

## 5. Where the harmonic route returns to the exhausted envelope

For the optimal half-integral cover with fewest half-valued vertices, this is exactly the old nonregular-core partition:

    a=2n+2,    b=1,    K=2n+1,    a=b+K.

The core is completely joined to its one external hub, already satisfying the additional incidence assumption that a generic optimal cover would not guarantee. Nevertheless the virtual degree-one lower envelope from the earlier route fails. Counting the six original edge types gives

    H(G_n)=n/4+4n/(n+3)+1/(2n+2)
                  +4n/(2n+7)+4/(4n+5)+1/(n+2),

whereas that envelope is

    Phi_1=(n+1)/2+(4n+4)/(2n+5)+1/(n+2).

Thus `H-Phi_1=-n/4+7/2+O(1/n)`, tending to minus infinity. This harmonic calculation is already in the fixed nonregular-envelope source and is recorded here to identify the stopping boundary, not presented as a new counterexample or theorem. The new conclusion is that optimizing the half-integral cover cannot change this core partition to avoid the failure.

Accordingly this branch stops here. Half-integrality supplies exact matching mass, saturation, witnesses, and allowed edge types; it does not supply the harmonic comparison needed to replace the core by a degree-one envelope. Deleting unused core edges and completing outside neighborhoods are also unavailable as unconditional fixes, by the exact fixed-`F` examples in the compressed-envelope source.

## Limits and handoff

The precise obstruction concerns the proposed cover-guided regularization route. It does not show that a more carefully paid repartition, a different lower envelope, or a direct inequality on arbitrary fractional-perfect cores is impossible. The family above is not a counterexample to the finite `31/8` inequality and is not claimed to be near sharp for it.

Candidate new deliverables are the explicit optimal-cover-face calculation (4) for the existing obstruction and the exact penalties for forcing its hidden hubs to value one. The exact cover decomposition and rigidity lemma are elementary supporting facts, with no novelty claim. No universal finite improvement, lowered mass threshold, or full extremal classification is obtained. Independent review is required before promoting these deductions.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "bounded harmonic half-integral-cover exploration",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Explicit primal-dual identity, positive matching, full cover face and constrained minima derived symbolically."], "limits": ["New deductions await independent audit; universal finite conjecture remains open."]},
    "scope_discipline": {"status": "pass", "evidence": ["Single assigned note; stopped when envelope route reached the known obstruction."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Fixed source hashes and self-contained structural derivations."], "limits": ["No numerical or literature work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read; bounded symbolic-only work and no delegation respected."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Only own output path written; existing reports unchanged."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Precise obstruction and stopping decision delivered for parent consideration."], "limits": ["No integration or publication in this assignment."]},
    "recovery_quality": {"status": "pass", "evidence": ["Recognized reduction to exhausted route and stopped further repetition."], "limits": []},
    "learning_quality": {"status": "pass", "evidence": ["Cover-face rigidity identifies why minimizing half-valued vertices cannot expose all degree hubs."], "limits": ["No shared guidance changed."]},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical reasoning and public-scope source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["New rigidity and penalties distinguished from inherited envelope failure and unresolved target."], "limits": []}
  },
  "decision": "ready"
}
```
