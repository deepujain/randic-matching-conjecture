# Independent audit of the harmonic residual boundary certificate

Reviewed 2026-11-28. Verdict: **PASS for the exact identities, stated residual inequalities, and finite conditional exclusion**.

Exact reviewed source: `overnight-harmonic-residual-boundary.md`, SHA-256 `f091c6143c1bc15d6b1f8d4a0122aca36c0df06e4d3eab7b030df57d92d6fdda`.

No mathematical correction is required. This verdict does not establish global control of recomputation inflation, a safe outside-support deletion, an all-mass harmonic theorem, or historical novelty. The source expressly leaves those implications unresolved.

## Audit contract and dependencies

The independent audit checks the arbitrary edge partition, retained original matching, every recomputed denominator, one- and two-endpoint inflation, threshold applicability, finite exclusion margin, and local inflation upper bounds. All checks pass. Only this assigned review is written. Symbolic verification only: numerical/search diagnostic time zero, literature queries zero, seed none, no delegates, source/core edits, compilation, commit, publication, or external contact.

The accepted eventual input was read and its exact hash confirmed:

    overnight-harmonic-stopping-schedule.md
    f5e8ead43989956d4cd0c16b0b222e556933b27eb4a30221c679ce97cec168c4

Its separately accepted review was read and hash-confirmed as `93b6470bafbad8bb78f6e44474f2aa336f479e7bb63ec6f4487ddfc90c82be77`. That input gives H(J)>sqrt(8F(J))-31/8 only for F(J)>=7,777,636. This audit uses that accepted implication at its stated threshold; it does not independently repeat the entire stopping-schedule proof. The pending degree-five note is not required by any audited positive conclusion because the relevant neighborhood hypotheses are explicit here.

## Exact original-weight residual identity

For each residual edge uv in Q, both residual endpoint degrees q_u,q_v are at least one, so q_u+q_v>=2 and d_u+d_v>=2. Subtracting the original weight from the recomputed weight gives exactly

    2/(q_u+q_v)-2/(d_u+d_v)
      =2(b_u+b_v)/[(q_u+q_v)(d_u+d_v)].

Summing proves H_Q^orig=H(J)-I_P and the disjoint partition identity H(G)=H_P^orig+H(J)-I_P. The residual graph retains every original vertex; any resulting isolates create no summands or undefined reciprocal terms. The empty residual edge set is also covered by empty sums. If the original graph has no edges, the identities hold with all sums zero; the positive residual mass hypotheses for later theorem use then fail as they should.

For the endpoint bound, split the numerator by b_u and b_v. Every surviving neighbor w of v has q_w>=1 and d_w>=1, giving denominator at least (q_v+1)(d_v+1). There are exactly q_v assigned edge terms. Hence the bound in source equation (3) is correct. For q_v=0 its displayed summand is zero with positive denominator (q_v+1)(d_v+1); no 0/0 convention is needed. An isolate has b_v=q_v=d_v=0 and is likewise harmless.

## Matching loss and theorem threshold

Restricting the fixed original optimal matching to Q is feasible and loses exactly ell_P=sum_(e in P)z_e. Thus its mass is f=F-ell_P, and the recomputed residual optimum satisfies F_Q>=f. The source never identifies that restriction with a new optimum or claims the original mass was retained for free.

When f>=F_*, the accepted eventual theorem applies because F_Q>=f>=F_*. Monotonicity gives H(J)>sqrt(8f)-31/8; combining with the exact identity proves source equation (4), with strictness preserved. The necessary condition under H(G)<=sqrt(8F)-3 is correctly

    H_P^orig-I_P<7/8+sqrt(8F)-sqrt(8f).

The reverse weak inequality therefore excludes the promise. It is essential that the threshold be checked on f; the source does so explicitly. No all-mass extension is inserted.

## Incident-edge specialization and two-endpoint cost

For P consisting of every edge incident to s, the lost original matching mass is exactly the vertex load ell_s<=1. Therefore f>=F-1, regardless of whether s is protected. The stronger statements ell_s=1 on W and zero outside W refer to the stipulated saturated-support optimum; the residual certificate itself needs only the general load bound. Deleting a protected vertex is explicitly a comparison with charged matching loss, not a same-mass permitted deletion.

For every surviving edge uv, the original-to-residual degree decrease is a_u+a_v in {0,1,2}. Its new degree sum is at least two. Source equation (7) is the exact weight difference for all three cases. An edge joining two neighbors of s has numerator four and is counted once, correctly retaining both endpoint changes. A leaf neighbor of s becomes isolated and appears in no surviving-edge denominator. The vertex s also appears in no such term. Reserving all incident edges excludes both the degree-two boundary contribution and every other incident contribution from the residual theorem, so the displayed incident decomposition does not double count.

## Finite exclusion margin

Under d_s>=34 and n_2(s)>d_s/2, the reserved degree-two contribution is strictly greater than d_s/(d_s+2)>=17/18. The inflation assumption I_s<=1/18 therefore gives H_inc(s)-I_s>8/9=64/72.

At F>=7,777,637, the retained mass is at least F-1>=F_*. Moreover, for 0<=ell_s<=1,

    sqrt(8F)-sqrt(8(F-ell_s))
      <=sqrt(8)/(sqrt(F)+sqrt(F-1))<=1/72.

The last inequality follows already from F-1>=10368: sqrt(F)+sqrt(F-1)>=2sqrt(F-1)>=144sqrt(2). Thus the right side of the necessary condition is at most 7/8+1/72=64/72, whereas its left side is strictly larger. The conditional exclusion and its contrapositive I_s>1/18 are both correct, including equality at the inflation threshold and at the promised upper bound on H.

## Local exposure bound and limitations

Assign each surviving inflation summand to its changed endpoints, with charge 2/[(d_u+d_v)(d_u+d_v-h_uv)] per changed endpoint. Since h_uv<=2, this charge is at most 2/[(d_u+d_v)(d_u+d_v-2)]. For a nonleaf neighbor v of s, every other neighbor has original degree at least L_v, and d_v+L_v>=3; the denominator is positive and increases with the degree sum on this range. Summing its d_v-1 surviving incidences yields exactly source equation (12). Edges joining two neighbors receive two charges, matching their true two-endpoint numerator rather than omitting one or counting the whole edge twice.

The sufficient separation condition L_v>=36d_s makes each summand at most 2/L_v<=1/(18d_s), when d_s>0. There are at most d_s summands. If d_s=0, the defining sum is empty and I_s=0 directly, so the conclusion remains valid without using the displayed division by d_s. Leaf-only neighborhoods likewise have zero inflation. These trivial cases require no source correction and are outside the d_s>=34 conditional application in any case.

The three-vertex-path accounting example is exact: the residual edge has original weight 2/3, recomputed weight one, and inflation 1/3 while the selected original matching survives. It demonstrates why inflation cannot be discarded, without purporting to meet the large-mass or low-deficit hypotheses.

No step proves the global promise bounds I_s or the net payment in the necessary condition. A large local upper bound J_s is not used to infer large actual I_s. No finite verification below the eventual threshold is claimed.

## Delivery receipt

Correctness, scope discipline, evidence strength, policy compliance, collision avoidance, privacy and truthful reporting pass for this local exact-artifact audit. Delivery of the assigned review is complete. Runtime validation and recovery are not exercised; source hashes and whitespace validation are metadata checks only. No matching graph-research project adapter is present, and no adapter validation or external peer review is claimed.

The accepted output is a paid residual certificate and a conditional exclusion with explicit mass and inflation thresholds. Global inflation control and the universal finite deletion route remain unresolved. Any source change requires renewed exact-artifact review.
