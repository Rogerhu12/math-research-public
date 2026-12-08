# Cyclotomic support of the exceptional torsion and the square-root bound in relative degree

**状态：已证明。** 本条给逐个实际扩域的必要条件及条件范围内的平方根界；全部无限制扩域的次二次界仍未证明。

Let $H$ be the field of all singular moduli and $L/H$ any finite extension of degree $D$. Let $E/\mathbb Q$ be non-CM and $C/L$ geometrically isogenous to $E$. Write $C(L)_{\rm tors}\cong\mathbb Z/m\oplus\mathbb Z/n$, $m\mid n$. We use [the torsion growth theorem over $H$](R2119-the-torsion-growth-gap-over-all-singular-moduli.md), including its full projective field, pure principal scalar and integral special-linear statements. For primes $p>37$ for which $E$ has exceptional residual image, the exact cyclotomic obstruction already occurs over $L$ itself.

**Field criterion.** For each such $p$, there exists an elliptic curve $C/L$ geometrically isogenous to $E$ with an $L$-rational point of order $p$ if and only if $\mu_p\subset L$. In the affirmative case a quadratic twist of $E$ over $L$ has its entire $p$-torsion rational. If several exceptional primes divide the torsion of one given $C/L$, their scalar characters on $G_L$ all equal the same quadratic character, including the possibility of the trivial character.

Indeed the projective $p$-division field lies in $H$. Thus $E[p]|_{G_L}$ is the scalar character $\lambda_p$, with $\lambda_p^2=\bar\chi_p$. Let $\eta:G_L\to\{\pm1\}$ be the sign of the action on the rank-one geometric Hom group. An isogeny from $E^\eta$ to $C$ is defined over $L$, so $V_sC\cong V_sE\otimes\eta$ as $G_L$-modules for every $s$. The integral characteristic polynomials agree. An $L$-rational point of order $p$ supplies the eigenvalue one. Consequently $(1-\eta(g)\lambda_p(g))^2=0$ in the field $\mathbb F_p$ for each $g\in G_L$. This proves the equality of characters, even when $p$ divides the isogeny degree. In particular $\mu_p\subset L$. Conversely, with $\mu_p\subset L$ the character $\lambda_p$ takes values in $\{\pm1\}$, and the quadratic twist by this character has full $p$-torsion over $L$. For multiple primes the same proof gives the simultaneous sufficient condition that all the $\lambda_p$ be one quadratic character; one twist realizes full torsion at all of them. The assertion about an arbitrary preassigned target is the necessary equality.

In particular the explicit field $L=H(\mu_p)$ works for every exceptional $p$ and its witnessing $E$; no choice of its division field is required. If $E$ instead has full residual image, this field admits no such target with a point of order $p$. The second derived subgroup of $G_{\mathbb Q}$ fixes $H(\mu_p)$ and maps onto $\mathrm{SL}_2(\mathbb F_p)$. Choose there an element acting as $\operatorname{diag}(t,t^{-1})$ with $t\ne\pm1$. Its two eigenvalues remain distinct from one under either sign of the twist. This contradicts a point fixed on any target lattice.

**A uniform positive range.** Fix any finite set $S$ of primes. Over every $L/H$ for which the prime divisors of the orders of roots of unity in $L$ belong to $S$, one has

$$
                         |C(L)_{\rm tors}|\ll_S\sqrt D .                 \tag{1}

$$
The powers of the primes in $S$ and the extension degree $D$ may be arbitrarily large. For any $S$ containing the prime support of $\mu(H)$, the exponent $1/2$ is attained as an upper growth exponent. In particular (1) holds without any assumption on Serre uniformity.

To prove (1), put $B=\max(\{37\}\cup S)$. By the field criterion every prime $s>B$ occurring in $n$ has full residual image for its original $E$. Moreover $\mu_m\subset L$ by the Weil pairing. Put $\Omega=H(\mu_m)$. The independent special-linear groups from the torsion growth theorem, §4.2, occur over $\Omega$ in every slot dividing $n$, with fixed Arai depth at primes at most $B$. Pass from $L$ to the extension $L'/L$ of degree at most two defining an untwisted isogeny. The Haar index on arbitrary isogenous lattices in §4.3 gives $[L':\Omega]\gg_S n^2m$. Since the support of $m$ lies in $S$, the fourth-power index of the cyclotomic unit group gives $[\Omega:H]\ge\varphi(m)/(2\cdot4^{\omega(m)})\gg_S m$. Multiplication proves (1).

For sharpness fix a rational non-CM $E$. It has full image at all sufficiently large primes $\ell$, by Serre's open-image theorem for the fixed curve (Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, 1972, §4). Choose a nonzero point $P_\ell\in E[\ell]$ and $L_\ell=H(P_\ell)$. The second derived group fixes $H\mathbb Q^{\rm ab}$ and maps onto $\mathrm{SL}_2(\mathbb F_\ell)$, which acts transitively on nonzero vectors. Thus the orbit of $P_\ell$ over $H$ and over $H\mathbb Q^{\rm ab}$ has the same cardinality $\ell^2-1$. It follows that $L_\ell$ is linearly disjoint from $H\mathbb Q^{\rm ab}$ over $H$; in particular its roots of unity are precisely those of $H$. Its torsion has size at least $\ell$. This proves sharpness even under the disjointness condition.

**Concentration of near-quadratic torsion.** Let $R$ be the squarefree product of the exceptional primes $>37$ of $E$ which actually divide $n$. Write $n=n_Rn_0$, $m=m_Rm_0$ for the decompositions into parts supported on $R$ and coprime to $R$. For every $\epsilon>0$,

$$
       (n_0m_0)^2 n_R\ll_\epsilon D^{1+\epsilon},\qquad
       |C(L)_{\rm tors}|\, n_0m_0
          \ll_\epsilon D^{1+\epsilon}[H(\mu_{m_R}):H].                \tag{2}

$$
In particular if a sequence with $D\to\infty$ has torsion of size $D^{2-o(1)}$, its actual exceptional cyclotomic subextension has relative index

$$
                   [L:H(\mu_{m_R})]=D^{o(1)},\qquad n_0m_0=D^{o(1)}.  \tag{3}

$$
If instead $[L:L\cap H\mathbb Q^{\rm ab}]\ge D^\delta$, one gets the unconditional subquadratic estimate $|C(L)_{\rm tors}|\ll_\epsilon D^{2-\delta+\epsilon}$. These assertions concern individual moving extensions and the true exceptional factors on a single target.

For the proof take $w=\operatorname{lcm}(m,R)$, $\Omega=H(\mu_w)\subset L$. The inclusion uses the field criterion for $R$ and the Weil pairing for $m$. In the exceptional $r$-slot write $a_r=v_r(n)$ and $b_r=v_r(m)$. The independent pure principal scalar subgroup in §4.1 of the torsion growth theorem fixes $\Omega$ at least at depth $\max(1,b_r)$: its determinant is a square of a scalar, and its other coordinates are the identity. Fixing the target points of order $r^{a_r}$ over $L'$ then costs at least $r^{a_r-\max(1,b_r)}$ at this pure slot. Combine all the pure central subgroups before projecting to the complementary slots, which cost $\gg n_0^2m_0$ by the full/small Haar argument with cutoff 37. We therefore have

$$
       2D\gg [H(\mu_w):H]\,n_0^2m_0
                       \prod_{r\mid R}r^{a_r-\max(1,b_r)} .

$$
The cyclotomic degree is $\gg_\alpha w^{1-\alpha}$ for each $\alpha>0$, and $w=m_0\prod_{r\mid R}r^{\max(1,b_r)}$. As $w\mid n$ and $n\ll_\beta D^{1+\beta}$, choosing $\alpha$ small proves the first inequality of (2). Multiplying by $m_R$ gives $|C(L)_{\rm tors}|\,n_0m_0$. The same cyclotomic bound gives $m_R\ll_\alpha[H(\mu_{m_R}):H]^{1/(1-\alpha)}$. The degree in brackets is at most $D$, so reducing the exponents in the two intermediate inequalities proves (2). The upper bound $D$ for the cyclotomic degree and $n_0m_0\ge1$ give both claims of (3). The disjoint-degree saving follows by bounding that cyclotomic subdegree by $[L\cap H\mathbb Q^{\rm ab}:H]$.

The exceptional fields $H(\mu_p)$ above are permitted by the original unrestricted quantifier. At a witnessing prime $p$ their relative degree divides $p-1$ and is at least $(p-1)/(4,p-1)$; the indicated twist has $p^2$ points there. Thus (1) and (2) do not by themselves exclude arbitrarily large individual exceptional primes.