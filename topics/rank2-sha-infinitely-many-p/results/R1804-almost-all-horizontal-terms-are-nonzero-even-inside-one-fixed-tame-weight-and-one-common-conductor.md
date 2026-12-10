# R1804 — Almost all horizontal terms are nonzero even inside one fixed tame weight and one common conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-almost-all-horizontal-terms-are-nonzero-even-inside-one-fixed-tame-weight-and-one-common-conductor.md)。以下保留全部证明正文。

# Almost all horizontal terms are nonzero even inside one fixed tame weight and one common conductor

Let $N=24300$, $\phi:X_0(N)\to E$ and $p$ be as in [the even horizontal logarithm](../notes/2026-12-10-the-even-horizontal-logarithm-as-a-harmonic-ternary-theta-weight-and-its-full-affine-line-of-values.md). Fix one admissible imaginary quadratic field $F$ of fundamental discriminant $-pb$, with $p\nmid b$ and $2,3,5$ split. Fix a marked CM point of conductor one. Choose a prime $q\nmid pN$ unramified in $F$. Follow any fixed nonempty finite initial sequence of downward $q$-isogenies from that point. At each total length $n$ count all downward continuations of this prefix, so each endpoint has conductor **exactly** $q^n$. If the prefix length is $r$, there are $q^{n-r}$ continuations counted as paths.

For an endpoint take the even part of the logarithm of its image under $\phi$, after subtracting the prime-to-$p$ torsion lift of its reduction, divided by $p$ and reduced modulo the maximal ideal. Here even part uses the ramified quadratic involution over the unramified local base. This is $\varepsilon$ in the harmonic calculation. Equivalently one can use the nonvanishing of $b_2-b_{p+1}$ for downward neighbors at $p$ of the preceding horizontal source. Taking the preceding source for each desired endpoint just uses the inverse horizontal ideal action.

Let $\mathcal X$ be the finite set of geometric supersingular points of $X_0(N)$ and $\mathcal X^\circ$ the subset where $\phi$ is unramified modulo $p$. Then
$$
 \boxed{\quad
 \liminf_{n\to\infty}
    \frac{\#\{\text{continuations with }\varepsilon\ne0\}}
         {q^{n-r}}
       \ \ge\ (1-1/p)\frac{\#\mathcal X^\circ}{\#\mathcal X}.
       \quad}                                                       \tag{1}
$$
The right side is $1-O_\phi(1/p)$. The limit inferior is taken at fixed $p,F,q$ and prefix. There is no required uniformity in how large $n$ must be.

In particular take $q$ split with $p\mid q-1$ as in [the mixed test](../notes/2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md). Even a prescribed first downward line is allowed. All the ensuing paths project to that same class at conductor $q$, hence carry the same additive weight pulled back from conductor $q$. Conversely over a fixed Hilbert class any value of a surjective tame coordinate on the conductor subgroup can be selected by this first line. Thus (1) persists inside a single chosen tame weight, without averaging over weights, fields or final conductors. This controls the number of nonzero terms. A nonzero sum modulo $p$ does not follow merely from this count.

## A finite cover of the isogeny graph

Use the lattice $\Lambda_x$ of the harmonic calculation at each $x\in\mathcal X$, with form $Q=\operatorname{Nrd}/p$. Above $x$ put the finite set
$$
            \{v\in\Lambda_x/p\Lambda_x: Q(v)=b\bmod p\}.
$$
On a directed $q$-edge given by an isogeny $g$ transport $v$ by $g v g^{-1}$ in the local quaternion algebra at $p$. This action is well defined on the displayed spaces since $q$ is a $p$-unit and the lattices modulo $p$ are determined by their local lattices at $p$. The reverse edge gives the inverse transport. The marked automorphisms are scalars, so no further quotient of the labels is needed. Counting subgroup edges, this gives a finite covering of the regular $(q+1)$-valent graph. Multiple edges and self-dual arcs may be retained.

Start at the label given by $\Pi_0=\sqrt{-pb}$ on the reduction of the initial CM point. On any continued path let $v$ denote its transported label. The integral discriminant generator on the CM endpoint reduces to $q^n v$, since the rational CM embedding is transported by conjugation and the order has conductor $q^n$. Indeed the first edge is downward by assumption, and then the unique upward edge at each stage is the dual of the last edge. Every other edge goes down. Reduction gives a bijection of the prime-to-$p$ subgroup choices at every step by étaleness. Hence the continuations in (1) are exactly the walks without immediate reversals from the prescribed prefix in the finite cover. The quadratic formula in the preceding note gives
$$
                       b\,\varepsilon=\overline{P_x}(v),            \tag{2}
$$
since both $B=bq^{2n}$ and the homogeneous quadratic value acquire the factor $q^{2n}$.

## Even closed paths give every radical shift

At any vertex of the cover consider the line $v+\mathbf F_p t$ for a generator $t$ of the radical of $Q\bmod p$. We show the entire line occurs in the same connected component and is reached from $v$ by even length walks.

Write the local maximal order as $\mathcal O_L+\mathcal O_L j$ with $L/\mathbf Q_p$ unramified quadratic, $j a=\bar a j$ and $j^2=p$. A representative of $v$ has the form $p a+c j$ with $\operatorname{Tr}(a)=0$ and $c$ a unit. For $d\in\mathcal O_L$ conjugation by $1+d j$ gives modulo $p\Lambda_{x,p}$
$$
           p a+c j\longmapsto
                    p(a+d\bar c-c\bar d)+c j .
$$
The commutator gives the displayed change. Products of this commutator with $d j$ and commutators involving $p a$ vanish in the indicated quotient, as is also seen by the inverse $(1-dj)/(1-pd\bar d)$. The changes $d\bar c-c\bar d$ fill the trace-zero line modulo $p$. The norm of $1+dj$ is $1\bmod p$ and can be made one by a central square root, without changing conjugation.

Use strong approximation for the norm-one group of the definite quaternion algebra $B_{p,\infty}$ away from $q$ and infinity. The algebra is split at $q$, as required in [Voight, Quaternion algebras, Main Theorem 28.5.3](https://jvoight.github.io/quat-book.pdf#page=493). We can approximate each of these norm-one elements at $p$ sufficiently closely while requiring integral order units at all other finite places except $q$. This gives $\delta\in\mathcal R_x[1/q]$ of norm one realizing the specified change. Multiplying by $q^m$ for large $m$ yields an actual endomorphism preserving the marking of degree $q^{2m}$. Factoring it into degree-$q$ isogenies gives the required even closed walk in the base graph with the prescribed effect above it. Backtracking is allowed in this connectivity argument.

For completeness, the base graph is connected and nonbipartite. In the usual quaternionic description of marked supersingular vertices as
$$
        B^\times\backslash\widehat B^\times/\widehat{\mathcal R}^{\,\times},
                    \qquad B=B_{p,\infty},
$$
every class has a norm-one representative. Indeed first remove the norm valuations by a global reduced norm, using the reduced norm theorem over $\mathbf Q$ and positivity at infinity. Then remove the unit norms by local order units, whose norms are onto by diagonal matrices at split places and unramified field units at $p$. Strong approximation as above gives a norm-one representative supported at $q$ alone. Its local elementary divisors have opposite exponents, hence it is reached by an even walk from the initial vertex in the $q$-isogeny graph. This works for every vertex and proves the claim, since the graph has edges.

## Counting without immediate reversals

Pass to the connected component of the cover reached by the fixed prefix. It covers every base vertex. Its fibers have constant size since the transport along every edge is invertible. If the component is bipartite, the two parts above each base vertex have equal size. Indeed an odd closed walk in the base based at that vertex gives a bijection interchanging them. The even walks just constructed therefore give a partition into complete radical lines in every fiber and in either part of a bipartite fiber.

On the directed edges of the component take the transition which chooses uniformly any successor other than the reverse edge. This finite directed graph is strongly connected. To see this, any two incoming edges at a vertex have a common allowed successor since there are at least three outgoing edges. Every outgoing edge is an allowed successor of some incoming edge. Thus the directed edge graph is weakly connected, and equality of in-degrees and out-degrees gives strong connectivity. The uniform measure is stationary. Its period divides two, since in the cyclic decomposition any two incoming edges at a vertex have the same label by the common successor argument. The labels of adjacent vertices then differ by one in both directions. If the period is two these vertex labels give precisely the bipartition.

The finite Markov chain convergence theorem gives uniform limiting measure on the appropriate cyclic part along each length residue. Its projection to vertices is uniform there because all vertices have the same in-degree. By the equal fiber assertions it projects further to uniform measure on $\mathcal X$. In each complete radical line over $\mathcal X^\circ$, formula (9) of the harmonic calculation says at most one of its $p$ labels has zero value in (2). This proves (1). Finally the degree of the ramification divisor of the fixed separable map stays bounded at good reduction primes and the supersingular count at fixed level grows linearly in $p$, giving the last estimate.