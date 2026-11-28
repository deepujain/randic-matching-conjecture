# Full review: harmonic proofs, sharpness, and framing

Baseline: `b6f3e8fda0069f2159b952b09a56f2eae3918d17`.

Scope: every paragraph and display of manuscript.tex:1362–1788, plus abstract/introduction and README/CLAIMS for mission, present claims and readability. This is an independent agent source review and hand reconstruction, not formal verification, external human refereeing, a new numerical experiment, or a comprehensive novelty search. Shared manuscript and documentation were not edited. The lead owns dispositions and integration.

Baseline SHA-256:

- manuscript.tex: `0ed1452320362532f6e950cd6539b0c61432438acecfdd1f66292959513c5c96`
- README.md: `fa7fc70ca48555727b496e3e944feee2aac685145b7c79bf54e2931908830da0`
- CLAIMS.md: `a92c0735c95599d7c2175280b14c1d176ce50ca9a2c4d71649f97e5c41bcd060`

## Findings for the common ledger

No mathematical blocking defect was found in the assigned proof range. This finding is limited to the inspection and reconstruction below; it does not certify the entire paper or priority.

| ID | Severity | Baseline location | Finding, rationale and proposed correction |
| --- | --- | --- | --- |
| HF-001 | P2, required documentation correction | CLAIMS.md:7–11,21 | The current-claim ledger omits the strongest general polylogarithmic Randić theorem and eventual harmonic theorem. It retains error285 and explicitly says the main PDF retains285 pending consolidation, although manuscript:1391–1400,1487–1494 and1541–1551 contain185/6 and eventual31/8. Add strongest current results, give their exact scope, remove the false consolidation status, and label weaker rows historical. The structural row is valid but no longer the strongest general leading-coefficient statement. |
| HF-002 | P2, editorial | manuscript.tex:15–39,42–59; README.md:3–49,53–73 | The first statement and plain-language proof explanation emphasize the earlier constant-one/rank result; the strongest polylogarithmic theorem and eventual31/8 result arrive after several weaker stages. A newcomer cannot quickly distinguish present contributions from derivation history. Add a compact contribution hierarchy/roadmap near the start, lead current explanation with the strongest results, and retain historical stages under a clearly identified record. Explain the necessary one-third error and remaining growing logarithmic factor in plain words. This is a readability issue, not a false theorem. |
| HF-003 | P3, clarity | manuscript.tex:1363–1370 | J_a and J_b are not explicitly defined in the displayed inverse calculation. Define them as square all-ones matrices and say matching permutation matrices satisfy P²=I and Q²=I. The product is correct; these definitions make it independently reproducible. |
| HF-004 | P3, derivation clarity | manuscript.tex:1663–1673 | The transition to Q(a,E) suppresses a nonnegative term. Combining the external charges gives loss (7b²−3b)/(4P); the displayed weaker expression replaces it by7b²/(4P), dropping +3b/(4P). State that this term is discarded. The inequality direction is valid; the coefficient7 otherwise looks unmotivated. |
| HF-005 | P2, reproducibility | manuscript.tex:1746–1757 | The reproduction section gives a mutable repository URL and three commands but no immutable source revision or artifact manifest reference, and no PDF build instructions. Pin an immutable release/commit or link a versioned receipt identifying manuscript/PDF/code hashes, required runtime and PDF build command. This review did not rerun the commands; the lead owns executable validation. |
| HF-006 | P3, scope wording | manuscript.tex:1533–1539,1725–1728 | Explicitly call the still-open quantity the best additive constant valid at **all masses**. The nearby eventual31/8 theorem is correct, but the phrase universal additive constant can briefly appear contradictory. Give a precise reference for the repository-only matching-core family theorem. Keep the distinction between that restricted family, all sufficiently large graphs, and every finite graph. |

## Exhaustive assigned-range coverage

Every nonblank paragraph/display in1362–1788 is covered by a row below. Blank lines and section/theorem environments are included with their neighboring content. “No finding” means no defect found within this review, not formal certification.

| Baseline lines | Hand reconstruction and disposition |
| --- | --- |
|1362–1370| Both-parts-matched complete bipartite construction: block product gives(ab−1)I using PJ=J,JQ=J,JJᵀ=bJ_a and P²=Q²=I. HF-003. Attribution verification limit below. |
|1371–1375| Matching givesF=(a+b)/2; inverse gives full rank; three R contributions correct. No finding. |
|1376–1385| Oddt gives both sizes even. Expanded R=(3/2)t²−t−3/(2t)+3/(2t²)−1/(2t³), r=t³+t−2. Ratios give exponent and rank multiplier(2/3)^(3/2). No finding. |
|1387–1401| H definition uses original degrees and unordered edges; theorem scope distinguishes leading constant and finite error; rank consequence valid via r≤2F. No finding. |
|1403–1418| du+dv≤m+1 givesH≥1. Cross edge charge≥1/du; internal charge loss≤1/min(du,dv)≤1/D. ThusH_X≥k−e(X)/D. No finding. |
|1419–1429| Feasible mass touchingX≤k; remainder≤e(Y)≤DH_Y. Ceiling branchk≥n and edgeless case handled. Coarse last inequality equivalent to(H−1)(5H+2)≥0. No finding. |
|1431–1444| j=ceil(5H/3) and prefix bound give next degree≤25H/12+5/4; #high≤K and other high neighbors≤Q. RetainedP≥F−K correct. No finding. |
|1445–1456| T internal contribution≤e(Y), cross contribution≤Pw; weighted CauchyP²≤yT and rearrangement valid forP,y>0. No finding. |
|1458–1476| Charge ratio derivative sign−d²+2Qd+QD gives no interior minimum. Endpoint condition atq=4/5 reduces to(2x−1)(x−4)/5≥0. d≥2P monotonicity correct. No finding. |
|1478–1494| Disjoint charges and positive AM–GM coefficients yieldH²≥8P−4Q−20D. K+4D=10H+6 and8K+4Q+20D=(185/3)H+33. Other branch difference(H−19)²+32 is positive. Universal185/6 valid. No finding. |
|1496–1504| Published one-part-matching construction formula verified against primary source; b even permits cross matching to b/2 complete pairs. F=(a+b)/2 andH/√F→2√2. No finding. |
|1505–1515| Rank certificate supplies feasible massr/2. Both-parts inverse andH formula giveH/√r→2. Single edge disproves error-free leading coefficient. No finding. |
|1517–1527| Matching core, clique hubs and private leaves: three degree types and four H contributions agree. Constant expansion4b−23/8 correct. No finding. |
|1528–1539| √(8F)=4b+1+O(1/b), deficit→31/8. Kernel equations force hubs, core, leaves successively zero; r=2F. All-mass interval and restricted-family boundary valid. HF-006. The repository-only full family theorem is not reproved here. |
|1541–1551| Theorem distinguishes threshold7,777,636, rank threshold15,555,272, asymptotic error and unresolved smaller masses. No finding. |
|1552–1564| Greedy deletion terminates; prior failed integer test givesL=b²−8b+8; selected original degrees≥L from monotone maxima. No finding. |
|1566–1580| Mass removal≤b, E=m−P≥0, effectivew∈[0,b]. Weighted reciprocal sum≤m+Pw; unused mass contributesE/(b+Δ). First-order lower tangent gives subsequent bound, includingP=0 separately. No finding. |
|1582–1594| Reciprocal expansion cross-neighbor degree sum≤bdu+2m. Actual internal edges supplyK0; reciprocal monotonicity yieldsK0≤3/L andK=(7b²−3b)/(2L). No finding. |
|1596–1610| Atb≥35,L≥7b²/9. Reciprocal difference and rational comparison420175>419904 verifyδ_b>0; α>0,1−2/b≤bα≤1,K<9/2. F≤P+b used in correct direction. No finding. |
|1611–1624| Violation impliesg_b(x)≤0. Derivative intervals and boundsusing√8<17/6 giveg_b(2)>0,g_b(√(1+1/b))>0. HenceP/b²∈(1,4). No finding. |
|1626–1639| Normalized H_Y bounds reconstructed from finitecore/external charges. A upper bound remains valid for a negative first numerator; γ≤324/(49b)<1/5. No finding. |
|1640–1649| φ'>1−1/5−9/16>0 fore≥1/3; margin numerator196b²−6409b−15552 equals233 at35 and increases. HenceE/P<b/3 andm<4b²(1+b/3). No finding. |
|1651–1662| c_u bounds from retained loads; sumc_u=w; both reciprocal inequalities checked separately ford_u≥t andd_u<t, usingd_u≥L. No finding. |
|1663–1674| Reciprocal kernel partials∈[0,2] andsumh_u=a/L give displayed conservativeQ. HF-004 clarifies dropped nonnegative term; no mathematical defect. |
|1675–1688| Q_a positive term>(105/143)²>1/2; losses<6/b,10/b,1/b. b≥35 givespositivity. At a=0,Q_E>4/b³ usingP>b² and reciprocal difference>5/b³. Minimization at(0,0) valid. No finding. |
|1690–1701| Scalar gap decomposition correct. Positive rational excess establishesq>0 before bounding it; root bounds and(36/35)(71/20)²<13 yieldG>q²/(13b³). No finding. |
|1702–1709| ReplacementP≥b² occurs after excess numerator positivity. Bracket completion(k−91/16)²/13+47/1280 correct. F≤P+b gives contradiction in correct direction. No finding. |
|1711–1723| b≤34 gives original residual degree≤986. H≥(F−34)/986. Threshold8*986²+68=7,777,636 and squared identity retainpositive34² at equality. Rank and full-rank sharpness follow. No finding. |
|1725–1728| All-mass constant remains open, eventual sharp constant determined. HF-006 for clearer terminology. |
|1730–1737| Inspected2024 Conjecture9 and following suggestion match primary source. Mathematical implication and historical priority clearly separated. No finding. |
|1739–1744| Generalized windmill and formula agree with primary Proposition7. K144,3 correspondsk=73,r=1 in source parameters; source construction is credited, rank/registry deduction is local. Registry assertions require lead's certificate/source audit; not independently rerun here. |
|1746–1757| Reproduction commands and saved diagnostic count inspected. Sumcounts=33,868includingorders0and1; saved JSON identifies rational rank,double-cover matching,integer-root radical intervals,and exactfraction SOS. No rerun claimed. HF-005. |
|1758–1768| Correlatedagentchecks,human/formalverificationand noveltylimits stated correctly. Minimum maximal matching distinguished from maximum/fractional maximum matching. No finding; targetedliteratureclaim is a report of bounded coverage, not priority proof. |
|1770–1788| Bibliography entries and document closure inspected. Akbari v2 and Bıyıkoğlu primary metadata checked. Full Chen–Guo and Cazenave statements were not newly verified in this assignment. FMS scan retrieval limitation below. No claim of comprehensive bibliographic certification. |

## Additional current-document coverage

- Abstract15–39: statements match the assigned harmonic proof and strongest result description, subject to other reviewers' Randić proof findings. HF-002 concerns hierarchy and density, not correctness.
- Introduction42–78: definitions are explicit; classical inputs clearly attributed. Main theorem is the earlier uniform result, motivating the contribution roadmap suggestion. Full core proof review belongs to the other assigned reviewer.
- README1–31 and35–73: current top-level polylogarithmic and eventual harmonic statements accurately distinguish unresolved bounded multiplier, finite smaller-mass question and priority. Long historical layers and earlier proof emphasis motivate HF-002. Dated reports should stay historical rather than be rewritten to claim earlier discovery.
- README75–104: actual bounded roles, inherited-model uncertainty, independent-agent review limits and inherited constructions are explained. This inspection cannot independently recover unavailable model identifiers or certify every historical role claim.
- CLAIMS1–21: HF-001. Parameter conventions and warning against rank≤2ν are correct.

## Primary-source checks and limits

Only specific cited statements were checked; no broad novelty queries were run.

1. [Akbari et al., arXiv2402.12884v2](https://arxiv.org/html/2402.12884v2), Conjecture9 and subsequent paragraph, Proposition7. The former asks for a positive constant and suggestsone; the latter supplies the generalized windmill and its R formula. These support the narrow attributions at1731–1744. They do not establish priority for this repository's deductions.
2. [Bıyıkoğlu, MATCH96(2026)1097–1099](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf), printed1098. The matching-join construction and harmonic formula agree with1496–1500 after settinga=2m andb=|I|. The source parameter is minimum maximal matching; the manuscript correctly distinguishes it. Metadata and DOI agree with1782–1786.
3. [Favaron–Mahéo–Saclé, MATCH47(2003)7–23](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf): official17page scan retrieved; text extraction returned no lines and screenshot tooling returned a placeholder without inspectable pixels in this context. Therefore the precise printed14 attribution at1364–1365 is **not newly directly verified by this reviewer**. The algebraic family itself was checked independently; lead should preserve or obtain primary visual evidence for the historical attribution before labeling this citation fully checked.
4. Chen–Guo and Cazenave bibliography entries were inspected but their complete primary texts were not newly audited here. Earlier repository reports were pointers only, not substitutes for primary verification.

## Handoff

The assigned proof range survived hand reconstruction, including threshold cases and strictness. Resolve HF-001 and review the editorial/clarity recommendations before publication. Lead must combine this report with the other mathematical and executable reviews, validate revisions, and avoid turning this bounded review into novelty or referee certification.
