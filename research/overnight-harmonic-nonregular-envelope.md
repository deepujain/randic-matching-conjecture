# A nonregular fractional-perfect core certificate and a tight-support obstruction

Written 2026-11-28. This symbolic exploration provides two candidate finite deductions, pending independent exact-artifact review:

1. A nonlinear lower envelope for arbitrary fractional-perfect cores, with an explicit surplus criterion implying the degree-one envelope and therefore the finite `31/8` bound.
2. An infinite family, with an exactly protected perfect matching and a tight fractional vertex cover, showing that the regular-core size condition `a>=b+K` alone cannot imply that degree-one envelope for nonregular cores.

No universal finite `31/8` theorem is claimed. The obstruction concerns the intermediate envelope, not the conjectured inequality.

## Scope and directly read sources

Only this note is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical processes, scripts, core changes, commits, publication, contacts, or delegates were used.

I read `overnight-harmonic-compressed-envelope.md`, SHA-256 `e31985d5824f59e4ebe56ee256c5a4170ecb57e71634e676c52e917e25c8788a`, and `overnight-harmonic-family-extension.md`, SHA-256 `852649324bf825fed45c084439d96facee1f84e2af9faf4385d8b0880bb813ce`. Both hashes were checked directly. The former's regular-degree differentiation is not assumed to hold for nonregular cores. The only inherited scalar input is its parity-free degree-one comparison, explicitly identified below.

The plan is to retain fractional-perfect used and unused core mass, use convexity rather than regularity for the core-to-hub contribution, and test the resulting virtual-envelope claim against a protected nonregular core. This is an exploration branch separate from the Randić candidate's independent reviews.

## 1. General nonregular core and the exact nonlinear certificate

Let `Q` be an arbitrary simple core on `a` vertices having a fractional perfect matching. Write its internal vertex degrees as `k_v`, its maximum degree as `K`, and its number of edges as `m_Q`. Thus `k_v>=1` and its maximum fractional matching mass is `P=a/2`. The core is completely joined to `b>=1` hubs; the hub graph is arbitrary; any other vertices are independent satellites adjacent only to hubs. No other edges occur.

For hub `i`, let `r_i` be its hub degree, `s_i` its satellite degree, and

    D_i=a+r_i+s_i

its original degree. The original degree of core vertex `v` is `b+k_v`. Put

    E=m_Q-P>=0,    s=E/P>=0,
    A_i=D_i+b+1.

Let `H_CC,H_CI` denote the actual original-degree hub-edge and hub-satellite contributions. Define the virtual degree-one envelope

    Phi_1=P/(b+1)+sum_i 2a/A_i+H_CC+H_CI.           (1)

It need not correspond to an actual degree-one core when `a` is odd.

Choose a fractional perfect matching `z` in `Q`. Every core load is exactly one, so the used reciprocal Cauchy factor is exactly

    T=(1/2)sum_v(b+k_v)=bP+m_Q.

Weighted Cauchy gives used harmonic contribution at least `P^2/T=P/(b+1+s)`. Unused coefficients have total mass `E`, with harmonic weight at least `1/(b+K)`. Therefore

    H_Q>=P/(b+1+s)+E/(b+K).                       (2)

The core-to-hub contribution is bounded by Jensen at each hub:

    sum_v 2/(D_i+b+k_v)
      >=2a/(D_i+b+2m_Q/a)=2a/(A_i+s),             (3)

because `2m_Q/a=1+s`. No regularity is inserted into this step; it is a scalar convex reciprocal inequality.

Subtract (1) from the sum of (2)-(3) and the unchanged outside contributions. Since `a=2P` and `Ps=E`, this proves the finite certificate

    H>=Phi_1+E Lambda(s),                          (4)

    Lambda(s)=1/(b+K)
       -1/[(b+1)(b+1+s)]
       -4sum_i 1/[A_i(A_i+s)].                    (5)

The formula remains valid at `E=0`, where the correction is zero. Every denominator is positive. The function `Lambda(s)` is nondecreasing for `s>=0`; the negative reciprocal terms both increase toward zero. The sufficient condition `Lambda(s)>=0` at the actual surplus therefore proves `H>=Phi_1` even when its zero-surplus version fails.

A simpler, stronger sufficient condition is

    Lambda(0)=1/(b+K)-1/(b+1)^2
                         -4sum_i1/(D_i+b+1)^2>=0. (6)

Replacing every `D_i` by its lower bound `a` gives a condition in three core parameters alone:

    1/(b+K)>=1/(b+1)^2+4b/(a+b+1)^2.              (7)

This is not claimed necessary. Certificate (4)-(5), rather than only (7), is the stronger new envelope.

## 2. A finite nonregular class with the sharp `31/8` constant

The parity-free scalar comparison in Section 3 of `overnight-harmonic-compressed-envelope.md` states that, for `a>=b+1`,

    Phi_1>=h_0(a,b)>2sqrt(a+2b)-31/8,

where

    h_0(a,b)=a/[2(b+1)]+2ab/(a+2b)
                              +b(b-1)/[2(a+b-1)].

That comparison involves only the virtual degree-one expression and the actual hub/satellite parameters. It does not require the original core to be regular once `H>=Phi_1` has been proved separately. Its proof and parity-free domain were read in the two sources listed above; no new graph realization at odd `a` is assumed here.

Putting cover value one-half on the core, one on each hub and zero on the satellites proves `F<=a/2+b`. Therefore (4) proves the following candidate theorem:

> In the general fractional-perfect-core class of Section 1, if `a>=b+1` and the actual surplus satisfies `Lambda(s)>=0`, then `H>sqrt(8F)-31/8`.

Either (6) or (7) is an explicit stronger sufficient condition. A convenient concrete subclass allowing **arbitrary nonregular cores** is

    K<=b^2,    a>=2b^2+b-1.                       (8)

Indeed,

    1/(b+K)-1/(b+1)^2
       >=1/[b(b+1)]-1/(b+1)^2
       =1/[b(b+1)^2],

whereas `a+b+1>=2b(b+1)` gives

    4b/(a+b+1)^2<=1/[b(b+1)^2].

Thus (7) holds. Also `2b^2+b-1>=b+1` for every integer `b>=1`, so the scalar comparison applies throughout (8). The minimum case `b=1` merely requires `K<=1,a>=2`, and causes no zero denominator.

The known sharp private-leaf sequence with `a=4b^2` and a degree-one core belongs to (8); hence `31/8` cannot be reduced for this nonregular class as a whole. This sharpness observation uses the already attributed construction; it is not a claim of a new extremal family.

## 3. Exact obstruction to extending the regular size criterion alone

The previous regular-core theorem assumes `a>=b+K`. That condition alone is insufficient to prove `H>=Phi_1` in the nonregular class, even with a protected perfect matching and a tight cover.

For an integer `n>=1`, form the core

    Q=(n K_2) join K_2.

There are `a=2n+2` core vertices. The `2n` blade vertices have internal degree three, and the two internal hub vertices have internal degree `2n+1`. The core has a perfect matching consisting of the `n` blade edges and the edge between its two internal hubs. In particular it is a valid fractional-perfect core with

    K=2n+1=a-1.

Add one external hub adjacent to every core vertex, and give that hub one private pendant leaf. Thus `b=1` and

    a=b+K

holds with equality. The original core blade degrees are four; the two internal core hubs have degree `2n+2`; the external hub has degree `2n+3`; the leaf has degree one.

The protected matching consists of all `n` blade edges, the internal hub edge, and the external hub-leaf edge. It is a perfect matching of size `n+2`. The cover values one-half on the `a` core vertices, one on the external hub and zero on its leaf have objective `a/2+1=n+2`. Thus

    F=n+2

is exact, and both the protected support and cover certificate are tight. Failure of the comparison cannot be blamed on an unmatched vertex or a slack mass upper bound.

Counting the six original edge types gives

    H=n/4+4n/(n+3)+1/(2n+2)
                   +4n/(2n+7)+4/(4n+5)+1/(n+2),

whereas (1) gives

    Phi_1=(n+1)/2+(4n+4)/(2n+5)+1/(n+2).

Consequently

    H=n/4+6+O(1/n),
    Phi_1=n/2+5/2+O(1/n),
    H-Phi_1=-n/4+7/2+O(1/n)->-infinity.           (9)

There is also a concrete rational witness at `n=20`: `a=42,b=1,K=41,F=22`, and

    H=5+80/23+1/42+80/47+4/85+1/22,
    Phi_1=21/2+28/15+1/22.

Using `80/23<7/2`, `80/47<7/4`, `1/42<1/40`, `4/85<1/20` and `1/22<1/20`, the first value is less than `83/8<12`; the second is greater than `21/2+3/2=12`. Therefore `H<Phi_1` is decided exactly, without a numerical diagnostic.

This is a failure of the virtual degree-one lower envelope under the old size condition. It is not a counterexample to `H>sqrt(8F)-31/8`. The large negative envelope difference in (9) explains why a bounded-error adjustment to that particular comparison would also fail for this partition.

The obstruction has two high-degree vertices hidden inside the designated nonregular core. Moving them into a different hub set may be useful, but is a new repartitioning argument: the resulting hub set no longer has the same private-witness arrangement or necessarily the same tight `a/2+b` upper bound. Neither protected support nor the original size condition supplies that argument automatically.

## Disposition

New positive result: the nonlinear surplus certificate (4)-(5), its finite `31/8` consequence when nonnegative, and the explicit arbitrary-nonregular subclass (8). New obstruction: an exact protected perfect-matching family where `a=b+K` yet the proposed degree-one envelope fails by an unbounded amount. These clarify a real boundary between the regular-component result and arbitrary compressed cores.

No universal reduction, finite all-graph `31/8` proof, optimal nonregular criterion, or novelty assessment is claimed. Independent exact-artifact review is required before promoting the new certificate or family theorem. Numerical/search diagnostic usage remains **0 seconds**, literature queries **0**. Only this note is delivered.
