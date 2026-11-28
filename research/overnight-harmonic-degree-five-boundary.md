# Degree-five twins force a large degree-two boundary before deletion can fail

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite refinements and paid boundary inequality, pending independent exact-artifact audit.** Neither global promise `H<=sqrt(8F)-3` nor `H<=sqrt(8F)` is resolved here for degree-five twins. No low-deficit obstruction is constructed. The branch stops at an explicit remaining payment requirement.

## Inputs, scope, and work performed

The accepted protected-twin source was read directly and hash-checked:

    overnight-harmonic-low-deficit-twins.md
    9279a411f500002ce983c6a652f2a0cb0b524fd36a4bbb2d90c982c8b2aeb61c

Its independent review was also read and hash-checked:

    overnight-harmonic-low-deficit-twins-review.md
    c98b9d6fdc8ba2374aebcb6938e1fd72af1df5b779ba9045793f64d1dfd82c97

Plan: specialize the exact weighted boundary criterion to degree five; identify which low degrees actually permit failure; use the fixed matching to distinguish protected boundary mass from unmatched boundary vertices; pay an explicitly disjoint portion of the harmonic index; stop if the global deficit cannot be linked without spending that portion twice.

One symbolic branch was pursued. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. Only this assigned note is written. No mathematical scripts, numerical processes, delegates, core/source edits, compilation, commits, publication, or contact were used. Hashing and receipt validation are metadata work. The project adapter is absent. The 20-minute budget is a bound, not a claimed duration. No historical novelty is assessed.

Fix the same optimal fractional matching `z` of mass `F`, saturated on its support `W` of size `2F`. Put `U=V minus W`. A degree-five false-twin module `T subset U`, of size `m>=6`, has common neighborhood `S`, with `|S|=5`. All degrees below are original unless explicitly discussing deletion. Keep `z` and `W` fixed.

If any unprotected leaf exists, the accepted leaf lemma already supplies a strict same-`F` deletion. Thus the new discussion assumes there is no such leaf. Every leaf is then protected, and the fixed matching permits at most one leaf neighbor at each vertex.

## 1. The exact degree-five penalties

For `s in S`, write `d=d_s`, `r=d-m`, and

    B=(d+5)(d+4),
    n_e=number of neighbors of s of original degree e,  e=1,2,3,4.

These low-degree neighbors lie outside `S union T`, because `d_u>=m>=6` on `S`, while every module vertex has degree five. In particular `n_1<=1`, `n_1+n_2+n_3+n_4<=r`, and `d>=6`.

The accepted exact recomputed deletion identity gives the sufficient bound

    Delta=H(G)-H(G-t)
       >=sum_(s in S) 2[5-P_s]/[(d_s+5)(d_s+4)],
    P_s=sum_(e=1)^4 n_e xi_e(d_s),                 (1)

where direct specialization yields

    xi_1(d)=4(2d+5)/[d(d+1)],
    xi_2(d)=6(d+3)/[(d+2)(d+1)],
    xi_3(d)=2(2d+7)/[(d+3)(d+2)],
    xi_4(d)=2/(d+3).                               (2)

All four expressions are positive and decrease with the neighbor degree `e`. A failure of nonincreasing twin deletion means `Delta<0`, so some `s` necessarily has `P_s>5`. The converse is not asserted: compensation between different members of `S` and unused payment in (1) can still make deletion safe.

## 2. Failure requires degree at least 34

If `r=0`, then `P_s=0`. Otherwise `d>=7`, `r-1<=d-7`, and the accepted one-leaf capacity bound gives

    P_s<=xi_1(d)+(d-7)xi_2(d)
       =[6d^3-16d^2-90d+40]/[d(d+1)(d+2)].        (3)

Allowing one hypothetical leaf remains an upper bound when there is none. Subtracting this numerator from five times the denominator gives

    -d^3+31d^2+100d-40.

For `7<=d<=33`, this is at least

    -2d^2+100d-40>=34d-40>0.

Thus `P_s<5` throughout that interval. Combined with the `r=0` case, any witness `P_s>5` must satisfy

    d_s>=34.                                      (4)

Consequently, if every module neighbor has degree at most 33, a strict same-`F` outside-support deletion exists, without any global deficit hypothesis. This is a finite candidate extension of the accepted degree-four theorem, not a solution for arbitrary degree-five neighborhoods.

## 3. More than half the witness's neighbors must have degree two

The degree-three penalty bounds every nonleaf penalty other than degree two. Hence

    P_s<=r xi_3+n_1(xi_1-xi_3)+n_2(xi_2-xi_3)
       <=(d-6)xi_3+(xi_1-xi_3)+n_2(xi_2-xi_3).    (5)

This upper bound remains valid when a count in its relaxed interpretation would exceed `r`: it follows by separately increasing `r` to `d-6` and `n_1` to one in a formula with nonnegative coefficients. No negative count of neighbors is introduced in the derivation.

The positive differences satisfy

    xi_2-xi_3=2(d+5)(d+4)/[(d+1)(d+2)(d+3)],
    (xi_1-xi_3)/(xi_2-xi_3)=2+3/d.

Thus `P_s>5` forces the exact relaxed threshold

    n_2>Q(d)
       =(d+1)(d^2+35d+114)/[2(d+5)(d+4)]-2-3/d.   (6)

Its excess over `d/2` is

    Q(d)-d/2
      =[23d^3+87d^2-20d-120]/[2d(d+5)(d+4)]>0,

for `d>=6`: both `23d^3-20d` and `87d^2-120` are positive there. Therefore every failure witness has

    n_2>d_s/2.                                    (7)

A useful candidate sufficient condition follows: if each `s in S` has at most `d_s/2` degree-two neighbors, then the right side of (5) is strictly below five for every `s`. By (1), any twin deletion strictly decreases `H`, with `F` unchanged. This condition needs neither low-deficit promise, but neither promise has been shown here to imply it.

## 4. Fixed-matching consequences of the degree-two boundary

For a particular witness `s`, let `Q_s` be its set of degree-two neighbors and partition it as

    A_s=Q_s intersect W,    Z_s=Q_s intersect U.

The unmatched set `U` is independent: an edge between two zero-load vertices would admit positive additional matching weight, contradicting optimality. Since `T subset U`, its common neighbors `S` therefore lie in `W`.

Every vertex of `A_s` is saturated by the same fixed `z`. Define its directed matching mass escaping `S` and the corresponding degree moment by

    M_s=sum_(v in A_s) sum_(y adjacent v, y outside S) z_vy,
    D_s=sum_(v in A_s) sum_(y adjacent v, y outside S) z_vy d_y.

At most five units of matching mass can run from `A_s` into `S`, because the five vertices in `S` each have unit capacity. Therefore

    M_s>=max(0,|A_s|-5).                            (8)

Vertices of `A_s` whose two neighbors both lie in `S` contribute no escape mass, but their saturation is included in that same five-unit budget. No assumption that every protected degree-two vertex is integrally matched to its other neighbor is needed.

For vertices of `Z_s`, both neighbors lie in `W`. If three such vertices have the same second neighbor `y`, they form an unprotected degree-two false-twin module of size at least three with common neighborhood `{s,y}`. The accepted degree-two result, together with the present absence of unprotected leaves, gives a strict same-`F` deletion of one of them. Hence, under the stronger assumption that **no** safe outside-support deletion exists anywhere, each second neighbor occurs at most twice. In that case `Z_s` has at least `ceil(|Z_s|/2)` distinct protected second neighbors.

Combining this with (7), failure of every outside deletion has the following candidate structural alternative at a witness `s`: either `|A_s|>d_s/4`, producing `M_s>d_s/4-5`, or `|Z_s|>d_s/4`, producing more than `d_s/8` distinct protected second neighbors. This does not assume an allowed change of optimum.

## 5. A disjoint harmonic payment, with its degree moment retained

Let `E_s^esc` be the set of unordered edges `{v,y}` with `v in A_s` and `y outside S`. Such an edge has one endpoint of original degree two; an edge joining two vertices of `A_s` can occur twice in the directed sums defining `M_s,D_s`.

The degree-two edges from `s` to `Q_s` have total contribution exactly

    H(s,Q_s)=2n_2/(d_s+2).

They are disjoint from `E_s^esc`, since every edge in the latter avoids `S`. All remaining graph edges contribute nonnegatively. For `M_s>0`, weighted Cauchy gives

    sum_(v in A_s,y outside S) 2z_vy/(2+d_y)
        >=2M_s^2/(2M_s+D_s).

Each unordered escape edge is counted at most twice on the left, and `z_e<=1`. Consequently

    H(E_s^esc)>=M_s^2/(2M_s+D_s),
    H(G)>=2n_2/(d_s+2)+M_s^2/(2M_s+D_s).           (9)

Use zero for the fractional term if `M_s=0`. This is an actual paid inequality in original degrees: the two displayed portions use disjoint edge sets, the factor two for directed incidence is included, and the omitted contribution is a nonnegative remainder of `H(G)`. No harmonic index of a recomputed reduced graph is substituted without payment. At a failure witness, its first term exceeds `d_s/(d_s+2)` by (7).

The moment `D_s` has deliberately not been dropped or assumed small. Saturation alone controls matching loads at the escape partners, not their original degrees. Formula (9) therefore records a finite payment, not a constant lower bound per protected boundary vertex.

## 6. The unresolved global implication

The two global hypotheses imply only a total upper bound on `H(G)`. The local identity and (9) describe portions of that same total. They do not provide a lower bound for the remainder in terms of the original matching number after those portions are reserved.

In particular, one cannot add the positive boundary contribution in (9) to a global lower bound already proved using all graph edges. That would spend the boundary edges twice. One also cannot remove `S` or `A_s` and invoke a recomputed harmonic bound without accounting for increased contributions on every surviving edge whose degree changes, as well as the precise surviving fractional matching mass.

A concrete missing bridge is a residual certificate: after reserving the disjoint payment in (9), bound the remaining harmonic contribution in terms of a rigorously retained matching mass, with every degree-change cost included. Alternatively, an inequality tying the escape moment `D_s`, the protected/unprotected boundary alternative, and the residual fractional matching mass to the total low deficit could close the argument. Neither certificate was established in this branch.

Thus the new finite output is (3)-(9), including safe deletion under the half-degree-two condition and the explicit matching escape payment. No graph satisfying either low-deficit promise and resisting every outside deletion was constructed. Neither promise is proved to force a safe deletion. The far-from-sharp arm obstruction is not repeated as a new result, and no universal finite `31/8` conclusion follows.

## Validation and promotion boundary

Self-review checked all four specialized penalties, both polynomial differences, the degree-33 endpoint argument, the exact relaxed threshold `Q(d)`, the sign of its excess over `d/2`, the fixed five-unit matching capacity, the unmatched-set independence argument, the degree-two module alternative, and the disjoint edge accounting and directed multiplicity in (9).

Every new positive claim here requires independent exact-artifact audit before integration. The stopping conclusion is an explicit missing global implication, not a counterexample or a proof of either requested low-deficit deletion statement. No novelty claim is made.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "degree-five protected harmonic boundary exploration",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Specialized finite penalties, exact failure threshold, matching capacity and disjoint harmonic payment derived explicitly."], "limits": ["New finite claims require independent review; both global low-deficit deletion statements remain unresolved."]},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned note written; no source changes or promotion of a universal theorem."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact accepted source and review hashes checked; symbolic algebra and edge multiplicities recorded."], "limits": ["No numerical or literature diagnostics."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current canonical guidance read; bounded symbolic-only assignment and fixed-support restrictions followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own assigned output only; no delegates or shared edits."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Finite candidate inequality and precise unresolved global bridge delivered for independent audit."], "limits": ["No integration or publication in this task."]},
    "recovery_quality": {"status": "pass", "evidence": ["Stopped the attempted global payment where a residual matching certificate was missing, preserving the degree moment instead of assuming it bounded."], "limits": []},
    "learning_quality": {"status": "pass", "evidence": ["Identifies degree-two boundary dominance and explains why a local harmonic payment cannot be added to an already-spent global bound."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and artifact identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Candidate finite results separated from independently accepted inputs and unresolved low-deficit claims."], "limits": []}
  },
  "decision": "ready"
}
```
