# R2455 — The global division depth of the actual faithful tame component and a half-primitive bound

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-global-division-depth-of-the-actual-faithful-tame-component-and-a-half-primitive-bound.md)。以下保留全部证明正文。

# The global division depth of the actual faithful tame component and a half-primitive bound

Keep $K=\mathbf Q(\sqrt{-3})$, $E_1:y^2=x^3+1$ and the original ordinary construction for $E:y^2=x^3+225$. Write $A=E_1^d$ for the [fixed CM power](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md), with fixed field of definition $F$ containing $K$ and all the maps. For a sufficiently large prime $r$ on the strong split ray of $F$ write $e=r-1$. Use the marked conductor-$r$ field $F_1/F$, its group $\Delta=(\mathbf Z/r)^\times$, and the actual point $U=(f_i(P_{\zeta_r}))_i\in A(F_1)$ from [the integral Fourier and height comparison](../notes/2026-12-12-an-integral-cm-fourier-reader-of-controlled-canonical-height-and-at-most-two-global-divisions.md). We treat the primes for which the original exponent-one, trivial-wild Abel sum is nonzero. On the prescribed ray the [shifted Abel theorem](../notes/2026-12-11-small-cm-derivatives-and-near-uniform-nonvanishing-of-the-original-shifted-abel-quotient.md) gives this except for $O(\log\log x)$ possible split primes in $[x,2x]$.

Put $M=\mathbf Q(\zeta_e)$, $k=[M:K]=\varphi(e)/2$. The specified ordinary character $\eta$ of $\Delta$ is the one mapping to the positive Teichmüller character at the original embedding, so its projector is weighted by $\eta^{-1}$. Its faithful $K$-conjugates are exactly the faithful characters agreeing on the subgroup of order six. The residue-degree-one primes $\mathfrak P$ of $M$ over $r$ index the two orientations of this component, with $k$ above each prime of $K$. Let $m_{\mathfrak P}$ be the greatest global connected-prime division exponent of the projection of $U$ to the corresponding integral character component, modulo torsion. For the opposite embedding of $K$, the connected prime in this definition is interchanged. We measure division in the whole $A(F^{\rm ab})$. Then
$$
  \sum_{\mathfrak P\mid r} m_{\mathfrak P}
     \le k\left(1+O\left(\frac{\log\log r}{\log r}\right)\right).
                                                                    \tag{1}
$$
In particular at least $(1/2-o(1))\varphi(e)$ of the $\varphi(e)$ oriented components are globally primitive. The exact original Teichmüller component has global depth at most the right side of (1). After its actual divisions are removed, its next Kummer class can be detected at a positive-density set of auxiliary places splitting in any prescribed finite abelian extension of $F$. Its original place over $r$ continues to carry the one fixed differential of the ordinary test. The bound is averaged across both orientations and gives no specified first digit at that place.

## A single integral lattice and its fractional ideal

For each prime $\ell\mid e$ choose an element $t_\ell\in\Delta$ of order $\ell$. Identify the sixth roots of unity with their residues in $\Delta$ at the chosen place of $K$, and form the genuine integral point
$$
       Y=\left(\prod_{\ell\mid e}(1-\sigma_{t_\ell})\right)
                        \sum_{u\in\mu_6}[u^{-1}]\sigma_u U.
$$
The $K$-linear span of its translates has the single simple algebra $M$. In fact the product kills exactly the characters that fail to be faithful, and the six-term sum keeps the prescribed restriction to $\mu_6$. These faithful characters form one conjugacy orbit over $K$, since $K=\mathbf Q(\zeta_6)\subset M$. The chosen component of $U$ is nonzero modulo torsion: otherwise its original Abel logarithm would vanish. The operator producing $Y$ acts there by a nonzero scalar. Because one vector generates the module, no character has multiplicity greater than one in this span. The action of $\mathcal O_K[\Delta]$ on $Y$ thus identifies its lattice of translates modulo torsion with $\mathcal O_M$ itself: a generator of $\Delta$ acts as a primitive $e$th root and $\mathbf Z[\zeta_e]=\mathcal O_M$. This identifies $Y$ with $1$. At all primes above $r$ of this packet the multiplier taking $U$ to $Y$ is a unit, since each nontrivial root of unity of order dividing $e$ differs from one by an $r$-unit, and $r\nmid6$.

In $A(F^{\rm ab})$ modulo torsion saturate this lattice inside its rational span. Its points are discrete in that span endowed with the product Néron–Tate metric: every nonzero difference has canonical height bounded below by a fixed positive constant by [Baker–Silverman](https://arxiv.org/abs/math/0312393). This gives a full lattice containing $\mathcal O_M$ with finite index. Galois on this saturation acts through $\Delta$ modulo torsion, since it does so on some nonzero multiple of each point. The saturation is therefore a fractional $\mathcal O_M$-ideal $I\supseteq\mathcal O_M$. Write $m_{\mathfrak P}=-v_{\mathfrak P}(I)$. This is the global division statistic in (1). More explicitly, $r$ splits completely in $M$ because $r\equiv1\bmod e$. At the chosen prime of $K$ the finite group algebra splits integrally into its character lines. At any depth, its idempotents modulo that depth lift to integral group-ring elements. For a lift acting on $Y$, division of its point by that power modulo torsion takes place inside its rational span and hence in $I$. The other lines can be set to zero to the desired precision by the Chinese remainder theorem. This proves the identification with each true projection before completion, and also for the original $U$ by the unit-multiplier observation and the same integral idempotents applied to its full cyclic span.

## Covolume in the true height metric

Let $U'$ be the orthogonal projection of $U$ onto the rational character packet used for $Y$. It is a rational vector in the span of the orbit and its CM multiples, since the packet is Galois-stable over $K$. Orthogonality follows after complexification from simultaneous diagonalization of the isometric $\Delta$ and $\mu_6$ actions. Thus $\widehat h(U')\le \widehat h(U)\ll\log r$. The projection need not be an integral point. We still use the integral $Y$ to define both lattices.

In the Minkowski realization of $M$ with one embedding from each complex pair, the squared height norm in the coordinates $x\mapsto xU'$ is $\sum_\tau w'_\tau|\tau x|^2$ with $w'_\tau>0$. Indeed the finite rotation generated by $\zeta_e$ acts isometrically and the real irreducible rotation representations attached to distinct complex pairs are inequivalent. On each plane the invariant form is scalar Euclidean; $\sum_\tau w'_\tau=\widehat h(U')$. In the coordinates $x\mapsto xY$ defining $I$ the weights become
$$
         w_\tau=36w'_\tau\prod_{\ell\mid e}
                         |1-\tau(\xi_\ell)|^2,                       \tag{2}
$$
where $\xi_\ell$ is a primitive $\ell$th root. This follows by applying the finite differences on each eigenspace and the six-term sum on its surviving component. Writing $B_e=\prod_{\ell\mid e}\ell^{1/(\ell-1)}$, the field norm of $1-\xi_\ell$ in $M/\mathbf Q$ gives
$$
       \left(\prod_\tau w_\tau\right)^{1/k}
             =36 B_e^2\left(\prod_\tau w'_\tau\right)^{1/k}
             \le \frac{36 B_e^2}{k}\widehat h(U').
$$
Keeping the norm here avoids an exponential loss from the number of prime factors.

The covolume of $\mathcal O_M$ for this metric is $2^{-k}\sqrt{|D_M|}\prod_\tau w_\tau$. The open balls of radius $\sqrt{c}/2$ about $I$ are disjoint for a fixed $c>0$ by the height lower bound. As $k!\le k^k$ we obtain
$$
 [I:\mathcal O_M]\ \le\
 \frac{2^{-k}\sqrt{|D_M|}\prod_\tau w_\tau}
             {(\pi c/4)^k/k!}
       \ \le\ \big(C\, e B_e\,\widehat h(U')\big)^k .
$$
Here the cyclotomic root discriminant is exactly $|D_M|^{1/(2k)}=e/B_e$. We have $B_e\ll\log e$: for primes up to $y=\log e$ use $\sum_{\ell\le y}(\log\ell)/(\ell-1)=\log y+O(1)$ by the classical Mertens estimate, and the contribution of the remaining divisors to $\log B_e$ is at most $2\log e/y$. Since every $\mathfrak P\mid r$ has norm $r$, the integer index is divisible by $r^{\sum m_{\mathfrak P}}$. Taking logarithms with $\widehat h(U')\ll\log r$ proves (1).

## Detecting the first global nondivision of the specified character

Fix the prime $\mathfrak P$ inducing the original tame character, let $\mathfrak r=(\alpha)$ be its prime of $K$, and put $m=m_{\mathfrak P}$. Choose $D\in\mathcal O_M$ congruent to $1$ at $\mathfrak P$ modulo $\mathfrak P^{m+1}$ and to $0$ modulo $\mathfrak P'^{\,m+1}$ at the other $\mathfrak P'\mid\mathfrak r$. Lift it to $\mathcal O_K[\Delta]$. Then $D Y$ can be divided by $[\alpha^m]$ in $A(F^{\rm ab})$ but not by $[\alpha^{m+1}]$. The ideal calculation gives this modulo torsion, and all torsion of $E_1$ lies in $F^{\rm ab}$ with all its torsion division points by complex multiplication.

The division by $[\alpha^m]$ already takes place in $A(F_1)$. For clarity, the two residual CM characters over $F$ have image containing the whole split Cartan: at the two places above $r$ the ramified connected character has full tame inertia, while the opposite character is unramified. The field $F_1$ cuts out their projective ratio modulo $r$. Thus on $G_{F_1}$ the action on $E_1[\alpha]$ contains a scalar different from one, obtained from a diagonal pair $(a,a)$ in the Cartan. For every $j$, the group $\operatorname{Gal}(F^{\rm ab}/F_1)$ is abelian and this element acts on $E_1[\alpha^j]$ as a scalar whose difference from one is a unit. The central-element argument for cocycles gives $H^1(\operatorname{Gal}(F^{\rm ab}/F_1),E_1[\alpha^j])=0$. Inflation-restriction and the Kummer sequence prove the asserted descent of actual division. In particular there is a point $R\in A(F_1)$ with $[\alpha^m]R=D Y$, and the $\alpha$-Kummer class of $R$ is nonzero even over $F^{\rm ab}$. The same calculation applies at the other orientation by exchange of the two CM lines.

Given any finite abelian extension $B/F$, adjoin $F_1$ and $E_1[\alpha]$ to it. Some element fixing $F^{\rm ab}$ translates an $\alpha$-division point of $R$ by a nonzero vector in $A[\alpha]$. Restrict to a finite normal extension of $F$ containing $B$, $F_1$, the torsion and the Galois conjugates of these division points. Chebotarev supplies a positive-density set of places of $F$ split in the indicated abelian compositum, with a choice of place above each having the specified Frobenius. Away from bad reduction and $r$, the torsion is rational over the residue field and Frobenius acts nontrivially by translation on the division fiber; its reduction has no rational point. This detects the actual first global nondivision of the original character. The depth $m$ is an arithmetic quantity of the genuine orbit and can vary with $r$.