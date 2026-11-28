# Independent audit of the matching-core extremal family

Reviewed source: `research/overnight-harmonic-extremal-family.md`.

Accepted SHA-256:
`32274437efa192e84674917e3526575d11b8f4b6237873a2b551112fb7c9cee3`.

**PASS within the stated family.** For b>=1, even a>=b^2+1, an a-vertex
matching core fully joined to b arbitrary hubs, and any independent
satellites with arbitrary hub neighborhoods, the source proves

    H > sqrt(8F)-31/8.

The constant 31/8 is least possible throughout this family. Its sharpness
sequence is connected and nonsingular, with r=2F=n and
2sqrt(r)-H tending to 31/8. No general-graph upper bound with constant
31/8 follows from this family theorem.

This is an independent symbolic reconstruction. No numerical process,
diagnostic, enumeration, core edit, publication, or literature search was
performed. Acceptance is neither formal verification nor outside human
peer review, and it does not establish novelty.

## 1. Matching bound and external harmonic cost

At most a/2 fractional matching mass can lie on the disjoint core edges.
Every other edge touches a hub, and summing the b hub capacities bounds
that remaining mass by b. Hub-internal edges being counted twice only
strengthens the upper bound. Therefore F<=a/2+b for every allowed
satellite arrangement and hub graph. Equality is not required in the
satellite-free minimizing graph.

Every core vertex has degree b+1, independently of satellites or hub
edges. A nonisolated satellite has degree at most b. For hub i, with
internal hub degree r_i, satellite count s_i, and total degree
D_i=a+r_i+s_i, its core and satellite cross contributions satisfy

    sum of these weights >= 2(a+s_i)/(D_i+b+1)
                          = 2-2(r_i+b+1)/(D_i+b+1).

The inequality is exact for core edges and has the correct lower-bound
direction for satellite edges, since their other endpoint degrees are
smaller. These cross edges are counted once over hubs. Adding exact
hub-internal contributions gives the displayed L(D).

For the coordinate comparison D_i>=a+r_i, the degree domain is a
rectangle and a>=b^2+1>=b+1. Therefore D_j>=b+1 throughout it, and

    partial_i L = 2(r_i+b+1)/(D_i+b+1)^2
                  -2 sum_{j in N_R(i)} 1/(D_i+D_j)^2
                >= 2(b+1)/(D_i+b+1)^2 > 0.

The negative terms each have magnitude at most the corresponding
2/(D_i+b+1)^2; there are r_i of them. Integrating the positive
coordinate derivatives down to D_i=a+r_i proves L(D)>=L(a+r).
At that lower corner, the bound is exactly the external harmonic index
of the satellite-free graph. The unchanged core matching term can be
added back. Thus H(G)>=H(G-S) is proved for this family, without
assuming deletion monotonicity in general. Arbitrary satellite overlap,
degree distribution, and isolated satellites introduce no exception.

## 2. Completing the hubs

For a missing hub edge, the two old hub degrees lie between a and
a+b-2. The loss on their 2a existing core-to-hub edges is at least

    4a/[(a+2b-1)(a+2b)].

The new edge contributes at most 1/(a+1), while every other existing
edge contribution is unchanged or decreases. The required strict
comparison follows because

    4a(a+1)-(a+2b-1)(a+2b)
      = (a-2b)(3a+2b)+5a+2b > 0.

Here a>=b^2+1>=2b, with the last comparison equivalent to
(b-1)^2>=0. All denominators are positive. For b=1 the completion
claim is vacuous. Therefore the clique is indeed the unique minimum
among satellite-free hub graphs, up to the absence of any missing edge.
The final three edge classes give precisely the stated h_0(a,b).

## 3. Rational envelope and strict finite constant

Set u=b+1>=2 and z=sqrt(a+2b)>=u. The source's first-two-term
rewriting is exact:

    z^2/(2u)+2u-3+1/u-4(u-1)^2/z^2.

The clique term equals (u-1)(u-2)/[2(z^2-u)]. Its numerator is
nonnegative and z^2-u>0, so replacing that denominator by the larger
z^2 gives a valid lower bound. Combining coefficients gives

    h_0 >= z^2/(2u)+2u-3+1/u-A/z^2,
    A=(7u^2-13u+6)/2.

Subtracting 2z-31/8 and multiplying by positive 2uz^2 yields exactly

    N = z^2(z-2u)^2 + (7u/4+2)z^2-u(7u^2-13u+6).

For v=z-2u and B=7u/4+2, the second identity in the source is also
exact:

    N = z^2v^2+B(z+2u)v+21u^2-6u.

Completing the square and using 1+2u/z<=3 gives

    N >= 21u^2-6u-(9/4)(7u/4+2)^2
       = (903/64)u^2-(87/4)u-9
       = (903/64)(u-2)^2+(555/16)(u-2)+63/16
       > 0.

All coefficients and constants were reconstructed directly. In
particular the endpoint u=2, z=u is covered by the positive remainder;
there is no unproved large-b or large-core exception. At u=2 the
clique numerator vanishes, which is compatible with every inequality.

Thus h_0>2sqrt(a+2b)-31/8. Combining with F<=a/2+b has the correct
direction because sqrt(8F)<=2sqrt(a+2b). The restriction a>=b^2+1
is essential to this proof and is retained in the theorem statement.

## 4. Private-leaf sharpness and full rank

For a=4b^2, clique hubs, and one private leaf per hub, total order is
n=a+2b. The core matching plus all private-leaf edges is a perfect
matching, so F=n/2=a/2+b. The graph is connected, including b=1.

Its degrees are b+1 on the core, a+b on each hub, and 1 on each leaf.
Direct edge counting therefore gives exactly

    H = a/[2(b+1)] + 2ab/(a+2b+1)
        + b(b-1)/[2(a+b)] + 2b/(a+b+1).

The terms expand as 2b-2+O(1/b), 2b-1+O(1/b),
1/8+O(1/b), and O(1/b). Thus H=4b-23/8+O(1/b), whereas
sqrt(8F)=sqrt(16b^2+8b)=4b+1+O(1/b). The deficit tends to 31/8.
The strict finite bound and this limiting sequence show that 31/8 is
the least universal additive constant for this family; equality need
not occur at a finite member.

The block kernel proof is exact. In a kernel vector (x,y,t), the leaf
block forces y=0; the invertible matching adjacency block M then forces
x=0; the hub block forces t=0. No condition on the hub adjacency R is
needed. Hence private-leaf members have full rank n, and the sharpness
sequence also gives 2sqrt(r)-H ->31/8. This full-rank conclusion does
not extend to every satellite arrangement, nor does the source claim it.

## Scope and disposition

No mathematical correction is requested at the accepted hash. The proof
establishes the class-restricted best constant, including arbitrary hub
graphs and arbitrary independent satellite neighborhoods. It does not
reduce an arbitrary graph to the class, handle edges among satellites,
or establish the general-graph best constant. Construction priority and
the novelty of this family theorem remain separate unanswered questions.
