# The second angular coefficient of a single quartic Katz measure on the original split ray

**2026-12-01 勘正。** 原版本把分裂局部计算用于惰性的固定参考素数 $5$，所得 $15/(2q)$ 应为 $5/q$；$r$ 与 $5r$ 的对应固定因子应为 $5$。下面用真实环类质量和 Cai–Shu–Tian 的局部公式给出完整计算。所有估值判据以及后续使用同一 $U_q,U_r$ 的恒等式保持；特别是 $U_r/\operatorname{aug}U_q=q[q]^2$ 中这个固定改正完全约去。


**已证明。** 固定 $K=\mathbf Q(\sqrt{-7})$、原秩二曲线 $E_{137}$ 及允许的研究素数 $p$。对实际分裂辅助射线的任何深度 $m=p^a$，一个四次 CM 域的整 Katz 测度有一个必要的二阶消失同余，其精度只损失固定导子 $685$ 的一个非零椭圆对数平方的估值。下文给出完整群环等式、平凡角色的处理和真标记的局部因子。未证明该二阶系数在所需精度非零。

Use $I=\mathbf Q(i)$, $F=\mathbf Q(\sqrt7)$ and $H=KI=FI$. Let $f$ be the actual weight-two normalized form of $X_0(32)$ and $\psi$ the ideal-valued primary Gaussian character giving $f$. Keep $r=137$, $\gamma=\chi_{137}\circ N_{K/\mathbf Q}$, and $\delta_5=\chi_5\circ N_{K/\mathbf Q}$. The fixed study prime $p>137$ satisfies $p\equiv7\bmod8$, splits in $K$, and has $\chi_{137}(p)=-1$. Take the genuine single-prime ray and its anticyclotomic order-$m$ quotient $C=\langle Z\rangle$ of the [split regular-prime theorem](R1082-a-split-regular-ring-prime-and-two-single-prime-theta-characters-for-the-class-number-one-input.md). Thus $q$ splits in $K$, is inert in $I$, has $\chi_{137}(q)=-1$, and $p^a\Vert q-1$. We impose the same Artin-digit prescription at the two study places. There is no division by the prime-to-$p$ Hall subgroup. Omit the finitely many auxiliary primes at which a chosen different, polarization ideal or level frame is not a unit. Let $\mathcal O$ contain the necessary unramified $p$-adic coefficients, local additive roots of unity of order prime to $p$, and the coordinates of the completed oriented CM points. We may extend it inside the ring of integers of $\mathbf C_p$. Valuations are normalized by $v_p(p)=1$.

## Two primitive packets at each classical weight

Orient the embedding of $K$ as for the ordinary CM differential in the Bertolini–Darmon–Prasanna formula. On ideals of $K$ put
$$
 \chi_{j,\epsilon}=\mathbf N_K\,\Lambda_{j+1}\epsilon,\qquad
 \Lambda_{j+1}((z))=(z/\bar z)^{j+1}.
$$
Use $\epsilon=\gamma\eta$ at $c=rq$, where $\eta$ ranges over all nontrivial characters of $C$ in the chosen Artin convention, and $\epsilon_0=\gamma\delta_5$ at $c_0=5r$. In particular the primitive local conductor at $q$ is one for every nontrivial character, including those of order strictly smaller than $m$. These characters of type $(2+j,-j)$ satisfy the central condition for $f$. Both $c$ and $|D_K|$ are odd, $2$ splits, and $(32,7c)=1$. All the finite local sign conditions in BDP §4.1 therefore hold. Write
$$
 \lambda_{j,\epsilon}=(\psi\circ N_{H/I})
                       (\chi_{j,\epsilon}^{-1}\circ N_{H/K}).
$$
Automorphic induction and restriction of the two-dimensional Gaussian parameter give
$$
 L(f/K,\chi_{j,\epsilon}^{-1},0)=L_H(0,\lambda_{j,\epsilon})
$$
with the primitive factors, including the conductors. Indeed restriction of $\operatorname{Ind}_I^{\mathbf Q}\psi$ to $K$ is $\operatorname{Ind}_H^K(\psi\circ N_{H/I})$, and twisting before induction by the pullback of $\chi^{-1}$ gives the formula place by place.

The two archimedean embeddings over the chosen complex embedding of $K$ form the ordinary type $\Sigma$ of $H/F$. Its two embeddings induce the **same** prime $\mathfrak P$ of $H$ above $p$, of residue degree two. There is exactly one prime of $F$ above $p$, split in $H$, so the p-Euler product below is taken once at this pair of places. In the idelic infinity-type convention of Hida–Tilouine, $\lambda$ has type $\Sigma+d(1-c_H)$ with the two entries of $d$ equal to $j,j+1$ in the appropriate order. This follows from the two extensions of the chosen $K$ embedding, one over each Gaussian embedding. For $j\ge0$ the character is critical in their Theorem II with $m_0=1$. Its dual $\lambda^*(x)=\lambda(x^{c_H})^{-1}|x|_H$ equals $\lambda$, since on ideals the product $\lambda\lambda^{c_H}$ is inverse norm. Also
$$
 \lambda(\bar{\mathfrak P})
    =\psi((p))\,\chi_{j,\epsilon}(\bar{\mathfrak p})^{-2}
    =-p\,\chi_{j,\epsilon}(\bar{\mathfrak p})^{-2}.
$$
Here $N_{H/I}\bar{\mathfrak P}=(p)$ and $N_{H/K}\bar{\mathfrak P}=\bar{\mathfrak p}^2$. The Gaussian primary generator of $(p)$ is $-p$. Thus the two Katz factors $(1-\lambda(\bar{\mathfrak P}))(1-{\rm N}(\mathfrak P)^{-1}\lambda(\mathfrak P)^{-1})$ are **exactly**
$$
 (1+p\,\chi_{j,\epsilon}(\bar{\mathfrak p})^{-2})^2,
$$
as in BDP (5.2.3), with $a_p(f)=0$. The archimedean gamma factor on both sides is $\Gamma(j+1)\Gamma(j+2)$. No CM type induced by $I$ was used. The two conjugate-place factors in this ideal convention are also displayed explicitly in [Büyükboduk–Sakamoto, (16)](https://arxiv.org/pdf/2006.02264). [Hida–Tilouine, (0.2), (0.3), (0.8)–(0.10), Theorem II and §4](https://www.numdam.org/item/10.24033/asens.1671.pdf). [Bertolini–Darmon–Prasanna, Duke Math. J. 162 (2013), Theorems 4.6, 5.4, 5.7, 5.9, 5.13](https://dept.math.lsa.umich.edu/~kartikp/research/BDP1.pdf).

## The complete integral Katz outputs and their tame factors

Use the Katz measure in the interpolation normalization of Hara–Ochiai, Kyoto J. Math. 58 (2018), §2.3.2 and Theorem 2.19, or Büyükboduk–Sakamoto (16). In particular, the factor denoted by $W_p$ in the interpolation formula is the product over the study places in $\Sigma_p$. The local tame Gauss sums in a Fourier-transformed version of the measure are addressed below. [Hara–Ochiai, Theorem 2.19 and Remark 2.20](https://doi.org/10.1215/21562261-2017-0018).

For each of $c,c_0$ use this measure at the actual tame conductor of the indicated $\lambda$, and identical $H/F$, $\Sigma$, polarization, and period data. Its boundary value on the moving group ring, denoted $\mathcal K_q\in\mathcal O[C]$, is obtained by twisting integration with the continuous avatar of $\lambda_{-1,\gamma}$ and pushing forward along the ring digit on $N_{H/K}$ with the inverse sign in $\lambda$. Thus its $\eta$-specialization integrates the avatar of $\lambda_{-1,\gamma\eta}$. Its value also at the trivial character is determined by this one measure. Define $K_0\in\mathcal O$ by integrating the avatar of $\lambda_{-1,\epsilon_0}$ at the fixed conductor. These definitions are valid outside the classical critical region by integration of continuous characters.

We check the tame conductors and the effect of a change to a Fourier-transformed test function. $H/F$ is unramified at every finite place since $D_H=(-4)(-7)(28)=28^2=D_F^2$. The Gaussian conductor at 2 is pulled back on the two split factors over $F$ (2 splits in $K$), with the same local exponent three as the primary Gaussian character. The character $\gamma$ is ramified at all four places over $137$ since $137$ splits in $K$ and $I$; at each the exponent is one. There is no tame conductor at 7. At $5$ in the reference, and $q$ in the moving packet, the prime is inert in $F$ and splits in $H/F$. In the reference there are two ramified quadratic unit characters over $5$, via residue norm from $\mathbf F_{25}$. At $q$ each ramified unit character is the pullback of the order-$p$-power character of $\mathbf F_q^\times$ via residue norm $\mathbf F_{q^2}^\times\to\mathbf F_q^\times$. All these exponents are one. In each conjugate pair choose one member for $\mathfrak F$ and the conjugate for $\mathfrak F^c$ in HT. The exponents on both members agree. Fix the same orientations at unchanged places. For primitive tests the removed tame Euler factors at these conductors are all one in the primitive-L convention of Theorem II.

For clarity one can instead convolve the test by the following explicit tame Gauss factor $G_q(Z)\in\mathcal O[C]^\times$ (distinct from the modular form of that name). This describes a possible alternate array. The group-ring measure $\mathcal K_q$ defined above uses (16) as it stands and is not convolved. At each chosen $\mathfrak R\mid\mathfrak F$ use exactly the local sum $G(2\delta,\lambda_{\mathfrak R})$ in HT (0.8),(0.10), with the conductor exponent of the primitive moving packet held fixed. In particular for exponent $e$ its uniformizer multiplier is $\lambda(\varpi^{-e})$, and the sum uses $\lambda(u)$ times the additive character at $u\varpi^{-e}(2\delta)^{-1}$, for units $u$ modulo $\varpi^e$. Choose the allowed local different component as in HT at conductor places. Replace each angular character value in that formula by the corresponding group element, specialize all other characters at $j=-1$, and take the product. The same prescription at $c_0$ gives the scalar $G_0\in\mathcal O^\times$. At an unchanged conductor place the moving angular character is unramified, so only the uniformizer multiplier varies. The other local primitive Gauss sums are $p$-units: multiplying a primitive Gauss sum by its inverse-character sum with opposite additive sign gives the residue cardinality to the conductor exponent. At $q$, up to the stated unit/group uniformizer factor and change of additive unit, the exact new sum is
$$
 \sum_{t\in\mathbf F_{q^2}^{\times}}
       Z^{\pm d_{\mathfrak l}(N_{\mathbf F_{q^2}/\mathbf F_q}t)}
       e_q({\rm Tr}_{\mathbf F_{q^2}/\mathbf F_q}(ut)),\qquad u\ne0 .
$$
Its augmentation is $-1$, since the additive character is nontrivial. It is a unit in the entire group ring, whose reduction is local at $Z-1$. In particular no Fourier inversion divided by $m$ is required. The value assigned by this polynomial at $Z=1$ uses exponent one at $q$ even though the corresponding unramified local character has actual conductor zero. We only use the interpolation formula at nontrivial angles. The unramified study factors have $W_p=1$ using $p$-unit different data. The fixed conductor assumptions of HT Theorem II are fulfilled for both primitive packets. For raw local Gauss conventions differing by an additive unit or inverse Artin convention, use the corresponding unit/group translation in this construction. A convolution at each of the two conductors would multiply the right side of (1) by the ratio of those convolutions. The tame factor in the functional equation of HT Theorem II is a separate formula and is not an interpolation factor in the chosen normalization.

## Comparison before and after passage to the boundary

Write $B_{j,c}(\eta)$ for BDP's squared $p$-adically normalized $p$-depleted period at this conductor with one oriented $32$-flag, and $B_{j,c_0}$ for the fixed conductor analogue. Let $K_{j,c}(\eta),K_{j,c_0}$ be the corresponding HT integrals. For $\eta\ne1$ compare the two interpolation identities by **cross multiplication**. The $H$ periods, the powers of $2i,\pi$, $\operatorname{Im}(\delta)$, the archimedean gamma factors, the unit index and $D_F$ on the HT side all cancel between its two tests. The BDP archimedean constants and the common parent periods cancel between its own tests. The $p$-Euler factors for each individual character agree as just computed. Therefore
$$
 B_{j,c_0}K_{j,c}(\eta)
 = K_{j,c_0}B_{j,c}(\eta)\,
   \frac{\mathcal D_{j,c_0}}{\mathcal D_{j,c}(\eta)}.                 \tag{1}
$$
Here $\mathcal D$ includes the conductor-dependent part of BDP's real factor, its phase $w(f,\chi)^{-1}$ from (5.1.11), and the conductor scaling of its periods. Formula (1) remains true when either central value vanishes. It only divides by local constants, never by a central value or a Katz value.

For the unaveraged proper ring-class sum used here, the real conductor factor before the phase is
$$
                    c\,{\rm vol}(\mathcal O_c)^{-(2+2j)}.
$$
At a prime $v$ unramified in $K$ and good for $f$, put $\varepsilon=\chi_K(v)$. On the Bruhat–Tits tree the descending vertex has intersection order $\mathbb Z_v+v\mathcal O_{K,v}$. The compact torus modulo its stabilizer has order $h=v-\varepsilon$. For $\varepsilon=-1$ it permutes all $v+1$ neighbors of its fixed vertex. For $\varepsilon=1$ it permutes the $v-1$ neighbors off the split apartment at the designated vertex. The nonzero valuation translates in the latter case give zero against the primitive unit character since the distance there is constant on the unit orbit. With compact torus volume one the unnormalized integral is $(1-\Phi(2))/h$, where $\Phi$ is the spherical matrix coefficient with $\Phi(0)=1$. The stabilizing coset has distance zero, the others have distance two, and the character sum over all $h$ cosets is zero.

For completeness, write $a_v$ for the weight-two Hecke eigenvalue. The tree relation gives $\Phi(2)=(a_v^2-v-1)/(v(v+1))$. Put $D_v=(v+1)^2-a_v^2$. Then the raw toric integral is $D_v/(v(v+1)(v-\varepsilon))$, while the normalizing product $L_v(1,\chi_K)L_v(1,\mathrm{Ad}f)/\zeta_v(2)$ is $v^2(v+1)/((v-\varepsilon)D_v)$. The ramified primitive toric character has local Rankin factor $1$. Their product is therefore exactly $v/(v-\varepsilon)^2$.

In the normalization of Cai–Shu–Tian the resulting local Waldspurger factor is $L_v(1,\chi_K)^2/v=v/(v-\varepsilon)^2$. The factor for the unaveraged period square is therefore $h^2\cdot v/(v-\varepsilon)^2=v$. The two factors of $h$ convert the two torus integrals to sums on the proper Picard torsor. Every order here has units $\{\pm1\}$. The global factor also follows from the $\sqrt{|D_K|c^2}$ denominator when the central value is expressed in terms of the unaveraged period square in Theorem 1.8. At fixed classical weight the archimedean test, raised vector, elliptic level and self-pairing are fixed between conductors. BDP §4.6.2 uses the split coordinates $(t,a/t)$ in evaluating the local norm fiber. At $5$ the separate nonsplit calculation uses all six descending lines. The moving prime contributes $q$ and the fixed inert prime contributes $5$. [Cai–Shu–Tian, Theorem 1.8 and Proposition 3.12](https://arxiv.org/pdf/1408.1733). [BDP, §4.6.2, pp. 1119–1121](https://sites.lsa.umich.edu/kartikp/wp-content/uploads/sites/1326/2024/07/BDP1.pdf).

For the periods one can take $\mathbf C/\mathcal O_K\to\mathbf C/\mathcal O_c$ to be multiplication by $c$ on the complex coordinate. Transport the marked differential and ordinary formal-group identification by this prime-to-$p$ isogeny as in BDP (5.1.1),(5.1.16),(5.2.2). The complex differential coefficient changes by $c^{-1}$ and the $p$-adic period of these transported data is the same. By BDP Theorem 5.5 and (5.2.3), the squared period factor in $\mathcal D_{j,c}$ is $(\Omega_{p,c}/\Omega_{\infty,c})^{2(k+2j)}$. Consequently its contribution to $\mathcal D_{j,c_0}/\mathcal D_{j,c}$ is $(c_0/c)^{4(j+1)}$ for $k=2$. The separate contribution of the covolumes to that same ratio is $({\rm vol}(\mathcal O_c)/{\rm vol}(\mathcal O_{c_0}))^{2(j+1)}$. Both factors tend to one along the progression below.

In the phase (5.1.11) choose $\mathfrak b\mathcal N_c=(b_N)$, prime to $cp$ for $\mathfrak b$ apart from the prescribed $32$-data, and use the same diamond convention throughout. On the weight progression the powers of $b_N$ and $-32$ tend to one; the remaining value of $w$ is $w_f\epsilon(\mathfrak b)$ with $\mathfrak b$ in the inverse class of $\mathcal N_c$. Its angle is a group monomial; at the fixed $137$-mark $\gamma(\mathcal N)=\chi_{137}(32)=1$. At the reference $\gamma\delta_5(\mathcal N)=\chi_5(32)=-1$. Hence the limiting factor $\mathcal D_{-1,c_0}/\mathcal D_{-1,c}$ in (1) is
$$
 \frac{5}{q}\,
       \frac{w(f,\mathbf N\,\gamma\eta)}
            {w(f,\mathbf N\,\gamma\delta_5)} ,
                                                                    \tag{2}
$$
where in (2) the phase means precisely the finite limiting phase just described. In particular (2) is an explicitly prescribed $p$-unit times a single group element. Transporting a class origin on either side contributes its true Artin monomial with the matching sign. One can alternatively retain the phase as the quotient of the finite expressions (5.1.11). This also covers the opposite ordering of the two primes above 2.

To pass to $j=-1$ take $2(j+1)=(p^2-1)p^n$ and let $n$ tend to infinity for the fixed finite $q$. The algebraic factors at each tame place are values of fixed roots of unity and powers of $p$-units in $K$ in the varying $\chi$-part. The chosen progression kills their residual weight characters. Any finite Fourier normalization, if applied separately, would specialize to its explicit integral group-ring unit above. Both genuinely normalized $p$-adic functions are continuous. No individual complex $L$-value or archimedean factorial is specialized at $j=-1$.

Let $A_q\in\mathcal O[C]$ be the elliptic one-flag log array at conductor $rq$ including its boundary $p$-depletion, and write $B_0$ for the reference elliptic log square including depletion. More explicitly the coefficient array before depletion sums $\gamma(\mathfrak a)\log_\omega\varphi(P_{\mathfrak a})$ over **all** ideal classes above that digit, including the $136$ marks and every prime-to-$p$ lift. Fix one integral invariant differential and the same modular parametrization $\varphi:X_0(32)\to E_1$ as for the reference; a fixed nonzero Manin or isogeny normalization cancels in (1). Choose the inverse labels if evaluating the array against $\eta^{-1}$. The depletion operator on the array is $1+p^{-1}[\bar{\mathfrak p}]^{\mp 2}$ because $\gamma(\bar{\mathfrak p})^2=1$. The same scalar on the reference is $1+1/p$. The values of every raw logarithm belong to $p\mathcal O$: the ring fields are unramified at $p$, the elliptic reduction is supersingular with no geometric $p$-torsion, and the logarithm of its integral formal point lattice is in $p\mathcal O$. This also proves integrality after the displayed depletion uniformly in $q$. BDP Theorem 5.13 with $k=2,j=-1$ gives precisely $B_{-1,c}(\eta)=\eta(A_q)^2$ and $B_0=((1+1/p)\log_\omega Y_{685})^2$. The [complete genus point at fixed conductor $685$](R1082-two-nonzero-fixed-genus-periods-with-the-original-upper-theta-character.md) is nontorsion. Hence $v_p(B_0)$ is finite, with no dependence on $q$.

Let $U_q\in\mathcal O[C]^\times$ be (2), with the same Artin convention in its group monomial. This is the factor for the Katz array as defined using the cited interpolation normalization. We have proved the **integral** identity
$$
 (Z-1)B_0\,\mathcal K_q=(Z-1)K_0\,U_q A_q^2
                      \qquad\hbox{in }\mathcal O[C].                \tag{3}
$$
Indeed (1) at the boundary holds on every nontrivial character. Over a splitting field characters separate all coordinates of the semisimple group algebra; multiplying by $Z-1$ also kills the trivial character. Both sides of (3) already belong to the torsion-free group ring over $\mathcal O$. Equivalently the unmultiplied difference is an integral multiple of $\mathcal N_C=\sum_{j=0}^{m-1}Z^j$, since its annihilation by $Z-1$ means its coefficients are all equal. It remains to identify the trivial-angle term at the full modulus.

## The target genus at its actual conductor

Let $K_r$ denote the quartic boundary value for $\lambda_{-1,\gamma}$ at its actual tame conductor, retaining the Gaussian conductor at $2$. Apply the primitive comparison to the fixed pair of ring conductors $r$ and $5r$. Namely at $j\ge0$ put
$$
 \chi_{j,\gamma}=\mathbf N_K\Lambda_{j+1}\gamma,\qquad
 \lambda_{j,\gamma}=(\psi\circ N_{H/I})(\chi_{j,\gamma}^{-1}\circ N_{H/K}).
$$
Restriction and induction of the Gaussian parameter identify the primitive complex $L$-values entering the elliptic and quartic tests for each character. The two study Euler factors agree at each character as in the comparison above. The archimedean constants and periods cancel between the two conductors within each interpolation, and the ramified factors at the two tests' common places match. The ratio of the remaining conductor constants at the boundary is the finite phase quotient times $5$, a $p$-unit. Cross multiplication and the sequence $2(j+1)=(p^2-1)p^n$ thus give
$$
 B_0 K_r=K_0 u_r \big((1+1/p)\log_\omega Y_r\big)^2,
 \qquad u_r\in\mathcal O^\times .
$$
Here $Y_r$ is the complete one-flag genus trace at $137$. Its log is zero. The fixed signed genus base in the [actual split-prime source](R1082-a-split-regular-ring-prime-and-two-single-prime-theta-characters-for-the-class-number-one-input.md) is torsion. On the one-flag genus row the signed trace multiplies the log by $2(1+\gamma(\mathcal N))=4$ through the genuine $W_{32}$ relation, since the cusp translation is torsion. The $p$-depletion on this row is $1+1/p$. Hence $B_0K_r=0$, and $B_0\ne0$ proves $K_r=0$.

## The two deleted Euler factors

The modulus defining the quartic measure at $rq$ includes both primes $\mathfrak Q,\overline{\mathfrak Q}$ of $H$ over $q$, also at its trivial angular specialization. For the standard measure Hida–Tilouine define in (5.5), their Theorem 5.1, formula (5.6a), applies to all characters modulo that modulus of the present type $m_0=1$, $d\ge0$, including imprimitive tame characters. Its tame factor is the product over the primes of that modulus of $1-\lambda(\mathfrak L)$, multiplying the primitive complex $L$-value. The periods and the study $\epsilon$-factor stay fixed when the angle is forgotten. At every classical weight the value at the trivial angle therefore equals the quartic value for the primitive genus at $r$ times
$$
 (1-\lambda_{j,\gamma}(\mathfrak Q))
 (1-\lambda_{j,\gamma}(\overline{\mathfrak Q})).
$$
The multiplicative identity also holds at zero values. [Hida–Tilouine, Theorem 5.1, pp. 229–230](https://www.numdam.org/item/10.24033/asens.1671.pdf). [Büyükboduk–Sakamoto, §3.5, (16)](https://arxiv.org/pdf/2006.02264). [Hara–Ochiai, §2.3.2, Theorem 2.19](https://doi.org/10.1215/21562261-2017-0018).

Write $q=\mathfrak l\overline{\mathfrak l}$ in $K$. The relative ideal norms of both primes of $H$ to $I$ are $(q)$, and their relative norms to $K$ are $\mathfrak l^2,\overline{\mathfrak l}^{\,2}$. The Gaussian primary generator over $q\equiv3\bmod4$ is $-q$. The values appearing in the two factors are therefore $-q\,\chi_{j,\gamma}(\mathfrak l)^{-2}$ and $-q\,\chi_{j,\gamma}(\overline{\mathfrak l})^{-2}$. The anticyclotomic powers at both places tend to one along the chosen progression, since the corresponding generators in $K$ are units at the study places and the progression kills their residual weight characters. At the limit the squares of the two $\chi$ values are $q^2$. Consequently
$$
 \operatorname{aug}(\mathcal K_q)=(1+q^{-1})^2K_r=0.
$$
This treats the unramified specialization in the interpolation normalization of the quartic comparison, including the two factors at the unchanged auxiliary modulus.

The augmentation of $A_q$ is also zero. The full trace down from $rq$ sums the $q-1$ descending neighbors; adding the two horizontal neighbors gives $T_q$ on the fixed marked base. Each horizontal contribution is an Artin translate of the complete genus trace at $r$, whose log vanishes. The same holds for $T_q$ and after the study depletion.

## An identity in the integral group ring

Equation (3) gives $X(B_0\mathcal K_q-K_0U_qA_q^2)=0$. Write $R=\mathcal O[C]$, $N_C=\mathcal N_C$ and $X=Z-1$. An element of $R$ killed by $X$ has every coefficient equal, so the difference is $bN_C$ for some $b\in\mathcal O$. Taking augmentations now gives $mb=0$. The ring $\mathcal O$ has characteristic zero and is torsion free. Thus
$$
                  B_0\mathcal K_q=K_0U_q A_q^2 \quad\text{in }\mathcal O[C] .
$$
This equality is coefficientwise. It requires no inverse to $B_0$, $K_0$ or the order of the ray group.

## The test for the usual group of the fixed elliptic curve

Put $X=Z-1$. Through degree two modulo $p^a$ the group-ring expansion is well-defined, since $\binom m1,\binom m2$ vanish modulo $p^a$. The full comparison gives the coefficients at these degrees in the unaveraged group ring. We first record what the signed elliptic derivative gives on the one-flag log array.

The bad-case first-derivative theorem uses $2(1-c)$ on the oriented base point before translating along the ring orbit. Passing back to the single-flag array here costs a unit, as follows. On $X_0(32)$ the two opposite horizontal $32$ flags are related by $W_{32}$ and the ideal class of the ordered norm-$32$ ideal, up to the choice of inverse ideal and origin. This is the ideal action $\overline{(A_0,t)}=\mathfrak b\,W_{32}(A_0,t')$ in BDP (5.1.6)–(5.1.15); any diamond on the generator is trivial for $f$. The eigenvalue of $W_{32}$ on $f=\eta(4z)^2\eta(8z)^2$ is $-1$ by the eta transformation. The cusp correction on $\varphi$ is torsion. Thus the signed two-flag difference on the generating point and all its translates multiplies the single-flag group-ring log by $2(1+\gamma(\mathcal N)[u])$ for an actual Artin shift $u$ (reversing class origin or convention changes the shift). Here $\gamma(\mathcal N)=+1$, so its augmentation is $4$. A reselected origin introduces a square in the fixed quadratic component and cannot change this sign. Consequently the signed first-digit Kummer vanishing in the bad case gives vanishing of the single-flag first digit to exactly the same depth. This use of the real reflection concerns the *target* $\gamma$; the calibration uses one flag and has the opposite reflection sign.

More explicitly, if the Kummer digit is zero modulo $p^a$, its log is in $p^{a+1}\mathcal O$ at the unramified study place. Since the augmentation is zero, the shift in the two-flag relation does not affect the linear moment. After the boundary depletion the linear coefficient of $A_q$ is zero modulo $p^a$. Fixed prime-to-$p$ torsion clearings and the fixed isogeny do not reduce this precision. There is also an exact lattice consequence. Choose $B$ with $A_q=XB$, which is possible since the augmentation is zero. Modulo $m$ the first coefficient of $A_q$ is $\operatorname{aug}(B)$, so under the bad hypothesis $m$ divides $\operatorname{aug}(B)$. Replacing $B$ by $B-(\operatorname{aug}(B)/m)N_C$ gives an integral preimage of augmentation zero. Thus $A_q=X^2D_q$ for an actual $D_q\in\mathcal O[C]$ and $B_0\mathcal K_q=K_0U_q(X^2D_q)^2$ at every angle. In particular,
$$
 B_0\,\mathcal K_q=0
 \quad\text{in }\ (\mathcal O/p^a)[X]/(X^3)
 \quad\text{under the bad hypothesis.}                              \tag{4}
$$
In particular, if for a chosen $p$ and an admissible $q$ the actual quadratic binomial moment of this single quartic Katz measure has valuation $<a-v_p(B_0)$, the usual $\Sha(E_{137}/\mathbf Q)[p^\infty]$ is finite. This implication uses the fixed nonzero $B_0$, the source theorem, and the full Hall-normalized packet. It needs no nonzero assertion about $K_0$ and no signed square root of a $p$-adic $L$-value. It leaves open the specified nonvanishing of the quartic measure's low moment as $q$ varies.
