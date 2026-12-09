# R1524 — 三个固定有理映射与原全纯迹的四层整同余

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-three-dyadic-pencil-maps-and-four-digits-from-fixed-division-coordinates-for-the-native-holomorphic-trace.md)。以下保留全部证明正文。

# The three dyadic pencil maps and a fixed marked formula through four powers of an ordinary or supersingular prime

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, and $\nu=dx/(2y)$. In the additive uniformization $x=\wp(z)$, $y=\wp'(z)/2$ we have $\nu=dz$. Select one primitive generator $A_*=\Omega/90$ for the original $\mathcal O_K/(90)$-module $E[90]$. Write $\mathcal A$ for its orbit under the kernel of the primitive finite character $\eta$ of the Hecke character of $E$. It contains 648 points. Use the purely imaginary period convention of [the original holomorphic and noncentral traces](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md). The differential operator $D=d/\nu$ and the normalized number in this note are
$$
 T_p=\delta^{-1}\sum_{A\in\mathcal A}D^{p-2}x(A),
 \qquad W_{1,p}^{\rm raw}=-\frac{\delta T_p}{(p-1)!}.
 \tag{1}
$$
Here $p$ runs through sufficiently large good primes. All finite data may be fixed separately in the two congruence classes $p=1,5\bmod6$. The two classes use the same geometric points and conjugate residue weights.

Put
$$
 \mathcal B(X)=\sum_{n\ge0}\frac{[X^n](1+12X+48X^2)^{-1/2}}{2n+1}X^n,
 \qquad L(X)=\log\mathcal B(X).
 \tag{2}
$$
Put $b=(p-1)/2$, $b_p=b$ at an inert prime and $b_p=b-1$ at a split prime, and let $[\,]_{\le b_p}$ denote truncation. We give 648 algebraic pairs $(a,d_a)$, each with $a\ne0$, and a fixed $e$ with $e^3=-225$. Set $X_a=e a^2$. We prove the exact characteristic-zero coefficient identity
$$
 \frac{\delta T_p}{(p-1)!}
       =6\sum_a d_a a^{-p}[\mathcal B(X)^{-p}]_{\le b_p}(X_a).
 \tag{3}
$$
The field of the pairs is contained in the fixed field of the old division points and the roots of unity used below. The $X_a$ are pairwise distinct.

For a good place of the Galois field $M=K(E[180])$ over $p$ let $\sigma$ be its arithmetic Frobenius. Omit the finite set of primes where any of the fixed nonzero numbers required to be units below fails to be one. Set
$$
 q_a=\frac{a^p/\sigma(a)-1}{p},\qquad u_a=\frac{d_a}{\sigma(a)},
 \qquad H_j(a)=[L(X)^j]_{\le b_p}(X_a),\quad 1\le j\le3 .
$$
At every such place $q_a$ and all three $H_j(a)$ are integral. The divided term at degree $b$ in (2) yields an integral coefficient in the supersingular case. On the ordinary branch its entire coefficient is removed by an exact sum over the old marks. There is an exact algebraic cancellation $\sum_a u_a=0$. Define
$$
 \begin{aligned}
 U_1&=\sum_a u_a(q_a+H_1(a)),\\
 U_2&=\sum_a u_a(q_a^2+q_a H_1(a)+H_2(a)/2),\\
 U_3&=\sum_a u_a(q_a^3+q_a^2 H_1(a)+q_a H_2(a)/2+H_3(a)/6).
 \end{aligned}
$$
Then
$$
 \frac{\delta T_p}{6(p-1)!}
             \equiv -pU_1+p^2U_2-p^3U_3\pmod {p^4}.
 \tag{4}
$$
Formula (4) separates actual Frobenius quotients of fixed algebraic numbers from three explicitly truncated functions at the original fixed division coordinates. It involves one formal Abelian integral, independently of $p$. The opposite finite weights at the two reduction types both arise from that same primitive orbit.

## The three rational maps on the original curve

Let $H=E[2]$. Write $e_i,e_j,e_k$ for the three roots of $X^3+225$. Define the odd rational function
$$
 t_i(P)=\frac{-y}{(x-e_i)^2-(e_i-e_j)(e_i-e_k)} .
$$
The duplication formula gives
$$
 t_i(z)^2=\frac{1}{4(x(2z)-e_i)},\qquad
 t_i(z)=z+O(z^3),\qquad
 (t_i'(z))^2=(1+4(e_i-e_j)t_i^2)(1+4(e_i-e_k)t_i^2).
 \tag{5}
$$
For the last equation differentiate $x(2z)=e_i+1/(4t_i^2)$ and use the cubic equation at $2z$. The zero divisor of $t_i$ consists of the four points in $H$, all simple. Its poles are the four points mapping under multiplication by two to $(e_i,0)$, all simple. In particular $t_i:E\to\mathbf P^1$ has degree four. Translation by $T\in H$ multiplies $t_i$ by a sign $\varepsilon_i(T)$ since it fixes $t_i^2$. The sign character is nontrivial. A trivial character would give a function on $E/H$ with just one simple zero and one simple pole, impossible on a genus-one curve. The three characters are different. Multiplication by $\omega=(-1+\delta)/2$ cycles the three roots and has no fixed nontrivial character of $H$. The exact law is $t_{i'}(\omega P)=\omega t_i(P)$ when $e_{i'}=\omega e_i$. It follows either from the formula for $t_i$, or from its square and normalization at the origin.

Translation by $\ker\varepsilon_i$ and the involution $P\mapsto T-P$ for any $\varepsilon_i(T)=-1$ fix $t_i$. These four automorphisms form the entire group of the cover, by its degree. Translation by $T$ alone takes $t_i$ to $-t_i$. From (5) the actual local inverse in the additive coordinate is
$$
 z_i(t)=t\,\mathcal B(e_i t^2).
 \tag{6}
$$
Indeed the two factors on the right in (5) have product $1+12e_i t^2+48e_i^2t^4$. The differential normalization gives the positive unit constant in (2).

## Taking the complete original angular component

For an old point $B$ write
$$
 \mathcal Z_B(z)=\zeta(z+z_B)-\overline {z_B}/A_\Lambda,
 \qquad A_\Lambda=\operatorname{area}(\Lambda)/\pi .
$$
It is independent of the choice of the elliptic lift $z_B$, using the equianharmonic quasi-period relation. Under simultaneous rotation, $\mathcal Z_{vB}(vz)=v^{-1}\mathcal Z_B(z)$. Let $s=1$ on the split branch and $s=5$ on the inert branch. Use the coefficient $v^s=v^p$ to define, once for each branch,
$$
 G(z)=\frac16\sum_{v\in\mu_6}v^s\sum_{A\in\mathcal A}\mathcal Z_{vA}(z).
 \tag{7}
$$
The total polar weight is zero, hence this function is elliptic. It is defined over $M$. For example the addition formula writes $\mathcal Z_B(z)$ as $\zeta(z)+Z(B)+(y(z)-y(B))/(x(z)-x(B))$. The fixed mark value $Z(B)$ is algebraic by the old division-function formula. We have $G(vz)=v^{s-1}G(z)$ and $G$ is even. At degree $p-1$ the summands in (7) before their six-term average recover exactly the raw coefficient in (1), since $\zeta'=-x$ and $p=s\bmod 6$.

The full averaged function over the dyadic translations vanishes. To see the old character in this assertion, on writing every primitive mark as $vA$, the coefficient of that mark in (7) is $v^s/6$. Up to a common unit it is the corresponding power of the actual primitive character of $(\mathcal O_K/90)^\times$. On the factor $(\mathcal O_K/2)^\times=\mathbf F_4^\times$ it is a nontrivial cubic character. The same holds when the residues are conjugated. The three primitive dyadic labels have coefficient sum zero at each fixed odd label. The distribution identity
$$
 \sum_{T\in H}\mathcal Z_B(z+T)
        =2\mathcal Z_{2B}(2z)+\text{a constant independent of }B
$$
can be checked by taking the four completed zeta functions $Z(z+B+T)$. Their sum is $2Z(2z+2B)$ since the polar parts and quasi-period correction agree and oddness fixes the constant. Choosing different lifts of the four translations for $\mathcal Z_B$ changes only the displayed common constant. Consequently the sums over the three primitive dyadic labels vanish even when a constant elliptic function is allowed by rotation. This observation applies also to the opposite coefficients.

Put $G_i(z)=\tfrac14\sum_{T\in H}\varepsilon_i(T)G(z+T)$, so $G=\sum_iG_i$. The functions are rational, even, and translation by $T$ multiplies $G_i$ by $\varepsilon_i(T)$. In particular $G_i(z)\,dz$ is invariant under the four automorphisms of the cover $t_i$. It descends to a rational differential on $\mathbf P^1$. It has only simple poles, all at images of the old dyadic translates. It is regular over infinity since every pole of $t_i$ is above a nonzero two-torsion point under doubling, whereas every pole of $G_i$ has primitive odd component at $45$. In characteristic zero descent cannot hide a pole under pullback. Thus partial fractions give exactly
$$
              G_i(z)\,dz=\sum_{a} d_{i,a}\frac{dt_i}{t_i-a}.
 \tag{8}
$$
Here the sum is over all finite poles of the descended form. The scalar $d_{i,a}$ is the residue at any preimage, since the old labels are unramified under this degree-four cover. Every $d_{i,a}$ belongs to $K$. It is obtained by the real signs in the dyadic projector applied to the six original coefficients. There is no holomorphic differential on $\mathbf P^1$ to be added to (8).

For a precise count, at each primitive odd label the nontrivial dyadic additive transform of the multiplicative cubic character, extended by zero at zero, is nonzero. This is the finite-field Gauss sum over $\mathbf F_4$: its squared absolute value equals four, by elementary character orthogonality. All four translates of that label occur, their residues being related by the sign character. The odd labels are the units of $\mathcal O_K/45$ acting on the original primitive odd component. Their number is $3888/3=1296$. Thus there are $4\cdot1296$ simple polar points of $G_i(z)dz$. The fourfold deck action is free there, as a fixed point of $P\mapsto T-P$ would have $2P\in H$. There are $1296$ values $a$ in (8). All are nonzero. They occur in pairs $a,-a$ with residues $d_{i,-a}=-d_{i,a}$ by translation by a point with $\varepsilon_i=-1$. Choose one in each pair. The $648$ values
$$
                        X_a=e_i a^2=\frac{e_i}{4(x(2B)-e_i)}
$$
are consequently distinct, where $B$ is any preimage. Either choice of sign gives the same term in (3). The map $B\mapsto\omega B$ permutes the three sets of pencils, taking $(a,d_{i,a})$ to $(\omega a,\omega^s d_{i,a})$. This last factor is the weight of the differential in (7). In particular each set gives the same sum after multiplication by $a^{-p}$, including its argument $X_a$. We use any one $i$ in (3), and write $e=e_i$, $d_a=d_{i,a}$.

## Four integral digits

The raw coefficient is $\operatorname{Res}_O G(z)\,dz/z^p$. Substitute (6) and expand (8) at zero. For each $a$ the geometric series for $(t-a)^{-1}$ gives
$$
 \operatorname{Res}_{t=0}\frac{dt}{(t-a)t^p\mathcal B(e t^2)^p}
    =-a^{-p}[\mathcal B(X)^{-p}]_{\le b}(e a^2).
$$
The factor six comes from the three pencils and the two signs of $a$. This proves (3) with cut $b$ for either branch. On the ordinary branch, $G(0)=\sum_A Z(A)=0$ by the original central zero and $G(\omega z)=G(z)$. The three $G_i(0)$ are equal by rotation and sum to zero, hence each is zero. The coefficient of degree $b$ of any series placed in the bracket contributes a multiple of $e^b\sum_a d_a/a=-e^bG_i(0)/2$, because $2b=p-1$. It is thus removed in characteristic zero before reduction, giving exactly the stipulated cut $b_p=b-1$.

For integrality in (4), the coefficients of the square root in (2) are integral away from two. Up to degree $b-1$ each $2n+1$ is a unit at $p$. For $n=b$ on the supersingular branch the numerator of this possibly divided coefficient is divisible by $p$. Indeed $\nu$ written in the local coordinate $t_i$ is precisely $dt_i/(1+12e_i t_i^2+48 e_i^2t_i^4)^{1/2}$, and its Cartier image on the supersingular fiber is zero. The coefficient of $t_i^{p-1}dt_i$ thus vanishes on reduction, and $e_i^b$ is a unit. This proves the assertion even for the last divided coefficient. The coefficients of $L$ through the relevant degree $b_p$ are integral since $b_p<p$ and $\mathcal B(0)=1$. In this degree range no factorial in the exponential expansion of $\exp(-pL)$ is divisible by $p$. Reduction modulo $p^4$ therefore leaves precisely the terms of orders zero through three.

It remains to verify the exact cancellation in the stated field. For either branch apply $\sigma^{-1}|_K$ to just the coefficient $v^s$ in (7), and denote the resulting function by $G^\natural$. Its coefficient is $v$ in both cases: for a split prime the action on $K$ is the identity, and for an inert prime it is conjugation. Its average under $H$ is zero by the same three-label calculation. For each $i$ its descended differential has, at exactly the same points $a$, the transformed residues $\sigma^{-1}(d_{i,a})$. This operation acts only on the residue scalars from $K$, while the arguments of the functions and the geometric points $a$ remain in place. The dyadic signs are real, and (8) for this differential follows by the same deck invariance, including parity. Evaluating at the origin gives
$$
 -\sum_{i,a\ {\rm all}}\frac{\sigma^{-1}(d_{i,a})}{a}
   =G^\natural(0)
   =\frac16\sum_{v\in\mu_6}v\,v^{-1}\sum_{A\in\mathcal A}Z(A)=0.
$$
The last equality is the primitive weight-one value at the central zero of the curve, as in [the complete original rational trace formula](../notes/2026-12-09-two-rational-trace-formulas-for-the-first-noncentral-tests-of-the-curve-with-coefficient-225.md). Apply $\sigma$ to this equality. All six normalized copies give the same value because $\sigma(\omega)=\omega^s$. This proves $\sum_a d_a/\sigma(a)=0$ exactly, before reduction. Finally expand $a^{-p}=\sigma(a)^{-1}(1+p q_a)^{-1}$ through the same precision and multiply with the preceding exponential expansion. The result is (4).

The [holomorphic Selmer bounds for both reduction types](../notes/2026-12-09-one-coates-liang-sujatha-critical-value-at-both-reduction-types-of-the-curve-with-coefficient-225.md) apply to exactly (1). At inert primes they give $v_p(T_p)\ge2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$, hence $U_1=0\bmod p$. At precision four the test
$$
                   -U_1+pU_2-p^2U_3\ne0\bmod p^3 .
$$
gives vanishing of the usual $p$-primary group at an inert prime and finiteness at a split prime. It still contains the truncated values $H_j(a)$. The tangent normalization (6) also describes why replacing these by ordinary logarithms evaluated at the marked point would lose information. At every fixed prime-to-$p$ torsion preimage $B$, the global $p$-adic group logarithm of $B$ is zero. On its residue disk, writing $P=B+z$ in the local additive coordinate, $t_i(P)=a+t_i'(B)z+O(z^2)$, with $t_i'(B)\ne0$. The quotient $\log_E(P)/t_i(P)$ therefore has a simple zero there. Relative to the parameter $t_i(P)-a$, its first coefficient is $1/(a t_i'(B))$. Under multiplication by a nonzero integer $m$ prime to the old level the map between these two parameters has derivative $m\,t_i'([m]B)/t_i'(B)$. Substituting these values in $\log_E([m]P)=m\log_E(P)$ gives the same elementary first-coefficient identity at both ends, including $m=-p$. This regularization does not evaluate the finite Taylor truncations in (4). Establishing the test for infinitely many primes requires a further arithmetic comparison or a noncancellation estimate.