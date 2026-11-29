# Cross-examination by reviewer 2

Frozen subject: `baseline manuscript`, SHA256 `d66c92f6cec926c8e2506db6a557840f34d52b0c8320bc6ea8dfc4a77febd1d7`.

Read reports 01-extremal.md, 03-harmonic.md and 06-cross-extremal.md in full; reread the harmonic source at lines 1780–1916. Scope remains a bounded read-only mathematical cross-examination. Only this report was written; no enumeration, repository edits, delegates or external actions were performed.

## External-charge challenge

**Challenge.** Does reviewer 3's proposed intermediate cross-edge equation lose a factor of two or count an internal-X edge twice? That would affect the constant 31/8, even if the leading coefficient survived.

**Independent reconstruction.** Put `p_u=d_X(u)` and `a_u=d_Y(u)=d_u-p_u`. Every Y vertex has `d_X(v)<=b`, and the total internal-Y degree is `2m`. Consequently

`sum_{v in N(u) cap Y} d_v <= b a_u+2m <= b d_u+2m`.

Using `1/(d_u+d_v)>=1/d_u-d_v/d_u^2` on each cross edge yields

`H_XY >= sum_{u in X}[2a_u/d_u - 2(b d_u+2m)/d_u^2]`

`          = sum_{u in X}[2-2p_u/d_u-2b/d_u-4m/d_u^2]`.

Here each cross edge is counted exactly once, at its X endpoint. Furthermore

`sum_{u in X} p_u/d_u = sum_{uv in E(X)}(1/d_u+1/d_v)`.

Adding each actual internal-X contribution `2/(d_u+d_v)` therefore gives precisely the manuscript's kernel `K_0=2/d_u+2/d_v-2/(d_u+d_v)`. No edge has been paid twice.

**Resolution.** Reviewer 3's E1 insertion is correct. It is useful exposition, not a repair of a wrong external-charge formula. The three displayed equations above are safe to insert, with `H_XY` defined as the cross contribution and `H_X` as cross plus internal-X contributions.

## Individual reciprocal ledger and Q challenge

**Challenge.** Does the proposed derivative formula conceal an earlier coefficient error when the reciprocal majorants and the internal-X kernel are combined?

**Independent reconstruction.** With `t=2P` and `sum h_u=a/L`, the kernel satisfies

`sum_{uv in E(X)} K_0(d_u,d_v) <= 3b(b-1)/(2t)+2(b-1)a/L`.

The other reciprocal terms give

`2b sum_u 1/d_u <= 2b^2/t+2ba/L`,

`4m sum_u 1/d_u^2 <= 4bm/t^2+4ma/L^2+4ma/(Lt)`.

Thus an explicit stronger intermediate inequality, safe to insert before defining Q, is

`H >= P/(b+1-a+E/P)+E/(b^2-5b)+2b`

`     -(7b^2-3b)/(4P) -(4b-2)a/L -bm/P^2 -4ma/L^2 -2ma/(LP)`,

where `m=P+E`. Weakening `-(4b-2)a/L` to `-4ba/L`, and dropping the positive `3b/(4P)`, gives exactly the displayed Q(a,E). The factor bookkeeping is correct.

**Resolution.** No kernel or ledger error found. The stronger intermediate inequality explains both deliberate weakenings explicitly.

## Sequential minimization challenge

**Challenge.** A joint monotonicity claim would be invalid if the actual bound `E/P<b/3` were needed after varying E outside its licensed range, or if a were varied in a direction that enlarged the denominator beyond its proven bound.

**Rebuttal and checks.** At fixed actual P,E, throughout `0<=a<=b`, the denominator is at least 1 and

`b+1-a+E/P <= b+1+E/P < (4/3)b+1 <= (143/105)b`.

The exact derivative is

`Q_a=P/(b+1-a+E/P)^2 -4b/L -4m/L^2 -2m/(LP)`.

Since `P>b^2`, its positive term exceeds `(105/143)^2>1/2`. The three negative terms are bounded by `6/b`, `10/b`, `1/b`: using `L>=7b^2/9`, `m<(152/105)b^3`, and `m/P<1+b/3` gives, respectively, constants at most `36/7`, `49248/5145`, and `228/245` times `1/b`. Therefore `Q_a>1/2-17/b>0` for all b>=35 on the full required path.

Only after setting a=0 is E decreased. For any intermediate `E'>=0`,

`d Q(0,E')/dE' = -1/(b+1+E'/P)^2 +1/(b^2-5b) -b/P^2`

`                 >= 1/(b^2-5b)-1/(b+1)^2-b/P^2 >0`.

The last inequality uses `P>b^2` and the reciprocal difference already bounded below by more than `5/b^3`. This step is uniform for every E'>=0 and does not reuse the original e<1/3 assumption.

**Resolution.** Reviewer 3's E3 equation and reviewer 1's sequential-order explanation are both correct. Safe insertion: “First reduce a to zero at fixed actual P,E. Then reduce E to zero with a=0; the second displayed derivative is positive for every intermediate E>=0.” The exact derivative equations above make the path auditable.

## Sign-sensitive final denominator challenge

**Challenge.** Replacing P by its lower bound b^2 in a negative reciprocal term normally risks reversing the desired comparison. The final constant depends on doing this only after checking its numerator.

**Independent reconstruction.** Set `q=2b^2+3b+2-P`. Direct algebra gives

`b(7b+4)/(4P)-7/8 = (7q-13b-14)/(8P)`.

If the left side is nonpositive, the gap is already positive. Otherwise set `N_q=7q-13b-14>0`; only in this branch is the inequality

`-N_q/(8P) >= -N_q/(8b^2)`

licensed by P>=b^2. Together with `G>q^2/(13b^3)` and `1/(b+1)>=9/(10b)`, this gives

`gap > q^2/(13b^3)+9/(10b)-(7q-13b-14)/(8b^2)`

`    = (1/b)[(q/b)^2/13-7(q/b)/8+101/40]+14/(8b^2)`.

The bracket equals `((q/b)-91/16)^2/13+47/1280`, strictly positive.

**Resolution.** The source and reviewer 3 use the correct sign-sensitive order. The displayed two-case branch and the equation involving N_q are safe to insert if further clarification is wanted. Replacing P before establishing N_q>0 would be unsafe; no such replacement is recommended.

## Reconsidered threshold clarification

Reviewer 1's cross-examination correctly sharpens my original editorial suggestion. The safe complete replacement is:

> Fix a finite S_0>=1 validating the already proved initial core bound and interface. At each successor, write every displayed gate as F^a>=K with a>0, and choose S_{j+1}=max{1,S_j,max_gates K^{1/a}}. Choose Q only after S_0 and the initial coefficients have been fixed, as specified below. The successor gates themselves are defined independently of Q; Q bounds their costs.

Here the maximum runs over all successor gates in the table, including support, cross count, N, every-prefix mass and final lambda gates. The initial threshold comes from the finite four-ninths proof and all-hub lemma before Q is introduced. There is no circular dependence: the gate exponents and constants are explicit functions of earlier interface data, while Q is an envelope chosen later. This makes the normalized logarithmic maximum argument literal.

**Resolution.** Retain P3 / exposition-only classification. The explicit recursion is preferable to “suitably chosen thresholds.” No theorem, coefficient or threshold exponent changes are required.

## Disposition

The harmonic external-charge identity, proposed intermediate equations, sequential Q minimization and final denominator replacement survived independent reconstruction. No fatal gap or sign error found in these challenged steps. Accept the displayed equations as optional auditability improvements, and accept the precise threshold recursion above. This remains correlated model cross-review, not human refereeing or formal verification.
