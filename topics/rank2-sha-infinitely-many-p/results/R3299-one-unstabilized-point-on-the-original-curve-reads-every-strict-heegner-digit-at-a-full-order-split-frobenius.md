# R3299 — One unstabilized point on the original curve reads every strict Heegner digit at a full-order split Frobenius

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-unstabilized-point-on-the-original-curve-reads-every-strict-heegner-digit-at-a-full-order-split-frobenius.md)。以下保留全部证明正文。

# One unstabilized point on the original curve reads every strict Heegner digit at a full-order split Frobenius

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p=\pi\bar\pi$ be a sufficiently large prime of the strong split ray used for the [direct point system on $A$](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md). Use its generator $s$, $\gamma=1+p$, and its fixed old toric projection. Clear the fixed old denominators, excluding their prime factors. Denote by $X_b$ the image on $A$ of **one marked graph vertex** at depth $b$, with just this fixed old projection. The $p$-part of the graph marking lies in $(\mathbf Z/p^b)^\times$. No sum over these markings is needed in the following test.

Let $\nu_p=v_p(c_p)$ for the [original strict Heegner specialization](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md), using the primitive strict rational line to measure its content and putting $\nu_p=\infty$ when the specialization vanishes. For every $m\ge1$ one can select a positive-density set of **split rational primes** $q$ from the original rational basis of $A$. Choose one of the two primes $\mathfrak q$ of $K$ above $q$ as below. At every selected prime, simultaneously for $1\le b\le m$, the single point satisfies
$$
   \operatorname{ord}\!\left(\operatorname{red}_{\mathfrak q}X_b
       \bmod \pi^b A(\mathbf F_{q^{(p-1)p^{b-1}}})\right)
                          =p^{\max(0,b-\nu_p)}.                         \tag{1}
$$
Interpret the exponent as zero for $\nu_p=\infty$. The ambient quotient is cyclic of order exactly $p^b$. Every tame and wild translate of the one vertex gives the same order. Thus finiteness of the entire usual primary for $A/\mathbf Q$ is equivalent to a nonzero reading of one vertex at one precision on this prime selection. Compared with the [weighted orbit at inert prime reductions](../notes/2026-12-13-preselecting-one-inert-prime-from-two-original-rational-points-detects-the-exact-order-of-every-genuine-heegner-digit.md), the residue degree here grows with the level.

## Selecting the split prime

Choose a fixed old ray modulus $M$ containing the conductors of the old CM markings, twists and point maps. For each $m$ specify a primitive root $g$ modulo $p^{\max(2,m)}$. Select prime ideals $\mathfrak q=(\lambda)$ of degree one whose old-normalized generator is $1$ modulo $M$ and for which in the connected embedding
$$
             x=\lambda\equiv g\bmod p^{\max(2,m)},\qquad
             y=\bar\lambda\equiv1+p^m\bmod p^{m+1}.                    \tag{2}
$$
One can impose (2) by the Chinese remainder theorem and prime ideal distribution in ray classes. Finitely many old splitting requirements on abelian CM data may be incorporated into $M$. For (2) the marking of $\mathfrak q$ over $q$ is unique since $x\not\equiv 1\bmod p$. At the base prime Frobenius acts on the $\pi$ and $\bar\pi$ lines of the original $A$ by $x$ and $y$, respectively.

Use a rational basis $P_1,P_2$ modulo torsion, and let $R_p$ be an integral linear combination lifting modulo $p$ the primitive relation between their two elliptic logarithms at the connected $\bar\pi$-place, as in the inert selection above. Add the condition
$$
                     R_p\bmod\mathfrak q\notin\bar\pi A(\mathbf F_q).  \tag{3}
$$
Within (2) its relative natural density is $1-1/p$. Indeed the mod-$\bar\pi$ Kummer class of $R_p$ is nonzero over $K$ (the rational basis gives a primitive CM coefficient vector outside a fixed index). Its restriction to the absolute commutator of $G_K$ stays nonzero. Otherwise it would inflate from an abelian quotient on which the nontrivial residual CM character gives vanishing $H^1$, by using a central element acting by a scalar different from $1$. On the commutator the class is a homomorphism onto the additive residue field $\mathbf F_p$. On any abelian Frobenius coset in (2) its values are consequently uniform, and zero is exactly failure of (3) by unramified Kummer. Vanishing is a conjugacy-invariant condition, so Chebotarev gives the stated proportion. The $\bar\pi$ part of $A(\mathbf F_q)$ has order $p^m$ by (2). For $1\le b\le m$, the reduction of the original strict class modulo $p^b$ therefore has order $p^{\max(0,b-\nu_p)}$ at $\mathfrak q$.

## Keeping the full order under local corestriction

Write $n_b=p^{b-1}$, $D_b=(p-1)n_b$, and let $K_{b-1}/K$ denote the wild anticyclotomic layer of degree $n_b$. The Frobenius at $\mathfrak q$ acts on the graph labels by $x/y$, a generator of $(\mathbf Z/p^b)^\times$. The wild layer has a single prime above $\mathfrak q$, of residue degree $n_b$. The full marked orbit is defined locally over $\mathbf F_{q^{D_b}}$. Indeed its old data split and its stabilizer in the two principal CM units is precisely the congruence $x/y\equiv1\bmod p^b$.

Let $Y_b$ be the stabilized, tame-projected direct point. The direct point comparison cited above gives
$$
     Y_b=\alpha^{-b}(P_b-\alpha^{-1}P_{b-1})=u_b z_b,\qquad
     P_b=e_\theta X_b,\qquad \alpha=\bar\pi,\qquad P_0=0 ,
$$
where $u$ is one integral Iwasawa unit and $z=(z_b)$ is the original norm-compatible global Heegner class. In its inverse tame realization the coefficient is $T_\Phi=T_{\bar\pi}A\otimes\kappa$ with $\kappa(s)=\gamma$. Thus specializing $Y$ at $s=\gamma$ multiplies the original strict class by the scalar unit $u(\gamma)$. Modulo $p^b$ the arithmetic twist is trivial on $G_{K_{b-1}}$. By finite Shapiro the specialization modulo $p^b$ is the corestriction of $Y_b$ in this identified coefficient. Localization at $\mathfrak q$ gives one local corestriction, since the wild residue degree is full.

For an unramified coefficient $T$ with arithmetic Frobenius $F$, unramified $H^1$ over a residue extension of degree $n$ is $T/(F^n-1)T$. Corestriction sends the representative of a cocycle at $F^n$ to the same representative modulo $(F-1)T$, whereas restriction is multiplication by $1+F+\cdots+F^{n-1}$. Apply this to $T=T_{\bar\pi}A/p^b$. Since $F=y=1\bmod p^b$, this corestriction is an isomorphism. Extending the residue field further by the tame degree $p-1$ gives an isomorphism as well, by the restriction formula. In this latter field the inverse tame realization is identified with the ordinary $\pi$-Kummer component of the direct point, since the old and tame twists are trivial there. Both finite CM lines are free of rank one over $\mathbf Z/p^b$, so their coefficient identification preserves additive orders. The unramified Kummer map at this good prime identifies the order on the $\pi$ point quotient with the order of that local class. This proves the claimed order for $Y_b$ at every $b\le m$. In particular the degree-$n_b$ corestriction has incurred no loss of $b-1$ digits.

## Removing both operations on the vertex

On $A(\mathbf F_{q^{D_b}})$ arithmetic Frobenius acts by the CM endomorphism $[\lambda]$. On its $\pi$ component this is multiplication by $x$. The order of that component is exactly $p^b$ because
$$
             v_p(x^{D_b}-1)=v_p(x^{p-1}-1)+b-1=b .
$$
It is cyclic by the rank-one CM Tate module, so passage to the quotient by $\pi^b$ preserves this entire component. The tame factor of the full generator of the graph acts there by $\omega(x)$. To verify this, raise Frobenius to an exponent congruent to $1$ modulo $p-1$ and to $0$ modulo $n_b$ and use $x^{D_b}=1\bmod p^b$. The tame point character on the same generator is $\omega(x/y)=\omega(x)$, with the old factor trivial. Thus the normalized idempotent $e_\theta$ acts as the identity on the reduction of $X_b$ in this component. In particular it incurs neither a Gauss factor nor a factor of $p-1$. Changing the initial graph label applies a power of Frobenius and so preserves the order. At level zero the original split CM point with the old markings belongs locally to $A(\mathbf F_q)$ and its $\pi$ part is zero because $x\not\equiv1\bmod p$.

Inclusion of $\mathbf F_{q^{D_{b-1}}}$ into $\mathbf F_{q^{D_b}}$ injects the actual $\pi$-primary groups, preserving the additive order of the parent. Consequently the stabilized equation compares the $\pi$ part of the top vertex with that of a parent at the preceding level and a unit multiple of $Y_b$. Start with the level-zero vanishing. If $b\le\nu_p$, both the parent and $Y_b$ vanish by induction. If $b>\nu_p$, the order of $Y_b$ is strictly greater than the order of the parent (this includes the first visible level). The sum therefore has exactly the order of $Y_b$. This proves (1) for the unstabilized and unprojected vertex.

The test uses the same fixed old maps to $A$ at every level and only one new graph point. It does not bound the first visible precision $\nu_p+1$ as $p$ varies or establish infinitely many study primes with finite $\nu_p$.
