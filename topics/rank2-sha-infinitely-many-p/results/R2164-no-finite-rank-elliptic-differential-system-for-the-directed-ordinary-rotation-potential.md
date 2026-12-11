# R2164 — No finite-rank elliptic differential system for the directed ordinary rotation potential

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-no-finite-rank-elliptic-differential-system-for-the-directed-ordinary-rotation-potential.md)。以下保留全部证明正文。

# No finite-rank elliptic differential system for the directed ordinary rotation potential

Let $\Lambda$ be the equianharmonic period lattice, let $d=90$ and let $C=s_{225}$ be the fixed section in its holomorphic sigma frame. For distinct independent auxiliary split rotations $g_1,\ldots,g_r$ put $R_i f(z)=f(g_i z)$ and write $B$ for the [entire directed potential](../notes/2026-12-11-the-directed-cm-rotation-potential-its-ordinary-weight-constant-and-transcendence-over-the-universal-vector-tower.md) with $(r-\sum_i R_i)B=C$ and $B(0)=0$. Its trivial-weight ordinary constant at a study prime equals $-H_p/\log_p(\prod_i g_i)$. The result below applies already for a single non-torsion generator selected as in that construction.

Every meromorphic solution $S$ of the directed equation has the following property. On each finite period level $N\Lambda$, the normalized function $y=S/\sigma_\Lambda^d$ satisfies no nonzero homogeneous linear ordinary differential equation with coefficients elliptic for $N\Lambda$, for the invariant derivation $d/dz$. Thus no linear flat system of finite rank on any finite-level elliptic curve can realize this normalized potential by a component, including systems with meromorphic, irregular or unipotent connections. The same conclusion holds for finite algebraic extensions of the elliptic function field as coefficient fields whenever the alleged relation is taken in an extension of the meromorphic germ field: an algebraic differential field extension of finite degree does not change D-finiteness of a given solution. Indeed the derivative span over the extended field, if finite, is also contained in a finite-dimensional space over the base field by restriction of scalars.

By the circle-of-poles argument for the directed equation every such $S$ is entire. Suppose the asserted differential relation holds. The meromorphic functions $y(z+\lambda)$ for $\lambda\in N\Lambda$ satisfy the very same equation. On an ordinary disk avoiding coefficient poles and zeros of the leading coefficient they lie in a solution space of dimension at most the order. The meromorphic identity theorem then shows their global span over $\mathbf C$ is finite-dimensional. Equivalently the theta translations
$$
 (t_\lambda S)(z)=\exp(-d(\bar\lambda z+|\lambda|^2/2)/\mathscr A)
                                   S(z+\lambda),\qquad
                 \mathscr A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}
$$
span a finite-dimensional space of entire functions. In fact $t_\lambda S=\sigma_\Lambda^d y(z+\lambda)$ since $d$ is even. We show directly that no such solution exists.

On the space of entire functions whose translations by some finite-index sublattice span a finite-dimensional space, define a linear projector as follows. On a common period lattice $L\subset\Lambda$ the degree-$d$ translation operators commute and multiply by the lattice group law, since their period cocycle is trivial. The two generators on each finite-dimensional span are simultaneously decomposable into joint generalized eigenspaces. Retain the summands whose two eigenvalues are roots of unity, equivalently the character of $L$ has finite image. Restricting to a smaller finite-index sublattice preserves the sum of the retained spaces: joint characters can merge under restriction, but a character with infinite image still has infinite image on every such sublattice. This also makes the definition independent of increasing the common finite-dimensional space for finite sums of functions. Denote the resulting projector by $Q$. It fixes $C$ and commutes with $R_i$ because $t_\lambda R_i=R_i t_{g_i\lambda}$ whenever comparing the chosen commensurable lattices, and finite-image character is invariant under this transport. Thus $S_0=QS$ still satisfies the directed equation. On a sufficiently small common sublattice $L_0$ its translations have only unipotent Jordan blocks.

For $\lambda=n_1\lambda_1+n_2\lambda_2\in L_0$, $t_\lambda S_0$ is a polynomial in $n_1,n_2$, by the finite binomial expansions of powers of commuting unipotent matrices, also at negative integers. Equivalently it is a polynomial in $\lambda,\bar\lambda$ with entire function coefficients. Coefficients are uniquely determined because the lattice is Zariski dense in these two complex variables; this is polynomial uniqueness on $\mathbf Z^2$ after an invertible linear change. Each coefficient $U_{a,b}$ of highest total degree $m$ is a holomorphic theta section for $L_0$. Indeed $t_\mu t_\lambda=t_{\lambda+\mu}$ for $\mu,\lambda\in L_0$, and translating the variables of a polynomial does not change its top homogeneous part. If $m>0$, translating the directed equation over the finite-index sublattice with all $g_i\lambda\in L_0$ gives
$$
                  r U_{a,b}=\sum_i g_i^a\bar g_i^b\, R_i U_{a,b}
                             \qquad(a+b=m).
$$
Here $C$ is invariant under those lattice translations. Each summand on the right has the norm of $U_{a,b}$ in the Gaussian mean norm. Since the average has that norm, every summand equals $U_{a,b}$, including as entire functions by taking the norm on a common finite lattice. An entire scalar eigenfunction for a rotation of infinite multiplicative order is a single Taylor monomial or zero. Positive-degree theta growth under periods excludes a nonzero monomial. Thus all top coefficients vanish, contradicting $m>0$. In degree zero, $S_0$ is an ordinary finite-level theta section, so its directed equation gives a finite rotation relation for $C$ prohibited by [the finite retraction](../notes/2026-12-11-a-retraction-for-all-finite-cm-rotation-relations-and-the-exact-hilbert-threshold.md). This proves the assertion.

The same direct argument excludes unnormalized D-finiteness over $\mathbf C(z)$: if $S$ were D-finite there, so would each $S(g_i z)$ and their combination $C$. For a polynomial-coefficient relation $\sum_k q_k(z)C^{(k)}(z)=0$ translate by $n\lambda$, remove the common Gaussian period multiplier, and extract the highest power $n^m$ where $m=\max_k(\deg q_k+k)$. The coefficient is $C(z)$ times
$$
         \sum_{\deg q_k+k=m}\operatorname{lc}(q_k)
                 \lambda^{\deg q_k}(d\bar\lambda/\mathscr A)^k .
$$
It must vanish on every lattice period; its distinct monomials and the same polynomial uniqueness contradict the definition of $m$. This excludes these finite differential representatives for transferring the ordinary constant. The existence of infinitely many nonzero native constants remains open.
