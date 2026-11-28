# Integrated artifact review

Date: 28 November 2026. Scope: direct inspection of the final `CONSTANT-ONE.md`, rewritten `manuscript.tex`, the renamed equality field in `verify_constant_one.py`, and the saved order-six diagnostic. No numerical enumeration was rerun and no core files were edited. This is independent agent review, not external human refereeing or proof-assistant verification.

## Verdict

**PASS for the main theorem, the asymptotic refinement, and the displayed extremal family.** No mathematical error was found in the actual integrated text. One minor source-hypothesis clarification was sent to the lead: the cited 2003 source uses a connected-graph convention, so extending its order bound to disconnected graphs without isolates should be made explicit. That extension is valid and is proved below. It does not alter the claimed theorem.

Publication priority and significance are outside this correctness verdict and remain unconfirmed.

## Inspected artifact identities

The following SHA-256 values identify the exact files read for this review, before any subsequent clarification edit:

| Artifact | SHA-256 |
| --- | --- |
| `CONSTANT-ONE.md` | `6662ed0f71eaa72da30c56ba1fb4c2e98cf05d6b5066123c187a7cd50e715206` |
| `manuscript.tex` | `b7ecaf947010f08be43b7f4eebdf5547bfb28f0a6b10022bb0f56b6bc658deae` |
| `verify_constant_one.py` | `beff24c17e73660c0d15dba84868e3c45dc44fae459d45f8ae39ecbc2de6fda8` |

Reversing only the verifier's advertised label replacement, `nonempty_lower_endpoint_equalities` to its previous label, restores the previously reviewed script digest `d9b975bf3d4d800fbba2d0b621d2aa6354e794cc3efcb0fbf162ccad34711867`. Thus the new script differs from that reviewed version only in the equality-field wording, not in its mathematical computation.

## Classical hypotheses

I freshly opened the primary [Favaron-Mahéo-Saclé 2003 PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf) and inspected its image at printed page 19. Section 4 declares a connected-graph convention; Theorem 4.1(1) displays the order lower bound `R>=sqrt(n-1)`. The papers under review remove isolated vertices but allow disconnected graphs.

The extension needed here is elementary. Let the nontrivial components have orders `n_1,...,n_k`, each at least two. Additivity and the connected theorem give

    R >= sum_i sqrt(n_i-1).

Squaring the right side gives `sum_i(n_i-1)+2 sum_{i<j}sqrt((n_i-1)(n_j-1))`. Each cross term is at least one, so this is at least `sum_i n_i-k+k(k-1)`, which is at least `sum_i n_i-1` for every integer `k>=1`. Therefore the claimed no-isolates form is valid. Adding this one-line explanation avoids silently expanding the source's hypotheses.

All other premises have the required hypotheses: the graph is finite, simple and undirected; the adjacency matrix is real symmetric with zero diagonal; each edge is counted once; all edge endpoint degrees are positive; and the fractional constraints imply `0<=z_e<=1`.

## Main proof in the actual files

| Step | Verdict | Check |
| --- | --- | --- |
| Remove isolated vertices | PASS | Leaves `R`, matching masses, edge count, and adjacency rank unchanged. Nonempty graphs have `F>=1`. |
| Spectral bounds | PASS | For square-root degree vector, `S=x^T A x/2<=m rho`; edge Cauchy gives `m^2<=RS`; trace gives `rho^2<=2m`. |
| Fractional factor | PASS | `0<T<=m` follows from edgewise AM-GM and incident fractional sums. |
| Complementary Cauchy | PASS | Splitting by `z` and `1-z` gives the two displayed terms with original graph degrees. |
| Degenerate complement | PASS | `m=F` forces `z_e=1` on every edge, hence a disjoint union of edges. The manuscript treats this before using the two denominators. |
| Large edge-count regime | PASS | If `m>2F^2`, the spectral lower bound gives `R>F>=F^(2/3)`. |
| Constrained minimization | PASS | Replacing `S` by `m sqrt(2m)` weakens the bound. The unconstrained minimizer is `F sqrt(2m)`, which is at least `m` precisely in the stated regime. |
| Small-mass case | PASS | `2F<=n`; the concave function and endpoint comparison `81<125` prove the claimed interval bound. |
| Equation (3) in the Markdown proof | PASS | With `x=sqrt(2m)`, `t=F^(1/3)`, and `u=x/t^2`, direct expansion gives `B-F^(2/3)=F^2 Q(u)/(2x(x-1))`. |
| Cubic coefficient | PASS | For `F>=3`, `t>10/7`; the decreasing coefficient is at most `91/50<11/6`. |
| SOS | PASS | The exact rational identity is the same checked certificate. Its multipliers are nonnegative for `u>=0`, with positive constant `23/1728`. |
| Fractional versus integral matching | PASS | `nu<=F` is used in the correct direction. |
| Rank bridge | PASS | The nonsingular principal-minor argument yields a valid mass-`r/2` fractional matching. The 2022 prior source is explicitly credited. |
| Uniform constants | PASS | `K2` attains `R=F=nu=1`, `r=2`. The files correctly distinguish this from asymptotic sharpness. |

The Markdown's first split formula is followed immediately by its `m=F` exception. The LaTeX source presents the exception before the formula. Both texts contain the necessary boundary treatment.

## Asymptotic refinement

This is an additional claim and was independently checked from the actual text rather than inferred from the previous constant-one review.

For `m>F`, replacing the two denominators separately by `m` and `m sqrt(2m)` is valid and gives

    R >= F^2/m + sqrt(m/2) - sqrt(2)F/sqrt(m).

The omitted term in expanding `(m-F)^2` is nonnegative. From `F^2<=Rm` we obtain `F/sqrt(m)<=sqrt(R)`, so moving that bounded error to the left gives

    R+sqrt(2R) >= F^2/m+sqrt(m/2) >= (3/2)F^(2/3).

The last minimization has equality at `m=2F^(4/3)` and can also be proved by AM-GM on three positive terms. Solving the increasing quadratic in `sqrt(R)` gives exactly

    R >= 1+(3/2)F^(2/3)-sqrt(1+3F^(2/3)).

For `m=F`, the needed inequality follows directly, as stated. For example AM-GM gives `F+sqrt(2F)>=3*2^(-1/3)F^(2/3)`, which is stronger. The edgeless case gives zero on both sides of the root bound. Dividing the root bound by `F^(2/3)` shows the claimed asymptotic lower coefficient `3/2`. No optimal asymptotic multiplier is asserted. The root bound improves the pure constant-one lower bound when `F>16 sqrt(2)`, consistent with the text's qualified statement.

## Extremal family and finite diagnostic

The block inverse identity in the manuscript expands correctly: its diagonal blocks are `(ab-1)I`, and both off-diagonal blocks vanish. Even `a,b` give internal perfect matchings, hence `r=a+b=2nu=2F`. The displayed Randić formula uses the correct original degrees `b+1` and `a+1`. Substituting odd `t>=3` yields the displayed expansion and `r/R^p` diverges for `0<=p<3/2`. The construction's older source is explicitly acknowledged.

The saved diagnostic has `max_order=6`, counts `1,1,2,8,64,1024,32768`, and total `33,868`, matching the actual manuscript. Its script hash matches the inspected renamed script. Its enumeration digest is `6605b88c294d2a570f6e921a64874bce49d686148e19a3ae561228c78d08ee0f`. The renamed equality field reports `35` lower-endpoint equalities. These remain finite diagnostics; neither file calls them the universal proof or formal proof-assistant verification.

## Remaining limitations

This audit does not establish that the result is new, journal-worthy, formally verified, or externally refereed. It does not verify typography or the PDF export. A later substantive mathematical edit requires a new artifact review; a source-hypothesis clarification should at least have its revised bytes identified and checked.

## Final clarification acceptance

I directly reread the added component-additivity paragraphs in both artifacts. **PASS; the minor source-hypothesis clarification is closed.** Each component has `n_i>=2`, so every cross product under the square is at least one. The final comparison follows from `sum_i(n_i-1)+2 binomial(k,2)-(n-1)=(k-1)^2>=0`. This explicitly proves the extension from the cited connected-graph premise to the no-isolates form used in the theorem.

The accepted revised artifact SHA-256 values are:

| Artifact | Accepted SHA-256 |
| --- | --- |
| `CONSTANT-ONE.md` | `925c440b9637e3ca112d73c289699a1d48eb8151790242df04efa8e0c6c3dec1` |
| `manuscript.tex` | `8fdf46aeedd298c1815d574f00e2da2316993d2ce0174f2ef24a3a9d3f68d0fb` |

This narrow recheck accepts the added justification and closes the only issue identified above. The earlier correctness verdict and novelty limitations remain unchanged. It makes no additional claim about the compiled PDF or external review.
