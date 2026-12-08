# R1371 — 原高中心 Hecke 值的超奇异双槽首位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md)。以下保留全部证明正文。

# The supersingular two-slot reduction of both high central factors of the original first toric moment

Let $C$ be $D=E_{-648}$ or $R_0=E_{5625}$, with $E_d:y^2=x^3+d$, $K=\mathbf Q(\sqrt{-3})$ and $\mathcal O=\mathcal O_K$. Fix the differential $\omega=dx/(2y)=dz$, the period lattice $\Lambda=\Omega_C\mathcal O$, and $A=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\mathbf R}$. Write $\phi=\varphi_C$ for the Hecke character of type $(1,0)$, $(f)$ for its primitive conductor and $\phi((b))=\epsilon(b)b$ there, with $\epsilon$ taking values in $\mu_6$. Put $T_b=\Omega_C b/f\bmod\Lambda$ for $b\in(\mathcal O/f)^\times$. For every sufficiently large prime $p\equiv11,17\bmod24$ set $n=p+1$, $m=2n+1=2p+3$. These give the original primitive high factors and central arguments of the [trilinear decomposition](../notes/2026-12-08-the-vanishing-trilinear-projection-and-the-two-remaining-critical-cm-powers.md).

Define their algebraic normalizations by
$$
 \mathcal H_{p,C}=6 n!\,
 \frac{\overline{(\Omega_C/f)}^n}{A^n(\Omega_C/f)^{n+1}}\,
 L_K(\phi^{\,2n+1},n+1),\qquad
 \mathcal H_{0,C}=6\,\frac f{\Omega_C}L(C/\mathbf Q,1).
$$
All algebraic values and old character coefficients are reduced at the same place above $p$ of the fixed field of the marks, their reduced zeta values, and $\mu_6$. Set
$$
 \kappa_C={ (p-1)/2\choose (p-2)/3}\,d^{(p-1)/2-(p-2)/3}\ \in\mathbf F_p^\times .
$$
The value $\mathcal H_{p,C}$ is integral there, and
$$
                   \mathcal H_{p,C}\equiv\kappa_C^2\mathcal H_{0,C}\pmod p. \tag{1}
$$
In particular $\mathcal H_{p,R_0}$ is a unit for every sufficiently large study prime, whereas $\mathcal H_{p,D}$ belongs to $p\mathcal O_{\mathfrak p}$. This uses the positive central value of $R_0$ and the vanishing central value of $D$ in the [original toric test](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md). The two low factors of its surviving product are $L(E_{81},1)$ and $L(E_{-45000},1)$. Formula (1) concerns the displayed normalization of the two high factors. The original usual-Selmer criterion uses a divided Petersson coefficient and retains its full old sum and its period normalization.

## The canonical tame section in the Néron frame

In the equianharmonic frame the reduced theta with tangent one agrees with Weierstrass sigma: the weight-two correction vanishes by the cubic automorphism. Set $a_T=\zeta^*(T)=\zeta(T)-\overline T/A$ for any fixed nonzero tame torsion point, using the same representative in both terms. This is the algebraic number $e^*_{0,1}(T,0)$ and is independent of the representative. The finitely many fixed old marks and their reduced zeta values are integral away from a fixed finite set. In the translated first variable put $a=\zeta(T+z)-\overline T/A$. The invariant derivative $\partial=d/dz$ acting on the polynomial ring of the additive variable $a$ over the Weierstrass affine ring satisfies
$$
                  \partial x=2y,\qquad\partial y=3x^2,\qquad\partial a=-x .
$$
The antiholomorphic correction is constant in this differentiation.

At an inert prime the invariant field derivation on the curve has $\partial^p=0$. Thus $\partial^{p-1}x$ is a $p$-th power with only a possible pole at the origin of order at most $p+1$. Its $p$-th root has at most a simple pole at the origin and so is constant. Put $R=\partial^{p-2}x$. On the full affine ring with the additional variable one has
$$
           \partial^p=\kappa_C\partial_a,\qquad
           \partial R=\partial^{p-1}x=-\kappa_C.                       \tag{2}
$$
For the scalar including its sign, the Cartier operator satisfies $\mathsf C(x\omega)=(-\partial^{p-1}x)^{1/p}\omega$. Indeed $\mathsf C(\omega)=0$ makes $\omega$ exact in the function field over the perfect residue field. Take a rational separating parameter $v$ with $dv=\omega$, write $x=\sum_{i=0}^{p-1}h_i^p v^i$, and both sides are $h_{p-1}\omega$. On $E_d$ the coefficient of $\omega$ in $\mathsf C(x\omega)$ is the $p$-th root of the coefficient of $x^{p-1}$ in $x(x^3+d)^{(p-1)/2}$. This proves the displayed binomial formula, whose value lies in $\mathbf F_p^\times$.

The actual marked lift satisfies
$$
                              R(T)=a_T^p\bmod p.                        \tag{3}
$$
Here $a_T^p$ is the $p$-th power of its reduction in the chosen field; $T$ need not be individually rational over $\mathbf F_p$. A direct proof uses a fixed positive integer $c>1$, congruent to $1$ modulo $6$ times the exponent of the old marks. Omit the finitely many primes dividing $c(c-1)$. The elliptic function $\sigma(v)^{c^2}/\sigma(cv)$ has derivative of its logarithm
$$
 g_c(v)=c^2\zeta(v)-c\zeta(cv).
$$
The same identity holds with reduced zeta in the evaluations: the two antiholomorphic corrections cancel, also after translating by $T$. The sigma quotient is elliptic up to constant by the multiplication formula, and its logarithmic derivative is that of a rational function with fixed tame divisor, so it reduces at all sufficiently large good primes. In the function field, conjugating $\partial$ by that function shows $(\partial+g_c)^p=0$. The characteristic-$p$ differential identity $(\partial+g)^p=\partial^p+g^p+\partial^{p-1}g$ now gives $g_c^p+\partial^{p-1}g_c=0$. Substituting the displayed expression for $g_c$ at $T$ gives
$$
 c^2(a_T^p-R(T))-c(a_{[c]T}^p-R([c]T))=0 .
$$
Here $c^p=c$ in the residue field, including the chain factor from $cv$. Since $[c]T=T$, this proves (3). Translation to the fixed physical and external embeddings has required no replacement of the labeled point by a Frobenius conjugate.

## Both integral derivatives and their mixed term

In the two analytic variables write
$$
 \Theta_{T,0}(z,w)=e^{-\overline T w/A}
           \frac{\sigma(T+z+w)}{\sigma(T+z)\sigma(w)},\quad
 B_0=1,\quad B_{j+1}=(\partial+a)B_j,\quad b_s=s![w^s]\frac w{\sigma(w)}.
$$
The $B_j$ are polynomials integral over this fixed model. They give the $j$-th derivative of the numerator ratio in the second variable with its exponential correction. If $P_j=j![w^j]\Theta_{T,0}(z,w)$, multiplication of generating functions and differentiation in $a$ give
$$
 P_j=\frac{1}{j+1}\sum_{s=0}^{j+1}{j+1\choose s} b_s B_{j+1-s},
 \qquad \partial_aP_j=jP_{j-1}\quad(j\ge1).                         \tag{4}
$$
The last identity follows from $\partial_a\Theta=w\Theta$, equivalently $\partial_aB_j=jB_{j-1}$.

We check all denominators through $s=p+2$. The parameter $t=-x/y$ transforms by its tangent character under $\mu_6$. Consequently the invariant differential is $(1+\sum_{h\ge1}c_{6h}t^{6h})dt$ with integral coefficients at good primes. In integration to degree $p+5$ the sole possible denominator divisible by $p$ is in degree $p$ for $p\ge11$. This degree is $5\bmod6$ and is absent. Both $z(t)$ and its inverse are integral to this precision. Hence substitution in the integral Laurent expansion of $x(t)$ gives integral coefficients of $x(z)$ through degree $p$. The coefficient of $\log(w/\sigma(w))$ in degree $s\ge2$ is $[z^{s-2}](../notes/x(z)-z^{-2})/(s(s-1))$. Only multiples of six occur, so through degree $p+2$ the sole possible loss is one $p$ in degree $p+1$. Exponentiating introduces no other loss: the terms have degree at least six, hence the relevant exponential denominators are units; a degree-$p+1$ contribution can occur at most once. Thus $b_s$ is integral throughout, including $b_{p+1}$ by its factorial. This proves integrality of both $P_p$ and $P_{p+1}$, since their outside denominators are $p+1$ and $p+2$. It uses no ordinary bounded-theta assertion at this supersingular place.

By Lucas's congruence $P_p=(B_{p+1}+b_{p+1})/(p+1)$ modulo $p$, as $b_1=b_p=0$. The operator identity used above, applied on the full ring with $a$, gives
$$
       (\partial+a)^p=\partial^p+a^p+\partial^{p-1}a
                      =\partial^p+a^p-R .
$$
For completeness the difference from $\partial^p$ commutes with all multiplication operators, by the iterated commutator. Its value on $1$ is $B_p$. In the complete Bell polynomial all partition coefficients are divisible by $p$ except those for $p$ singleton blocks and for one block of size $p$. This gives exactly the two multiplication terms. Evaluating the operator on $a$ gives $B_{p+1}=\kappa_C+(a^p-R)a$, and hence
$$
                 \partial B_{p+1}=\kappa_C a-x(a^p-R).
$$
By (2), (3) and (4), in the original first and second variable frames,
$$
 \begin{aligned}
  (n!)^2[z^nw^n]\Theta_{T,0}(z,w)
   &=\partial^{p+1}P_{p+1}(T)\\
   &\equiv\kappa_C\,\partial(\partial_aP_{p+1})(T)
    =\kappa_C\big(\kappa_C a_T-x(T)(a_T^p-R(T))\big)
    =\kappa_C^2 a_T\pmod p.                                         \tag{5}
 \end{aligned}
$$
Thus $P_{p+1}$ is the actual coefficient being differentiated, whereas $P_p$ enters after the first additive-coordinate derivative. The factor $p+1$ in that step cancels the exact denominator of the expression for $P_p$. The surviving constant $b_{p+1}$ disappears under the invariant derivative. The mixed term $x(a^p-R)$ cancels only on the canonical tame section.

## Return to the primitive central values

Bannai–Kobayashi, [Theorem 1.17 and Corollaries 2.10–2.11](https://arxiv.org/pdf/math/0610163), identify the left side of (5) with $n!e^*_{n,n+1}(T,0)/A^n$. The total Taylor degree $2n$ is even. In particular the two factorials on the bivariate coefficient leave precisely one $n!$ on the Eisenstein–Kronecker value.

Sum (5) over $b\bmod f$ with weight $\epsilon(b)^{-m}$. The lattice sum at $T_b$ is indexed by $\alpha\equiv b\bmod f$. It has angular numerator $\overline\alpha^{2n+1}$ and norm denominator $|\alpha|^{2n+2}$. Start in the absolutely convergent range by adding a complex norm exponent and then continue to the indicated central value. Homothety contributes $\overline{(\Omega_C/f)}^n/(\Omega_C/f)^{n+1}$; grouping the six associates of each ideal gives the factor six. The character primitivity at the old conductor is unchanged since $m\equiv1\bmod6$. This sum gives $L_K(\overline\phi^{\,m},n+1)$, equal to $L_K(\phi^m,n+1)$ by conjugating ideals of the rational CM curve. The same calculation for $e^*_{0,1}(T_b,0)=a_{T_b}$ yields $\mathcal H_{0,C}$. The old weights are literally identical since $\epsilon^{-m}=\epsilon^{-1}$. We have obtained (1) in a single coordinate field with the full fixed old sum. At an imprimitive common level one first returns to the two displayed primitive factors and handles the old toric vectors in the original projection.

The first integral digits of the two high factors therefore have different behavior at all sufficiently large inert study primes. For the positive-rank factor its next digits, and for the full original test its trilinear normalization, still enter the usual finiteness question.
