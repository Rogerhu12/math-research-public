# The two signed descending 3-isogenies for the quadratic twist from $E_{73}$ to $E_{219}$

**已证明。** 在 $K=\mathbf Q(\sqrt{-23})$ 上，固定的 $E_{219}$ 参数化经扭曲同构变成 $E_{73}$ 上两条真实下降 $3$-同源的差。三项最大阶类群迹全部保留。复共轭在 $E_{73}$ 上交换两条完整的一阶下降矩，而在 $E_{219}$ 上原带符号导数为正。两个水平 $3$-邻点的一阶矩各等于原中心矩。故两条下降矩之和为中心矩的 $-2$ 倍，而差给目标导数。在导子一处，固定消挠后两条下降迹各自等于负的原中心迹。

Put $N=32\cdot73^2$, $K=\mathbf Q(\sqrt{-23})$, and let $\chi$ be the primitive quadratic character modulo $3$, attached to $\mathbf Q(\sqrt{-3})$. All primes dividing $3N$ split in $K$. Write $H_f$ for the ring class field and $G_f=\operatorname{Pic}(\mathcal O_f)$, where $(f,3N\cdot23)=1$. Let $\phi:X_0(N)\to E_{73}$ be a rational modular parametrization taking $\infty$ to zero. We may multiply it by a fixed integer to kill its cuspidal torsion. Superscripts below denote the same fixed Artin convention for every level. [Rank and reference trace at discriminant $-23$](R1082-two-independent-points-on-E219-and-its-fixed-rank-one-companion.md)

## The map and its sign under conjugation

Choose $\sqrt{-3}=i\sqrt3$ at the specified complex place. For the invariant differentials $dx/(2y)$ use
$$
 \iota:E_{219}\longrightarrow E_{73},\qquad
 (x,y)\longmapsto (x/(-3),y/((-3)\sqrt{-3})).
$$
It satisfies $\iota^*\omega_{73}=\sqrt{-3}\,\omega_{219}$ and $c\iota=-\iota c$. On $X_0(9N)$ set
$$
 A(z)=\phi(z+1/3)-\phi(z-1/3),\qquad
 \Phi=\iota^{-1}A .
$$
For $\delta=\left(\begin{smallmatrix}a&b\\c_0&d\end{smallmatrix}\right)\in\Gamma_0(9N)$ the translated arguments $z+t/3$ are permuted modulo $\Gamma_0(N)$ by $t\mapsto td/a\bmod3$. Here $d/a=d^2=1\bmod3$. Each map extends across the cusps upstairs, and $A(\infty)=0$. The identity
$$
 \exp(2\pi i n/3)-\exp(-2\pi i n/3)=\sqrt{-3}\,\chi(n)
$$
shows that $\Phi^*\omega_{219}=c_\phi(f_{73}\otimes\chi)\,dQ/Q$, where $Q=\exp(2\pi iz)$ and $\phi^*\omega_{73}=c_\phi f_{73}\,dQ/Q$. The rational newform is that of $E_{219}$. The map $\Phi$ is rational, since it and every Galois conjugate have the same differential and the same value at the rational cusp $\infty$. In particular a negative parent projection $2(1-c)$ on $E_{219}$ is exactly $2(1+c)$ after $\iota$ on $E_{73}$. This identity uses the imaginary Gauss sum.

## Descent of all marked centers

Take the oriented cyclic $9$-isogeny that enters a conductor-$f$ center through its first horizontal $3$-edge and leaves through its other horizontal $3$-edge. Transport the full $N$-flag. This is an $H_f$-rational point $Q_f$ on $X_0(9N)$. Starting with the lattice $\langle z,1\rangle$, the center is $\langle3z,1\rangle$. Its four neighboring lattices have coordinates $0,\infty,1,-1$. The first two are horizontal and the other two are exactly $\langle z+1/3,1\rangle,\langle z-1/3,1\rangle$. The latter retain the actual cyclic $N$-subgroup generated in this chart by $1/N$. Their endomorphism order is $\mathcal O_{3f}$. The ratio of the two local components of a split $3$-adic unit interchanges the descending lines precisely when its quadratic character is negative.

On ideals prime to $3f$ the genus character is $\gamma(\mathfrak a)=\chi(N_{K/\mathbf Q}\mathfrak a)$. It factors through $G_{3f}$ because the norm of a unit that is scalar at $3$ is a square modulo $3$. On the kernel of $G_{3f}\to G_f$ it is the quadratic character of the ratio of the two coordinates, since their product and ratio have the same square class in $\mathbf F_3^\times$. The local order exact sequence identifies this kernel with $(\mathbf F_3^\times\times\mathbf F_3^\times)/\mathbf F_3^\times=C_2$; the units of every order in question are $\{\pm1\}$. Consequently
$$
 G_{3f}= C_2\times\ker\gamma,\qquad \ker\gamma\xrightarrow{\sim}G_f.
$$
The quadratic field cut out by $\gamma$ is $K(\sqrt{-3})$, by comparison at the unramified ideals. Write $\tilde a$ for the unique lift of $a\in G_f$ fixing this field, and $j$ for the other element of the kernel of $G_{3f}\to G_f$. The labels for the two descending points over $Q_f^a$ may thus be written $x_{3f}^{\tilde a}$ and $x_{3f}^{j\tilde a}$.

Fix the identity descending line at the maximal center with an ordered symplectic basis of its $3$-torsion, using the ordering of its two horizontal eigenspaces. Transport the marked center by the prescribed degree-$f$ descent. The Weil pairing is raised to the $f$-th power, so restoring the original pairing multiplies the two eigenvectors by scalars of product $f^{-1}$ modulo $3$. The quadratic character of the change of slope is therefore $\chi(f)$. The remaining origin sign $\epsilon_1=\pm1$ is fixed at the maximal center. Since $\tilde a$ fixes $\iota$, for every individual class one has
$$
 \iota\Phi(Q_f^a)=\epsilon_1\chi(f)
  \bigl(\phi(x_{3f}^{\tilde a})-\phi(x_{3f}^{j\tilde a})\bigr).
$$
The degree-$f$ normalization is relative to the chosen identity center. All other ideal classes are reached by their indicated Artin transports. No averaging by $2$ or $3$ occurs. [Lattice, level structure, and Weil pairing calculation for the general two-horizontal construction](R1082-the-complete-136-term-genus-sum-is-an-integral-point-on-the-fixed-twist-at-level-32-times-137-squared.md)

## The two horizontal terms, the two descending terms, and complex conjugation

Choose a prime $q\nmid 3N\cdot23$ inert in $K$ and in $\mathbf Q(i)$, an odd $p>3$ prime to $qN$, and $m=p^a\mid q+1$. Let $d:G_q\to\mathbf Z/m$ extend the prescribed surjective additive character on the $q$-ring kernel. It extends uniquely because $G_q$ is abelian and $|G_1|=3$ is a $p$-unit. Use its pullback at conductor $3q$. Let $Y$ be a marked conductor-$q$ central image under $\phi$. In the common point group modulo $m$ write
$$
 W=\sum_{a\in G_q}d(a)Y^a,\quad
 V_+=\sum_{a\in G_q}d(a)\phi(x_{3q}^{\tilde a}),\quad
 V_-=\sum_{a\in G_q}d(a)\phi(x_{3q}^{j\tilde a}).
$$
Each sum includes all three maximal ideal classes and the full $q$-ring kernel, including every element of $\ker d$. Changing a $q$-digit origin adds a multiple of the unweighted sum. On every $3$-row, and on the center, the norm to the preceding conductor equals $a_q(E_{73})$ times the actual parent. It is zero since $q$ is Gaussian-inert. Thus the claimed origin invariance holds separately on each row.

The horizontal terms at $3$ are the two translates of the center by the primes of $K$ above $3$. They preserve the $N$-flags through their canonical oriented isogenies. Both full moments equal $W$, because translation shifts only the digit origin in the complete $G_q$ sum. The Hecke correspondence has four terms and $a_3(E_{73})=0$. Consequently
$$
 V_++V_-=-2W.
$$
Choose the original split ideal $\mathfrak n$ of norm $N$ for the cyclic subgroup. On a CM ideal class $b$ the complex conjugation of the marked $N$-isogeny is the Fricke transform of the inverse class shifted by $\mathfrak n$ or by $\mathfrak n^{-1}$, according to the convention. Indeed the marked lattice is the arrow $\mathfrak b^{-1}\subset\mathfrak n^{-1}\mathfrak b^{-1}$. Its conjugate, after scaling by a rational norm, is the reverse of the arrow for the inverse class shifted by the level ideal. An arbitrary change of packet origin adds a square to this shift multiplicatively. The sheet of the shift is unambiguous:
$$
 \gamma(\mathfrak n)=\chi(N)=\chi(2)^5\chi(73)^2=-1 .
$$
The fifth power comes from the original $32$-flag. The Fricke eigenvalue on $E_{73}$ is $-1$, since the functional-equation sign is $+1$ (also forced by the nonzero central value). The conjugation of the digit contributes a second minus sign because $d(b^{-1})=-d(b)$. The shift in its origin is harmless by the separate zero norms. Hence
$$
 cV_+=V_-,\qquad cV_-=V_+,\qquad cW=W .
$$
In particular, for the original negative parent convention on $E_{219}$ the differentiated two-orientation expression is $2(1+c)$ on its native first moment. After $\iota$ it equals
$$
 2\epsilon_1\chi(q)(1-c)(V_+-V_-)
 =4\epsilon_1\chi(q)(V_+-V_-).
$$
A zero of this target would give $V_+=V_-=-W$ modulo $m$. Thus a unit value on the reference center is compatible with the vanishing of this particular difference. [Original Heegner norm relations](https://math.mcgill.ca/darmon/pub/Articles/Research/36.NSF-CBMS/chapter.pdf)

## The common base point before differentiation

At conductor one let $B_\pm$ be the unweighted three-class sums on the two descending $3$-sheets. Let $Y_0$ be the corresponding full central trace on $E_{73}$. As before the whole $3$-star gives $B_++B_-=-2Y_0$. The other combination $\epsilon_1(B_+-B_-)$ is $\iota$ of the maximal Heegner trace on $E_{219}$, for the fixed morphism above. Rank at least two over $\mathbf Q$ rules out analytic ranks zero and one by the rank theorems of Gross–Zagier and Kolyvagin. Thus $L(E_{219},s)$ vanishes to order at least two, and $L'(E_{219}/K,1)=0$. Gross–Zagier gives height zero to this full trace. Its image under $\iota$ is torsion. Multiplication by a fixed even torsion-clearing integer therefore gives
$$
 [b]B_+=[b]B_-=-[b]Y_0 .
$$
This is an equality of actual elliptic points. The reference $Y_0$ has infinite order by the fixed companion calculation. The equality at conductor one identifies the two parents. The difference of the two conductor-$q$ moments is still an independent arithmetic condition.
