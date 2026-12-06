# R1195 — 原两源的中心有理迹、固定全分母与真实生成元

**状态：已证明。** 同一原 $S/H_{3,17}$ 小球给出有理中心迹 $Z_g$。固定 $C=2^4 3^4\cdot7\cdot17$ 满足 $CZ_g\in\mathbf Z$；原通常whole-primary无限时 $p\mid CZ_g$。真实生成元的改变检测的是精确反对称交叉谱，以下未证明该谱或某个小绝对值迹在无穷研究素数非零。

## 1. 原秩零参考给出的局部对偶迹

Let $S,H$ be the rationally normalized degree-$34$ sources $S_{17},H_{3,17}$, whose masses are $0,1$. Work at a good ordinary $p>17$ with the exact CM generator and norm conventions of [R300](../results/R300-jzero-full-theta-prime-core-and-single-euler-measure.md) and [R308](../results/R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md). Write $\lambda_S=1/\bar\pi,\ \lambda_H=\epsilon/\bar\pi$, $\epsilon\in\mu_6$, for their genuine core constants. The ordinary unit mass of $H$ is a unit. Put $M=p^2,\ b=\bar\pi^2$, and $A_G(c)=\nu_G(c+M\mathbb Z_p)$ for $G=S,H$. Take the actual tame subgroup $T$ of order $p-1$, and let $g$ represent a generator of the wild quotient of $(\mathbb Z/M)^\times$. Define
$$m_j^G=\sum_{\omega\in T}A_G(\omega g^j),\qquad
 B=\sum_{j=0}^{p-1}j m_j^S,\qquad F=K(E[b])^T.$$
The source labels in R376 use only the degree and the formal trivialization. Hence they are the same for $S$ and $H$. Both masses are Galois translates under $g$ with no scalar. Denote this generator of $\operatorname{Gal}(F/K)$ by $\sigma$.

### 1.1 真实局部对偶元素

At $\bar{\mathfrak p}$, differentiate the ordinary $\Sigma$-division identity at the primitive connected $E[b]$-point from [R376, (7)](../results/R376-original-additive-ball-theta-group-formula-and-integral-torsion-values.md). For a common primitive $M$-th root $\xi$ this yields
$$ bA_G(c)=e_G^2\int_{\mathbb Z_p}\xi^{cx}d\nu'_G(x),
 \qquad e_S=1,\ e_H=\epsilon. \tag{1}$$
Here $\nu'_G$ is the ordinary conjugate-place measure with the same choice of formal coordinate for both sources. Its core uses the conjugate CM generator. The possible change of the primitive additive label is a common multiplication of the additive indices by a unit.

Define
$$u_j=\bar\pi\left(m_j^H-(p-1)\lambda_H^2\right)\in F.$$
At the chosen prime $u_j$ is integral. At the conjugate prime its valuation is at least $-1+1/p$. Indeed for $A(T)$ the integral Amice transform of $\nu'_H$ we have $A(0)=1$. The integral power series $\sum_{\omega\in T} A((1+T)^{\omega}-1)-(p-1)$ is tame-invariant with constant zero; use the Teichmüller representatives for the exponents. The integral coordinate
$$t(T)=\frac1{p-1}\sum_{\omega\in T}\omega^{-1}((1+T)^\omega-1)=T+O(T^2)$$
linearizes the finite tame action. The nonconstant powers of $t$ in that average thus start at degree at least $p-1$. At a primitive $p^2$-th root minus one we have $v(t)=1/(p(p-1))$, which gives the claimed $1/p$ after dividing $b$ and multiplying by $\bar\pi$ in (1).

For precision, under whole bad the complementary estimate for the original $B$ is
$$v_{\bar{\mathfrak p}}B\ge-1+2/p. \tag{2}$$
In (1), first sum over the tame subgroup. The contribution of $p\mathbb Z_p$ to that sum at a primitive $p^2$-th root is zero: the original core reduces it to the sum of the Fourier values at all nontrivial $p$-th roots. Its Ramanujan kernel is constant on the units and the nonunits, and both masses of $\nu'_S$ are zero. On the units, tame projection of the measure has a strictly one-dimensional multiplicative group parameter, and whole bad is division by $(U-1)^2$ in its integral Iwasawa algebra, $U$ denoting multiplication by $\langle g\rangle$. This follows from the vanishing of the value and first derivative of the true Mellin germ. Lift the quotient measure to the units by normalized tame averaging; it is integral and tame-invariant. Write its integral Amice transform as $V(T)$. On the primitive $p^2$-th root the tame-invariant function has $U^p=1$, and
$$\left(\sum_{j=0}^{p-1}j U^j\right)(U-1)^2=p(U-1).$$
Changing the orientation of the generator only changes a unit and replaces $U$ by its inverse. Thus $b B/p$ is, up to units, the value of $(U-1)V$ there. The constant term cancels; every other term has $t$-degree at least $p-1$. For $\xi$ primitive, $v(t(\xi^{\langle g\rangle}-1)-t(\xi-1))\ge1/(p-1)$, since $\langle g\rangle-1$ has valuation one and $t$ is integral. The difference of each positive tame power therefore has valuation at least $1/(p-1)+(p-2)/(p(p-1))=2/p$. This proves (2).

The cyclic degree-$p$ extension $F/K$ is tame-free and of conductor exactly $\bar{\mathfrak p}^2$ at $\bar{\mathfrak p}$. Locally the connected ordinary representation is cyclotomic times an unramified character, and the $p$-part of the inertia action on $E[\bar\pi^2]$ first occurs at level two. Equivalently every nontrivial character on the order-$p$ wild quotient has conductor exponent two. The local different has exponent $2(p-1)$ by the conductor-discriminant formula. Hence (2) gives $u_j B\in\mathfrak D^{-1}_{F/K}$ locally at $\bar{\mathfrak p}$. Since $v_{\mathfrak p} B\ge1$ under whole bad, the actual algebraic trace
$$T_j=\operatorname{Tr}_{F/K}(u_{-j} B)
 =\bar\pi\operatorname{Tr}_{F/K}(m_{-j}^H B) \tag{3}$$
is integral at $\bar{\mathfrak p}$ and belongs to $\mathfrak p$ at the chosen prime. The second equality uses $\operatorname{Tr}(B)=0$. With any common non-$p$ clearing of the traces, there is now a $K$-scalar with Archimedean nonzero threshold $\sqrt p$. No integrality of the unscaled balls $A_H(c)$ at the opposite prime was presumed.

### 1.2 复相位与指定中心

Let $\chi(g)=\zeta$, a primitive $p$-th root, let $S_k=\sum_c\chi(c)^{-k}A_S(c)$, $H_k=\sum_c\chi(c)^{-k}A_H(c)$. For $1\le k<p$ put
$$D_k=\epsilon^{-1}\bar\pi^2 S_k H_{-k}.$$
The elements $D_k$ belong to $K(\mu_p)$: the two wild ray factors under every Galois translation cancel. Every $D_k$ is real at all embeddings. To see this, conjugation on the genuine division functions carries $A_G$ to the conjugate-place ray masses, allowing a common change of the primitive ray generator by a unit $t$ for both sources. Summing (1) against $\chi^{-k}$ and using the primitive Gauss sum gives
$$b S_k=\tau(\chi^{-k}) \chi(t)^{\pm k}\overline{S_k},\quad
 b H_{-k}=\epsilon^2\tau(\chi^{k}) \chi(t)^{\mp k}\overline{H_{-k}}.$$
The signs reflect only the choice of additive label and cancel in the product. Since $\chi(-1)=1$ and $\tau(\chi^k)\tau(\chi^{-k})=p^2$, one obtains $D_k=\overline {D_k}$. The field $K(\mu_p)$ is abelian over $\mathbb Q$, so this persists at every embedding. With the minus in the definition of (3), the corresponding actual trace spectra are
$$T_j=\frac{\epsilon}{\bar\pi}
      \sum_{k=1}^{p-1}\frac{\zeta^{jk}D_k}{\zeta^k-1}. \tag{4}$$
This follows by summing the ordinary finite Fourier expansions of both factors in (3). There is no complex conjugate on the second physical ball sequence in (3). At $2j\equiv1\bmod p$, the ratio $\zeta^{jk}/(\zeta^k-1)$ is purely imaginary. Thus $\bar\pi T_j/(\epsilon\sqrt{-3})$ is a genuine rational number. Under whole bad it belongs to $p\mathbb Z_{(p)}$. A nonzero value strictly inside the corresponding integer interval after clearing its other denominators would certify a good prime.

Because $H$ has $p$-unit principal mass, each $H_{-k}$ is a unit at the chosen prime. Consequently the $p$ traces in (3) vanish simultaneously exactly when all first-wild $S_k$ vanish; a nonzero $B$ is detected by at least one shift. This does not establish nonvanishing of the centered rational trace. Its expression is a signed sum of the actual real cross periods $D_k$, with no sign condition on them; the missing simultaneous smallness and nonzero value have not been proved.


## 2. 同一中心迹的统一整数分母

Use the degree-$34$ original sections $S,H=H_{3,17}$ from [R300](../results/R300-jzero-full-theta-prime-core-and-single-euler-measure.md) and [R307](../results/R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). Write $b_0=17$, and use $P_i$ in the following fixed scaling:
$$
\begin{split}
 f_S(x)&=x^2 b_0^4 P_S(x^3/b_0),&
 7 P_S(v)&=7v^4-53v^3-12v^2-80v-128,\\
 f_H(x)&=x^2 b_0^5 P_H(x^3/b_0),&
 P_H(v)&=v^5-208v^4+400v^3+8128v^2+12032v-2048 .
\end{split}
$$
The sections in the original frame are $\sigma^{34}f_G$. Fix a good ordinary $p>17$, let $a=\pi^2$, $b=\bar\pi^2$, $M=Na=Nb=p^2$ and $\delta^2=-3$. Take the actual primitive balls $A_G(c)$ of [R376](../results/R376-original-additive-ball-theta-group-formula-and-integral-torsion-values.md), and a primitive wild character $\chi$ with a chosen primitive value $\zeta=\zeta_p$. As in the two-source trace identity put
$$
 S_k=\sum_{c\in(\mathbf Z/M)^\times}\chi(c)^{-k} A_S(c),\qquad
 H_k=\sum_{c\in(\mathbf Z/M)^\times}\chi(c)^{-k} A_H(c),\qquad
 D_k=\epsilon^{-1}\bar\pi^2 S_kH_{-k}.
$$
The core parameter for $H$ is the actual $\epsilon/\bar\pi$. The centered rational trace is
$$
 Z=\frac1\delta\sum_{k=1}^{p-1}
       \frac{\zeta^{(1/2)k}D_k}{\zeta^k-1},\qquad
 1/2\in\mathbf F_p .
$$
Then
$$
                         2^4\,3^4\,7\,17\, Z\in\mathbf Z .
$$
Under whole bad this integer is divisible by $p$. The same constant works for every generator, at every $p$ in the stated range.

### 2.1 原挠点的全有限处估值

At a non-study prime $\ell$ take a finite local extension giving a good integral Weierstrass model and write $\omega=u^{-1}\omega'$ for the original and the good invariant differentials. The original division functions $r_a,r_b$ have leading terms $a z^{1-M},b z^{1-M}$ in the original additive parameter. Thus $r'_a=u^{1-M}r_a$, and similarly for $b$, have leading coefficients $a,b$ in a good parameter normalized by $\omega'$. Indeed $z=u^{-1}z'$. The divisors of $r'_a,r'_b$ on the smooth integral curve have zero vertical coefficient: the special fiber is irreducible, the prime-to-$\ell$ kernels are étale, and the horizontal divisors away from the identity are disjoint from its section. In the local ring at the identity the vertical coefficient is therefore the valuation of the leading coefficient in its good parameter, which is zero. After an extension allowing all kernel points, a primitive $Q\in E[b]$ remains primitive in the special fiber, and $aQ$ remains nonzero there. Hence $r'_a(Q)$ and $D' r'_b(Q)$ are units. For the derivative, the simple horizontal zero at $Q$ is a section and $D'$ is dual to the good invariant differential. As $D=uD'$, the actual ball formula gives
$$
 v_\ell A_G(c)=v_\ell\big(u^{-34} f_G(x(aQ_c))\big).
 \tag{1}
$$
The order-$6$ phase, $b$, and both original core parameters are $\ell$-units. This argument compares division functions of the same norm before estimating either; no exponent $M$ remains in (1).

Away from $2,3,17$, the original curve has good reduction. Its $x$-coordinate at $aQ_c$ is integral. Equation (1) gives integral $A_H(c)$ and $7A_S(c)$. At $17$ take $u^6=17$ and $x=u^2 X,y=u^3Y$, obtaining $Y^2=X^3+1$. At the same primitive point $X$ is integral. In this frame $u^{-34}f_S=17^{-1}X^2P_S(X^3)$ and $u^{-34}f_H=X^2P_H(X^3)$.

At $2$ choose $u^3=2$, $x=u^2X$, $y=2Y+\sqrt {17}$. The model $Y^2+\sqrt {17}\,Y=X^3$ is good and the differential again satisfies $\omega=u^{-1}\omega'$. Substitution in (1) gives
$$
 u^{-34} f_G=u^{-30} X^2 b_0^{d_G} P_G(4 X^3/b_0),
 \qquad d_S=4,\quad d_H=5 .
$$
Here $v_2(u^{-30})=-10$. The valuations of the coefficients of $P_S(4v)$ in descending order are $8,6,6,6,7$; those of $P_H(4v)$ are $10,12,10,10,10,11$. This proves the respective bounds $-4,0$.

At $3$ choose $u^4=3$, $r^3=-17$, $x=r+u^2X$, $y=u^3Y$. The good equation is
$$
 Y^2=X^3+(3r/u^2)X^2+r^2 X .
$$
The reduction is nonsingular since $r$ is a unit in residue characteristic three. The point $aQ_c$ still has integral $X$, hence $v_3(W)\ge3/2$ for $W=x^3/b_0+1$, by expanding $(r+u^2X)^3$. In the $W$ variable the first polynomial factors as
$$
 P_S(W-1)=W(W-9)(W^2-18W/7+27/7),
$$
so it has valuation at least six. The second polynomial has the expansion
$$
 P_H(W-1)=W^5-213W^4+1242W^3+5670W^2-2187W-6561 .
$$
The respective termwise bounds in ascending order are $8,17/2,7,15/2,7,15/2$. Thus $v_3 P_H(W-1)\ge7$. Since $v_3(u^{-34})=-17/2$, (1) proves the bounds $-5/2,-3/2$.

### 2.2 返回同一有理整数

Each $D_k$ belongs to $K(\mu_p)^+$ and the centered sum divided by $\delta$ belongs to $\mathbf Q$, by the same-source phase and trace formula. For $\ell\ne p$, $\zeta^k-1$ is an $\ell$-unit. The local bounds just proved give $v_2 Z\ge-4$, $v_7 Z\ge-1$, $v_{17}Z\ge-1$ and $v_3 Z\ge-9/2$. The last becomes $v_3 Z\ge-4$ by rationality. All other non-study valuations are nonnegative.

At the chosen study prime the integral primitive spectrum $S_k$ is divisible by $\zeta-1$: its augmentation is the true zero principal mass. $H_{-k}$ is integral there. The reality of all conjugates $D_k$ gives the same divisibility at every place of $K(\mu_p)$ above the conjugate study prime as well. Each summand defining $Z$ is therefore integral at $p$. Under whole bad, division of the actual principal Iwasawa measure by the square of its augmentation ideal gives $S_k\in(\zeta-1)^2$ at the chosen prime, and each summand of $Z$ vanishes modulo $\zeta-1$. Rationality gives $v_p Z\ge1$ as claimed. The individual non-study bounds before passage to $Z$ are lower bounds: they do not assert that the displayed common denominator is optimal.


## 3. 改变真实生成元的准确检测范围

Use the rank-zero trace-dual notation $K=\mathbf Q(\delta)$, $\delta=\sqrt{-3}$, $\zeta=\zeta_p$ and $D=\epsilon^{-1}\bar\pi^2S_1H_{-1}\in K(\zeta)^+$. Let $\tau$ fix $K$ and send $\zeta$ to $\zeta^{-1}$. There is a unique decomposition
$$
 D=U+\delta V,\qquad U\in\mathbf Q(\zeta)^+,\quad V\in\mathbf Q(\zeta)^-,
 \qquad V=(D-\tau D)/(2\delta).
$$
Indeed the compositum has basis $1,\delta$ over $\mathbf Q(\zeta)$, and complex conjugation fixes $D$. For a fixed wild generator $g$ and $a\in\mathbf F_p^\times$ put
$$
 k_a=\frac{\zeta^{a/2}}{\zeta^a-1},\qquad
 Z_{g^a}=\operatorname{Tr}_{\mathbf Q(\zeta)/\mathbf Q}(k_a V).
$$
This is the actual centered trace for $g^a$: the new character with value $\zeta$ there is $\chi^{1/a}$. Reindexing its trace replaces $k_1$ by $k_a$, and the trace of $k_aU$ is zero because $k_a$ is odd under inversion. Also $Z_{g^a}\equiv a^{-1}Z_g\bmod p$ in $\mathbf Z_{(p)}$. At the chosen prime $D$ is divisible by $\zeta-1$, by the true zero principal mass of $S$. The same holds on all conjugates by the reality of $D$. Hence $V$ is divisible by $\zeta-1$ there. In the residue field $k_a/k_1$ reduces to $1/a$, so the difference of the integral summands vanishes modulo $\zeta-1$; on the rational trace this gives the claimed congruence. In particular $V/(\zeta-\zeta^{-1})$ is a $p$-integral real cyclotomic number. That cancellation gives no uniform archimedean bound for the quotient.

If $-1$ belongs to the subgroup generated by $2\bmod p$, then
$$
              (\forall a\ne0,\ Z_{g^a}=0)\quad\Longleftrightarrow\quad V=0.
$$
For $c_a=(\zeta^a+1)/(\zeta^a-1)$ one has $2k_a=c_{a/2}-c_a$. The $c_a$ span the odd cyclotomic subspace. For completeness, the partial fraction expansion of the cotangent gives for every odd Dirichlet character modulo $p$
$$
 \sum_{a=1}^{p-1}\chi(a)\cot(\pi a/p)=(2p/\pi)L(1,\chi)\ne0.
$$
The equality follows by pairing the positive and negative integers in each residue class, and the nonvanishing is Dirichlet's theorem. It shows the orbit has every odd isotypic component, as in T. Okada, *On an extension of a theorem of S. Chowla*, Acta Arith. 38 (1981), [author's article](https://matwbn.icm.edu.pl/ksiazki/aa/aa38/aa3842.pdf). Applied to that orbit, differentiation by the group-ring element $\sigma_{1/2}-1$ kills exactly those components with $\chi(2)=1$. Under the displayed subgroup hypothesis none of these characters is odd. Thus the $k_a$ span $\mathbf Q(\zeta)^-$, on which the trace pairing is nondegenerate (the two opposite parity subspaces are orthogonal). The hypothesis holds for every prime $p\equiv19\bmod24$, since $2$ is a quadratic nonresidue there and $p-1$ has exactly one factor of two. These primes are split in $K$.

This compares legitimate centered traces only and detects their precise antisymmetric source component. It leaves open its nonvanishing and the size of a nonzero trace.
