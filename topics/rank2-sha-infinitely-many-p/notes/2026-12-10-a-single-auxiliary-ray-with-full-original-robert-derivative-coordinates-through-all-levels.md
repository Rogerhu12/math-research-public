# A single auxiliary ray with full Robert derivative coordinates through all levels

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and $\mathfrak f=(90)$. Fix a sufficiently large good inert study prime $p$, and a fixed split smoothing prime $\mathfrak l=(\lambda)$ away from $30p$. Write $T=T_pE$, $\mathcal O=\mathcal O_{K,p}$, $\psi_p$ for its CM character, and $\chi=\omega_{\rm cyc}^{-1}\psi_p=\bar\psi_p^{-1}$. Take the same anticyclotomic $D_\infty/K$, generator $\gamma$, and CM coefficient basis $w,\delta w$ as in [the two original Robert radicals](2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). Write $\mathfrak D_n=\sum_{i=0}^{p^n-1}i\gamma_n^i$ at the degree-$p^n$ layer, where $\gamma_n$ is the restriction of $\gamma$.

For every finite set of rational primes $S$ there exists a nontrivial ideal $\mathfrak m$ whose norm avoids $S$, $30p$ and $N\mathfrak l$, with the following property. Put $M=K(\mathfrak m)$, the ray class field. At modulus $\mathfrak f p^{n+1}\mathfrak m$ take a compatible tower of primitive CM points and use Kato's reciprocal Robert units, the coefficient twist $\chi$, and the corestriction to $M D_n$ to form $z_{\mathfrak m,n}$. For every $n\ge1$, restrict
$$
                -\mathfrak D_n z_{\mathfrak m,n}\pmod {p^n}
                      \quad\hbox{to }K^{\rm ab}.                                      \tag{1}
$$
Its two scalar Kummer coordinates are independent of order $p^n$: their joint radical field over $K^{\rm ab}$ has degree $p^{2n}$. Here $K^{\rm ab}$ contains the full CM torsion and all roots of unity. The same $\mathfrak m$ works for every $n$. The points can be chosen at infinitely many pairwise coprime auxiliary moduli by applying the assertion with each preceding prime divisor in $S$.

## Exact sixfold transfer at the first layer

Put $\mathfrak a=\mathfrak f p^2$, $L=K(\mathfrak a)$, $G=\operatorname{Gal}(L/K)$ and $B=(\mathcal O_K/\mathfrak a)^\times$. The ring class number of the maximal order is one, so the ray map $B\to G$ is onto with kernel the six global units. Fix a primitive $\mathcal O_K/\mathfrak a$-generator $P$ of $E[\mathfrak a]$. Its Weber class is the marked CM pair. We may enlarge $L$ to $k_0=L(E[\mathfrak a])$ to make each individual point rational; $k_0/K$ is abelian by CM. For $r\in B$ write $g_r$ for its class in $G$, in the arithmetic CM convention $rP$ on Weber points. Define $j(g)\in\{0,\ldots,p-1\}$ by $g|_{D_1}=\gamma_1^{j(g)}$ and lift the coordinates
$$
                \chi(g)=c_0(g)+\delta c_1(g)\pmod p
$$
to rational integers. Let $\theta={}_{\mathfrak l}\theta_E$, with divisor $N\mathfrak l[O]-E[\lambda]$. On $E$ over $k_0$ form two rational functions
$$
             V_i(Z)=\prod_{r\in B}
                \theta(Z+rP)^{\,j(g_r)c_i(g_r)},\qquad i=0,1.                          \tag{2}
$$
The positive exponent is the product of the minus in (1) and the reciprocal in Kato's unit. Choices of lifts change (2) by $p$-th powers.

Suppose $Z$ has annihilator $\mathfrak m$ of norm coprime to $\mathfrak a\mathfrak l$, with underlying integer order prime to $6$. Then $P+Z$ is a primitive generator of modulus $\mathfrak a\mathfrak m$. The fields $L$ and $M$ have disjoint finite ramification and intersection $K$, since $h_K=1$. The ray group over $M$ at modulus $\mathfrak a\mathfrak m$ is exactly $B$: every class in that kernel has a unique representative congruent to $1$ modulo $\mathfrak m$. Uniqueness here uses injectivity of $\mu_6$ modulo $\mathfrak m$. Its action on the Weber point is $P+Z\mapsto rP+Z$. A possible scalar in $\mu_6$ on the entire CM pair disappears from $\theta$. Restriction to $L$ is the original map $r\mapsto g_r$, so both $j$ and the Tate coefficient really are those of (2). Expanding restriction of corestriction for the norm to $MD_1$ and then applying $-\mathfrak D_1$ gives precisely $(\mathrm{Kum}\,V_0(Z),\mathrm{Kum}\,V_1(Z))$ after restriction to $K^{\rm ab}$. This argument retains all six preimages of each $g$. In particular (2) already contains the complete old transfer of the actual unit.

## One prime-to-$S$ specialization detected over the full abelian closure

Choose $g$ on the principal-unit $p$-part mapping to $\gamma_1$ on $D_1$. Its residual $\chi$ is one. Thus some exponent $j(g_r)c_0(g_r)$ in (2) is prime to $p$. For any $T_0\in E[\lambda]\setminus\{O\}$ the divisor coefficient at $T_0-rP$ is the negative of that exponent. The other factors cannot contribute there: the difference of two distinct $rP$ is a nonzero $\mathfrak a$-division point whereas every difference of two points in the support of $\operatorname{div}\theta$ is $\lambda$-division. Their intersection is zero. This remains true after any multiplication-isogeny pullback in characteristic zero, since multiplication is étale. Consequently the normalized cyclic cover $Y^p=V_0$ is geometrically integral and Galois, and all its multiplication-isogeny pullbacks are geometrically integral. The constants contain $\mu_p$.

Apply Corvaja, Demeio, Javanpeykar, Lombardo and Zannier, *On the distribution of rational points on ramified covers of abelian varieties*, Compositio Mathematica 158 (2022), Lemma 6.3, over $k_0$. This is their GPB hypothesis for the Galois closure; here the cover is already cyclic Galois. For any finite set of excluded primes the lemma produces a prime-to-that-set torsion point $Z$ with étale fiber having no $k_0(Z)$-point. The proof in §6.1 applies over any smaller nonempty open in the target, by geometric Chebotarev there. Remove $O$ and all zeros and poles of both $V_i$ before applying it, and include the primes dividing $6N\mathfrak a N\mathfrak l$ in the excluded set. It follows that $V_0(Z)$ is a unit of the multiplicative group $k_0(Z)^\times$ with nonzero class modulo $p$-th powers. [Primary proof, Lemma 6.3](https://www.cambridge.org/core/journals/compositio-mathematica/article/on-the-distribution-of-rational-points-on-ramified-covers-of-abelian-varieties/775198D2DDCD37DC7E16DF3406EA70CB)

Put $k=k_0(Z)$, an abelian extension of $K$. Choose an inertia element $s$ at $p$ acting on $E[p^2]$ by a Teichmüller generator $a$ of $\mathbf F_{p^2}^\times$, possible by the inert CM Lubin–Tate character. It fixes $Z$ and $E[\mathfrak f]$ by good reduction. Its class on $D_1$ is trivial. On the index $r$ it therefore acts by multiplication by the element of $B$ congruent to $1$ on the old factor and $a$ on the $p$-part. The image of this element in $G$ is the restriction of $s$: its old scalar is one. Reindexing (2), the two formal coefficients of $1,\delta$ in the vector of classes transform by multiplication by $\chi(s)^{-1}=\bar a$ modulo $p$. More explicitly, $s$ applied entrywise to the column of the two classes equals the multiplication matrix of $\bar a$ applied to this column. Its transpose acts on linear relations. The matrix and its transpose are irreducible over $\mathbf F_p$. The kernel of the map from the two formal generators to $k^\times/k^{\times p}$ is stable, and the first image is nonzero. Hence both generators are independent.

Let $N/k$ be the joint Kummer field of these two classes. Its Galois group has rank two over $\mathbf F_p$. It is normalized by $s$ by the same transformation. On that group the $s$-eigenvalues over $\mathbf F_{p^2}$ are the cyclotomic multiplier $N_{\mathbf F_{p^2}/\mathbf F_p}(a)$ divided by the two eigenvalues $a,\bar a$ on the span of the classes. They are $a,\bar a$, neither of which equals one. The quotient belonging to $N\cap K^{\rm ab}$ is centralized by $s$, since $K^{\rm ab}/K$ is abelian. As $s-1$ is invertible on the Kummer group, this quotient is trivial. Thus the two classes stay independent in $(K^{\rm ab})^\times/(K^{\rm ab})^{\times p}$.

## One auxiliary conductor for the whole tower

Starting with $P+Z$, extend the marked points by the usual compatible $p$-division on the CM ray tower. On the auxiliary factor the inverse to multiplication by $p$ is unique, so the auxiliary annihilator stays $\mathfrak m$. Kato's elliptic-unit norm relation through successive levels at the already present prime $p$ has no new Euler factor. With the same coefficient twist and ray transfer it gives
$$
 \mathrm{cor}_{MD_n/MD_a}z_{\mathfrak m,n}=z_{\mathfrak m,a}\qquad(n\ge a\ge1)
$$
with compatible integral coefficients, or first modulo $p^a$ at each level. The sum defining $\mathfrak D_n$ factors modulo $p^a$ as
$$
  \mathfrak D_n\equiv
   \left(\sum_{i=0}^{p^a-1} i\gamma_n^i\right)
   \left(\sum_{b=0}^{p^{n-a}-1}\gamma_n^{bp^a}\right)
                \pmod{p^a}.                                                            \tag{3}
$$
Acting on a cohomology class, the second factor is restriction of corestriction. On its image the first factor is the restriction of $\mathfrak D_a$. Accordingly (1) reduced modulo $p^a$ agrees with (1) at level $a$, over $K^{\rm ab}$. This calculation retains restriction of the norm in (3); replacing it by its augmentation would introduce an erroneous factor $p^{n-a}$.

At $a=1$ the two coordinates are independent by the preceding construction. The Galois representation and all the roots of unity are trivial over $K^{\rm ab}$. Hence the image of the pair of Kummer characters modulo $p^n$ is a submodule of $(\mathbf Z/p^n)^2$ surjecting modulo $p$ by (3). It equals the entire module, by Nakayama's lemma. This proves the asserted degree for every $n$. In the inverse limit the corresponding pair of characters has image $\mathbf Z_p^2$.

At $\mathfrak m=1$, (1) reads the original base derivative by the augmentation divisibility in the two-radical calculation. At the new $\mathfrak m$, (1) is the stated first Kolyvagin operator on the genuine Robert class; the proof does not assume its undifferentiated augmentation vanishes in every character over $M$. Descending it to $K$ would require the auxiliary-conductor norm, which can kill nontrivial auxiliary components. The point furnished by specialization and its conductor may depend on the study prime, and no nonvanishing assertion at $\mathfrak m=1$ follows from the tower constructed here.
