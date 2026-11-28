# A residual harmonic certificate with an exact recomputation cost

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite identities, residual inequalities, and conditional exclusions pending independent exact-artifact audit.** A reserved edge payment can be combined with a theorem about the residual graph after paying its exact harmonic inflation and restricting the original matching. This supplies a genuine residual certificate. It does not establish that either global low-deficit promise forces a safe outside-support deletion.

## Inputs, scope, and completed work

The accepted eventual finite theorem was read directly and hash-checked:

    overnight-harmonic-stopping-schedule.md
    f5e8ead43989956d4cd0c16b0b222e556933b27eb4a30221c679ce97cec168c4

It states `H(J)>sqrt(8F(J))-31/8` for every finite simple graph `J` with `F(J)>=F_*=7,777,636`. Its accepted review hash is `93b6470bafbad8bb78f6e44474f2aa336f479e7bb63ec6f4487ddfc90c82be77`.

The earlier degree-five boundary note was read and hash-checked as

    overnight-harmonic-degree-five-boundary.md
    5cdf8b1eb60ec4a582490417b6412bf1b2bc80b73a521dd41ba977b32e3984ec

That note is under independent audit. **None of its new positive claims is assumed accepted here.** It motivates the explicit hypotheses `d_s>=34` and `n_2(s)>d_s/2` in the conditional application below; this note proves its residual results directly from those hypotheses.

Plan: partition original edge contributions; restrict the same original optimum to the residual edges; derive the full degree-change cost; apply the accepted theorem only to the recomputed residual graph; specialize to reserving a comparison vertex's incident edges; identify the remaining inflation condition rather than silently drop it.

One symbolic branch was performed. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. Only this assigned note is written. No mathematical scripts, numerical process, delegates, core/source edits, compilation, commits, publication, or contact were used. Hashing and receipt validation are metadata work. The project adapter is absent. The 25-minute budget is a bound, not a claimed duration. No novelty is asserted.

Fix one original optimal fractional matching `z` of mass `F`, saturated on its support `W` of size `2F`. All original degrees below are `d_v`. Later matchings are restrictions of this same `z`; no replacement optimum is used to claim retained mass.

## 1. Arbitrary reserved edges: exact original-weight residual

Partition the original unordered edges into a reserved set `P` and its complement `Q`. Write

    b_v=d_P(v), q_v=d_Q(v), d_v=b_v+q_v,
    H_P^orig=sum_(uv in P)2/(d_u+d_v),
    H_Q^orig=sum_(uv in Q)2/(d_u+d_v),
    ell_P=sum_(e in P)z_e, f=F-ell_P.

The restriction to `Q` is feasible and has mass exactly `f`, so the maximum fractional matching mass `F_Q` of `J=(V,Q)` is at least `f`. Define the exact recomputation inflation

    I_P=sum_(uv in Q)
          2(b_u+b_v)/[(q_u+q_v)(d_u+d_v)].          (1)

Every edge in `Q` has `q_u,q_v>=1`, so its denominator is positive. Subtracting the two harmonic weights on that edge gives

    2/(q_u+q_v)-2/(d_u+d_v)
       =2(b_u+b_v)/[(q_u+q_v)(d_u+d_v)].

Consequently

    H_Q^orig=H(J)-I_P,
    H(G)=H_P^orig+H(J)-I_P.                        (2)

These are exact identities, including all effects on edges with one or two changed endpoint degrees. No reserved edge also appears in the residual index.

A finite endpoint upper bound, sometimes easier to verify, is

    0<=I_P<=sum_v 2q_v b_v/[(q_v+1)(d_v+1)].       (3)

Indeed split each term of (1) by the two lost endpoint degrees. For a fixed endpoint `v`, every residual neighbor has `q_w>=1,d_w>=1`. Its assigned denominator is at least `(q_v+1)(d_v+1)`, and there are exactly `q_v` residual neighbors. Vertices with `q_v=0` have no assigned residual edges and contribute zero. This estimate explicitly pays all inflation; it is not assumed small.

## 2. The residual theorem is applied only after restriction and recomputation

If the retained mass `f>=F_*`, then `F_Q>=f>=F_*`. Applying the accepted eventual theorem to `J`, followed by monotonicity of the square root, gives

    H_Q^orig>sqrt(8f)-31/8-I_P,
    H(G)>H_P^orig+sqrt(8f)-31/8-I_P.              (4)

This answers the residual accounting question: the remaining **original-weight** harmonic index is related to a rigorously retained fractional matching mass, with the exact recomputation cost subtracted. Replacing `I_P` by the upper bound in (3) weakens (4) validly. In particular, any explicit local payment supported on `P` may be substituted for a lower bound on `H_P^orig`; it is not added to a theorem about the full original index.

Under the target promise `H(G)<=sqrt(8F)-3`, (4) forces the strict necessary condition

    H_P^orig-I_P
       <7/8+sqrt(8F)-sqrt(8f).                    (5)

Thus the reverse weak inequality is already a sufficient finite exclusion of that promise, provided the residual mass threshold holds. The comparison contains both real costs: lost matching mass and changed residual degrees.

The threshold must be checked on `f`, not on `F` alone. If it fails, this note does not invoke the eventual theorem anyway or replace it by an unproved all-mass `31/8` inequality.

## 3. A useful partition loses at most one matching unit

Choose any comparison vertex `s` and reserve **all** its incident edges, `P=E(s,V)`. The residual graph is `G-s` together with the isolated vertex `s`. The original matching loss is exactly its original load

    ell_s=sum_(v adjacent s)z_sv<=1,
    f=F-ell_s>=F-1.                               (6)

With the fixed saturated-support convention, `ell_s=1` if `s in W`, and zero otherwise. Removing a protected vertex is used here only as a lower-bound comparison with the explicitly charged loss. It is not asserted to be an allowed same-`F` outside-support deletion.

Write

    H_inc(s)=sum_(v adjacent s)2/(d_s+d_v),
    a_v=1 if v is adjacent to s, otherwise 0,  v!=s,
    h_uv=a_u+a_v for uv in E(G-s).

Every surviving degree becomes `d_v-a_v`, and the exact inflation specializes to

    I_s=sum_(uv in E(G-s))
          2h_uv/[(d_u+d_v)(d_u+d_v-h_uv)].         (7)

For a surviving edge the recomputed degree sum is at least two, so every denominator is positive. The cases `h_uv=0,1,2` are all included. In particular a surviving edge joining two neighbors of `s` has the two-endpoint increase; it is counted once in (7).

Equations (4)-(6) give, whenever `F-ell_s>=F_*`,

    H(G)>H_inc(s)+sqrt(8(F-ell_s))-31/8-I_s.       (8)

This reserves any desired local boundary edges incident to `s` and also reserves the other incident edges. More explicitly, if `Q_2(s)` is the set of original degree-two neighbors and `n=|Q_2(s)|`, then

    H_inc(s)=2n/(d_s+2)
       +sum_(v in N(s) minus Q_2(s))2/(d_s+d_v).

Both portions are excluded from the residual theorem. Dropping the second nonnegative portion is valid; using it again inside `H(G-s)` would not be valid.

## 4. A finite conditional exclusion in the low-deficit regime

Assume explicitly

    F>=F_*+1=7,777,637,
    d=d_s>=34, n_2(s)>d/2,
    I_s<=1/18.                                    (9)

Then the graph cannot satisfy `H(G)<=sqrt(8F)-3`.

Proof: the reserved boundary contribution is strictly larger than

    2n_2(s)/(d+2)>d/(d+2)>=17/18.

The matching loss is at most one. Also

    sqrt(8F)-sqrt(8(F-ell_s))
      <=sqrt(8F)-sqrt(8(F-1))
       =sqrt(8)/(sqrt(F)+sqrt(F-1))<=1/72.         (10)

For the last inequality it is enough that `F-1>=10368=8*36^2`, which follows from the stated threshold. Indeed `sqrt(F)+sqrt(F-1)>=2sqrt(F-1)>=144sqrt(2)`.

Therefore

    H_inc(s)-I_s>17/18-1/18=8/9=64/72,
    7/8+sqrt(8F)-sqrt(8(F-ell_s))<=63/72+1/72.

This violates (5), proving the conditional exclusion. Equivalently, in a graph satisfying the low-deficit promise and the mass threshold, **every** degree-two-rich comparison vertex with `d_s>=34,n_2(s)>d_s/2` must have

    I_s>1/18.                                    (11)

This is a new finite conditional certificate requiring independent audit. It does not assume acceptance of the preceding degree-five note: its neighborhood and inflation hypotheses are stated explicitly. A later accepted implication from twin-deletion failure to such a vertex would still leave (11) to address; it would not by itself prove a safe deletion.

## 5. Local exposure upper bounds for the actual inflation

An explicit sufficient test for (9) can be read from original two-step neighborhoods. For a neighbor `v` of `s` with `d_v>=2`, let

    L_v=min {d_w: w adjacent v, w!=s}.

Then

    I_s<=J_s
       =sum_(v adjacent s,d_v>=2)
          2(d_v-1)/[(d_v+L_v)(d_v+L_v-2)].         (12)

To prove this, assign each inflation term (7) equally per changed endpoint: each affected endpoint is charged `2/[(d_u+d_v)(d_u+d_v-h_uv)]`. Since `h_uv<=2`, that charge is at most `2/[(d_u+d_v)(d_u+d_v-2)]`. For an edge from `v` to its other neighbor `w`, use `d_w>=L_v`. There are `d_v-1` such surviving edges. A leaf neighbor has none and gives zero. The denominator in (12) is positive because `d_v>=2,L_v>=1`.

This includes edges between two neighbors with both endpoint charges; neither is silently lost. For a degree-two neighbor it retains the original degree of its unique other neighbor, so it measures the same exposure that the earlier escape-degree moment left uncontrolled.

For example, the strong explicit condition `L_v>=36d_s` for every nonleaf neighbor implies `I_s<=1/18`. Indeed every summand in (12) is at most `2/L_v<=1/(18d_s)`, using `d_v-1<=d_v+L_v` and `d_v+L_v-2>=L_v`. There are at most `d_s` terms. This provides a wholly finite sufficient subclass of the conditional exclusion, not a global claim that the degree separation holds.

## 6. Why inflation and the residual mass cannot be omitted

A minimal accounting check already shows the need for (1). On the three-vertex path `s-a-b`, reserve only the edge `sa` and protect the optimum matching `ab`. The retained mass is still one, while the original-weight residual contribution is `2/3` and its recomputed residual index is one. Its inflation is exactly `1/3`. A theorem about the residual graph cannot be applied to the original-weight remainder without this correction, even when no matching mass was lost. This is an accounting example, not a low-deficit obstruction.

For degree-five twins, large low-degree boundaries can have neighbors whose other incident edges have small degree sums. Those edges can contribute substantial inflation in (7) or (12). The current low-deficit promise has not been shown to bound that exposure by `1/18` or to make the exact difference in (5) positive. Conversely, a large upper bound `J_s` alone does not establish large actual inflation: (12) is one-way.

Below `F_*+1`, the residual threshold is a separate obstacle. No all-mass sharp theorem was inserted to remove it. The existing eventual theorem does not automatically extend merely because a local harmonic contribution was reserved.

Thus (1)-(8) give a paid residual relation, (9)-(12) give a concrete conditional exclusion and its exact remaining cost, and the global deletion implication remains unresolved. No graph meeting either low-deficit promise and resisting every allowed outside deletion was constructed. No far-from-sharp arm obstruction is repeated, and no universal finite `31/8` theorem or novelty claim is made.

## Validation and promotion boundary

Self-review checked the edge partition, exact restricted matching loss, recomputed degree sums and zero-edge cases, all one- and two-endpoint inflation factors, the endpoint upper bounds, the residual mass threshold, monotonicity directions in (4)-(5), and the rational margins `17/18`, `1/72`, and `1/18`. The result uses the same original matching throughout; `G-s` is only a comparison when `s` is protected.

Every new finite claim requires independent exact-artifact audit before integration. The missing unconditional implication is now control of the explicit residual inflation or the equivalent net payment in (5), together with a separate treatment of the bounded residual-mass range.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "harmonic residual boundary certificate exploration",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Exact original/residual identity, restricted matching mass, inflation accounting and finite conditional low-deficit exclusion derived explicitly."], "limits": ["New finite claims need independent audit; no unconditional low-deficit deletion theorem proved."]},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned note written; pending degree-five claims not assumed accepted."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Accepted eventual source and pending motivation hashes checked; all residual costs and finite threshold conditions recorded."], "limits": ["No numerical or literature diagnostics."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current canonical instructions read; fixed matching, symbolic-only and no-delegation boundaries followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own assigned output only; no shared source changes or delegates."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Paid residual certificate, finite conditional application and exact unresolved global cost delivered for review."], "limits": ["No publication or core integration in this assignment."]},
    "recovery_quality": {"status": "pass", "evidence": ["Replaced an unjustified full-index addition by a disjoint edge partition with explicit matching loss and inflation."], "limits": []},
    "learning_quality": {"status": "pass", "evidence": ["Identifies a one-unit matching-loss comparison and exposes the remaining reciprocal two-step neighborhood cost."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and artifact identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Candidate finite certificate separated from accepted dependency, pending motivation and unresolved universal implication."], "limits": []}
  },
  "decision": "ready"
}
```
