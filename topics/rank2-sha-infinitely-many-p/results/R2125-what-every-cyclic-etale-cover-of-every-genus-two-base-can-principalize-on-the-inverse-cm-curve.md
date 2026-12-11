# R2125 — What every cyclic étale cover of every genus-two base can principalize on the inverse CM curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-what-every-cyclic-etale-cover-of-every-genus-two-base-can-principalize-on-the-inverse-cm-curve.md)。以下保留全部证明正文。

# What every cyclic étale cover of every genus-two base can principalize on the inverse CM curve

Let $K=\mathbf Q(\sqrt{-3})$, $C=E_{1/225}$, $\mathcal O_K=\mathbf Z[\omega]$, and let $F$ be a number field containing $K$, unramified at the old prime above five. For $p>5$ consider **any** geometrically connected étale cyclic cover $Y\to H$ of degree $p^m$ of a smooth proper genus-two curve $H/F$. Here cyclic means cyclic over $\bar F$; the arithmetic deck action is arbitrary.

**Theorem.** If $p$ is inert in $K$, then restriction
$$
              H^1(F,C)[p^\infty]\longrightarrow H^1(F(Y),C)        \tag{1}
$$
is injective. If $p$ splits, its kernel is contained in one cyclic $\mathcal O_K$-submodule supported on one CM orientation. It is therefore cyclic as an abelian group as well. The assertions are uniform in $H$, its geometric cover and its scalar Galois character, at every depth.

## Passing to a smaller degree while keeping the genus-two base

Put $G=\mathbf Z/p^m$ with its actual deck character, and $M=F(G)$. As proved in [the theta kernel calculation and the neutral twist of any genus-two cover](../notes/2026-12-11-the-exact-elliptic-weil-chatelet-kernel-of-each-twisted-theta-cover.md), $Y$ is the translation twist of a neutral cover $Y^0$ by a class $x\in H^1(F,G)$. Its neutral model has a rational zero-cycle of degree six. Indeed its rational lift of the hyperelliptic involution has a unique fixed point above each Weierstrass point because multiplication by two is invertible on each deck fiber. Write $B$ for the image of $x|_{G_M}:G_M\to G$.

Recall why a map from the twist imposes a constraint on $B$, even though the deck character is arbitrary. Choose $\ell\equiv1\bmod p^m$ inert in $K$. On the neutral cover each nontrivial geometric deck character has a two-dimensional $\mathbf Q_\ell$-space in $H^1$, by the Euler characteristic of a connected unramified cover of a genus-two curve. Its determinant on $G_M$ is $\mathbf Q_\ell(-1)$ by the alternating form obtained by pairing a vector with hyperelliptic inversion applied to the second vector. On the twist this determinant is multiplied by the square of the character evaluated on $x|_{G_M}$, up to inversion. Moreover $H^1(C,\mathbf Q_\ell)$ is irreducible on $G_M$: at a good rational prime splitting completely in the normal closure of $M/\mathbf Q$ the ordinary CM Frobenius in $K$ has prime norm and is nonrational, hence its polynomial is irreducible over $\mathbf Q_\ell$. Its determinant is also $\mathbf Q_\ell(-1)$. Therefore the cohomological projection of any rational homomorphism $\operatorname{Jac}(Y)\to C$ to a nontrivial character space can be nonzero only when that character is trivial on $B$. Here $|B|$ is odd. It follows by faithfulness on homomorphisms that the induced map on Jacobians is invariant under every translation in $B$.

For a class annulled in $F(Y)$ take an $F$-morphism $f:Y\to T$ to its $C$-torsor; a rational map extends by properness. The differences
$$
                     \phi_f(b)=f(w+b)-f(w)\quad (b\in B)            \tag{2}
$$
are independent of $w$ by the preceding Jacobian calculation. They give a homomorphism $B\to C[\exp B]$. This homomorphism is $F$-equivariant on the **twisted curve itself**: both the torsor action and $f$ are defined over $F$, and the arithmetic deck action is the prescribed scalar action. Consequently if $\phi_f=0$ then $f$ factors over $F$ through $Y/B$, another connected cyclic cover of the same genus-two base of degree $|G/B|$. This argument does not require that a representative of $x$ take values in $B$.

If $B=0$ then $x$ is zero. In fact $x$ inflates from $H^1(D,G)$ for the faithful scalar group $D=\operatorname{Gal}(M/F)\subset (\mathbf Z/p^m)^\times$. If its action modulo $p$ is nontrivial, a central scalar $s$ has $s-1$ invertible, which annihilates this cohomology. Otherwise $D$ is cyclic of $p$-power order. If nontrivial take a generator $a$ with $v_p(a-1)=k<m$. Its order is $p^{m-k}$, and the geometric-series norm $N$ has valuation $m-k$ by the odd-prime lifting formula. Hence $\ker(N:G\to G)=p^kG=(a-1)G$, proving the same vanishing. For a trivial group it is immediate. With $x=0$ the neutral six-cycle annihilates every kernel class, hence its $p$-primary component is zero.

If $p$ is inert, a nonzero cyclic image of (2) would have a nonzero $F$-stable subgroup of order $p$ in $C[p]$. The old inertia at five acts by a primitive cube root because $C$ becomes $E_1$ over $F(\sqrt[3]{15})$, the latter has good reduction there, and this cubic extension is totally ramified. Its polynomial $X^2+X+1$ is irreducible modulo the inert prime $p$. Thus $\phi_f=0$. If $B\ne0$ the quotient by $B$ strictly reduces the degree; if $B=0$ the preceding paragraph applies. Induction, with $H$ itself having a canonical divisor of degree two, proves (1).

## The split kernel for an arbitrary deck character

Suppose first that $p$ splits and $G_F$ acts trivially on $G/p$. The same property holds on all its nonzero cyclic quotients. Its old inertia character is trivial modulo $p$, whereas the two old cubic eigenvalues on $C[p]$ are both different from one. A nonzero equivariant image in (2) would contain an order-$p$ subgroup with trivial old action, which is impossible. Indeed on every cyclic quotient of $B$ the character on its subgroup of order $p$ is the reduction of the original scalar character. So the same induction proves injectivity in this case too.

In the remaining split case the scalar image contains $s$ with $s-1$ invertible. It is central in $D$ and $s-1$ remains invertible on $G/B$. The class of $x$ modulo $B$ inflates from $H^1(D,G/B)=0$. Choose a representative $z$ of $x$ with values in $B$. Each homomorphism $h:\operatorname{Jac}(Y)\to C$ used above is $B$-invariant, hence defines the same arithmetic homomorphism on the neutral Jacobian after this untwisting. Its Albanese torsor image is
$$
 h_*[\operatorname{Pic}^1Y]
     =h_*[\operatorname{Pic}^1Y^0]\ \mathbin{\pm}\ (\phi_h)_*[z]. \tag{3}
$$
Here $\phi_h$ is (2), equivalently obtained from any geometric map inducing $h$; changing that map by a constant leaves the differences unchanged. Formula (3) follows by transporting this map through the translation descent. The first term is killed by six.

If $B$ has exponent $p^e$, the possible maps $B\to C[p^e]$ form a cyclic group after imposing $F$-equivariance. Indeed the target splits as the two cyclic CM coordinates; the old inertia has distinct cube-root eigenvalues on them and acts by a scalar on $B$. For an old inertia element acting as $\omega$ on $C$, at most one of its two eigenvalues is congruent modulo $p$ to the scalar on $B$. Its difference on the other coordinate is a unit, so every equivariant map lands in that single allowed cyclic coordinate. The group of such maps is a subgroup of $\operatorname{Hom}(\mathbf Z/p^e,\mathbf Z/p^e)$ and is cyclic; it can be zero. Taking a generator if it exists, (3) puts the whole $p$-primary kernel in its cyclic image on $[z]$. This proves the theorem. In particular no old marking of the cover is assumed in determining which orientation, if any, can occur.

For a product of finitely many independent such curves the same bounds add: the $p$-primary kernel is contained in the sum of the individual $p$-primary kernels. For the possibly nonprimary terms in the product Albanese calculation, the image of each individual homomorphism is a kernel class in $H^1(F,C)$, whose primary projection is itself a multiple of that class. Thus the bound requires no simultaneous choices of neutralizations and also gives equality with the sum, by projection to each factor.

In the original $L_m$-tower, at split $p$ the least number of cyclic covers of arbitrary $p$-power degrees, over arbitrary genus-two bases, whose product function field annihilates the full group $p^{j_m}Z_m$ for large $m$, equals the original divisible corank $r_p$. Each factor supplies at most one generator by the theorem, and the actual theta covers of depth $m$ attain this number by the strict lift and [the exact kernel calculation](../notes/2026-12-11-the-exact-elliptic-weil-chatelet-kernel-of-each-twisted-theta-cover.md). At an inert prime an arbitrary product of these geometrically cyclic covers preserves **every** original class, including the entire dangerous subgroup. This remains true on the union of the independent product function fields by finite presentation. Thus a proof that, at infinitely many inert primes, such a product actually principalizes that high subgroup would force its vanishing. No such arithmetic principalization is proved here.
