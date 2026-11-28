# A one-third Randić correction for nonregular sparse fractional-perfect cores

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite family theorem, pending independent exact-artifact audit:** let a finite simple graph `C` on `n` vertices admit a fractional perfect matching, and let `J` be any finite simple graph on `b` vertices, where `1<=b<=n`. Form the complete join `G=C vee J`, retaining both internal graphs. Write

    q=2e(C)/n,       N=n+b,       F=F(G).

Then `F=N/2` exactly, and

    R(G)>= (3/2)N^(2/3)-q N^(1/3)
                       -q^2/2-27(q+1)^(3/2)-1/2.       (1)

In particular, for every fixed average-degree cap `Q`, the whole family with `q<=Q` satisfies

    R(G)>=[3/2^(1/3)]F^(2/3)-Q(2F)^(1/3)-C_Q,
    C_Q=Q^2/2+27(Q+1)^(3/2)+1/2.                       (2)

The core need not be regular and its maximum degree is unrestricted. The assumption is on average internal degree, not maximum degree, original degrees, or discarded exceptional mass. The hub graph is arbitrary. This rules out a faster-than-one-third growing deficit in this specified bounded-average-degree family. It does not prove a universal one-third remainder or handle arbitrary growing-average cores by an absolute one-third bound.

Only this note was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, core/source edit, compilation, publication, commit, contact or delegate was used. Historical novelty is unassessed. Parent review and integration are separate.

## Read sources and nonduplication boundary

The existing matched complete-bipartite family, original-degree accounting and hub obstruction were read in:

- `overnight-randic-hub-credit.md`, SHA-256 `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`.
- `overnight-randic-hub-loss-frontier.md`, SHA-256 `d5ecd9fae626f444a01fec33d4682d29a933f3a06026161a263405a23cd0ef39`.
- `overnight-randic-remainder-frontier.md`, SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.
- `overnight-randic-endpoint-remainder.md`, SHA-256 `93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.

The harmonic family-extension note was also read for scope, not as an input inequality. No Randić inequality is transferred from harmonic-index estimates. The proof below is self-contained apart from elementary fractional-matching feasibility, weighted Cauchy, Jensen and a scalar square completion. It is an enlargement to nonregular fractional-perfect cores, rather than another regular-core expansion.

## 1. Exact fractional matching mass

Let `z` be a fractional perfect matching of `C`, so each core vertex has load exactly one and its mass is `n/2`. Give each of the `nb` cross edges weight `1/n`, and multiply every original core weight by `1-b/n`. The multiplier is nonnegative since `b<=n`.

Each hub receives load one from its `n` cross edges. Each core vertex receives cross load `b/n` and internal load `1-b/n`, hence also has load one. Hub-internal edges receive zero weight. This is a fractional perfect matching of `G`. The sum of all vertex loads bounds every fractional matching mass by `N/2`; consequently

    F(G)=N/2.                                           (3)

No integrality of the core matching, parity condition or fractional-perfect assumption on `J` is required. Fractional-perfect `C` has no isolated vertex, hence `n>=2` and `q>=1`.

## 2. An exact average-degree lower envelope

Let `r_i` be core-internal degrees and `p_j` hub-internal degrees. Original degrees in `G` are `b+r_i` and `n+p_j`.

Use the original fractional perfect matching `z` of `C` as a feasible used part of the core contribution in `G`. Its reciprocal-weight Cauchy bound uses

    T=sum_(ik in E(C)) z_ik sqrt((b+r_i)(b+r_k))
       <=(1/2)sum_i (b+r_i)=n(b+q)/2.

The inequality uses AM-GM and exactly unit core loads. Thus the entire original core contribution, being at least its used part, is at least

    (n/2)^2/T>=n/[2(b+q)].                              (4)

No maximum-degree estimate or regularity assumption occurs here. Extra unused core edges are nonnegative and simply retained in the original index or dropped from this lower bound.

For any fixed hub `j`, convexity of `x^(-1/2)` on positive reals gives

    sum_i 1/sqrt((b+r_i)(n+p_j))
       >=n/sqrt((b+q)(n+p_j)).

Summing the hubs and using `p_j<=b-1` gives the finite lower envelope

    R(G)>= n/[2(b+q)]
             +[n/sqrt(b+q)]sum_j 1/sqrt(n+p_j)
             +sum_(jk in E(J))1/sqrt((n+p_j)(n+p_k))
         >=n/[2(b+q)]+nb/sqrt((b+q)(n+b-1)).             (5)

All denominators concern original degrees in the unedited join. The full hub-internal contribution is allowed to be zero. In particular there is no assertion that removing internal edges monotonically lowers the recomputed graph index.

The new point is that both relevant sums see the same average `q`: unit fractional-perfect loads control the internal weighted Cauchy denominator, while convexity controls the cross reciprocal degrees. A sparse nonregular core may have individual degrees of order `n`; that does not invalidate either estimate.

## 3. A finite scalar square completion

Put `x=b+q` and `N=n+b`. Weakening `n+b-1` to `N` in (5) and expanding gives

    R>= (N-b)/(2x)+(N-b)b/sqrt(xN)
      >=N/(2x)+sqrt(Nx)-q sqrt(N/x)
                         -1/2-b^2/sqrt(xN),             (6)

where `b/(2x)<=1/2` was used. Define

    y=sqrt(x/N^(1/3))>0,       w=1-1/y.

The exact identity

    y+1/(2y^2)-3/2
       =(y-1)^2(2y+1)/(2y^2)
       =w^2(2y+1)/2>=w^2/2

then implies

    N/(2x)+sqrt(Nx)-q sqrt(N/x)
       >=(3/2)N^(2/3)-q N^(1/3)
                             +(N^(2/3)/2)w^2+q N^(1/3)w
       >=(3/2)N^(2/3)-q N^(1/3)-q^2/2.                 (7)

The last step is an ordinary finite square completion. It holds uniformly for every positive `x`, including cutoffs far from the scalar optimum. No Taylor expansion, compactness rate or unstated near-optimality assumption enters (7).

## 4. Control the remaining cross-volume correction

If `R>=(3/2)N^(2/3)`, theorem (1) is immediate. Otherwise use only the cross part of (5). Since `b<=n`, we have `n>=N/2`; and since `b>=1`, `b+q<=(q+1)b`. Hence

    R>=nb/sqrt((b+q)N)
       >=sqrt(Nb)/[2sqrt(q+1)].

The assumed `R<(3/2)N^(2/3)` therefore forces

    b<9(q+1)N^(1/3).

As `x>=b`, this gives

    b^2/sqrt(xN)<=b^(3/2)/sqrt(N)
                          <27(q+1)^(3/2).              (8)

Combining (6)-(8) proves (1). The previously separated complementary case obeys it as well. All constants are explicit, finite and uniform over core and hub graphs with the stated parameters. Replacing `q` by an upper bound `Q` worsens only monotone nonnegative correction terms, so (2) follows directly using (3).

## 5. Strength and remaining boundary

For each fixed `Q`, the deficit from the sharp leading expression is at most `Q(2F)^(1/3)+C_Q`. Thus unbounded core maximum degrees alone cannot create a faster correction inside a bounded-average-degree fractional-perfect core joined completely to at most as many hubs.

The order cannot be reduced to `o(F^(1/3))` uniformly even in this family: the already recorded construction with a matching core on `t^3` vertices and `t` independent hubs has `q=1`, and deficit asymptotic to `t~(2F)^(1/3)`. It satisfies `b<=n` and belongs to the present family. Therefore for the subfamily `q<=1` (necessarily matching cores), the leading coefficient one on the correction `(2F)^(1/3)` in (2) is asymptotically sharp. This is a consistency consequence of the previously established example, not a new construction or priority claim.

For `q>1`, the coefficient `q` in (1) is a proved upper bound, not an optimality claim. For growing `q`, the displayed error can exceed order `F^(1/3)`; this note supplies no super-one-third counterexample and no absolute constant independent of `q`. It also does not cover an arbitrary core lacking a fractional perfect matching, incomplete joins, satellites, or `b>n`. Such cases cannot be silently reduced to this theorem.

## Validation and handoff

Self-review checked original-degree denominators, unit core loads, matching feasibility at `b=n`, odd fractional-perfect cores, arbitrary hub edges, both Cauchy and Jensen directions, every term of the exact lower envelope, the scalar identity and square completion, the explicit cross-volume dichotomy, and monotonicity of the bounded-average specialization. The candidate requires independent audit before promotion. No universal improvement, novelty, external peer review or numerical evidence is claimed. Only this report is delivered.
