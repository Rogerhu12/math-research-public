# The integral size of the original derived Robert class

Keep $E=E_{137}$ over $K=\mathbf Q(i)$ and a split ordinary study prime to which R153–R157 apply. Work outside the fixed primes dividing the old ray class degree, the two-point Mordell–Weil index, the smoothing factor or the Tamagawa numbers. Fix $\gamma$ with anticyclotomic principal ratio $1+p$ and put $\Lambda=\mathbf Z_p[[S]]$, $S=\gamma-1$. The connected CM lattice at $v_0=\mathfrak p$ is $T$, its Tate dual is $T^*$, and $v_1=\bar{\mathfrak p}$. Assume in the valuation formula that $\Sha(E/\mathbf Q)[p^\infty]$ is finite, and put $L=\operatorname{length}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$.

Write $P_1=P,P_2=P'$ for the fixed rational points. Let $h_\Gamma$ be the ordinary integral Selmer Bockstein pairing, pairing the $T$-component with the $T^*$-component and identifying $(S)/(S^2)$ with $\mathbf Z_p$ by $S\mapsto1$. Write $j_\Gamma=h_\Gamma(P_1,P_2^*)$ in the bases given by these same points on the two CM components. Their matrix is alternating and $j_\Gamma\ne0$ by the ordinary height calculation used in R131. With the physical logarithmic normalization of that calculation, conversion to the present coordinate divides by $\log_p(1+p)$, together with the CM polarization factor $(2\iota(i))^{-1}$ and a possible common sign. The valuation formula uses $j_\Gamma$ itself.

For the Néron logarithm put $\lambda_i=\log_E(P_i)$, $t=\min_i v_p(\lambda_i)$ and $l_i=p^{-t}\lambda_i$. The coefficient for the fixed odd function $g$ of R157 is determined by
$$
 z_g=b_p(g)(l_2P_1-l_1P_2).
$$
Here $z_g$ is the derived class corresponding to the power classes $W_h(g)$ and the orientation of the étale Weil basis in R155. Equivalently it is the R155 smoothed class divided by the unit $6d(d-1)$ for one fixed $d\equiv1\bmod\mathfrak f$. Then
$$
 \boxed{\quad v_p(b_p(g))= L+v_p(j_\Gamma)+t-1.\quad}                  \tag{1}
$$
In particular the first $h$ for which the actual $W_h(g)$ is nontrivial modulo $p^h$ equals $L+v_p(j_\Gamma)+t$. The valuation on the right uses the two original points and the full primary order. When the primary group is infinite R155 instead gives $z_g=0$.

## The integral ordinary determinant

Use the ordinary Selmer complex for $\mathbb T=T\otimes\Lambda(\Psi^{-1})$, with full local cochains at $v_0$ and zero at $v_1$. Take the global ramification set to consist of $p$ and the bad primes. At the latter the CM character on inertia is nontrivial of fixed prime-to-$p$ order at all sufficiently large $p$. The unramified ordinary local term is acyclic: inertia invariants vanish, and potential cohomology of the pro-$p$ tame quotient also vanishes after the nontrivial finite inertia action. The anticyclotomic deformation is unramified there. At each good prime outside this set use unramified cohomology. Nonanomaly at the two $p$-places gives the stated full/zero ordinary conditions on the integral and the discrete CM lattices. In particular the ordinary condition at the connected place coincides with integral Kummer and the finite condition at the complementary place is zero.

Here are the integral base change and the identification needed for the determinant. Form the mapping cone of global continuous cochains and these local conditions. The coefficient complexes for global $G_{K,\Sigma}$ and for the local groups are perfect and commute with derived coefficient reduction: they can be computed from finite projective cochain models for $p$-cohomology, of cohomological dimension at most two. The same base change holds for the cone. Its residual $H^0$ vanishes since the connected character has nontrivial tame inertia, and residual $H^3$ vanishes by Poitou–Tate and the same assertion for its Cartier dual. Minimalizing the perfect complex over the local ring $\Lambda$ leaves two finite free terms in degrees one and two. Over $\Lambda$ its $H^1$ is zero by Agboola–Howard, Theorem 2.4.17(1)(a). Its $H^2$ is the dual ordinary Selmer module $X^*(D_\infty)$ up to the coefficient involution. Indeed Poitou–Tate identifies it with the dual of extended discrete ordinary $H^1$, and the possible extra local $H^0$ vanishes: the unramified residual character at the strict $p$-place has Frobenius different from $1$, and the old inertia invariants vanish. The same holds for the dual choices, and passing from residual to discrete coefficients preserves this absence of invariants. Shapiro gives the discrete module of the tower. It is torsion by part (1)(b). Consequently the differential is a square matrix $B(S)$, and its determinant generates the characteristic ideal. An involution sends $S$ to $-S/(1+S)$ and has no effect on the valuation of a nonzero quadratic leading coefficient.

On putting $S=0$, the kernel of $B(0)$ is the ordinary compact Selmer group at the base. Its basis is $P_1,P_2$ by the finite-primary assumption, Kummer theory and the excluded fixed index. The cokernel is the Pontryagin dual of the ordinary discrete dual Selmer group over $K$. Its torsion length is $L$ and its quotient by torsion is the exact integral dual of the Mordell–Weil lattice on the other CM component. To see the length assertion, quadratic descent over $K/\mathbf Q$ splits the full $p$-primary group into the components of $E$ and its twist by $-1$. These two rational curves are isomorphic for the $j=1728$ model. Complex conjugation exchanges the two split CM-primary components over $K$. Each therefore has length $L$. The exact dual of the discrete Kummer sequence gives the torsion and the stated integral free quotient without an index.

Choose two constant invertible integral matrices putting $B(0)$ in Smith form with the two zero rows and columns last. The product of the nonzero Smith entries has valuation $L$. The bottom right two-by-two block of $B'(0)$ is the connecting map modulo torsion to the free cokernel, namely the $S$-Bockstein. Its determinant in the indicated integral bases has valuation $2v_p(j_\Gamma)$. In the coefficient of $S^2$ of $\det B$ both final columns must have supplied factors of $S$ and every other column must use its constant diagonal entry. Since $j_\Gamma\ne0$, this proves
$$
 v_p([S^2]K_E^{AH})= L+2v_p(j_\Gamma).                                 \tag{2}
$$
Here Agboola–Howard, Theorem 2.4.17(1)(c), identifies the characteristic ideal with their surviving Katz ideal over the integral unramified coefficient ring when $p\nmid[K(\mathfrak f):K]$. The unit in this statement has unit augmentation and preserves (2). The computation uses derived coefficient reduction of the ordinary Selmer complex; it requires no surjectivity assertion for specialization of compact $H^1$.

## Evaluation of the first-order local discrepancy

Use the smoothed original Robert class $c=c_{\mathfrak a}$. R155 gives the integral global division $d_\infty=c/S$. Its specialization $z$ is $6d(d-1)z_g$. The genuine integral local Coleman map at $v_1$ is an isomorphism after the unramified coefficient extension by Agboola–Howard, Proposition 2.3.4, and the same old-degree exclusion. It sends $\operatorname{loc}_1 c$ to $\lambda_{\mathfrak a}(S)K_E^{AH}(S)$, with $\lambda_{\mathfrak a}(0)=d-d^2$ a unit. The $v_1$ local cohomology specializes integrally: residual local $H^0=H^2=0$ and local Euler characteristic give a free rank-one module and its coefficient base change, as in R153. Thus
$$
 y_1=\left.(\operatorname{loc}_1 d_\infty/S)\right|_{S=0}
 \quad\text{has integral divisibility}\quad v_p([S^2]K_E^{AH}).           \tag{3}
$$
At $v_0$ the entire Robert class has zero localization. At $v_1$, the ordinary localization of $z$ is zero. The full lift $d_\infty\bmod S^2$ computes the first-order ordinary obstruction to lifting $z$: it satisfies the imposed places other than $v_1$ and its discrepancy there is $S y_1$. Equivalently, lift an ordinary cocycle to global cochains modulo $S^2$ by this cocycle, remove a local coboundary at $v_1$ to kill its constant term, and divide the remaining local component by $S$. The mapping-cone boundary gives precisely the image of $y_1$ in ordinary $H^2$. Hence for all ordinary dual Mordell–Weil classes
$$
 h_\Gamma(z,P_i^*)=\pm\langle y_1,\operatorname{loc}_{v_1}P_i^*\rangle_{v_1}. \tag{4}
$$
The sign is common and immaterial in (1).

Integral local Tate duality is perfect between the two rank-one finite free local lattices. At $v_1$ the dual line is connected and its full local cohomology is the local Mordell–Weil Kummer lattice. Since $p\nmid\#\widetilde E(\mathbf F_p)$, reduction contributes no $p$-part, and the Néron logarithm identifies this lattice with $p\mathbf Z_p$. The two rational points have the same logarithm in the conjugate coordinate, using the rational Néron differential. Consequently a primitive dual functional evaluates $P_i^*$ as $\lambda_i/p$ up to one $p$-adic unit. Combining (3) and (4) at an $i$ with $v_p(\lambda_i)=t$ yields
$$
 v_p(b_p(g))+v_p(j_\Gamma)=v_p([S^2]K_E^{AH})+t-1 .
$$
Substitution of (2) proves (1). All comparisons of units in this argument are integral. No ratio between independently normalized complex and Katz periods enters the calculation.

### Sources

- Agboola and Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Propositions 2.3.4 and 2.4.3, Theorem 2.4.17(1), especially the integral coefficient clause on p. 1034. [Published paper](https://doi.org/10.5802/aif.2206).
- The actual ordinary anticyclotomic matrix and its non-degeneracy for the original two-point lattice are recalled in R131. R153 gives the integral local freeness at the surviving place. R155 gives the global integral division and the strict specialization, and R157 gives the odd-source smoothing scalar.
