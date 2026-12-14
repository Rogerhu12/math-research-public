# R4095 — The original Fermat square differences on every split ring class packet have a uniform positive mean already at the first study layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-fermat-square-differences-on-every-split-ring-class-packet-have-a-uniform-positive-mean-already-at-the-first-study-layer.md)。以下保留全部证明正文。

# The original Fermat square differences on every split ring class packet have a uniform positive mean already at the first study layer

Use the [fixed weight-one tables on the common old level](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md). Put $K=\mathbf Q(\sqrt{-3})$, $\mathfrak o=\mathcal O_K$, and let $x_0$ be the marked complex CM point with lattice $\mathfrak o$. Use either all the unprojected tables $f_\xi=E_\xi$, or all the sixfold angular projections $f_\xi=E_\xi^{[6]}$. In each case take a fixed full level $M$ supporting the selected forms. At $19,37$ retain the projective-axis deletions even in the passive row. On $Y=\Gamma(M)\backslash\mathfrak H$ put
$$
 F_\xi(z)=\operatorname{Im}(z)(|f_\xi(z)|^2-|f_0(z)|^2),\qquad
 m_\xi=b_f\sum_{q\in S(\xi)}\log q,
$$
where $b_f>0$ is the cusp mass of the selected passive table divided by the hyperbolic volume. The [signed square integral](../notes/2026-12-14-the-signed-hadamard-square-means-of-the-two-original-fermat-tables-are-one-common-cusp-mass-times-log-nineteen-and-log-thirty-seven.md) gives this normalized surface mean for the projections. Its same Green calculation before taking the sixfold average gives it for the raw tables, with the corresponding raw cusp mass.

Take split study primes $p\equiv1\bmod M$; this restriction keeps every transferred full marking in the chosen determinant component. Denote the two split coordinates of $\alpha\in\mathfrak o$ at $p$ by $\alpha_+,\alpha_-$. For every $b\ge1$, $N=p^b$ and $t\in(\mathbf Z/N)^\times$ let
$$
 L_{b,t}=\{\alpha\in\mathfrak o:\alpha_+\equiv t\alpha_-\bmod N\},
 \qquad
 x_{b,t}=\mathbf C/(N^{-1}L_{b,t})
$$
with the prime-to-$p$ marking transported from $x_0$ by the cyclic isogeny of degree $N$. Then
$$
 \boxed{\displaystyle
 \frac1{\varphi(N)}\sum_{t\in(\mathbf Z/N)^\times}F_\xi(x_{b,t})
     =m_\xi+O_M\!\left((b+1)p^{-(1/2-7/64)b}\right).}                 \tag{1}
$$
This is uniform in the study prime, depth, and the finitely many original rows. In particular both individual rank-two target rows have a strictly positive mean on every sufficiently large first layer. More precisely, on each such packet a positive proportion, uniform in $p,b$, of the labels satisfy $F_\xi(x_{b,t})>m_\xi/2$ for each fixed nonempty row. The assertion is separate for each row. The mean difference between the singly active $19$ and $37$ rows equals $b_f\log(19/37)$ with the same error. It involves just the two original rank-two sources, since the passive row cancels.

## Removing the horizontal paths exactly

Work in the tree of $p$-adic lattice homothety classes, retaining multiplicities of different cyclic isogenies when they lead to an isomorphic elliptic curve. The split CM torus fixes an apartment as a set; index its vertices by $\mathbf Z$ with the original maximal-order CM point at $0$ and write $U$ for horizontal translation by one vertex. The lattices above, at distance $b$ from vertex $0$, are precisely the rays whose initial edge is neither horizontal direction. Indeed primitive directions with both split coordinates units are graphs of the indicated ratio modulo $p^b$, and all their descendants retain that property. Their multiplier order locally is $\{(u,v):u\equiv v\bmod p^b\}$, and the away-from-$p$ order is unchanged. Thus these are the original ring class conductor $N$ lattices with their transport markings. The unit rotations, if subsequently identified, occur with their natural multiplicities.

For a test function $F$ on marked points, let $A_j$ be the sum on the full sphere of radius $j$ about any apartment vertex and $D_j$ the sum on its off-apartment rays as just defined. At radius zero both equal the single vertex value. Every vertex of the tree projects to exactly one vertex of the apartment. Accordingly, for an indeterminate $T$ the generating operators on functions along the apartment satisfy
$$
     (1-T^2)\sum_{j\ge0}D_jT^j
      =\big(1-(U+U^{-1})T+T^2\big)\sum_{j\ge0}A_jT^j.                \tag{2}
$$
In fact the full sphere series is the product of the outward series with $1+\sum_{k\ge1}(U^k+U^{-k})T^k$. Inverting this geometric series gives (2), including the endpoint vertices of each sphere.

On the fixed modular curve the full sphere is the unnormalized spherical Hecke operator for cyclic isogenies. On the orthogonal complement of constants its $L^2$ norm is $O((j+1)p^{j(1/2+7/64)})$. The unramified Satake parameters in unitary normalization have absolute value at most $p^{7/64}$ on the cuspidal spectrum and are tempered on the Eisenstein spectrum. The sphere eigenvalue at degree $j$ is $p^{j/2}$ times the $j$th symmetric power character, with the correction $-p^{j/2-1}$ times the $(j-2)$nd one for $j\ge2$. Unit central-character phases do not change the bound. On the chosen connected congruence surface the remaining constant spectrum is removed by subtracting the mean. [Kim and Sarnak, Appendix 2 to Kim, *Journal of the AMS* 16 (2003)](https://doi.org/10.1090/S0894-0347-02-00410-1)

The difference $F_\xi$ and its invariant Laplacian powers have rapid decay, and $F_\xi-m_\xi$ has the required $L^2$ Sobolev bounds. Commuting a fixed Sobolev norm through the Hecke operator gives the same pointwise bound on the needed vertices. Indeed the three centers used in (2) are $x_0$ and the two horizontal neighbors. The latter are maximal-order CM points with one of finitely many fixed level markings independent of $p$, since $K$ has class number one. Local evaluation on this fixed finite set is bounded by the Sobolev norm. Summing over the powers $T^{2i}$ in $(1-T^2)^{-1}$ gives $O_M((b+1)p^{b(1/2+7/64)})$ for $D_b(F_\xi-m_\xi)$; the geometric decay in $i$ is uniform. The count $D_b(1)=(p-1)p^{b-1}$ gives (1). Finally $F_\xi$ is bounded globally. A mean at least $3m_\xi/4$ therefore forces a uniform positive proportion above $m_\xi/2$ whenever $m_\xi>0$.

## What the raw endpoints transform into

There is also a direct check of the arithmetic labels in (1). For the unprojected row take the differential on the outgoing quotient whose pullback is the fixed $dz$ at $x_0$. The analytic weight-one value in the common lattice normalization is
$$
       a_{\xi,b,t}=\frac{N}{6}\sum_{0\ne\alpha\in L_{b,t}}
                         \frac{c_\xi(\alpha/N)}{\alpha}.
$$
Here $c_\xi$ is the original primary lattice function, interpreted modulo the fixed old level; division by $N$ there is invertible and for the stated progression has no effect. As usual the sum is obtained by continuation of Hecke's absolute convergence factor. Any fixed CM period used to evaluate a differential on an algebraic model must be inserted uniformly. For a primitive character $\chi$ modulo $p^b$, trivial on the CM unit ratio images, one has in this same normalization
$$
       \frac1N\sum_t \chi(t)a_{\xi,b,t}
       =\frac16\sum_{\substack{\alpha\ne0\\p\nmid N_{K/\mathbf Q}\alpha}}
          \frac{c_\xi(\alpha)}{\alpha}\,
                         \chi(\alpha_+/\alpha_-).                       \tag{3}
$$
This is the individual complete fixed-old-level Hecke value at the angular twist, with inverse character if the opposite reciprocity convention is used. To prove it use the same convergent Hecke trick on all lattices before taking the common value at zero. For a unit at each split prime exactly its ratio contributes. If just one coordinate is divisible by $p$, there is no compatible unit $t$. If both are divisible by $p$, the admissible $t$ form either the empty set or a full coset of the kernel of reduction to a strictly shallower level. Primitivity makes the character sum zero there, including the case where every $t$ is allowed. At the common deformation parameter the dilation by $N$ supplies the same scalar to all endpoints and specializes to the explicit factor $N$ in (3).

Formula (3) keeps the finite conductor of the actual torus character. It is a Fourier transform of the raw values, whereas (1) averages the invariant Petersson squares of those values. Passing to a bounded marked Katz measure requires the local interpolation factors, CM periods, and the tame projection. The positive real mean reads a full packet and does not give the order at its trivial character.
