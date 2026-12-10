# The finite-to-singular comparison for a divided Robert unit at a split tame prime

Retain $K=\mathbf Q(\sqrt{-3})$, the split $p>7$, $p\nmid s=91$, the fixed ordinary marking $(\pi)=\mathfrak p$, $\pi\bar\pi=p$, and $\Gamma=\operatorname{Gal}(D_\infty/K)$ of [the specified anticyclotomic Robert unit](2026-12-10-the-anticyclotomic-derivative-of-a-specified-robert-system-in-the-original-prime-unit-cup.md). Fix a generator $\gamma$ and write $t=\gamma-1$, $v_0=\pi/\bar\pi$, $L=\log_\gamma\operatorname{rec}_{\mathfrak p}^{D_\infty}(\bar\pi)$, $d=v_p(L)<\infty$. The ordinary marked Robert system, in additive notation, satisfies
$$
 \mathbf a=t\mathbf k,\qquad k_0=c[v_0],\qquad
 c=-\frac{s^2-1}{6}L,\qquad v_p(c)=d .
$$
Here and below brackets denote $p$-completed multiplicative classes. Fix $n\ge1$, $M=p^n$, and an oriented prime $\lambda$ of degree one over a good split rational prime $q$, with $q\equiv1\bmod M$, $q\nmid 30ps$. Write $F_\lambda$ for the cyclic subfield of $K(\lambda)$ of degree $M$. Impose $\pi\bmod\lambda\in(k_\lambda^\times)^M$. Then $\mathfrak p$ splits in $F_\lambda$ by the ray sequence, since the units of $K$ have order six.

## The integral auxiliary division

Fix a generator $\lambda_0$ of the ideal $\lambda$. The product $\lambda_0p^{m+1}$ specifies the complex primitive point. Define
$$
 a_{\lambda,m}=
 N_{K(\lambda p^{m+1})/F_\lambda D_m}
       \theta_s\big(\Omega/(\lambda_0p^{m+1})\big).
$$
Changing $\lambda_0$ by a global unit leaves the value unchanged. Distribution at the existing $p$-primes gives norm compatibility. In the norm to $F_\lambda$ the two $p$-Euler factors occur, acting on the Robert class of conductor $\lambda$; the factor $1-\mathrm{Fr}_{\mathfrak p}^{-1}$ vanishes since $\mathfrak p$ splits in $F_\lambda$. The correction by units in the norm relation is harmless in the $p$-completion, as $p>7$. In particular $a_{\lambda,0}=0$ integrally. The fields $F_\lambda,D_\infty$ are disjoint by total ramification at $\lambda$ in the first and lack of ramification there in the second. The inverse universal coefficient sequence over $F_\lambda$ with quotient at $t=0$ and $H^0(F_\lambda,\mathbf Z_p(1))=0$ gives a unique integral division
$$
                   \mathbf a_\lambda=t\mathbf k_\lambda.
$$
The quotient is in the inverse limit of the $S$-units with $S=\{\infty,p,\lambda\}$ over this tower, by Shapiro. The same argument applies to a product of distinct oriented prime ideals meeting the split-$\mathfrak p$ condition, using the compositum of the $F_\lambda$ and the product of the generators. All these quotient systems retain the elliptic-unit Euler relation under lowering a tame conductor. Indeed both sides satisfy the undivided distribution, commute with $t$, and $t$ acts injectively. In particular
$$
        N_{F_\lambda/K}\mathbf k_\lambda
                       =(1-\mathrm{Fr}_\lambda^{-1})\mathbf k         \tag{1}
$$
uses the Artin action in $D_\infty$. The argument uses distribution at a new prime and at an already present prime separately. [Kato, §§15.4–15.5](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=137).

For these split rational primes the decomposition subgroup of $\lambda$ in $\Gamma$ is open. The Artin coordinate of its ideal is proportional to the pro-$p$ part of $\lambda_0/\bar\lambda_0$ in the split local units. This algebraic number cannot be a root of unity, as its divisor is $\lambda/\bar\lambda$. In the unramified $D_\infty$-tower over $\lambda$, residue degrees therefore grow by $p$ at every step past a finite level. Norms in the valuation lattices multiply by those residue degrees. Consequently every norm-compatible sequence of the indicated $S$-units has zero valuation at every prime above $\lambda$ at every layer. This applies also after the totally ramified extension $F_\lambda$. Reduction at $\lambda$ is defined on each of the four systems $\mathbf a,\mathbf k,\mathbf a_\lambda,\mathbf k_\lambda$.

Identify the residue fields of $F_\lambda D_m$ and $D_m$ at matching primes. Let $\mathrm{red}_\lambda$ take all residue components with their norm transitions. The reduction relation before division is
$$
 \mathrm{red}_\lambda\mathbf a_\lambda
       =\frac{q-1}{M}\mathrm{Fr}_\lambda^{-1}\mathrm{red}_\lambda\mathbf a.
                                                                         \tag{2}
$$
To verify (2), the ray kernel from $\lambda p^{m+1}$ to $p^{m+1}$ has order $q-1$: the $p^{m+1}$-mark already distinguishes the six global units. Its quotient acting on $F_\lambda$ has order $M$. Each conjugate in the $p$-only norm thus has exactly $(q-1)/M$ lifts in the marked norm to $F_\lambda D_m$. All these lifts reduce to the same point, since $E[\lambda]$ is connected at $\lambda$ on the ordinary reduction. Multiplication by $\lambda_0$ on that reduction is $q$-Frobenius up to a global unit; the CM value at $(\lambda)$ has ideal $\lambda$, and $\theta_s$ is invariant under the units. The common value is the inverse Frobenius translate of the original one. The point avoids the zero and pole divisor after reduction since its $p$-component is nonzero. One may discard the finitely many $q$ of bad integral model for the normalized function. This proves (2), including its multiplicity and its action at every residue component.

Multiplication by $t$ is injective on the norm inverse limit of these residue-unit groups. After the finite splitting stage each of the finitely many factors is the inverse limit of the $p$-parts of $\mathbf F_{q^{p^i}}^\times$ with finite-field norms, hence is torsion-free of rank one over $\mathbf Z_p$ (the orders grow by $p$, and norms are surjective). If $\gamma$ fixes an element, arithmetic $\mathrm{Fr}_\lambda$ fixes it as well, whereas at every factor $\mathrm{Fr}_\lambda$ acts by $q$. Its fixed subgroup is zero. Thus (2) holds with both $\mathbf a$ replaced by $\mathbf k$. At degree zero inverse Frobenius is trivial on $k_\lambda^\times$.

## The actual tame derivative and its elliptic coefficient

Fix a generator $\sigma$ of $H=\operatorname{Gal}(F_\lambda/K)$ and a local uniformizer $\varpi$ of the totally ramified completion. Its tame character $\zeta=\overline{\sigma\varpi/\varpi}$ generates $\mu_M(k_\lambda)$. Equation (1) gives $N_{F_\lambda/K}k_{\lambda,0}=0$. Multiplicative Hilbert 90 followed by flat scalar extension to $\mathbf Z_p$ gives $k_{\lambda,0}=(\sigma-1)z_\lambda$ in $F_\lambda^\times\otimes\mathbf Z_p$. Hilbert 90 applies to the full multiplicative group; no principal ideal assertion over $F_\lambda$ is needed. Define
$$
 \kappa_\lambda=-N_{F_\lambda/K}z_\lambda\quad\bmod M
                      \quad\text{in }K^\times/(K^\times)^M .
$$
Any change in $z_\lambda$ changes the norm by a multiple of $M$. For $D_\lambda=\sum_{i=0}^{M-1}i\sigma^i$, the identity $D_\lambda(\sigma-1)=M-N_H$ shows that $\kappa_\lambda$ restricts to $D_\lambda k_{\lambda,0}$ modulo $M$. Reducing the ratio $\sigma z_\lambda/z_\lambda$ and using the divided version of (2) gives the exact singular coordinate
$$
 v_\lambda(\kappa_\lambda)
  =-\operatorname{ind}_\zeta\left((v_0\bmod\lambda)^{(q-1)/M}\right)c
                         \quad\bmod M .                               \tag{3}
$$
Here $\operatorname{ind}_\zeta$ is the exponent relative to $\zeta$. Indeed unit factors of $z_\lambda$ have trivial ratio on residue, whereas its uniformizer part contributes $\zeta^{v_{\lambda F_\lambda}z_\lambda}$, with the valuation normalized to send $\varpi$ to one. The norm on valuations multiplies by residue degree one. Outside $p,\lambda$, $k_{\lambda,0}$ has zero valuation and the corresponding valuations of $z_\lambda$ are invariant under $H$. Unramifiedness makes each valuation of the norm divisible by $M$. Therefore, since $h_K=1$, there are $b_\lambda,b'_\lambda\in\mathbf Z/M$ for which
$$
 \kappa_\lambda = v_\lambda(\kappa_\lambda)[\lambda_0]+
                       b_\lambda[\pi]+b'_\lambda[\bar\pi] .           \tag{4}
$$

There are infinitely many such $\lambda$ also satisfying $\bar\pi\bmod\lambda$ primitive in $k_\lambda^\times/(k_\lambda^\times)^M$ and, on $E[M]$, arithmetic Frobenius equal to $(u,u^{-1})$ with $u-1$ a $p$-adic unit. For clarity, $K(E[M])/K$ is abelian, contains $\mu_M$, and has independent full tame components and full principal units by the two ordinary inertia characters. The Kummer map of $\pi,\bar\pi$ over this field surjects onto $\mu_M^2$. Modulo $p$ the two classes are independent by their valuations in $K$. Inflation-restriction preserves this independence on restriction, since the abelian quotient has a central element acting on $\mu_p$ by a scalar different from one. Surjectivity at precision $M$ follows by Nakayama. First choose the CM Frobenius $(u,u^{-1})$, which fixes $\mu_M$, then adjust its lift to fix a root of $\pi$ and give a primitive Kummer coordinate on a root of $\bar\pi$. Chebotarev supplies degree-one primes with the required action. For each of these $\lambda$ and $n>d$, (3) has valuation exactly $d$.

For the elliptic classes write $T=T_{\mathfrak p}E$, $W=T^{-1}$, $\bar T=W(1)$. Write a subscript $n$ for reduction modulo $M$. The three local complexes for $T_n,W_n,\bar T_n$ at $\lambda$ are acyclic: the eigenvalues are $u,u^{-1},u^{-1}$, and $q\equiv1\bmod M$, so the invariants and dual Tate-twist invariants vanish. The unramified local complexes are acyclic as well. Thus adjoining $\lambda$ preserves the global and compact cohomology of these coefficients. In the original $H^2(G_{K,S},\bar T_n)$, modulo the two old rows $[\pi]\cup\eta_{K,n},[\bar\pi]\cup\eta_{K,n}$, one has
$$
 \kappa_\lambda\cup\eta_{K,n}
       = v_\lambda(\kappa_\lambda)\,[\lambda_0]\cup\eta_{K,n}.        \tag{5}
$$
Any normalization $b\eta_{K,n}$ of the Robert class multiplies both sides by $b$. In particular the loss in the coefficient of the new prime divisor is precisely $d$ at the selected primes. Equation (5) calculates that coefficient even when the cup itself vanishes. It exhibits a genuine one-prime derivative of the divided Robert system; bounding the strict Selmer kernel of the single unramified-conductor (bottom) row still requires further information.
