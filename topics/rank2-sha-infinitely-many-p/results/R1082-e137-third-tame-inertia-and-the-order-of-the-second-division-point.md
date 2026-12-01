# The third tame inertia value and an order bound for the reduction of the specified second division point

**已证明。** 在二阶整差的同一射线上，假设只有有限个研究素数使通常主部有限。对整点 $T_q$ 的原 $q$ 处约化，令 $G_q$ 为固定两独立有理点在 $E_{137}(\mathbf F_q)$ 中生成的子群。则
$$
 \operatorname{ord}(\overline T_q)_{\rm odd}\,|G_q|_{\rm odd}\mid (q+1)/4 .
$$
这里 $n_{\rm odd}$ 是正整数 $n$ 的奇数部分。对该算术级数内相对密度一的 $q$，实际约化点的阶为 $O(\sqrt q\log q)$。证明直接使用第三个导出类的惯性值，保留该全局类可能非零的情形。

## The actual third class

Use exactly the $S$-primary lifts, oriented genus point $Y_q$, generator $\sigma$ and integral point $T_q$ in [the simultaneous second difference](R1082-e137-one-integral-laplacian-for-the-whole-minus-959-auxiliary-ray.md). Write $n=q+1=4m$. Fix $p^j\parallel m$, $d=p^j$, $h=n/d$. Use the $p$-primary cyclic group $C_d$ with generator $\sigma_q$ induced by $\sigma$, $D_q=\sum_{k<d}k\sigma_q^k$, and the identical full Hall genus point $P_q$ on the twist $E=X_0(32)^{137}$. The fixed isogeny to $E_{137}$ has degree prime to all the current odd primes. The second-division result gives the genuine point
$$
 M_2=D_q^2 P_q/d^2\in E(D[q]),\qquad N_q M_2=0,\qquad cM_2=-\sigma_q^2 M_2 .
$$
The membership can first be taken in the $p$-adic completion, since division of an actual finitely generated group element by $p^{2j}$ there implies actual division in the group and the lack of $p$-torsion makes the result unique. The identity for $c$ follows from $cD_qc^{-1}=-D_q-d$ on the norm-zero lattice.

Put $V_q=D_qM_2$. Its $d$-Kummer descends uniquely from $D[q]$ to a class $b\in H^1(D,E[d])$, since $(\sigma_q-1)V_q=dM_2$ and $E[d](D[q])=0$. At the place of $D$ over $q$, take an inertia lift $\tau$ mapping to $\sigma_q$. For a point $R$ with $[d]R=V_q$ the descended cocycle is given on $\tau$ by
$$
 \tau R-R-M_2.
$$
The subtraction respects the cyclic relation because $N_qM_2=0$. The first two terms have equal reduction. Inertia acts trivially on $E[d]$, and good reduction at $q$ identifies $E[d]$ with its reduction. Thus the singular value is precisely $-\overline{M_2}\in E[d]$. This calculation only constructs $b$ and evaluates its inertia. At every place away from $q$, $b$ satisfies the usual local Kummer condition by unramified ring-field descent at good places, also at the study prime by Lang on the special fiber and the unramified formal logarithm. The local cohomology vanishes at $2$ and the twist becomes good at $137$ over $D$, as in [the integral exponent bound](R1082-partial-integral-order-bounds-the-usual-sha-exponent.md).

On the good reduced Gaussian curve the $q$-Frobenius $F$ satisfies $F^2=[-q]$ and the residue field over $D$ is $\mathbf F_{q^2}$. The extension $D[q]/D$ is totally ramified at $(q)$. A Frobenius lift over $\mathbb Q$ at the chosen place differs from complex conjugation by an element of $C_d$; even when complex conjugation itself does not fix the chosen prime, the decomposition group in this $2d$-extension is the full group because its tame inertia has order $d$ and its residual degree is two. Hence $F$ acts on the reduction of $M_2$ by $-1$. The fixed twist has $\chi_{137}(q)=1$ on the ray, so this identifies the physical and twisted reductions over $\mathbf F_q$ at each place, up to the fixed twist sign. More concretely, for $e'$ the $p'$-average on the relative group upstairs, the second-division proof gives
$$
 e'(\sigma^{-1}T_q)= \frac{16}{h}\, M_2
$$
in the $p$-adic completion and in the same twist trivialization. Indeed $P_q=h e'Y_q$ and $D_C=hD_q$ on $e'\ker N_C$. All the elements of the full $C$ act by inertia at each prime above $q$. Therefore the $p$-part of $\overline T_q$ agrees up to the displayed $p$-unit with $\overline M_2$.

## Reciprocity and a rational reduction group

Let $P,Q$ be two independent rational points on $E_{137}$ and $G_q=\langle\bar P,\bar Q\rangle$. One may apply a fixed isogeny to use the twist $E$ in the Kummer computations; no odd primary order changes outside its fixed excluded degree. Apply global reciprocity over $D$ to $b$ and the restriction of the $d$-Kummer of any rational point $P'$ in this subgroup of the rational Mordell--Weil group. Each place away from $q$ pairs two usual classes and contributes zero. At $q$ the second class is unramified, with finite value $-h\overline{P'}$ on $\operatorname{Fr}_{q^2}$, because $F^2=[-q]$ on a $d$-division point. Under the finite--singular pairing the remaining cup is the Weil pairing of $-\overline M_2$ and $-h\overline{P'}$, up to unit normalizations of the tame generator and residue invariant. In particular the full $p$-part of $G_q$ annihilates $\overline M_2$.

The two eigenspaces of $F$ on $E[d]$ are cyclic of order $d$ with signs $+1,-1$, since $p$ is odd, $\operatorname{tr}F=0$ and $-q=1\bmod d$. Each line is isotropic and they pair perfectly. The $p$-part of $G_q$ lies on the positive line and $\overline M_2$ on the negative line. If $|G_q|_p=p^a$, the order of $\overline M_2$ divides $p^{j-a}$. Applying this to all $p\mid m$ proves the stated product divisibility: $\#E_{137}(\mathbf F_q)=n$ by Gaussian CM and the exponent of $X_0(32)(\mathbf F_{q^2})$ divides $n$ by $F^2=[-q]$. This covers all its odd primes and also bounds its two-primary exponent by $4$.

## The estimate on the whole ray

For $x\le q\le2x$ and $y\ge2$, if $|G_q|\le y$, consider the reductions of $aP+bQ$ for $0\le a,b\le\lceil\sqrt y\rceil$. Two coincide. Thus some pair $(u,v)\ne(0,0)$ with $|u|,|v|\le\lceil\sqrt y\rceil$ gives a nonzero rational point $uP+vQ$ reducing to the origin. On a fixed integral Weierstrass equation, write its abscissa as $A/B^2$ in lowest terms. Outside the fixed bad primes the condition implies $q\mid B$. The standard bounded difference between half the naive abscissa height and the canonical height, together with the quadratic height pairing, gives
$$
 \log B \ll 1+\widehat h(uP+vQ)\ll 1+u^2+v^2\ll y.
$$
There are $O(y)$ such pairs. Counting prime divisors in the dyadic interval bounds the number of possible $q$ by $O(y^2/\log x)$. For $y=\sqrt{x}/\log x$ this is $O(x/\log^3 x)$, also an upper bound after imposing the fixed ray. The prime number theorem for this fixed ray yields relative density zero for the exceptional set, by dyadic summation. For the remaining primes the odd part of $|G_q|$ is at least $|G_q|/4$. The product divisibility and the two-primary exponent bound now give $\operatorname{ord}(\overline T_q)\ll\sqrt q\log q$. The proof supplies no lower bound for the reduction of this specific global point.
