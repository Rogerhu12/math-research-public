# Two fixed horizontal CM packets detect the original first coefficient on the proper Jacobian

**已证明。** 在原研究射线上再要求 $\chi_{-11}(p)=-1$，可用判别式 $-55$ 的固定最大阶属包及真实四分之一平移，在 $\mathbf F_{q^2}$ 上构造 $\ker N^2$ 内的 Tate 检验点。其 $N$ 倍在原 $-7$ 包上的读数对每个充分大的研究素数均为本原 $p$ 次单位根。它本身在完整 $-959$ 属包上的读数，以这个本原单位根为底，离散对数恰为 $4H'(0)$。评值只需固定数目的水平 CM 标和一条实际曲线上的有理 Miller 函数；这些标的剩余域范数全部保留。已证明的本原性属于分母。分子在无穷多个 $p$ 非平凡仍是原问题。

Keep $X=X_0(32)$ with origin the cusp at infinity, $J=\operatorname{Jac}X_0(32p^3)$, the characteristic-$p$ good primary projector $e$, positive middle reversal $e_+$, the two middle vertices $\delta_1,\delta_2$, $d_+=\delta_1^*+\delta_2^*$, and the actual reciprocal-slope operators $S,N$ of [the divided graph](R1082-the-divided-weight-four-graph-on-the-three-edge-jacobian.md). We use $N=N_0$ there and reserve subscripts $t$ for a test point of $J[p]$. The original points are $P=e e_+(1-c)Y_7$ and $P_D=e e_+Y_D^\eta$ for $D=\mathbf Q(\sqrt{-959})$, $\eta=\chi_{-7}$, as in [the full integral Heegner ratio](R1082-an-integral-heegner-square-root-of-the-three-edge-winding-ratio.md). Its relation is $S\kappa(P_D)=H'(0)NS\kappa(P)$ modulo $p$, with $t_p/p=-2(m_D/m_7)H'(0)$. The projectors on points mean their actions on the completed Mordell–Weil group or on its Kummer image. All uses of $e$ on torsion are integral mod $p$. The good scalar Hecke and reversal projectors are self-adjoint for the Jacobian Weil pairing, as are $S,N$.

### A fixed genus point with opposite horizontal pushforwards

Put $L=\mathbf Q(\sqrt{-55})$. Its fundamental discriminant is $5\cdot(-11)$, so the unramified genus character on $\mathrm{Pic}(\mathcal O_L)$ is $\gamma_5=\chi_5\circ N=\chi_{-11}\circ N$. The genus field is $G=\mathbf Q(\sqrt5,\sqrt{-11})$. The prime $2$ splits in $L$. Choose one horizontal $32$ flag, and sum the maximal-order level-$32$ CM points over the whole class group with weight $\gamma_5$. Denote this degree-zero divisor by $A$. It is defined over $G$, and its class is nontorsion.

Here are separate exact inputs for the last claim. With $E_d:y^2=x^3-d^2x$, the conductor of $E_5$ is $32\cdot25=800$ by the primitive coprime quadratic twist formula. The root number equals $-\!1$, since the level-$32$ form has sign $+1$ and $\chi_5(-32)=-1$. Equivalently the original weight-two form is $\eta(4z)^2\eta(8z)^2$, with $W_{32}=-1$. Set $b=2\pi/\sqrt{800}$, so $11/50<b<1/4$. Splitting the completed Mellin integral at its functional-equation fixed point, differentiating at the center and using $L(E_5,1)=0$ gives
$$
 L'(E_5,1)=2\sum_{n\ge1}\frac{a_n(E_5)}n E_1(bn),
 \qquad E_1(y)=\int_y^\infty e^{-u}\frac{du}{u}.
$$
Indeed the integral on the upper half contains $\log(t)e^{-bnt}dt$ for $t\ge1$ and integration by parts produces $E_1(bn)/(bn)$. The even coefficients vanish since $2^2$ divides the conductor. The coefficients at $3,5,7$ vanish by Gaussian inertness at $3,7$ and new bad reduction at $5$. The first term is $E_1(b)>e^{-1}\log 4>4/9$. For all $n$, $|a_n|/n\le d(n)/\sqrt n\le2$. The entire remaining sum before its factor two has absolute value at most
$$
  \frac{2e^{-9b}}{9b(1-e^{-2b})}<
  \frac{100}{99}\frac{3}{7}<\frac49 .
$$
Here $e^{99/50}>7$ and $e^{11/25}>3/2$, for instance by the elementary exponential series. Thus $L'(E_5,1)>0$ without a floating-point rank determination. Next, for $n=11$ the counts of $2x^2+y^2+32z^2=n$ and $2x^2+y^2+8z^2=n$ are $4,12$. At $z=0$ the four choices have $|x|=1,|y|=3$, and at $|z|=1$ the second form gives eight further choices. Thus Tunnell's coefficient is $4-12/2=-2$, and his Theorem 3 gives $L(E_{11},1)\ne0$. The quadratic twists by $-11$ and by $11$ have the same displayed rational elliptic curve. See [Tunnell, Inventiones 72 (1983), pp. 325 and 328–331](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf).

The genus $L$-function is the product $L(E_5,s)L(E_{11},s)$ by induction of the genus character. The level-$32$ Heegner hypothesis, the full ideal-class sum, and Gross–Zagier I (6.3) give positive canonical height of the class of $A$. Both factors use the actual $X$, which is rationally isogenous to $E_1$. Under $\operatorname{Gal}(G/\mathbf Q)$ the class can only have characters $\chi_5,\chi_{-11}$ because its restriction to $\operatorname{Gal}(G/L)$ has character $\gamma_5$. Its $\chi_{-11}$-part is torsion by the analytic-rank-zero theorem for $E_{11}$. Choose the **unnormalized** rational character sum $C_5=\sum_{\sigma\in\operatorname{Gal}(G/\mathbf Q)}\chi_5(\sigma)\sigma$ and put $P_5=[C_5 A]\in X(\mathbf Q(\sqrt5))^{\chi_5}$. This is a fixed nontorsion point. No power of a varying prime was divided out. See [Gross–Zagier, I (6.3)–(6.4)](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01388809/fulltext.pdf).

Use the original progression $p\equiv67\bmod168$, $\chi_{137}(p)=1$, $\chi_5(p)=-1$, and add $\chi_{-11}(p)=-1$. This last choice is independent by CRT at $11$. The prime $p$ now splits in $L$, with $\gamma_5(\mathfrak p)=-1$ at either prime above $p$. Extend every level-$32$ CM flag along the chosen horizontal apartment to a level-$32p^3$ CM path. Index the full sum by its first **middle** vertex, so the first middle degeneracy gives $A$ and the second gives $-A$ by the horizontal ideal permutation. Apply $C_5$ to this full sum; call the resulting divisor $D_5$. Then the two middle pushforwards of $D_5$ as divisor classes are exactly $P_5,-P_5$. The two signed orbits and the $32$ marking are part of this convention.

Take $\beta:z\mapsto z+1/4$ on $X_0(32p^3)$. This matrix normalizes the level group: for any element with lower left entry divisible by $32p^3$, the diagonal entries agree modulo $4$, and the conjugated upper right entry is integral. The inverse has the same property. It fixes infinity and is defined over $\mathbf Q(i)$ by its $q$-expansion action. On the base elliptic Jacobian it is $[i]$, with $[i]^*\omega=i\omega$, since the nonzero Fourier terms of the normalized level-$32$ form have index $1\bmod4$. The two middle degeneracies are $z\mapsto pz,p^2z$ in the usual analytic chart. Consequently they transport $\beta$ to $\beta^p,\beta^{p^2}$ on $X$, respectively. There is therefore an exact identity
$$
        (\delta_{1*}+\delta_{2*})\,e e_+\beta_*D_5=-2[i]P_5 .
                                                        \tag{1}
$$
Indeed positive reversal leaves the sum of the two middle maps unchanged and the good primary projector acts identically on the resulting old factor. This calculation does not replace a horizontal point by an arbitrarily chosen extension. The matrix of $\beta$ up to rational scalar is integral of determinant $16$; on the underlying CM elliptic curve this can change the order at $2$. The map on the complete modular curve is the specified automorphism with the actual changed marking. It preserves the horizontal $p^3$ group via a prime-to-$p$ isogeny. If the [short-Hecke separation bound](R1082-short-hecke-separation-of-the-two-horizontal-cm-packets.md) is used on its output, that fixed degree $16$ must be included.

### Simultaneous finite Kummer tests and the two complete periods

Use the degree-two residue field $k=\mathbf F_{q^2}$ at the auxiliary primes of [the physical two-sign order](R1082-weight-four-two-sign-order-and-the-auxiliary-miller-ray.md) with $\tau=0$. We can require in addition $\chi_5(q)=-1$, $\mathrm{Fr}_q^2=1$ on **all** of $eJ[p]$, and
$$
      v=\kappa_p(P_-)(\mathrm{Fr}_q^2)\ne0,\qquad
      u=\kappa_p(P_5)(\mathrm{Fr}_q^2)\ne0,\qquad
      P_-=x-\bar x .
$$
Here $P_-$ is the fixed primitive negative-seven CM point of the original proof. Both $u,v$ lie in the same minus line of the rational Frobenius on $V=X[p]$. Indeed $\chi_5(q)=\chi_{-7}(q)=-1$, and untwisting the two rational Kummer cocycles gives $F_q u=-u,F_qv=-v$ when evaluated on $F_q^2$. The mod-$p$ eigenvalues of $F_q$ on $X[p]$ are $1,-1$.

We give the field checks. Enlarge the old prime-to-$p$ base $A_0$ by $\sqrt5$; the new quadratic sign at $q$ is free because the former fields are unramified at $5$. In particular the ray hypotheses at the old primes $2,7,11,53,73,137$ may all be retained. Over this base the extension cut out by $eJ[p]$ is a $p$-extension, since every composition factor is $X[p]$. Take the prime-to-$p$ part of a common lift of the prescribed Frobenius of $A_0(\sqrt5)$ in this extension and the full reference/physical torsion fields. Its square is one on $eJ[p]$: the square acts trivially on all the composition factors and thus has $p$-power order there. The same choice gives the required reference splittings and $\tau=0$ modulo the prescribed power $p^a$. At the Gaussian scalar $-1$ in the inertia at the study prime the same prime-to-$p$ lift acts by an actual scalar on $eJ[p]$, since its order is two and all composition factors have sign $-1$. It acts by scalars also on the original reference and physical matrix modules. The old proof separating Kummer translations from all matrix kernels therefore remains valid. For $P_5,P_-$ and the old point on $E_{137}$ the three first-division translation modules are $V\chi_5,V\chi_{-7},V\chi_{137}$. They are irreducible and pairwise nonisomorphic: they differ at one of $5,7,137$, where $X[p]$ is unramified. Each field over the prime-to-$p$ base has the entire translation module for sufficiently large $p$ by the fixed nontorsion point and injective restriction. The translation subgroup in their direct sum surjects onto each, hence is the full sum by pairwise inequivalence. Thus one may prescribe a nonzero Frobenius class in each of the relevant one-dimensional cokernels, for all three points simultaneously. Over the unramified quadratic local field the resulting values for the two negative points are still nonzero since $2$ is a unit. At $7$ the first-division fields of these points are unramified after the tame base: on the good reduction of $X$ multiplication by $p$ is étale there. The new geometric matrix field for $J$ is unramified there as well. The independent original $7$-inertia giving the nonpower Gaussian residue, and the fixed-$p$ exclusions of torsion-translate coincidences, may consequently be retained. Chebotarev yields infinitely many $q$ for each such sufficiently large $p$.

Over $k$ define $T=\kappa_p(e e_+\beta_*D_5)(\mathrm{Fr}_q^2)\in e e_+J[p]$. The point and its Kummer value are defined over $k$ by the sign descent and by $i\in k$. This assertion is about the full signed divisor and does not require individual CM parents to be $k$-rational. From (1), $d_+^\vee T=-2[i]u$. Put $U=ST$, so $U$ belongs to the actual length-two submodule $\ker(N^2)$ by $N^2S=0$ and the image of $S$ in the full endpoint kernel. To fix all orientations of the finite pairings use on a smooth curve the divisor convention $e_p(T_1,T_2)=f_1(D_2)/f_2(D_1)$ for moved degree-zero divisors with $\operatorname{div} f_j=pD_j$. It gives the reduced finite Tate pairing
$$
       [U,D]_k=f_U(D)^{(q^2-1)/p}
                 =e_p^J\big(U,\kappa_p(D)(\mathrm{Fr}_q^2)\big).
                                                        \tag{2}
$$
For example choose a moved divisor $B$ representing a $p$-division of $D$ and $g$ with $\operatorname{div}(g)=pB-D$. Reciprocity gives $f_U(D)=(f_U(B)/g(D_U))^p$; taking the Frobenius ratio of this root gives exactly the displayed Weil pairing. A $k$-rational divisor representative $D_U$ avoiding the finitely many evaluation points exists by using the rational cusp and moving divisors; the corresponding $f_U$ can be taken over $k$ by Hilbert 90. For a nonrational closed point, $f_U(D)$ uses the field norm from its residue field with its actual multiplicity.

Let $D_*=4Y_D^\eta$, an integral complete fixed-discriminant degree-zero divisor, and let $D_-= (1-c)Y_7$. In (2) one may evaluate the raw $D_*,D_-$ since the two torsion arguments already lie in $e e_+$. Define
$$
            \Lambda=[U,D_*]_k,\qquad
            \Lambda_0=[NU,D_-]_k .
$$
Using $NS=-\Pi^*\Pi_*$ and the unit middle old Gram, the element $\Pi_*T$ in the positive localization of $J_0(32p)[p]$ is $(\pi_1^*+\pi_2^*)d_+^\vee T/(2(p+1))$. The pullback of this sum to the full three-edge curve is $d_+$. Therefore
$$
 NU=-\frac{d_+d_+^\vee T}{2(p+1)}
       =\frac{d_+[i]u}{p+1},\qquad
 \Lambda_0=e_p^X([i]u,v)^{\,2/(p+1)}.                 \tag{3}
$$
The last equality uses $d_+^\vee\kappa_p(P)(\mathrm{Fr}_q^2)=2v$. Since $q$ is inert in $\mathbf Q(i)$, $[i]u$ lies in the plus line and $v$ lies in the minus line. On $X[p]$ they are a basis, so $\Lambda_0$ has exact order $p$. In particular $U$ has genuinely nonzero $N$-image. The exact full correspondence $SN=NS$ is self-adjoint. Apply the original relation $S\kappa(P_D)=H'(0)NS\kappa(P)$ to (2), both over $k$ and with $T$ as first Weil argument. This proves
$$
 \boxed{\quad \Lambda=\Lambda_0^{\,4H'(0)}
   =e_p^X([i]u,v)^{-\,4(t_p/p)m_7/(m_D(p+1))} .\quad} \tag{4}
$$
The normalized exponent in the first equality uses both complete sign conventions. Reversing the common Weil convention inverts both $\Lambda,\Lambda_0$. The numerator is unchanged if $U$ is replaced by another vector in this same length-two submodule having the identical $N$-image: their difference lies in the old $d_+V$, and the two middle pushforwards of $D_*$ are fixed prime-to-$p$ torsion on the completed group. This proves independence of a lift without erasing the nontrivial extension.

The numerator uses one rational function and at most $4h_D$ actual geometric horizontal CM arguments, with the class-group weights, sign projector and all residue norms. Formula (3) gives, on the same curve and with the same full $-55$ input, an unconditionally primitive comparison period for the complete $-7$ divisor. Equation (4) reduces the desired first nonzero digit to a specific ratio of complete geometric periods. None of the auxiliary nonpower choices or the nontrivial lower period by itself gives $\Lambda\ne1$ for infinitely many $p$.
