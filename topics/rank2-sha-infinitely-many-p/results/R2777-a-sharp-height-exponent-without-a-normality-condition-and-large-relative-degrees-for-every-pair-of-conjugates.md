# R2777 — A sharp height exponent without a normality condition and large relative degrees for every pair of conjugates

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-sharp-height-exponent-without-a-normality-condition-and-large-relative-degrees-for-every-pair-of-conjugates.md)。以下保留全部证明正文。

# A sharp height exponent without a normality condition and large relative degrees for every pair of conjugates

Let $E/K$ be a fixed CM elliptic curve over a number field with the endomorphisms defined there. Let $X/K$ be any torsor, and take a degree-$n$ point $R$ with conjugates $R_i$ pairwise distinct modulo torsion. Work in the real Néron–Tate space using differences on $X$. Put
$$
                  H=\widehat h\left(\frac1n\sum_j(R_i-R_j)\right)
$$
independent of $i$. We prove the following uniform estimates.

1. For every $\epsilon>0$ and all sufficiently large $n$,
$$
                         H\gg_{E,K,\epsilon} n^{-1-\epsilon}.         \tag{1}
$$
If $\pi:X\to E$ is a covering by an isogeny of degree $D$, the centered height of $\pi R$ is $D H$ and its absolute height is at least $D H$. There is **no** restriction on the normal closure.
2. Suppose $n$ has no prime factor below $7$ and $H\le n^{-1+o(1)}$ along a family with $n\to\infty$. Put $F=K^{\rm ab}$. For **every** $i\ne j$,
$$
                  [F(R_i,R_j):F(R_i)]\ \ge\ n^{1-o(1)}.               \tag{2}
$$
The error is uniform in the pair. In particular every nontrivial subdegree over $K$ has this lower bound. Every block of imprimitivity of size greater than one has size at least $n^{1-o(1)}$. These statements also hold for the orbit of $\pi R$, since distinct conjugates cannot coincide under an isogeny.

For example, for every original rational CM usual class of order $n=p^a$ at any sufficiently large $p$, after the fixed good CM base change of [R2762](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md), **every** degree-$n$ splitting point on the $n$-covering has image of height at least $c_\epsilon n^{1-\epsilon}$. The upper bound $O(n\log n)$ of [R2750](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md) thus has optimal power exponent, and those small points satisfy (2) for both CM types. The mixed one-sided minimal points of [R2773](../notes/2026-12-12-one-minimal-degree-point-of-logarithmic-height-in-the-largest-factor-for-many-simultaneous-split-cm-lifts.md) have $D=n$, $H\ll_E\log(2n)/n$ and satisfy (2) for arbitrary numbers of distinct large split prime factors. When $n$ is a product of a fixed number of comparable distinct large primes, these actions are primitive for sufficiently large $n$: every proper block has size at most $n$ divided by its smallest prime factor.

## Keeping a common conjugate in the field degree

Write $k_0=\operatorname{End}^0 E$. All differences have height at most $4H$ by the triangle inequality on the centered vectors. Their $k_0$-span in $E(\overline K)\otimes\mathbf Q$ has dimension tending to infinity. Indeed the finite group permuting the orbit acts faithfully on that span. If all differences are fixed modulo torsion, the translations of the individual members are equal modulo torsion and their sum vanishes, hence all conjugates are fixed by the hypothesis. In fixed dimension finite group orders over $k_0$ are bounded, by restriction of scalars and reduction modulo three on a stable lattice, as in [R2758](../notes/2026-12-12-superpolynomial-normal-degrees-and-alternating-groups-for-small-splitting-points-of-cm-torsors.md).

Fix $t\ge1$. For all sufficiently large $n$ we can therefore take $t$ independent differences $U_j=R_{i_j}-R_1$, since the differences based at $R_1$ span. Their joint field over $F$ has degree at most $n^{t+1}$, by adjoining just those $t+1$ members of the original orbit. For any fixed $\delta>0$ the relative Lehmer bound on the fourth power of the product polarization of $E^t$ gives
$$
         16t H\ \ge\ 4\sum_j\widehat h(U_j)
            \ \gg_{E,K,t,\delta}\ [F(U_1,\ldots,U_t):F]^{-1/t-\delta}.
                                                                    \tag{3}
$$
Use [Carrizosa, Theorem 0.2 and the paragraph following it](https://www.numdam.org/item/CRMATH_2008__346_23-24_1219_0.pdf) and [the full proof](https://doi.org/10.1093/imrn/rnp042), as in R2758. Independence excludes every proper torsion translate, and the orbit of the tuple bounds the obstruction index by the $t$th root of the relative degree. The logarithmic loss is absorbed by $\delta$. Take $t$ so that $1/t<\epsilon/2$ and then $(t+1)\delta<\epsilon/2$. This proves (1). The assertions about the image use canonical scaling on differences and orthogonality of the barycenter to each centered vector, by transitivity.

## Small orbits of a point stabilizer

Use the permutation group $G$ of the normal closure over $K$ and its normal subgroup $N$ given by the image of the absolute Galois group of $F$. For a fixed ordered pair write
$$
               d=[F(R_i,R_j):F(R_i)]=|N_i R_j|.
$$
All pairs in its $G$-orbit have this same number. The reversed pair has it as well because the stabilizers $N_i,N_j$ have equal order by normality and transitivity of $G$.

If $d$ is sufficiently large in terms of $t$, then among the differences $R_u-R_i$ with $u$ in this $N_i$-orbit there are $t$ independent ones. The proof is again the finite group bound: their span admits the faithful permutation image of $N_i$ on the $d$ neighbors, as distinct neighbors are distinct modulo torsion. For this tuple the field degree in (3) is at most $nd^t$, since we first adjoin $R_i$ and each of the other conjugates separately costs at most $d$ over that same field. It follows that
$$
                         H\gg (nd^t)^{-1/t-\delta}.                 \tag{4}
$$
For $H\le n^{-1+o(1)}$ and any $\eta>0$, choose $t$ large and then $\delta$ small so $(1+t(1-\eta))(1/t+\delta)<1$. This excludes $d\le n^{1-\eta}$ in the indicated range.

It remains to exclude **bounded** $d$. Form the undirected graph of the $G$-orbit of the pair, adding its reversals. Its components have equal size dividing $n$ and each contains an edge, so each has at least seven vertices. The component stabilizer is transitive on a component. Its permutation image acts faithfully on the span of the edge differences there: connectedness gives all differences within the component. The span cannot have dimension one, since a finite subgroup of the multiplicative group of an imaginary quadratic field has order at most six. Some two adjacent edges must now have independent differences. Otherwise proportionality would propagate through the connected graph, whose edge differences are nonzero modulo torsion. For these two differences the joint degree over $F$ is at most $nd^2$, by adjoining the common vertex first. Equation (3) for $t=2$ and fixed $\delta<1/2$ contradicts $H\le n^{-1+o(1)}$ when $d$ is bounded. This proves (2). A block containing the chosen pair must contain the orbit of $R_j$ under the stabilizer of $R_i$, giving the last assertion.

This proves a degree constraint at the height scale of the small points. It does not produce an orbit violating the constraint for a putative divisible usual class.
