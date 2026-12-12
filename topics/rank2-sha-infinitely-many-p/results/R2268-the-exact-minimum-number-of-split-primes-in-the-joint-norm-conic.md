# R2268 — The exact minimum number of split primes in the joint norm conic

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-minimum-number-of-split-primes-in-the-joint-norm-conic.md)。以下保留全部证明正文。

# The exact minimum number of split primes in the joint norm conic

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the sufficiently large primes splitting completely in $K(E[20])$. Use the one-slot division field $F$, the residual strict space $D$, the joint unramified extension $Y/F$ with translation group $V=D^\vee$, and the one primitive cubic elliptic-unit representative $\varepsilon\in U_F$ of [R2263](../notes/2026-12-12-one-simultaneous-norm-and-the-split-prime-formula-for-the-cubic-class-conic.md). Fix the CM basis used there. Suppose $\dim_kD=3$ and the square compact pairing $\kappa_2$ has rank two, where $k=\mathbf F_p$. Choose a generator $a$ of its radical. These are the parameters of the ternary conic in [R2260](../notes/2026-12-12-one-plane-conic-counts-cubic-class-fields-and-simultaneous-elliptic-unit-norm-failures.md).

For a joint norm solution $N_{Y/F}b=\varepsilon$, a prime of $F$ is counted if it splits completely in $Y$, its valuation moment $m_{\mathfrak q}(b)\in V$ is nonzero and its ordinary square Artin class $k_{\mathfrak q}$ in the coinvariants of the class group of $Y$ is nonzero. In this setting this is equivalent to contributing a nonzero polynomial summand to R2263, equation (8). Let $h$ be the quadratic given by that equation, defined using the same unit, orientations and radical generator throughout. It is independent of $b$. The minimum number of counted primes among **actual solutions for that same $\varepsilon$** is
$$
 \begin{array}{c|c}
 h=0&0\\
 h\ne0\text{ and }h\text{ is a product of two }k\text{-linear forms}&1\\
 h\text{ does not factor over }k&2 .
 \end{array}                                                       \tag{1}
$$
A double line belongs to the middle row. The last row includes both a smooth conic and a pair of conjugate lines defined only over a quadratic extension. In each row a minimizing solution has divisor supported over at most three completely split primes in total, avoiding any prescribed finite set. Some of those primes can have trivial square Artin class. The first row concerns the contributions to the conic; it does not assert the existence of a global unit of $Y$ with norm $\varepsilon$.

## Determining the whole central square group

Write $P_Y=\mathrm{Cl}(Y)[p^\infty]$ and $W=e_{\beta^2}(P_Y)_V$. By R2263 the commutator gives a surjection $\rho:\bigwedge^2V\to W$. We claim
$$
    \dim W=2,\qquad
    W\longrightarrow V,\quad k_0\longmapsto
       \bigl(x\longmapsto\langle x\wedge a,\widetilde k_0\rangle\bigr)
    \ \text{identifies }W\text{ with }\ker a .                     \tag{2}
$$
Here $\rho(\widetilde k_0)=k_0$ and $V$ is the space of linear forms on $D$. Independence of the lift follows from R2263, equation (5), since every $x$ is orthogonal to $a$. The two independent functionals $x\wedge a$ as $x$ ranges over $D/ka$ descend through $\rho$ by that same formula. In particular the rank of the map in (2) is two. Its values kill $a$.

To see that $\rho$ has a kernel, assume it is an isomorphism. Take a pair $x,y$ with $\kappa_2(x,y)\ne0$. A functional on $W$ would then pull back to $x\wedge y$. In the central quotient $\mathscr G/[\mathscr G,\mathscr H]$ of R2263, push out the central kernel $(P_Y)_V$ along this square-equivariant functional, killing the other scalar types. This yields a finite central extension $G_0$ of $V$ by $k(\beta^2)$ with commutator $x\wedge y$. It has exponent $p$ by the power-homomorphism argument of R2263 and the vanishing of the downstairs square class group. Its extension over $K$ is stable and admits the tame complement $\Delta=\operatorname{Gal}(F/K)$ by prime-to-$p$ splitting. The preimage of $\operatorname{rad}(x\wedge y)$ is central, elementary abelian, and has a $\Delta$-stable complement to the central kernel by semisimplicity. Quotient by this complement. The resulting group is the exponent-$p$ Heisenberg group on the prescribed two independent coordinates, with scalar weights $\beta,\beta,\beta^2$. For instance the class-two logarithm (valid for odd $p$) gives a linear space with the commutator as bracket. Choose a $\Delta$-equivariant splitting of its projection to the two linear coordinates; the product is addition plus half the bracket. Changing its central coordinate by half the product of the two lower ones gives the usual upper triangular coordinates, with the commutator sign fixed once.

This Heisenberg extension splits above $S$ over $F$. In fact it is unramified everywhere over $F$, its lower coordinates split at $S$, and the remaining central unramified Frobenius at each such place must be fixed by the base decomposition group in $\Delta$. This follows by conjugating local Frobenius in the abelian unramified quotient of the local absolute Galois group; the central coordinate makes the choice of lift immaterial. The square character is nontrivial on that decomposition group at every finite place of $S$, by R2256, so the central value is zero. Consequently over $K$ each such local image is conjugate into the tame complement, by prime-to-$p$ splitting. The Heisenberg coordinates thus give a compact lift of $y$ through the extension attached to $x$, after transporting a coboundary if necessary to use the specified representatives. This contradicts $\kappa_2(x,y)\ne0$. Therefore $\dim W=2$ and (2) follows. Equivalently the kernel of $\rho$ is $\bigwedge^2(\ker a)$.

## Moving the tensor of a norm solution

Use the moment tensor of a solution,
$$
          T(b)=\sum_{\mathfrak q\ {\rm split}}m_{\mathfrak q}(b)
                                        \otimes k_{\mathfrak q}
                     \quad\in V\otimes W.                           \tag{3}
$$
It is additive on products of solutions or of elements with unit norm divisor downstairs. For any ordered basis $v_i$ of $V$, express $(b)=\sum_i(v_i-1)D_i$ as in R2263. Then
$$
                     T(b)=\sum_i v_i\otimes e_{\beta^2}[D_i]_V.    \tag{4}
$$
Indeed on a completely split orbit the moment of a difference is its direction times the sum of the divisor coefficients; on other orbits the coinvariant square class of every prime is zero by R2263, equation (4). This works for norm-one elements as well.

Let $J:W\to\ker a$ be (2). Sending $v\otimes k_0$ to the product of the two linear forms $v\,J(k_0)$ gives a map
$$
         \Phi:V\otimes W\longrightarrow\operatorname{Sym}^2 V .
$$
Its image consists of the ternary quadratics vanishing on $a$. Indeed take a basis $u,v$ of $\ker a$ and $w$ completing it. The image spans $u^2,uv,v^2,uw,vw$. Thus $\ker\Phi$ has dimension one, and $\Phi(T(b))=h$ by R2263. Its evaluations are independent of $b$ because each is the pairing of a fixed affine character with the ambiguous class of the same unit. Polynomials of degree two over $k$ are determined by these evaluations.

In fact every tensor in the affine fiber $\Phi^{-1}(h)$ comes from a genuine solution of the fixed norm equation. We construct the needed change of solution directly. Scale $w$ so that $a(w)=1$ and write $v_1=u,v_2=v,v_3=w$. In the relative Weil group of $Y/F$ choose lifts $s_i$ of the three elements $v_i$. Its kernel is the idèle class group $C_Y$. The map to the Galois group of the ordinary Hilbert class field of $Y$ over $F$ restricts on $C_Y$ to ordinary Artin reciprocity. This is the defining reciprocity compatibility of the relative Weil group; one can take the absolute Weil group over $F$ modulo the closed commutator of the subgroup over $Y$. [Artin–Tate, *Class Field Theory*, Weil groups; Lichtenbaum, §3](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n2-p05-p.pdf).

Write $s_i s_j=c_{ij}s_j s_i$ for $i<j$, with $c_{ij}\in C_Y$ written additively. Reordering $s_1s_2s_3$ by the two ways of reversing three terms gives the exact identity
$$
                (v_1-1)c_{23}-(v_2-1)c_{13}+(v_3-1)c_{12}=0
                       \quad\text{in }C_Y.                        \tag{5}
$$
Indeed the correction in one order is $c_{12}+v_2c_{13}+c_{23}$ and in the other order is $v_1c_{23}+c_{13}+v_3c_{12}$. Choose arbitrary idèle representatives of the $c_{ij}$ and apply the same expression to them. By (5) its result is the principal idèle of an element $z\in Y^\times$. Its idèle norm is one, since the norm kills every difference $v_i-1$, so $N_{Y/F}z=1$. The divisor of $z$ is that same expression on the three representative divisors. Their images in $W$ are $\rho(v_i\wedge v_j)$ by reciprocity and the commutator definition of $\rho$. Formula (4) consequently gives, with an immaterial common change of sign for the inverse Artin convention,
$$
 T(z)=u\otimes\rho(v\wedge w)-v\otimes\rho(u\wedge w)
                                      +w\otimes\rho(u\wedge v).     \tag{6}
$$
The last term is zero by (2); the two classes in the first two terms form a basis of $W$. Hence (6) is nonzero. Its polynomial is zero, either by (2) and commutativity of the product of linear forms or by the trivial norm unit whose ambiguous ideal class is zero. It spans $\ker\Phi$. Multiplying any initially chosen solution by powers of this one global element realizes every tensor of the affine fiber.

Finally fix one such tensor of rank $s$, viewed as a map $W^\vee\to V$. Choose a basis of $V$ starting with a basis of its image. By (4), only its first $s$ coefficient-divisor classes can have nonzero square Artin projection. Replace all three coefficient divisors by completely split primes in their respective ordinary ideal classes via the Chebotarev construction of R2263. The corresponding adjustment of the solution is by $(v_i-1)$-powers of global elements, and changes none of the tensor. Choose distinct base primes. Each resulting moment is exactly $v_i$, and there are just $s$ counted primes. Conversely the sum in (3) from any solution has rank no greater than the number of its counted primes. This proves that the minimum sought is the smallest tensor rank in $\Phi^{-1}(h)$, with attainment by actual fractional divisors.

If $h=0$ the zero tensor is in this fiber. If $h$ is a nonzero product of linear forms, at least one factor vanishes at $a$ and hence belongs to $J(W)$. The other factor belongs to $V$, so the fiber contains a rank-one tensor. A rank-one tensor always gives a product of linear factors; hence the remaining cases require rank at least two, and rank two suffices because $\dim W=2$. This proves (1). In particular the reduction from three counted primes to two is unconditional in this case; reducing to one amounts exactly to splitting the actual quadratic over $k$. No assertion that the quadratic splits, or that the upstairs cubic characters vanish, at infinitely many primes follows from this computation.
