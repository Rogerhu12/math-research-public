# R2053 — A positive circular unit giving the exact anticyclotomic descent of the three primitive CM central values

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-positive-circular-unit-giving-the-exact-anticyclotomic-descent-of-the-three-primitive-cm-central-values.md)。以下保留全部证明正文。

# A positive circular unit giving the exact anticyclotomic descent of the three primitive CM central values

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and let $p\ge5$ be inert in $K$. Fix the complex embedding and a compatible system $\zeta_{n+1}^p=\zeta_n$ of primitive $p^n$-th roots of unity. Write $P=p^n$, $H_n=K(\mu_P)$, and let $L_n/K$ be the degree-$P$ layer of the anticyclotomic $\mathbf Z_p$-extension. A bar denotes ordinary complex conjugation. For an integer class $a\bmod P$, let $[a]_P$ denote its representative between $-(P-1)/2$ and $(P-1)/2$. Form the explicit circular unit
$$
 U_n=\prod_{\substack{s=\pm1\\a\in(\mathbf Z/P)^\times}}
       (1-\omega^s\zeta_n^a)^{[s a^{-1}]_P},\qquad
 V_n=U_n^{(-1)^{n-1}}.                                                   \tag{1}
$$
Let $t_n$ be the positive real $P$-th root of $V_n$. Then
$$
 H_n(t_n)=H_nL_n,\qquad
 \kappa_n(\gamma)=\frac{\gamma(t_n)}{t_n}\quad
             (\gamma\in\operatorname{Gal}(L_n/K))                          \tag{2}
$$
is a primitive character with $\kappa_{n+1}^p=\kappa_n$ after inflation. In (2), $\gamma$ acts through the unique lift fixing $H_n$. Thus (1) supplies the same arithmetic orientation at every depth.

For $D=E_{225},E_{25},E_{5625}$ use the period $\Omega_D$, common old multiplier $f_0$, arithmetic CM type and arithmetic Artin convention in the primitive central-value field theorem. For its odd layer $n$, put $F=f_0p^{n+1}$. For $\chi=\kappa_n^b$ of exact order $P$, write
$$
 B_{D,\chi}=\left(\frac{6F}{\Omega_D}L_K(\psi_D\chi,1)\right)^6,\qquad
 C_{D,\chi}=\frac{B_{D,\chi}}{t_n^{6b}}.                                 \tag{3}
$$
Then $C_{D,\chi}\in H_n^+$, the maximal real subfield of $H_n$. For $B_{D,\chi}\ne0$ this is an integral descent of its finite divisor in the following exact sense:
$$
 (B_{D,\chi}^{P})_{H_n}=(C_{D,\chi})_{H_n}^{P},\qquad
 B_{D,\chi}^{P}=V_n^{6b} C_{D,\chi}^{P}\quad\text{in }H_n^\times.          \tag{4}
$$
The ideals may be fractional. Their indicated $P$-th root is principal, also in $H_n^+$. No assumption on a class group of $H_n$ is made. As $b$ changes by $P$, the change of $C_{D,\chi}$ is the explicit unit $V_n^{-6}$. In particular the Kummer unit in (4) is common to the three curves. It cancels from the equal-power ratios of central values that occur in the norm of the original wild Heegner quotient.

## Units and the sign in the distribution

Each $\omega^s\zeta_n^a$ has exact order $3p^n$. Its difference from $1$ is a unit since $\Phi_{3p^n}(1)=1$. Complex conjugation pairs $(s,a)$ with $(-s,-a)$, with identical exponents in (1). Every such pair has positive real product. This also holds after each embedding, since $H_n/\mathbf Q$ is abelian. In particular $V_n$ is a totally positive unit in $H_n^+$. Its positive root and its inverse are algebraic integers.

Write $\sigma\in\operatorname{Gal}(H_n/\mathbf Q)$ as $(t,v)$, where $t=\pm1$ acts on $\omega$ and $v\in(\mathbf Z/P)^\times$ acts on $\zeta_n$. Reindexing the product gives
$$
 \sigma V_n=V_n^{t\widetilde v} w_{\sigma,n}^{P},\quad
 w_{\sigma,n}=
 \prod_{s,a}
 (1-\omega^s\zeta_n^a)^{
 (-1)^{n-1}\big([s t^{-1}(av^{-1})^{-1}]_P
                    -t\widetilde v[s a^{-1}]_P\big)/P},                   \tag{5}
$$
where $\widetilde v$ is any integer lifting $v$. Each exponent in $w_{\sigma,n}$ is integral and paired with the same exponent under conjugation, so this correction too is a positive circular unit. In particular the Kummer class has character $\chi_{-3}\chi_{\rm cyc}$ modulo $P$.

To compare two layers inside $H_{n+1}$, keep the exponents modulo $P$. In each fiber $a'\equiv a\bmod P$, the exponent of $1-\omega^s\zeta_{n+1}^{a'}$ in $U_{n+1}$ is congruent to $[s a^{-1}]_P$. Moreover
$$
 \prod_{a'\equiv a\bmod P}(1-\omega^s\zeta_{n+1}^{a'})
    =1-\omega^{s p}\zeta_n^a=1-\omega^{-s}\zeta_n^a .
$$
Here all $p$ lifts of the unit $a$ are units. The second equality uses inertia of $p$ in $K$. It follows that $U_{n+1}\equiv U_n^{-1}\bmod H_{n+1}^{\times P}$. The sign in (1) gives
$$
 V_{n+1}=V_n w_n^P,\qquad w_n\in\mathcal O_{H_{n+1}^+}^{\times,+},
 \qquad t_{n+1}^p=t_n w_n.                                               \tag{6}
$$
Indeed the differences of exponents divided by $P$ explicitly give a circular unit, and the conjugate pairs give the positive choice. This also proves the root identity in (6) without choosing a root of unity. On the odd layers in (3) the sign in (1) is $+1$.

## Exact Kummer order and the anticyclotomic field

In $H_{1,p}$ use the uniformizer $\pi=\zeta_1-1$ and the residue field $\mathbf F_{p^2}$. For each $s$ the sum of the centered exponents over all $a$ vanishes. Expanding (1) at $n=1$ gives
$$
 V_1=1+
 \left(\frac{\omega}{1-\omega}-\frac{\omega^2}{1-\omega^2}\right)\pi
 +O(\pi^2)=1+\frac{\delta}{3}\pi+O(\pi^2).                               \tag{7}
$$
Indeed the coefficient in each summand of the logarithmic first-order expansion is $-a[s a^{-1}]_p\,\omega^s/(1-\omega^s)$, and $\sum_a a[s a^{-1}]_p\equiv(p-1)s\equiv -s\bmod p$. A $p$-th power of a local unit whose residue is $1$ is $1$ modulo $\pi^2$: the root also has residue $1$, since the residue Frobenius is injective. Thus $V_1$ is not a $p$-th power.

Set $M_n=H_n(t_n)$. Equation (5) shows $M_n/\mathbf Q$ is Galois. For the conjugation action on its Kummer kernel $\operatorname{Gal}(M_n/H_n)$, the cyclotomic action on roots of unity is divided by the action on the Kummer class. Hence this conjugation is by $t=\chi_{-3}(\sigma)$, modulo the order of the kernel. Explicitly, if $\tau t_n=\zeta_n^i t_n$, any lift $\widetilde\sigma$ of $(t,v)$ satisfies $\widetilde\sigma t_n=w_{\sigma,n}\zeta_n^j t_n^{t\widetilde v}$ for some $j$. Comparing $(\widetilde\sigma\tau)t_n$ and $(\widetilde\sigma\tau\widetilde\sigma^{-1})\widetilde\sigma t_n$ gives the exponent $ti$. This calculation applies also at $n=1$, where the kernel has order $p$ by (7). In particular its conjugation by complex conjugation is inversion. Consequently $V_1$ has no $p$-th root in any $H_n$: otherwise the nonabelian Galois extension $M_1/\mathbf Q$ would lie in the abelian field $H_n$. Formula (6) then implies that $V_n$ is not a $p$-th power in $H_n$. Since $\mu_P\subset H_n$, its Kummer class has order exactly $P$. For instance if $V_n^{p^{n-1}}=z^{p^n}$, then $V_n/z^p\in\mu_{p^{n-1}}\subset\mu_P^p$, a contradiction. Thus $[M_n:H_n]=P$.

The group $\operatorname{Gal}(H_n/K)$ is cyclic. The kernel in $\operatorname{Gal}(M_n/K)$ is central, so the latter group is abelian (a lift of a cyclic generator and the central kernel generate it). At a place away from $p$, adjoining a $P$-th root of a unit produces an unramified extension, by étaleness of the power map on units; $H_n/K$ is also unramified there. In the abelian $p$-primary part of $\operatorname{Gal}(M_n/K)$, conjugation by $c$ splits the two signs. The minus subgroup is the Kummer kernel: the quotient lies in the cyclotomic field and has trivial conjugation action, and the entire kernel has sign minus. The prime-to-$p$ part maps isomorphically to its image in $\operatorname{Gal}(H_n/K)$ and is also fixed by $c$.

For clarity the maximal abelian pro-$p$ extension of $K$ unramified outside $p$ has Galois group $1+p\mathcal O_{K_p}$ in this setting. Indeed $K$ has class number one and $\mathcal O_K^\times=\mu_6$. Passing to the $p$-parts in the ray group sequence modulo $p^k$ consequently gives $(1+p\mathcal O_{K_p})/(1+p^k\mathcal O_{K_p})$. The logarithm gives one $\mathbf Z_p$-line for each sign of $c$. There is exactly one anticyclotomic quotient of order $P$, with conductor $p^{n+1}$. It follows that the fixed field of the plus subgroup in $M_n$ is $L_n$, proving $M_n=H_nL_n$. The two fields are independent over $K$ by opposite signs and odd degree on the anticyclotomic side. Equations (2) and (6) now also prove the asserted compatibility of the characters. With this fixed marking, at a finite prime $\mathfrak L\nmid p$ of $H_n$, arithmetic Frobenius has character the unique root of unity whose reduction is
$$
     \kappa_n(\operatorname{Fr}_{\mathfrak L})
      \equiv V_n^{(N\mathfrak L-1)/P}\pmod{\mathfrak L} .                 \tag{8}
$$
This follows from $\operatorname{Fr}_{\mathfrak L}(t_n)\equiv
t_n^{N\mathfrak L}\bmod\mathfrak L$ and uses the unit property at every such prime.

## The original central values in the circular-unit frame

With the normalization in (3), the CM torsion calculation for the primitive central value proves $B_{D,\chi}\in H_nL_n$ and for all $\gamma\in\operatorname{Gal}(L_n/K)$ fixing $H_n$ gives
$$
          \gamma B_{D,\chi}=\chi(\gamma)^6 B_{D,\chi}.                    \tag{9}
$$
Here the inverse character on the conjugate torsion multiplier is the positive sixth power on $\gamma$: the norm is rational and $\chi$ is anticyclotomic. The uniformizer $p$ in (9) has conductor exponent $n+1$ although $\mu_{p^n}$ has exponent $n$. The fixed old level is still $f_0$ and the three ramified primes $2,3,5$ are included. The theorem also shows that $B_{D,\chi}$ is real in the marked embedding, since the primitive central value is real and $\bar\Omega_D/\Omega_D\in\mu_6$. [Primitive central-value field and its arithmetic Galois action](../notes/2026-12-11-a-primitive-central-value-generating-the-two-dimensional-cm-division-subfield.md)

By (2) the element $t_n^{6b}$ transforms by exactly the factor in (9). Division gives an element of $H_n$, and the positive real choice of $t_n$ puts it in $H_n^+$. This proves (3) and (4), including the assertion on ideals in the real field since $V_n$ is a unit there. For different curves $D,D'$ for which both values are nonzero,
$$
             \frac{B_{D,\chi}}{B_{D',\chi}}
               =\frac{C_{D,\chi}}{C_{D',\chi}} .
$$
At a primitive odd orbit on which these values are nonzero the common unit therefore explains precisely the anticyclotomic descent, with no denominator at any finite place. The remaining real cyclotomic elements still vary with $D$, $p$ and $\chi$. Their behavior at the trivial character is the separate issue in the original Selmer question.
