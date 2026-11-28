# Bounded source comparison for the sparse-core Randić correction

Written 2026-11-28. **Retain as a supporting family theorem; historical
priority remains unknown.** Two new targeted queries did not identify
an exact duplicate. The accessible primary statements inspected below
do not directly imply its sharp leading coefficient with a one-third
correction in the full stated family. This is a bounded comparison,
not evidence that the result never existed or is ready for submission.

Only this assigned note was written. Exactly two new search-engine
queries were issued; no numerical experiment, solver, enumeration,
delegate, core edit, publication, contact, key or paid compute was
used. Numerical/search experiment time zero; seeds none. Source
retrieval and reading are literature work, not numerical experiments.

## Exact reviewed claim under comparison

The source is `overnight-randic-core-correction.md`, SHA-256
`470f1875bcbe2b24eff1acd0d06b0b2f666cdd4b757ea6db000b6ecead765f22`.
Its independent source-hash review was also read in
`overnight-randic-core-correction-review.md`. This report compares
priority and implication, and does not replace that mathematical audit.

Let C have n vertices and a fractional perfect matching. Let J be
an arbitrary hub graph on 1<=b<=n vertices, and form the complete
join G=C vee J. Put q=2e(C)/n, N=n+b. The reviewed source proves
F(G)=N/2 and

    R(G)>=(3/2)N^(2/3)-qN^(1/3)
                     -q^2/2-27(q+1)^(3/2)-1/2.          (1)

Thus q<=Q fixed gives the sharp leading coefficient
K_*=3/2^(1/3) relative to F, with correction
Q(2F)^(1/3)+O_Q(1). The core may be nonregular and have unbounded
maximum degree; J need not be independent or regular. The statement
does not supply a universal one-third remainder for all graphs.

The key finite envelope being compared is

    R(G)>=n/[2(b+q)]+nb/sqrt((b+q)(n+b-1)).              (2)

The two terms come respectively from a fractional-perfect used
matching inside C and Jensen on all join edges, using original
degrees. These are elementary ingredients; this report does not
present Cauchy, Jensen, complete joins or fractional-perfect matching
feasibility as new ideas.

## Exactly two new queries

The revised scope justified searching for a join/average-core-degree
bound instead of repeating the exhausted universal matching queries.
The exact search strings were:

```text
"Randić index" "join" "average degree" lower bounds
"Randić" "join" "fractional perfect matching"
```

They were sent together in one search call. The combined returned
results were dominated by general power-mean bounds, minimum/maximum
degree bounds, graph energies, and a harmonic-index dense-graph paper.
No returned statement gave (1), (2), or the stated fractional-perfect
sparse-core join theorem. The engine did not separately identify
which combined result belonged to which query, so no stronger
per-query no-hit assertion is made. No third query was issued.

## Primary theorem bodies actually read

### 1. Closest matching paper: construction inherited, lower theorem weaker

[Akbari, Ghasemi Nezhad, Ghazizadeh, Haslegrave and Tohidi,
*Lower bounds for the Randić index in terms of matching number*,
arXiv:2402.12884v2](https://arxiv.org/html/2402.12884v2), Sections 4-5,
was reopened as primary HTML. Proposition 7 uses a matching core
joined to independent hubs and computes the sharp asymptotic upper
construction. Theorem 8 assumes an ordinary nearly-perfect matching
of size k and proves R>=3k^(2/3)/2-sqrt(k/2). Theorem 5 instead
uses an average-degree bound on the induced high-degree set to give
a linear bound with a threshold-dependent coefficient.

These are not (1): the sharp example is inherited, Theorem 8 has
a smaller leading coefficient, and Theorem 5 controls a different
induced set. The new theorem permits a fractional-perfect nonregular
core and arbitrary hub edges, while improving the family remainder
to one-third order. No exact duplicate appears in these inspected
statements. This does not describe every later version or citation.

### 2. Classical power means: genuine method overlap, insufficient direct bound

[Elphick and Wocjan, *Bounds and power means for the general
Randić index*, arXiv:1508.07950](https://arxiv.org/pdf/1508.07950),
Theorem 1 and Corollary 7, were read in the searchable primary PDF.
They state R>=m/rho and R>=m/sqrt(2m-N+1), with the first
ordinary-index result attributed there to Favaron, Mahéo and Saclé.
Their degree/power-mean treatment confirms that reciprocal convexity
and spectral degree-product bounds are established machinery.

These named whole-graph inequalities do not directly recover (1).
For the already attributed matching-core example n=t^3, b=t and
independent hubs, the equitable quotient has Perron root

    rho=(1+sqrt(1+4t^4))/2,
    m=t^4+t^3/2.

Hence m/rho~t^2, whereas the actual index and the sharp target
are asymptotic to (3/2)t^2. This explicit substitution loses a fixed
fraction of the leading term. It rules out that shortcut, not every
possible combination of classical inequalities or subgraph estimates.

### 3. Existing degree-range theorem also loses the sharp leading coefficient

The O-Shi degree-range lower bound is reproduced as Theorem 4 in
the primary Akbari et al. paper above:

    R>=N sqrt(delta Delta)/(delta+Delta).

On the same matching-core example, delta=t+1 and Delta=t^3;
direct substitution again has leading value t^2, rather than
(3/2)t^2. This is an implication check performed here. The original
O-Shi paper was not independently retrieved in this round, so its
other theorem bodies and possible extensions remain unassessed.

### 4. Related harmonic join construction supplies provenance, not this bound

[Bıyıkoğlu, *A Note on the TxGraffiti Conjecture about Harmonic
Index and Minimum Maximal Matching Number*, MATCH 96 (2026),
1097-1099](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf),
Theorem 1 and proof, were reopened in the readable primary PDF.
They use the join of disjoint edges and an independent set to
separate harmonic index from minimum maximal matching number.
This reinforces the inherited status of the construction. It is
neither a nonregular-core Randić lower theorem nor a one-third
correction result. The inequality H<=R does not turn an unrelated
saturation separation into (1).

[Gupta, arXiv:2606.15761v3](https://arxiv.org/html/2606.15761v3)
was also reopened as primary HTML. Its introduction and displayed
theorem statements concern saturation number and harmonic index,
including the same inherited join family. It provided no new
candidate duplicate for (1) in the inspected material; it is not
used as authority on Randić priority.

## Access limits and leads not promoted to evidence

The first query returned *Harmonic Index of Dense Graphs*, Ars
Combinatoria 120 (2015), 293-304. Its publisher listing is
[here](https://combinatorialpress.com/ars-articles/volume-120-ars-articles/)
and the primary PDF is
[here](https://combinatorialpress.com/article/ars/Volume%20120/volume-120-paper-27.pdf).
The listing describes harmonic-index extremality under minimum degree
at least half the order, which differs from sparse-core joins.
The PDF opened but exposed no readable lines. Screenshot requests
returned image placeholders without inspectable pixels in this tool
session; a local text-retrieval fallback could not execute because
of a tool-hook validation error. Accordingly its theorem bodies
were **not** read, and it is not certified irrelevant or nonduplicate.

Search snippets for graph energy, index surveys, and degree-range
papers were used only to identify leads. They were not treated as
primary proof evidence. In particular a title mentioning joins and
a Randić matrix may concern matrix energy rather than the ordinary
edge-sum index; it cannot be counted as overlap without reading it.

No comprehensive database, book, non-English, unindexed-preprint,
all graph-operation inequality, or forward-citation audit occurred.
In particular shifted-degree Randić bounds and general graph-join
inequalities may contain (2) in a different notation. The absence
of a returned hit is weak evidence about that possibility.

## Disposition

No inspected primary statement is an exact duplicate or a verified
stronger predecessor implying the full family theorem. Its elementary
ingredients and inherited sharp example should be credited plainly.
The finite envelope and square completion are short enough that an
equivalent older graph-operation inequality remains a realistic
possibility; this report cannot certify historical novelty.

Retain (1) as a checked supporting theorem with precisely stated
join and average-degree assumptions. Its mathematical value is that
nonregular sparse cores, even with unbounded maximum degree, still
have only a one-third-order correction in this family. It is a
restricted strengthening around an inherited example, rather than
the main unrestricted sharp-coefficient result. Do not advertise it
as never-before-existing, external peer review, or a universal
one-third solution. No discovered duplicate here justifies discarding
the mathematics, and no search miss justifies a novelty claim.

Accounting: two new queries; the primary theorem bodies and explicit
access gap above; zero numerical experiments, contacts, paid access,
delegation or publication. Parent integration and any further
independent source comparison remain separate.
