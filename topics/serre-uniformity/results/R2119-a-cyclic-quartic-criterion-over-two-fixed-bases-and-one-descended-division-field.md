# A cyclic quartic criterion over two fixed bases and one descended division field

**Theorem (proved).** Serre uniformity for non-CM elliptic curves over $\mathbf Q$ is equivalent to the following assertion.

> For all sufficiently large primes $p$, on the original non-CM $E/\mathbf Q$, over either $F=\mathbf Q(i)$ or $F=\mathbf Q(\sqrt{-2})$, the following configuration never occurs. There is a cyclic quartic $N/F$ with generator $\gamma$ and a point $P\in E(N)$ with $\gamma^2P=-P$ such that $P,\gamma P$ are independent in $E(N)/p$ and admit $p$-division points generating the same degree-$p^2$ field over $N$.

Here is the more precise forward construction from an actual exceptional image. Fix a Cartan field $K$ and let $n>1$ divide the product of the actual Cartan powers above $37$ having this sign. Put $F=\mathbf Q(i)$ if $K\ne\mathbf Q(i)$, and $F=\mathbf Q(\sqrt{-2})$ otherwise. Write $L=FK$. One can take $N/F$ with quadratic subfield $L$, a point $P$ as above independent with its conjugate modulo every $p\mid n$, and points $R,S$ dividing $P,\gamma P$ by $n$, such that for a **single** extension $D/F$ of degree $n^2$,
$$
      N(aR+bS)=N(R,S)=ND\qquad
            \text{whenever }\gcd(a,b,n)=1 .                       \tag{1}
$$
The automorphism of $ND$ fixing $D$ above $\gamma$ takes $R$ to $S$ and $S$ to $-R$. For fixed original data the number of distinct $N$ with $\operatorname{Norm}_{F/\mathbf Q}\mathfrak d_{N/F}\le X$ is
$$
                       \gg_{E,n} X^{1/6}/(\log X)^7 .              \tag{2}
$$
The base curves here are the given rational elliptic curves, with no twist of $E$ in (1).

## A cyclic lift and descent of the whole graph

Write $\sigma$ for the nonidentity of $L/F$. There are $\delta,u\in L^\times$ such that
$$
               \sigma(\delta)/\delta=u^2,\qquad u\sigma(u)=-1 .
$$
In the first case write $K=\mathbf Q(\sqrt d)$ and take $\delta=\sqrt d$, $u=i$. In the second take $u=\sqrt{-2}+i$, $\delta=1+u^{-2}$. These satisfy the displayed identities directly. For every $b\in F^\times$ the element $\delta b$ is nonsquare in $L$: a square root in $L$ would have conjugate ratio $\pm u$, of norm $-1$. Thus $N_b=L(\sqrt{\delta b})$ is cyclic quartic over $F$, with generator sending the root to $u$ times the root and acting by $\sigma$ on $L$. Denote the character to $\mathbf Z/4$ taking this generator to $1$ by $\lambda_b$. Then $\lambda_b=\lambda_1+2\chi_b$ for the additive quadratic character of $b$ over $F$.

Put $J(X,Y)=(-Y,X)$ on $E^2$. Twist $E^2_F$ by $J^{\lambda_1}$, meaning that the geometric coordinates of this form $W$ carry Galois action $J^{\lambda_1(g)}g$. This preserves the product polarization. Choose an element $a$ of the actual Cartan algebra at level $n$ of norm $-1$, nonscalar at every residual prime, as in [simultaneous attainment](R2119-simultaneous-attainment-of-every-prescribed-positive-division-depth-over-all-torsion.md). On geometric coordinates put
$$
                         H=\{(v,av):v\in E[n]\}.
$$
The action of $J$ sends its parameter to $-a^{-1}=\bar a$, exactly the action of an element outside the rotations. The parity of $\lambda_1$ is the Cartan character restricted to $F$. Thus $H$ is defined over $F$ on $W$. This works for every such parameter on the same source. The quotient $\pi:W\to A=W/H$ carries the descended principal polarization from $n$ times the product one. Its geometric elliptic subvarieties have polarization degree at least $n$ by the primitive-column argument of simultaneous attainment. Hence $A$ is the Jacobian of a smooth genus-two curve over $F$ by Torelli descent. The canonical linear system yields the quotient line over $F$, and we use a separable sextic model $y^2=f(t)$ with infinity unbranched. Write $j_C(T)=[T-\iota T]$ for the sign-changing difference map, with $\iota$ the hyperelliptic involution.

## Forcing all translations

At a parameter $t\in F$ off the branch set take $b=f(t)$. The point obtained by twisting $j_C(t,\sqrt b)$ is $Y\in A^b(F)$. On $W^b$ the descent action is now $J^{\lambda_b(g)}g$, so $W^b$ identifies over $N=N_b$ with $E^2$. For the twisted polarized adjoint,
$$
                         (\pi^b)^\dagger Y=(P,Q),
$$
the fixed-point condition gives $\gamma P=Q$, $\gamma Q=-P$.

Impose the following fixed finite list of open congruences on $t$. For each $p\mid n$, choose four distinct large good places of $F$, split in $N_1$ and the $p$-torsion fields of $A$ and $E$, using disjoint choices. Prescribe four basis translations of $A[p]$ in the covers obtained by pulling $[p]$ back along $j_C$. The covers are geometrically connected since $j_C$ induces twice the Abel isomorphism on homology. As in §2 of simultaneous attainment, twisting the reduction by a specified translation and using the Weil bound gives a rational point away from the excluded fibers for large enough residue fields. The parameter balls there force $b$ to be a local square and record the basis translations up to sign. In particular $N$ splits at these places. The images are still present over $N(A^b[p])$.

Over $N$ the image of the Kummer homomorphism of $Y$ over $N(E[p^\infty])=N(A^b[p^\infty])$ is all of $T_p A^b$. To see that the full tower loses no translations, the group on $T_p E$ over $N$ contains a nonidentity residual scalar lifting to a central scalar by taking successive $p$-powers. Indeed $[N:\mathbf Q]=8$, while the original scalar subgroup modulo $p$ has order at least $(p-1)/2>8$ by the norm argument. It acts by a scalar on $T_p A^b$ as well, by the isogeny over $N$. A quotient lost from the mod-$p$ translations would be an equivariant quotient of the tower group over the first level, on which the scalar acts trivially by conjugation, whereas on the translations its difference from one is invertible. This proves surjectivity modulo $p$ and then integrally by Nakayama.

Applying the adjoint gives as joint translation lattice the preimage of the graph of $a$ modulo $p^{v_p(n)}$, by the two composites being $[n]$ and the degree of the isogeny. In particular no nonzero scalar linear combination modulo $p$ can annihilate the translations, by nonscalarity of $a$. This proves the required independence in $E(N)/p$.

## Descending a division point

Choose $Z\in W^b(\overline F)$ with $\pi^b Z=Y$ and put $D=F(Z)$, with the field of definition taken on the descended form. In geometric coordinates over $N$ write $Z=(R,S)$. Then $nR=P$, $nS=Q$. The orbit over $N$ contains all $n^2$ elements of the fiber: at each prime the full Tate translations just proved map onto the kernel part of $\pi^b$, and the primary coordinates combine by coprime orders over $N$ for the action on the fiber after killing the kernel action. For clarity, restriction from each single-prime tower to the common finite torsion field is justified as follows.

It suffices to use $N(E[n])$, which trivializes $H$. For each $p\mid n$ the subgroup over $N(E[p^\infty])$ acts on the $p$-part of the fiber by all translations. The image lost after adjoining the other prime-power coordinates would be an equivariant quotient of a subgroup of the product of the other rotation groups, since $N$ contains $K$. This product is abelian and the conjugation action of $G_N$ on it is trivial. On the $p$-part of $H$ the nonidentity scalar above has invertible difference from one. Thus there is no loss. Over $N(E[n])$ the images on the primary parts together give $H$.

Consequently $[D:F]=n^2$ since this is already the degree over $N$ and the whole fiber has that size. The fields $D$ and $N$ are linearly disjoint over $F$. The generator over $D$ then fixes $Z$ in the twisted action, so in original coordinates it sends $R$ to $S$ and $S$ to $-R$. A primitive combination on $H$ is an isomorphism onto $E[n]$, because at each primary part the corresponding linear polynomial in the nonscalar parameter is invertible. This proves (1).

## Counting cyclic quartics and the converse

Use the [binary sextic count](R2119-many-independent-dihedral-quadratic-twists-with-the-same-division-field-defect.md), §§1–2, on the imaginary quadratic field $F$ with the fixed congruences just chosen. Its no-rational-branch hypothesis holds: on $A[2]$ over $L$ the odd-degree isogeny gives the product symplectic module $E[2]^2$. By [prime-level transitivity](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md) a three-cycle acts on $E[2]$, still over the degree-four field $L$. It fixes only the even quadratic refinement on the product, so no Weierstrass point is rational even over $L$. Accordingly for $Y_0$ large the count supplies $\gg Y_0/\log Y_0$ parameters with integral square-class representatives $b$ of absolute norm $\ll Y_0^3(\log Y_0)^{18}$ and separate odd valuations away from any fixed ramification set. Take that set to contain the primes of $L/F$ and the divisor of $\delta$. Thus the $N_b$ are distinct. After multiplying $\delta$ by an $L$-square to clear denominators, the relative discriminant of $N_b/L$ divides $(4\delta b)$. The tower formula gives $\operatorname{Norm}_{F/\mathbf Q}\mathfrak d_{N_b/F}\ll_{E,n}|\operatorname{Norm}_{F/\mathbf Q} b|^2$. Choosing $Y_0$ a small constant times $X^{1/6}/(\log X)^6$ gives (2).

Conversely for full residual image over $\mathbf Q$ the image over a degree-eight field contains $\mathrm{SL}_2(\mathbf F_p)$ for $p>37$, by the coset action and generation by order-$p$ unipotents. The central element $-I$ kills $H^1$ on the natural module. Independence of two points modulo $p$ therefore persists on restriction of their Kummer classes to the torsion field. The translation space is stable under the full matrix algebra generated by $\mathrm{SL}_2$, so by the matrix-unit argument it is the whole two-copy module. The joint degree is $p^4$ even over the torsion field, ruling out the indicated equality. This proves the equivalence. The varying cyclic extensions in this criterion still require uniform control.
