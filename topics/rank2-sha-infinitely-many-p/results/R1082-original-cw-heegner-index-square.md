# R1082：原完整CW迹等于真实Heegner指数平方乘标记单位

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

两个固定物理模型使用各自真实周期、相同指定系数素位和完整p+1个商。严格Honda标记消掉局部尺度的(p−1)次幂，固定秩零扭曲的完整正向常项付分母单位，得到原CW读数和原Heegner点指数的等式。尚未给指数的上界。

Use the fixed positive comparison discriminant $d$, the actual points $P,Q_\chi$ on the same optimal quotient, and the scalar $t_p$ from [(H1)--(H2)](R1082-primitive-genus-heegner-comparison.md). Both CM curves here have field $K=\mathbb Q(i)$. A prime $p\equiv11\bmod56$ is large, satisfies $\chi_d(p)=1$, and lies in the previously specified nonvanishing set. Comparisons use the same embedding at $p$ and the compatible real positive square root at the archimedean place. Put $q=p^2$.

**I1. Tame and period factors.** Use the physical equations $E:y^2=x^3-D^2x$ and $E':y^2=x^3-(Dd)^2x$ with $D=137$, the differentials $dx/(2y)$, and real periods $\Omega,\Omega'=\Omega/\sqrt d$. The algebraic isomorphism $(x,y)\mapsto (dx,d^{3/2}y)$ pulls $\omega'$ back to $\omega/\sqrt d$. If the original conductor generator is $f=(2+2i)D$, choose $f'=df$. Indeed the new character has $\psi'=\chi_d\psi$ and $\epsilon'(a)=\epsilon(a)\chi_d(Na)$ on the prime-to-$fd$ labels. At the primes over $2D$ the local square condition preserves the conductor. At every odd prime dividing $d$, the residue norm is onto over an inert prime and each split projection contributes the nontrivial quadratic character. The conductor exponent there is one. In particular
$$
 \eta'=[\bar\psi'/\psi'\bmod p]=\eta,\qquad
 \epsilon'(p)=\epsilon(p),\qquad [f'/\bar f']=[f/\bar f].
 \tag{I1}
$$
Here the comparison is on prime-to-conductor ideals, with the primitive extensions at the omitted places. Twisting a theta series gives $g'=g\otimes\chi_d$.

For either curve $P_1=\Omega/p$ denotes the point in its corresponding complex uniformization (use $\Omega'$ on $E'$). Let $s,s'$ be the strict Honda coordinates normalized by the stated differentials, and let $s_1=s(P_1)$, $s'_1=s'(P'_1)$. On both curves $[-p]$ reduces to the $q$-power Frobenius and the Honda polynomial is $-pX+X^q$. The marked isomorphism takes $P_1$ to $P'_1$. In the Honda coordinates it intertwines the identical Lubin--Tate polynomial with linear term $1/\sqrt d$. The formal logarithm over characteristic zero uniquely specifies the intertwiner. Since $1/\sqrt d$ is a unit in $\mathbb Q_p$, its action on the $[-p]$-torsion equals scalar multiplication by the Teichmüller lift of its residue in $\mathbb F_p^\times$. Therefore
$$
               (s'_1/s_1)^{p-1}=1.                    \tag{I2}
$$
The sign of the local square root does not affect (I2).

Write $C^{\rm norm}$ and $C'^{\rm norm}$ for the two complete normalized sums of the opposite-marked logarithmic derivatives. Formula (C) of the full canonical-companion calculation reads, on $E$,
$$
 \frac{L(g,1)}{\Omega}
   =\frac{(q-1)\bar\epsilon(p)[f/\bar f]}{4fp}
        s_1^{p-1} C^{\rm norm}.
 \tag{I3}
$$
The Hecke series $L(\overline{\psi\eta},s)$ appearing in (C) equals $L(g,s)$ by conjugating ideals. The identical lattice-coset proof on $E'$ uses every prime-to-$f'$ label and gives (I3) with primes and $L(g\otimes\chi_d,1)$. No smoothing factor or diagonal unit quotient is introduced anew. Taking the ratio and using (H2) and (I1)--(I2) yields the exact identity in the chosen completion
$$
 \boxed{\quad t_p^2=d\,\frac{C^{\rm norm}}{C'^{\rm norm}}.\quad} \tag{I4}
$$

**I2. The complete rank-zero denominator.** On $E'$ let $U'_\pm$ be the multiplicative tensors with divisors $\sum_t \epsilon_\pm'(t)[-T_t]$, for $\epsilon'_+=\epsilon'$ and $\epsilon'_-=\bar\epsilon'$. They may be constructed with fixed Miller functions after multiplying by a fixed tame annihilator; exclude its prime factors. Put $F'_\pm=d\log U'_\pm/\omega'$. The actual opposite function satisfies $F'_-(iZ)=-F'_-(Z)$, so $F'_-(O)=0$. For every cyclic order-$p$ line $H$ take the elliptic quotient $\phi_H$, its norm tensor $U'_H$, and the invariant differential with cotangent $d(\operatorname{Norm}_{\phi_H}s')(O)$. The exact norm formula (3) gives
$$
 C'^{\rm norm}=-\frac1{q-1}\sum_H
           (d\log U'_H/\omega'_H)(O).
 \tag{I5}
$$
All quantities in this expression are integral for large $p$. To check the residue map, pass to a common integral local field containing the finite tame markings and the lines. Supersingularity identifies each reduced quotient with the relative Frobenius target, using its map from the fixed source. The pullback of the norm parameter is $\prod_{T\in H}s'(Z+T)$; it reduces to $s'(Z)^p$. Since the source parameter has derivative one relative to $\omega'$, the quotient cotangent is exactly the Frobenius transport of this cotangent. The original model and differential are rational over $\mathbb F_p$. On the prime-to-$p$ points Frobenius is bijective, so the reduced tame sections remain distinct and the norm tensor has all their pushforward coefficients. One can normalize at $O$ before every reduction. On a smooth proper good model the only vertical divisor of a normalized rational function is a multiple of the special fiber; the value at $O$ removes that multiple. Thus the reduction commutes with taking the normalized tame function up to a constant, which drops out under $d\log$.

In the free rank-one $\mathcal O_K/f'$-module of marks, write $\operatorname{Fr}_p(T_1)=T_c$. The residue action conjugates $i$, so $\operatorname{Fr}_p(T_t)=T_{c\bar t}$ for every $t$. Since $\epsilon'(\bar t)=\bar\epsilon'(t)$, the weight on this point becomes $\epsilon'(c)^{-1}\epsilon'(c\bar t)$. These identities even hold for the lifted finite weights in $\mu_4$; no derivative of an exterior coefficient is taken. Hence under the common Frobenius identification every summand in (I5) has the same reduction
$$
        \epsilon'(c)^{-1}F'_+(O).
$$
The other marked logarithmic derivative has the fixed algebraic value
$$
               F'_+(O)=\frac{4f'}{\Omega'}\,L(\bar\psi',1)\ne0.
 \tag{I6}
$$
Indeed the sigma--Miller logarithmic derivative at $O$ is $\sum_t\epsilon'(t)E_1^*(\Omega't/f',\Omega'\mathbb Z[i])$. The complete residue-class expression for $L(\bar\psi',1)$ has $\Omega'/(4f')$ times this sum by the four generators of each ideal. The finite-order regularization is the same as for (I3); the algebraicity is also immediate from the tame logarithmic derivative. The nonvanishing follows from the choice of $d$. Its finitely many nonunit primes can be excluded once. The coefficient $-(p+1)/(q-1)$ multiplying the common reduction in (I5) is a unit and reduces to $1$. Thus $C'^{\rm norm}$ is a unit at every remaining prime. This verification retains all $p+1$ kernels and works for each possible Frobenius label $c$.

In particular $v_p(C^{\rm norm})=2v_\lambda(t_p)$, with the usual $v_p(p)=1$ on both sides. The original class-number-one Heegner point already lies in the first $\lambda$ multiple by (G4). The previous usual-Selmer result gives $v_p(C^{\rm norm})\ge4$ under the original bad hypothesis, hence then $P$ is in the second $\lambda$ multiple on its genuine negative Mordell line. To conclude finiteness for infinitely many $p$ it would suffice to show that the first multiple is exact for infinitely many of these $p$. Neither the nonvanishing of the individual complex central values nor the primitivity of the comparison point gives this last assertion.

Sources for (I3), the special-fiber frame, and (I5) are [the full canonical-companion calculation (C)](R1082-full-companion-cw-integral-bound.md), published as 9112890, and [the unweighted norm-quotient calculation (1)--(3)](R1082-actual-cyclic-quotient-norm-trace.md). The same-polarization comparison in (H2) uses Gross--Zagier, Invent. Math. **84** (1986), I (6.3)--(6.5) pp. 229--230 and V §1 p. 308. https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01388809/fulltext.pdf .
