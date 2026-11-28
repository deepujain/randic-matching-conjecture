# Overnight checkpoint 4: finite harmonic bounds and exact witness verification

The reviewed finite refinement establishes

    H >= sqrt(8F)-185/6,
    F>=10H+6 implies 8F<=H^2+(185/3)H+33.

Here H is the ordinary harmonic index and F is maximum fractional matching mass. A connected perfect-matching family has deficit sqrt(8F)-H tending to 31/8. Thus, for the optimal universal additive constant C_opt,

    31/8 <= C_opt <= 185/6.

The two endpoints are not equal; neither is claimed optimal. In particular the tempting constant 3 is false. These are finite-error refinements of the already proved sharp asymptotic leading coefficient, not a second claim of construction novelty.

## Proof and review

The proof chooses a degree cutoff with explicit ceiling slack, retains fractional matching mass on the low-degree set, and pays a multiplicative effective-hub charge. The endpoint comparison and positive AM-GM coefficients are proved with exact inequalities; a complementary finite case avoids every zero denominator. See `research/overnight-harmonic-finite-envelope.md` and the independent audit `research/overnight-harmonic-finite-envelope-review.md`.

The main PDF at the start of this checkpoint still proves the valid conservative error 285. The stronger 185/6 proof is published here as a reviewed research supplement, pending a consolidated manuscript update. This distinction avoids implying that the PDF already contains the latest supplement.

## The saved 68-vertex counterexample

The graph is the join of a four-vertex clique with 30 disjoint pairs and four singleton vertices. It has 292 edges, degrees 67 on the hubs, 5 on paired vertices and 4 on singletons. An explicit perfect matching has 34 edges, so F=34 exactly. Its harmonic index and counterexample certificate are

    H=188476/14271,
    8F-(H+3)^2=1901310431/203661441 > 0.

The complete edge list and perfect matching are saved in `data/harmonic-witness-verification.json`. Canonical graph-and-matching SHA-256 is `feeda86c04ceece969c30a6eaa3197c5e4be38875820db14ea3c9f6b0d2c184b`.

Verification is deliberately separate from the universal proof. The author's four-edge-class formula and independent integer expansion were checked in the mathematical audit. The lead's `python3 verify_harmonic_witness.py` reconstructed actual edges, degrees, connectivity, matching and the exact harmonic sum. A different role then independently read and validated the saved JSON without running or importing that generator, under `python3 -O`; its checks use explicit exceptions. Both procedures passed. See `research/overnight-harmonic-witness-review.md` for exact code hashes and execution receipt. Timing metadata was renamed to describe internal verification time precisely; graph and mathematics were unchanged.

## Adaptive Randić progress and limitation

The reviewed peeling lemma in `research/overnight-adaptive-trimming.md` removes hubs with too few surviving peripheral neighbors and peripheral vertices that lose too much original degree. It bounds total deleted degree volume and then bounds lost fractional matching mass by an oriented weighted-Cauchy estimate. It preserves almost all mass, retains the sharp structural regime, and removes the connected bad gadget from checkpoint 3.

Its index transfer still loses an arbitrarily slowly diverging factor g(F). That is not 1+o(1), does not pay the discarded-edge budget at coefficient one, and proves no new unrestricted Randić leading constant. The independent audit `research/overnight-adaptive-trimming-review.md` accepts precisely the partial theorem and this limitation.

## Budget and continuing work

The finite-envelope author's single diagnostic is conservatively charged one second. The lead's edge-list verification and the independent saved-JSON audit are each conservatively charged one second. Their internal measured times and commands are retained separately; tool waiting time is not misrepresented as full process time. No random seed or stochastic search was used.

This is a continuing checkpoint, not overnight completion or a novelty certification. Exploration is checking richer harmonic extremal families and primary-source comparisons for the bounded-additive theorem. The 08:00 Pacific hard search stop, process caps, and no-contact/no-submission limits remain unchanged.
