

# R295：原S的负算术射线、球面范数与整径向读数

承[原惰性极与Cartier卷](R295-original-s-inert-marked-poles-and-cartier-readers.md)§49，保持原固定E17、参考E1和usual全Sha。以下只登记有完整论证的比较或非零性；原无穷p的导数非零尚未得到。

## 50. 负算术射线的原Kato比较、真实周期斜率及整几何迹

**状态：本节列明的比较、斜率或非零性已证明；尚未给出无穷p的原导数非零或所需独立估值上界。**

Let the fixed primes, original curves and period comparison be those of R303 and of the conductor-$p$ opposite torus. Use $p\ge11$ inert, with the fixed congruence conditions of the faithful nonvanishing theorem when its four fixed ingredients are invoked, $d=p+1,\ Q=p^2$. Write $q_{\rm ac}$ for the R303 topological character with $v_p(q_{\rm ac}-1)=1$. Put
$$
 a=Q^r,\qquad m=a-1,\qquad \vartheta=[\psi_1\bmod p],
 \qquad \Theta_j=[\psi_j/\bar\psi_j\bmod p],\quad j=1,17 .
$$
All bracketed reductions are multiplicative Teichmüller lifts on ideals away from the indicated conductors. Keep the chosen embedding throughout. Write $\rho=\psi_{17}/\psi_1,\ \eta=\psi_1/\bar\psi_1,\ \chi=A_0^c/A_0,\ \Lambda=\Theta_j\bar\psi_j/\psi_j$. The last character is independent of $j$, has exact finite conductor $p$, and its $p$-adic avatar is $\langle\eta\rangle^{-1}$. We have $24\mid m$ on the specified ray. The formula $\Lambda^a=\Lambda\eta^{-m}$ uses $\Theta_1^a=\Theta_1$. The point corresponding to the original Rubin specialization here is $T_a=q_{\rm ac}^{-a}-1$, with $v_p(T_a)=2r+1$.

### 50.1. 原负射线的正权Kato实现

Take the Hecke character in arithmetic ideal notation
$$
 \lambda_{j,a}=\psi_j^{2a-1}\Theta_j^{-1}.
$$
It has positive holomorphic exponent $2a-1$, while
$$
 \bar\lambda_{j,a}N^{1-a}
 =\bar\psi_j^{2a-1}N^{1-a}\Theta_j=\psi_j\Lambda^a .
$$
Thus $L(\bar\lambda_{j,a},a)=L(\psi_j\Lambda^a,1)$. Conjugating ideals equates the $L$-functions of $\lambda$ and $\bar\lambda$ in this formula. The $p$-conductor is exactly $p$. At fixed tame units the finite character has the original conductor: the finite factor is a power with exponent $2a-3\equiv-1\bmod6$ of the original sextic unit character. In particular the primitive conductors differ only at 17 between the two curves.

Kato §15.8 associates to $\lambda$ a rank-one CM representation of character $\lambda^{-1}$. Form its CM elliptic-unit cyclotomic class as in (15.12.1), keeping the finite character $\Theta_j^{-1}$ **inside the inducing Hecke character**. Formula (15.16.1) and Theorem 12.5(1) at modular weight $2a$ and critical integer $a$ read its central value after Tate twisting by $a$. On the rank-one source the representation is precisely $\lambda_{j,a}^{-1}N^a=\psi_j\Lambda^a$. On the common full ray tower $K(p^\infty F)$, $F=34\sqrt{-3}$, the map is tensoring the original Kummer class by the CM Betti generator $b_j^{\otimes(2a-1)}$, the basis of the finite $\Theta_j$ line, and the cyclotomic tensor of exponent $a-1$. It is the same tensor whether one first takes the CM cyclotomic class and the Tate specialization, or makes this specialization directly from the complete ray group algebra. The $-1$ in (15.16.1) and the final $a$ give exactly the indicated $a-1$. Coefficient Frobenius on the unramified coefficient field conjugates $K$ and takes $\Theta_j$ to $\Theta_j^{-1}$. It acts on the scalar and rank-one CM factors, and fixes the underlying $\mathbf Z_p(1)$ Kummer vector and its Galois arguments. The resulting character is $\bar\psi_j\Lambda^{-a}$, exactly the source $T_j^{-1}(1)$ at $T_a$ in the R303 evaluation convention. Its comparison with the original class uses this base change followed by localization and exponential, with the same operations on both curves. The Galois variable is never conjugated in taking coefficient Frobenius.

Here are the period and integral comparisons. Descend over the same $K(pF)$ and fix the same modulus for the canonical CM pair in §15.8, or pull both primitive-modulus pairs to this pair. The only additional tame isogeny for that pullback is supported at 17. Its $p$-degree is a unit. The $p$-part of the CM-pair lattice relative to the maximal order is identical for both curves and is taken with the same tensor exponent. More explicitly, $\Theta_{17}/\Theta_1=\rho^2$ and
$$
                   \lambda_{17,a}/\lambda_{1,a}
                         =\rho^{2a-3}=\rho^{-1}.
$$
Factor the finite Artin line in the numerator as the common $\Theta_1$ and the fixed $\rho^2$ line. The finite Artin period, including the tame ramification at $p$ of $\Theta_1$, now cancels before taking valuations. The extra finite line is obtained from $K(17^{1/6})$, using a fixed eigenvector which is a power of $17^{1/6}$: its de Rham comparison at $p$ is a unit since $17^{1/6}\in\mathcal O_{K_p}^\times$. The compatible Néron and primitive Betti generators for the elliptic factors differ by $\theta^{\pm(2a-1)}$, $\theta=17^{1/6}$, again a unit. This also follows directly by tensoring the integral isomorphism R303 (9) over this same field and then taking the two finite-character descent lines. Their projections have prime-to-$p$ denominators: $[K(pF):K]$ divides a fixed $2,3$-power times $p^2-1$. One uses the two defining comparison diagrams of Kato Lemma 15.11 and the proved (15.16.1). Their arbitrary intermediate scalar cancels as in R303 §4. The two archimedean/Tate and factorial normalizations are identical, even when the common factorial has large $p$-valuation. Smoothing by $(5)$ gives $25+5$ since $\Lambda((5))=1$. At $p$ both $L$-factors are already ramified. At 17 taking the common modulus deletes from the reference the factor $1+1/17$, independent of $a$, while the target is already primitive. This list has no $a$-dependent $p$-nonunit after taking the ratio.

Consequently, for a nonzero reference the algebraic relative value satisfies
$$
 v_p\!\left({L(\psi_{17}\Lambda^a,1)\over L(\psi_1\Lambda^a,1)}\right)
       = v_p\mathcal A_p(T_a)=2v_pJ_p(-a/d).
\tag{1}
$$
For algebraicity one can first divide the two complex values by their Kato CM periods and the same Tate factors. The periods have ratio algebraic by the preceding comparisons and have unit valuation in the chosen embedding. The second equality extends R303 (25) by continuity from positive integers $k$ to $\mathbf Z_p$, putting $k=-a/d$. The needed nonvanishing for all sufficiently large $r$ can also be checked independently by ordinary auxiliary interpolation at 7: $m=a-1$ is a multiple of six, $\Lambda^a=\Lambda\eta^{-m}$, and the initial $L(\psi_j\Lambda,1)$ is nonzero on the fixed ray for each $j$. Use the conjugate CM type as in the preceding opposite-torus theorem and Strassmann on the closed parameter disk. For the reference the minus-one Cartier calculation already proves initial nonzero; for the target the faithful weight-25 calculation gives it.

### 50.2. 实际有限周期比与原中央阶

Use in both numerator and denominator the same plus induction
$\pi_m=\mathrm{AI}(A_0^c\psi_1^m)$ of modular weight $a$. For each $j$ project to the actual tame toric character of $\mu^j_m=\psi_j\psi_1^m/A_0$ and take the reverse torus $\mu^{j,*}_{m,p}=\mu^j_m\Lambda\eta^{-m}$. One can choose fixed tame test prescriptions for these plus periods. At any nonsplit bad place $\eta^m=1$ as an entire local character: six kills the finite unit factor, and the ratio of the chosen inert or ramified principal prime generator to its conjugate is a sixth root of unity. Hence the local plus induction is isomorphic to the minus induction there by conjugating its inducing character. For the target the previously established finite minus Hom on the split algebra therefore suffices. At 2 the two elliptic characters of $j=17,1$ coincide locally since 17 is a sixth power in $\mathbf Q_2$ (a square in $1+8\mathbf Z_2$ and cubing on this pro-2 group is invertible). At 3 and 17 the induction is principal since the unramified inducing character is Galois-invariant locally; any compatible smooth character of the nonsplit torus occurs by its transitive action on the projective line. A translate of a newvector has nonzero toric projection since its translates generate the local representation. Compact projectors and translations can be kept fixed in unitary normalization because the local types at these nonsplit places are independent of $m$. These plus test vectors are allowed to be chosen afresh. No assertion is made here about an arbitrary previously chosen minus vector working without adjustment on the plus branch.

Write $h^{j,+}_m$ for the resulting projected holomorphic vector in algebraic normalization. With the actual inverse Frobenius marked $A_*$, the $d$ physical lines and their transported differentials as before, put
$$
 P_{j,r}=\sum_C\xi_C^{-1}h^{j,+}_{a-1}(Q_C,(\varphi_C^*)^{-1}\omega_*).
$$
For a unitary central character $\omega_{\pi_m}$ and rational torus reflection $w$ inducing complex conjugation, use the contragredient test $\tilde v(x)=\omega_{\pi_m}^{-1}(\det x)v(xw)$ for the full translated vector $v$, including its $p$-neighbor. Left rational invariance and $ww=1$ show $P_{\mu^{-1}}(\tilde v)=P_\mu(v)$ by $t\mapsto \bar t$ in the entire period. This works for any chosen neighbor and does not assume that its line is fixed by $w$. The resulting CST two-vector identity is a literal square. At $p$ the normalized pairing of the compact projector at this translated spherical vector has the same nonzero factor in both ratios: the center coefficient is one, all distinct neighbors have pair coefficient $-1/p$ since the spherical adjacency eigenvalue is zero, and the nontrivial angular projection has norm ratio $1/p$. Equivalently shifting the base neighbor by a torus unit multiplies the period by a root of unity. The Galois normalization of $\xi$ and its holomorphic archimedean angle are those of the original opposite-torus reader. The toric/Petersson constants at infinity, the common adjoint factor of $\pi_m$ and the full Néron transport $(\sqrt{\Im\tau_*}\Omega_* /(2\pi i\sqrt p))^a$ are exactly common. All other good spherical local pairings cancel; the finitely many fixed nonsplit bad pairings are nonzero constants independent of $r$ by the choices just made. This gives, after genuine algebraic normalization or taking the quotient first,
$$
 \left({P_{17,r}\over P_{1,r}}\right)^2
 =C_p\,{L(\psi_{17}\chi\Lambda,1)\over L(\psi_1\chi\Lambda,1)}
             {L(\psi_{17}\Lambda^a,1)\over L(\psi_1\Lambda^a,1)}
\tag{2}
$$
with $C_p\ne0$ independent of $r$. Both fixed factors are nonzero on the simultaneous fixed progression: apply the same rank-zero auxiliary construction of the opposite-torus proof to $\psi_1\chi$ and $\psi_{17}\chi$. Algebraicity of the combined first factor follows by (2) at any one large nonvanishing $r$ using (1) and the algebraic neighbor values, so no valuation is assigned separately to a transcendental normalization. Writing $e=\mathrm{ord}_0J_p$, equations (1) and (2) give for all large $r$
$$
               v_p(P_{17,r}/P_{1,r})=2r\,e+c_p .
\tag{3}
$$
Here the additive constant is fixed for the given $p$. This measures the original central order, including orders whose derivative is nonzero but not a first-layer unit. A bound of $2r+O_p(1)$ for an unbounded sequence of $r$ at infinitely many of the specified primes would suffice for usual full Sha by R303. Neither the nonvanishing in each large weight nor that at weight 25 gives that upper bound.

### 50.3. 整几何迹与真实权零微分

After finite unramified base change containing the residue fields and $\mu_d$, the full marked lines over one root are cyclic totally tamely ramified of degree $d$. In its completed ring of integers choose a uniformizer $w$ transforming as $\sigma w=\xi(\sigma)w$. It exists integrally, for the character projector on any uniformizer induces the identity on its nonzero leading class in $\mathfrak m/\mathfrak m^2$. Then $b=w^d$ is in the base field with $v_p(b)=1$. In the original marked residue disk take any integral parameter $t$ vanishing at $A$ and equal to a uniformizer at $Q_{C_0}$, and any Néron frame $E$. Its value $t_0$ satisfies an Eisenstein polynomial of degree $d$; hence $\mathcal O_L=\mathcal O_{F_v}[t_0]$. The two units $w/t_0$ and $w/(\varphi_{C_0}^*E(Q_{C_0})/\omega_*)$ therefore lift to integral polynomials in $t$ having unit constant terms. Multiply $t$ and $E$ respectively by these lifts. The resulting new parameter $x$ and frame $E'$ satisfy simultaneously
$$
 x(Q_C)=\xi_Cw,\qquad \varphi_C^*E'(Q_C)/\omega_*=\xi_Cw
$$
at every labeled neighbor by equivariance, with base root $\xi_{C_0}=1$. This change preserves the center and is invertible on the integral formal disk. For an integral form $h$ of weight $a=Q^r$, write $h/E'^a=\sum_{i\ge0}b_i x^i$ there. Because $a\equiv1\bmod d$ one now has the exact trace
$$
        {1\over d w^a}\sum_C \xi_C^{-1}h(Q_C,(\varphi_C^*)^{-1}\omega_*)
                   =\sum_{i\ge0}b_{di} b^i.                     \tag{4}
$$
In particular both periods of (3) use **one** adapted parameter and frame. Finite fixed denominators in the tame choices may be removed before the integral assertion. Formula (4) gives all $p$-adic digits for each $r$; it does not assert interchange of an ordinary q-expansion limit with this Supersingular trace.

The formal q limit can itself be identified precisely. In the normalized plus theta newvector let $\lambda_0=A_0^c$. At a prime-to-$p$ ideal $\mathfrak b$, $\psi_1(\mathfrak b)^{a-1}$ tends to $\vartheta(\mathfrak b)/\psi_1(\mathfrak b)$; at $p$-divisible ideals the high positive powers tend to zero. The coefficientwise weight-zero limit is consequently
$$
           \sum_{p\nmid\mathfrak b}
                {\lambda_0(\mathfrak b)\vartheta(\mathfrak b)\over\psi_1(\mathfrak b)}
                            q^{N\mathfrak b}.
$$
Its derivative $q\,d/dq$ is precisely the weight-two cuspidal CM theta series $\theta(\lambda_0\vartheta\bar\psi_1)$ with the original tame omissions. The local inducing finite character at $p$ is fundamental of level two and regular, so induction has conductor exponent two, and its theta series already has zero coefficients at $p$-divisible indices. For old translates use the corresponding pullback of the weight-two differential and the chain rule, with the finite determinant normalization retained at the limit; individual constant Fourier terms are fixed by the normalized cuspidal primitive. The natural geometric primitive, when evaluated by Coleman integration, is an abelian logarithm on the modular Jacobian quotient of that weight-two system. It is not a nonzero global linear combination of logarithms of rational algebraic functions on the proper curve: vanishing residues would make the corresponding linear combination of divisors zero; the divisor map from rational functions modulo constants is injective and remains so after tensoring with the characteristic-zero coefficient field. Hence their differential would be identically zero. At weight zero the first weight derivative of the q-series additionally inserts $\log_p\langle\psi_1(\mathfrak b)\rangle$; this observation supplies neither a finite algebraic-unit logarithm nor an equality with (4). No fixed-radius evaluation theorem at these conductor-$p$ neighbors is used.

Sources: K. Kato, Astérisque 295 (2004), §15.8, Lemma 15.11, (15.12.1), (15.16.1) and Theorem 12.5(1), https://archive.numdam.org/item/AST_2004__295__117_0.pdf . Cai–Shu–Tian, Algebra & Number Theory 8 (2014), (2-1) and Theorems 1.8–1.9, https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf . Andreatta–Iovita, Comment. Math. Helv. 99 (2024), §4.2, Definition 4.24 and §5, https://ems.press/content/serial-article-files/48931?nt=1 ; the classical-weight inert construction there permits conductor $p^n$ for $n\ge2$. R303 provides the integral Rubin module, the original source identity, its order and the usual-full-Sha implication.

## 51. 同一局部signed整基与BFH二次扭见证参考所有负权非零

**状态：本节列明的比较、斜率或非零性已证明；尚未给出无穷p的原导数非零或所需独立估值上界。**

Use the notation of the negative arithmetic ray. This argument concerns the reference denominator. All local statements about the auxiliary curve concern nonzero over the field of fractions. Fix $p\ge11$ inert of good reduction for the original curves. Write $Q=p^2,\ \eta=\psi_1/\bar\psi_1,\ \Theta=[\eta\bmod p],\ \Lambda=\Theta\eta^{-1}$. Suppose $c\equiv1\bmod24,\ c>0$, the indicated finite character $\Theta^c$ is ramified at $p$, and $L(\psi_1\Lambda^c,1)\ne0$. Then
$$
                    L(\psi_1\Lambda^{cQ^r},1)\ne0
                        \quad(r\ge0).
$$
The constant prime-to-$p$ twists used to verify the auxiliary initial assumption in the multiple-angle application are separate from the witness below. The witness is allowed to depend on $p,c,r$.

Put $a=cQ^r$ and $\lambda_a=\psi_1^{2a-1}\Theta^{-a}$, of arithmetic ideal type $(2a-1,0)$. Its induction $f_a$ is a cuspidal newform of even weight $2a$. Its nebentypus is trivial: $\Theta$ is trivial on rational ideals and the restriction to the rational ideles of the unitary character underlying $\psi_1$ is the quadratic character of $K/\mathbf Q$; its odd power and the quadratic character from induction cancel. The equality $L(\bar\lambda_a,a)=L(\psi_1\Lambda^a,1)$ is literal, and conjugation of ideals gives the same $L$-function for $\lambda_a$. Its sign is the same as for $f_c$. At the finite nonsplit conductor places $2,3$ the complete unitary types are unchanged: finite unit exponents are fixed modulo six, and uniformizer phases of the primitive CM generator are roots of unity of bounded order dividing twelve there. At $p$, $\Theta^a=\Theta^c$ and the unitary $\psi_1((p))$ equals $-1$; the unramified uniformizer of $\Theta$ in a chosen local convention is also unchanged since the character power is identical globally. All other finite places are unramified. At infinity $i^{2a}=i^{2c}$. The initial nonzero value gives $W(f_c)=+1$, hence $W(f_a)=+1$.

Apply Bump–Friedberg–Hoffstein, Invent. Math. 102 (1990), introduction Theorem (ii), pp.543–544, to $f_a$. Choose $S$ containing $p$ and every prime of the conductors of $E_1,f_a$. There is a positive fundamental discriminant $D$ with every prime of $S$ split in $\mathbf Q(\sqrt D)$ and $L(f_a\otimes\chi_D,a)\ne0$. Let $E^{(D)}$ be the quadratic twist $y^2=x^3+D^3$ of $E_1$, and $\psi^{(D)}=\psi_1(\chi_D\circ N_{K/\mathbf Q})$. Its root number is $+1$, since the quadratic twist formula for $D$ prime to $N_1$ gives $W(E^{(D)})=W(E_1)\chi_D(-N_1)$, and $D>0$ and all primes above $N_1$ split. Locally $\sqrt D\in\mathbf Z_p^\times$. Scaling $x,y$ by $D,D^{3/2}$ gives a good-model, $\mathcal O_K$-linear isomorphism $E_1\to E^{(D)}$ over $\mathbf Z_p$. It transports the complete Tate lattice, all restriction and norm maps in the same anticyclotomic tower, and the Bloch–Kato exponentials. In particular it preserves the two signed submodules defined through their finite-character exponential vanishing. The quadratic factor in $\psi^{(D)}$ is real so its angular ratio and $\Theta$ are exactly those of $\psi_1$. The $p$-local quadratic character is trivial also on Frobenius, not merely on inertia.

Here is the precise signed-module input. Burungale–Kobayashi–Ota (JIMJ 23, 2024), §2.2.1 (2.7)–(2.9), identify $M=\varprojlim H^1(\Psi_n,T^{\otimes-1}(1))$ with $V_\infty^*$ and express the finite-character maps by actual dual exponentials. Theorem 2.1 gives the integral signed decomposition, and §2.2.2 fixes a $\Lambda_{\rm ac}$-basis in each line. The hypotheses of their §3.1.1 are an inert $p$, a CM $\mathbf Q$-curve over the Hilbert class field with good reduction above $p$ and its type-$(1,0)$ Hecke character (and the class-number condition here is automatic). All hold for $E^{(D)}$, defined over $\mathbf Q$, since the Hilbert class field is $K$. Proposition 3.1 (3.2)–(3.3) gives its standard original elliptic-unit class with the finite-character reciprocity. Immediately before Definition 3.13 the authors place this class in $V_\infty^{*,\epsilon}$ for $\epsilon=W(\psi^{(D)})$; (3.14) gives its expression as the Rubin function times the signed basis. Thus its localization $\xi_D$ is in the plus line. For $E_1$, R302 gives $L(\psi_1,1)/\varpi_1=(1-\omega)/6$. The first step of the proof of Corollary 4.11(i) in BKO asserts the Rubin function is in $\Lambda_{\rm ac}^\times$ when the central algebraic value is a unit. Hence $M_1^+=\Lambda_{\rm ac}\xi_1$, as recorded in R303 §3 (13)–(16). In the preceding local isomorphism we therefore have $F_D^*\xi_D=b_D(T)\xi_1$ for $b_D\in\Lambda_{\rm ac}$, with no requirement on $L(E^{(D)},1)$.

At $T_a=q_{\rm ac}^{-a}-1$, specialize the local module in the common convention to the representation $\bar\psi_1\Lambda^{-a}$ and take its dual exponential. These operations are functorial in the local representation and linear after evaluating $\Lambda_{\rm ac}$. Composing with the appropriate coefficient conjugation is semilinear and likewise preserves zero. This is one common local map on the two identified modules. To check that its value on the twisted class is nonzero, put $\lambda_{D,a}=(\psi^{(D)})^{2a-1}\Theta^{-a}=\lambda_a(\chi_D\circ N)$. On its full ray tower the Kato (15.16.1) generator is the elliptic unit tensored with $b_{E^{(D)}}^{\otimes(2a-1)}$, the finite $\Theta^a$ line and the inverse Tate basis. Kato Theorem 12.5(1) at weight $2a$, critical argument $a$, tensors by the $a$-th Tate basis. In total the Kummer input thus has CM and finite factors just displayed and Tate exponent $a-1$. The resulting Galois character is $\lambda_{D,a}^{-1} N^a=\psi^{(D)}\Lambda^a$. Conjugating **coefficients alone** gives $\bar\psi^{(D)}\Lambda^{-a}$, exactly the indicated low-weight elliptic-unit specialization, keeping every Galois argument unchanged. Norms and twists are the same base change whether done before or after passing to the anticyclotomic line. This is the negative-ray calculation applied to this individual quadratic twist, whose original finite angular $\Theta$ is unchanged. Its potentially additional conductor primes affect the global class but not the common local map. One may use its primitive modulus; any extra good deletions at the critical center cannot remove a nonzero value by purity. Auxiliary smoothing can be chosen prime to all relevant conductors with nonzero specialization. Only nonvanishing is used here, so a finite descent denominator for a new tame conductor is harmless. Its finite-Artin, Betti/Néron and Tate comparison maps are isomorphisms over the coefficient field.

The twisted exponential is nonzero by $L(f_a\otimes\chi_D,a)\ne0$. If the common local map annihilated $\xi_1$, it would annihilate $b_D(T)\xi_1$, a contradiction. Applying the same Kato identification to $\xi_1$ proves the asserted nonzero reference value. The argument establishes no valuation for $b_D(T_a)$ and replaces neither the target curve nor the original sufficient Sha comparison.

Sources: D. Bump, S. Friedberg and J. Hoffstein, “Nonvanishing theorems for $L$-functions of modular forms and their derivatives”, Invent. Math. 102 (1990), 543–618, introduction Theorem (ii), https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf . A. Burungale, S. Kobayashi and K. Ota, “$p$-adic $L$-functions and rational points on CM elliptic curves at inert primes”, JIMJ 23 (2024), §2.2.1 (2.7)–(2.9), §3.1.1, Proposition 3.1, §3.3.1 and (3.14), proof of Corollary 4.11(i), https://doi.org/10.1017/S147474802300021X . K. Kato, Astérisque 295 (2004), §15.8, Lemma 15.11, (15.16.1) and Theorem 12.5(1), https://archive.numdam.org/item/AST_2004__295__117_0.pdf .

## 52. 原同时角的两平方比较、整权差与二盘六位读数

**状态：本节所列恒等、整性及比较已证明；原指定读数的独立非零或目标估值上界仍未证明。**

Use the physical reversed marking, the projected plus theta and the original R303 Rubin coefficient $\mathcal A$ of $E_{17}$ compared with $E_1$. Set $Q=p^2,d=p+1$, write $u$ for a Fourier parameter, and denote the full Hecke norm of $E_{p-1}$ by $B_p$. It has weight $Q-1$, integral $u$-expansion congruent to 1 modulo $p$, and vanishes in characteristic zero at every actual marked neighbour $Q_C$ of the inverse Frobenius marking. All tangent and frame normalizations below are the ones in the negative-ray note. We discard a fixed finite set of primes, including primes of the level, the chosen finite transforms and the nonzero fixed pairing constants. The conclusions using simultaneous rank-zero Katz weights use the specified inert progression and the further fixed progression in that weight. This calculation concerns the usual full Sha gate $J'_p(0)\ne0$ of R303.

### 52.1. Changing the angular label and the arithmetic weight together

For every $c>1$ congruent to 1 modulo 24, put
$$
 a=cQ^r,\quad m=a-1,\quad \Xi_c=\Theta^c\eta^{-1},\qquad
 \Theta=[\psi_1/\bar\psi_1\bmod p],\quad\eta=\psi_1/\bar\psi_1 .
$$
Then $\Xi_c\eta^{-m}=\Lambda^a$, $\Lambda=\Theta\eta^{-1}$. One may use the same formula with $\psi_{17}$: its ratio differs by $\rho^2$, $\rho=\psi_{17}/\psi_1$ sextic, and the correction is $\rho^{2(c-1)}=1$. The character $\Xi_c$ is trivial on the rational center and at the fixed nonsplit tame places as an entire local character. More explicitly, use the CM identity $\bar\psi=\psi\circ c_K$. At 2 and 17 choose the rational uniformizers 2 and 17, so $\eta_v=\Theta_v=1$ on them. At 3 choose $\delta$, with $\delta^{c_K}=-\delta$; then $\eta_\delta(\delta)=\psi_\delta(-1)^{-1}\in\{1,-1\}$, whose Teichmüller lift is itself, and odd $c$ gives $\Xi_c(\delta)=1$. On the three local unit groups the ratio is in $\mu_6$, so $24\mid c-1$ kills the entire remaining character. Indeed there the unit parts have order dividing six and the uniformizer phase for a CM generator is a root of unity of bounded order dividing twelve. Its opposite-torus $p$-weight is $\xi^{-c}$. This character is nontrivial since $c$ is odd and $d$ even; being faithful would additionally require $(c,d)=1$.

For $j=17,1$ write $P_{j,a}$ for the actual opposite-torus sum of the prescribed fixed tame plus projection $h^{j,+}_{a-1}$ of $\operatorname{AI}(A_0^c\psi_1^{a-1})$, with angular weight $\xi^{-c}$, using the transported differentials. Here $A_0^c$ denotes conjugation of the Artin character as in R295 and is unrelated to the integer $c$. Use toric character $\mu_m^j\Xi_c\eta^{-m}$. The splitting of the two GL1 factors, with arithmetic center 1, is
$$
 L(\psi_j\chi\Xi_c,1)\,L(\psi_j\Lambda^a,1).
$$
All underlying local test vectors may be kept fixed in unitary normalization: the two nonsplit bad CM inductions are locally interchanged by conjugation since $\eta^m=1$, and the original nontrivial spherical-neighbour projector at $p$ has norm ratio $1/p$ for *every* nontrivial character of the compact orbit. The archimedean extreme weight, period powers and the residual $p$-normalization are the same between $j=1,17$. The rational normalizer used in the negative-ray note makes the two periods in CST's pairing literally equal.

Use also an auxiliary induction $\operatorname{AI}(\psi_1^{c-1})$, with toric character $\nu_j\psi_1^{c-1}\Xi_c\eta^{-(c-1)}$, $\nu_j=\psi_j\chi$. Its tame test $h'_{j,c-1}$ can be fixed uniformly in the indicated weights: at all bad nonsplit places the induction is principal and its compact torus contains every compatible character, and at all other good places use the spherical vector. Write $Q_{j,c}$ for its opposite sum on the identical neighbours with character $\xi^{-c}$. Its two factors are
$$
 L(\nu_j\Xi_c,1)\,L(\nu_j\Lambda^c,1).
$$
These are square identities over $\mathbf C$. They also apply if a central factor vanishes. The first factor for $Q_{j,c}$ is the identical fixed-in-$a$ factor for $P_{j,a}$.

The true negative-ray Kato comparison now uses $\lambda_{j,a}=\psi_j^{2a-1}\Theta_j^{-a}$. Here $\Theta_j^{-a}=\Theta_j^{-c}$; neither the change of label nor the high tensor changes the original analytic variable. In fact
$$
 \lambda_{17,a}/\lambda_{1,a}=\rho^{2a-1-2c}=\rho^{-1},\qquad
 \bar\lambda_{j,a}N^{1-a}=\psi_j\Lambda^a .
$$
Thus the rank-one Kato tensor identification, coefficient Frobenius, identical finite Gauss line, sextic descent and Néron-unit comparison of the negative-ray note apply verbatim with the displayed finite exponents. The point is $T_{-a}=q_{\rm ac}^{-a}-1$, with $v_p(T_{-a})=1+v_p(a)$. For the quadratic companion pair $\nu_{17},\nu_1$, the quadratic twist cancels in each angular ratio, so the same statement holds at $T_{-c}$ with the same $\Lambda$. Both companion curves $E_{-136},E_{-8}$ have fixed nonzero central modular-symbol values (R295 §35), respectively 4 and 1 in real-period normalization. Their primitive CM periods differ from these by a fixed nonzero algebraic change of basis. Outside fixed primes, BKO, proof of Corollary 4.11(i), shows that both local elliptic classes generate the same signed line after the genuine $p$-local isomorphism. Hence their relative coefficient $\mathcal A_\chi(T)$ is in $\Lambda_{\rm ac}^\times$.

Consequently we have the following un-divided comparison of $p$-adic valuations:
$$
 2v_p(P_{17,a}Q_{1,c}) =
 2v_p(P_{1,a}Q_{17,c})+
 v_p\mathcal A(T_{-a})-v_p\mathcal A_\chi(T_{-c}).       \tag{1}
$$
Use the zero convention, or read it as the equality of the two products squared up to a $p$-adic unit and the displayed two local coefficients. Indeed the factors $L(\nu_j\Xi_c,1)$ occur on both sides as an identical product, without any division when either is zero. The two moving $L$-value comparisons come from equalities of the localized classes under the same linear specialization and dual exponential. A zero reference exponential forces the compared source exponential to be zero as well, and for the companion pair the proportionality scalar is a unit in both directions. Thus both products vanish in these cases. In the remaining case one takes the genuine ratios. The distinct CST factors between $j=17,1$ are confined to 2,3,17. At those places the unitary characters, projected vectors and Haar factors are fixed across $p,c,r$; at $p$ the local elliptic characters match and the angular characters match in each pair, and the other good factors are normalized spherical factors. The common archimedean power (including the factor $p^{-a/2}$ or $p^{-c/2}$) and adjoint of each induction cancel within its own pair. The ratios of any Néron-to-complex period powers between the two elliptic curves are powers of a fixed algebraic $p$-unit. The residual fixed constants are algebraic: evaluate once at a nonzero instance of the ratios, using the faithful single-angle theorem for both fixed factors and the nonvanishing along the auxiliary split 7-adic weight disk (or evaluate the common fixed finite local factors directly). If using differing charts for $A_*$, choose from their fixed finite set with the same algebraic frame on numerator and denominator. Excluding fixed primes therefore gives (1); no $c$-dependent gauging of the angle is made.

### 52.2. A finite difference at all weights and its exact reduction

Take $r=1$. Define the following modular form of weight $cQ$ on the fixed fine tame cover:
$$
 {\cal F}_{j,c}=p^{1-c}\sum_{b=0}^c(-1)^{c-b}{c\choose b}B_p^{c-b}
                      h^{j,+}_{c-1+b(Q-1)} .                    \tag{2}
$$
The finite theta model used in R295 §39 applies to the chosen projected vectors as well. At a cusp its terms have the form $\sum_{x\in K}\Phi(x) X^m u^{N(x)/b_0}$ at degree $m$, where $b_0>0$ is a fixed rational determinant, $X=x/\sqrt {b_0}$ (or its conjugate coordinate under the equivalent model) and constant prefactors are absorbed in $\Phi$. One may have a fixed finite sum of such transforms. This follows by reducing the finite translates to $\mathrm{SL}_2(\mathbb A_f)$, where the finite Weil transform acts only on the fixed Schwartz function, while the harmonic monomial at infinity is $x^m$. The finite projection has constant character on compact units for all the weights in (2). The support and periodicity lattices and coefficient denominators are fixed. At our primes $X$ is integral and its residue is in $\mathbf F_Q$. The chosen integral Fourier parameter on a full tame component may have a fixed cusp width; all powers in this argument are read in that parameter.

The contribution of a single transform to the $u$-expansion of (2) is exactly
$$
       p\sum_{0\ne x}\frac{\Phi(x)}{X}\,Z_x(u)^c\,u^{N(x)/b_0},
        \qquad Z_x(u)=\frac{X^Q-X B_p(u)}p.                \tag{3}
$$
The exponents $c-1+b(Q-1)$ are positive, so the omitted $x=0$ term is identically zero before any division. The whole $B_p(u)$, including its nonconstant coefficients, is retained in the binomial identity. If $X$ is a $p$-unit, $X^{Q-1}\equiv B_p(u)\equiv1\bmod p$; the term $pX^{-1}Z_x^c$ belongs to $p\mathcal O[[u^{1/w}]]$. If $v_p(X)=j\ge1$, $v_p(Z_x)\ge j-1$ and $v_p(pX^{-1}Z_x^c)\ge(c-1)(j-1)$. Thus all terms are integral, and for $c\ge25$ the layers $j\ge2$ disappear upon reduction. Bounded positive Fourier exponents have finitely many contributing lattice vectors, so the expression is unambiguous coefficientwise.

For completeness the complete finite phases in the surviving $j=1$ layer are as follows. At every transformed cusp, outside the good prime $p$,
$$
             \Phi(p y)=\kappa(p)\,\sigma_p^2(\Phi(y)),
                                                               \tag{4}
$$
where $\sigma_p$ is arithmetic prime-to-$p$ Frobenius on the fixed roots of unity and $\kappa(p)$ is the value of the original finite inducing character at the rational ideal $(p)$. For the untwisted auxiliary model $\kappa=1$. Before transforming, (4) is the ideal-character identity and $\sigma_p^2$ fixes the original $\mu_4,\mu_6$ character values. To see that the same relation holds after all finite Weil transforms, for an upper unipotent use $e(uN(py))=\sigma_p^2 e(uNy)$. Diagonal changes of variables commute with scalar multiplication by $p$. For the Fourier generator substitute $z=p z'$ in the finite bad-place integral; $p$ is a unit there and preserves Haar measure, and the new Fourier phase is $e(p^2\operatorname{Tr}(\bar y z'))$. The fixed square roots of rational norms and Weil indices are fixed by square Frobenius (in particular $p^2\equiv1\bmod8$). This proves (4) for the Bruhat generators and hence the projected finite sum; the compact torus coefficients likewise belong to $\mu_4\mu_6$ times fixed rational Haar weights. At the good $p$-component restrict $y$ to the integral lattice after $x=p y$. Since $X_y\in K(\sqrt {b_0})$, $\sigma_p^2$ fixes $X_y$.

Only the $b=0$ piece of (2) on the $p$-divisible terms contributes modulo $p$. With $x=py$ its reduction is the Fourier series of $(-1)^c\kappa(p)\sigma_p^2(h^{j,+}_{c-1})(u^Q)$. Modulo $p$ this is the literal $Q$-th power of the original lower weight form, times its displayed scalar. Both sides have weight $cQ$, and the integral q-expansion principle, componentwise if necessary, now yields
$$
     {\cal F}_{j,c}\text{ integral},\qquad
     {\cal F}_{j,c}\equiv (-1)^c\kappa(p)(h^{j,+}_{c-1})^Q
                       \pmod p .                             \tag{5}
$$
In an admissible choice of tame translates any fixed common rescaling can first be cleared or the same fixed test, without extraneous scalars, can be used on every component. Most importantly, at every physical $Q_C$, $B_p(Q_C)=0$, so
$$
             {\cal F}_{j,c}(Q_C)=p^{1-c}h^{j,+}_{cQ-1}(Q_C)
                                                               \tag{6}
$$
as values in the *same* Hodge line of weight $cQ$, in characteristic zero.

### 52.3. One integral two-variable trace and all six digits

Use the single integral parameter $x$ at $A$, the Néron frame $E'$ and the tame uniformizer $w$ of the negative-ray note. They obey $x(Q_C)=\xi_C w=\varphi_C^*E'(Q_C)/\omega_*$. Write $b_p=w^d$, $v_p(b_p)=1$. With two independent copies of this disk, form
$$
 H_{j,\ell,c}(x,y)=
  ({\cal F}_{j,c}/E'^{\,cQ})(x)
  \,(h'_{\ell,c-1}/E'^{\,c})(y)
     =\sum_{i,j'} H_{i,j'}x^iy^{j'} .
$$
This is the local coefficient function of a section of
$\omega^{cQ}\boxtimes\omega^c$; these line bundles vary with $c$. The single physical frame trivializes each of their powers and permits the same integral coefficient-functional to be applied after trivialization. There is no comparison of two different powers as unframed global sections. Character orthogonality with $Q\equiv1\bmod d$, together with (6), gives exactly
$$
 \widetilde P_{j,cQ}\widetilde Q_{\ell,c}
   :=\frac{P_{j,cQ}}{d w^{cQ}p^{c-1}}\,
     \frac{Q_{\ell,c}}{d w^c}
     =\sum_{u,v\ge0} H_{du,dv}\,b_p^{u+v}.                 \tag{7}
$$
Both factors on the left are integral. All terms with $u+v\ge6$ are divisible by $p^6$, independently of $c$. The precision-six reader takes the 21 coefficients indexed by $u,v\ge0,\ u+v<6$; equivalently multiply the two lists of six one-variable radial coefficients while keeping their correct precisions. This is the same bounded operator on two integral power-series rings for every $c$; it samples increasing weights through their own actual forms. If $h^{1,+}_{c-1}(A)$ is a $p$-unit, (5) and reduction at $Q_C$ show $\widetilde P_{1,cQ}$ is a unit. If $h'_{1,c-1}(A)$ is also a unit then $\widetilde Q_{1,c}$ is a unit. The corresponding high target satisfies $h^{17,+}_{c-1}(A)=0$ from the original toric factor $L(\psi_{17},1)=0$.

If $J'_p(0)=0$, R303 gives $T^4\mid\mathcal A(T)$. Therefore for every $c\equiv1\bmod24,\ c\ge25$, taking (1), (7), the integral opposite product and the unit $\mathcal A_\chi$ gives
$$
       v_p(\widetilde P_{17,cQ}\widetilde Q_{1,c})
                          \ \ge\ 2(3+v_p(c)).                \tag{8}
$$
If the target product is zero read this inequality directly. For $25\le c<p$ the angles are distinct, nontrivial and number a positive proportion of $p+1$. The un-divided statement (8) needs no units of the individual low-weight values, and does not assert that every such $c$ is coprime to $p+1$. The two-variable Fourier origin before geometric evaluation is also uniform: writing $Y$ for the auxiliary lattice variable, it is the sum with coefficient $p\,\Phi(x)\Phi'(y)/(XY)$ and single moment $(Z_x(u_1)Y)^c$ at the two Fourier exponents. At $Y=0$ omit the term as $c-1>0$; nonunits of $Y$ have the original factor $Y^{c-1}$. This identity at the Fourier cusps does not permit termwise substitution of the supersingular CM points. Formula (7) gives the actual integral evaluations. The six-digit algebraic moment identity and (8) have not yet given a counterexample to those congruences at infinitely many primes.

### 52.4. Many unit low-weight readings on the same primes

One may separate the factors for many $c$ using fixed rank-zero curves only. The needed characters $\nu$ are $\psi_1,\psi_1\chi,\psi_{17}\chi$, all with $L(\nu,1)\ne0$ by the fixed exact modular-symbol data. Ordinary interpolation at 7, with the specified nonzero modified Euler and the correct CM type, gives a **single** congruence $m\equiv0\bmod 24\cdot 7^B$ on which $L(\nu\eta^m,1)\ne0$ for all three. Indeed one may take a common open neighbourhood of the nonzero weight zero on their three fixed branches. For $m=c-1>0$ in this progression, the original (unreversed) tame test with nonzero local factors has nonzero value at $A$: its Rankin pair consists of $\nu$ and $\nu\eta^m$ for the auxiliary model, and of $\psi_1$ and $\psi_1\chi\eta^m$ for the reference plus model. At any remaining $p$ where these algebraic evaluations are units, their opposite sums at $a=c$ have first order precisely $c/d$ since the weight $c$ equals the chosen angular exponent. This pays any initial nonzero factor needed in the separate quadratic-twist-witness lemma, if desired. The $a=cQ$ high reference is already a unit after (7)'s normalization by (5).

Here is a bound on the exceptional prime divisors uniform in $c$. For each of the three fixed CM characters and a fixed primitive generator period $\varpi_\nu$, put
$$
 {\cal E}_{\nu,m}=(2\pi/\sqrt3)^m
       L(\nu\eta^m,1)/(m!\varpi_\nu^{2m+1}) .
$$
Since $6\mid m$, the ideal character in this expression is the corresponding odd power of the elliptic character divided by $N^m$. The class-number-one finite coset calculation of R298 §3, with $m$ in place of 6, gives a finite sum of $[z^mw^m]\Theta_t(z,w)$ over fixed prime-to-conductor torsion $t$, times a fixed algebraic number to the power $O(m)$ and fixed coefficients. Indeed the reduced Kronecker coefficient is $e^*_{m,m+1}(t,0)/(m!A^m)$, $A=\sqrt3|\varpi|^2/(2\pi)$ on the base curve. The multiplier at a conductor generator $f$ is $\bar f^m/(6f^{m+1})$; converting between the base curve and the indicated fixed elliptic twist multiplies by a fixed sixth root to exponent $2m+1$. No varying torsion or level enters this coefficient formula.

To bound its denominator let $U_t(z)=e^{-\bar t z/A}\sigma(t+z)/\sigma(t)$. For nonzero torsion $t$, $X_t'=2Y_t,\ Y_t'=3X_t^2,\ Z_t'=-X_t,\ U_t'=Z_tU_t$, with $Z_t(0)=\zeta(t)-\bar t/A$ algebraic: the torsion zeta addition law, or its fixed multiplication formula, gives this over a fixed number field. For example for an integer $n$ stabilizing $t$ modulo the lattice with $n>1$, the reduced zeta addition identity $\zeta(nz)-n\zeta(z)$ is rational and evaluation at $t$ gives $(1-n)(\zeta(t)-\bar t/A)$. Choose $n\equiv1\bmod\operatorname{ord}t$ to avoid poles at $t,nt$. The derivatives of the displayed polynomial system have integral polynomial coefficients in the initial values and degree increasing by at most a fixed constant per differentiation. Thus their degree-$j$ Taylor coefficients have denominators dividing $D^{O(j+1)}j!$ for an integer $D$ independent of $j$. For $\sigma$ at zero use a fixed $t_0$ with $2t_0\ne0,\ X_{t_0}'(0)\ne0$. The sigma addition identity gives $\sigma(z)$ as a fixed multiple of $(X_{t_0}(z)-X_{t_0}(0))U_{t_0}(z)^2/U_{2t_0}(z)$, normalized by derivative 1. Inverses of series with constant 1 preserve the $D^{O(j)}j!$ bound by the composition formula and $\prod j_i!\mid j!$. For $\sigma(w)/w$, the bound uses $(j+1)!$; every product in the reciprocal satisfies $\prod(j_i+1)!\mid(2j)!$ for positive $j_i$ of sum $j$. Finally
$$
                 w\Theta_t(z,w)=
                 \frac{w}{\sigma(w)}\,\frac{U_t(z+w)}{U_t(z)} .
$$
Its total-degree-$n$ coefficients thus have denominator dividing $D^{O(n+1)}(2n)!$. The needed coefficient of this regular series has total degree $2m+1$. Cauchy's estimate on a fixed analytic bidisk bounds every complex conjugate by $C^{2m+1}$; the same result follows for conjugate algebraic initial data from their analytic polynomial differential systems. The log norm of the numerator ideal of each nonzero ${\cal E}_{\nu,m}$ is consequently $O(m\log(m+2))$. For $p>4m+2$ outside fixed support it has no $p$-denominator.

To keep the archimedean normalization explicit, §38(A) gives $T_m^2=C\Omega_A^{-2m-2}\Gamma(m+1)(2\pi/\sqrt3)^mL(\nu_m,1)L(\nu_*,1)$, since the CST factor is $C_\infty=4^m\pi^{m+2}/m!$. Substituting the definition of ${\cal E}_{\nu,m}$ gives exactly $C(m!)^2{\cal E}_{\nu,m}L_*^{\rm alg}(\varpi_\nu/\Omega_A)^{2m+1}(\varpi_*/\Omega_A)$. The two period ratios are fixed nonzero algebraic numbers because the fixed CM curves are isogenous with the specified algebraic differentials. Thus no varying factorial is hidden in a unit.

The genuine original CST square for each of the foregoing fixed families expresses $h_{c-1}(A)^2$, up to a fixed nonzero algebraic number and powers of fixed algebraic numbers, as $(m!)^2{\cal E}_{\nu,m}$ times the fixed rank-zero central value in its CM period. This is the archimedean weight/period computation of the literal-square formula: the factor $\Gamma(m+1)(2\pi/\sqrt3)^m$ of CST multiplies the raw moving central value and the normalized CM period power; in the quotient the ratio of the base/reference CM periods is an algebraic number to a linear power. The fixed local test types do not vary with $m$, and the fixed constants are algebraic by evaluating at one nonzero weight. Hence, apart from a fixed set and primes $\le4m+2$, any prime where some such algebraic physical evaluation fails to be a unit divides a nonzero numerator of the stated height bound.

For $p\in[X,2X]$ in the fixed prime progression and $c\le Y=o(X)$ in the fixed weight progression, the number of exceptional pairs is $O(Y^2\log(Y+2)/\log X)$: sum the preceding log norms and charge at least $\log X$ per rational prime. There are $\asymp XY/\log X$ eligible pairs by the prime number theorem in the fixed progression. For $Y=X/(\log X)^{1+\epsilon}$, $\epsilon>0$ fixed, the exceptional proportion tends to zero. Markov's inequality shows that on a subset of relative density one of those primes, a proportion tending to one of the eligible $c$'s have all these unit readings. In particular at each such prime one gets $\gg p/(\log p)^{1+\epsilon}$ distinct original angular exponents for which the low companion factor can be removed and both references have the indicated units. If all $c\le Y$ are required to succeed simultaneously, $Y=\sqrt X/\log X$ suffices by the union bound. These lower bounds do not say that arbitrary Teichmüller conjugation preserves a valuation; each arithmetic weight and its toric testing character were changed together.

Primary sources: Bannai–Kobayashi, “Algebraic theta functions and $p$-adic interpolation of Eisenstein–Kronecker numbers”, Duke Math. J. 153 (2010), Theorem 1.17, https://arxiv.org/pdf/math/0610163 . Cai–Shu–Tian, Algebra & Number Theory 8 (2014), (2-1) and Theorems 1.8–1.9, https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf . Kato, Astérisque 295 (2004), §15.8 and (15.16.1), https://archive.numdam.org/item/AST_2004__295__117_0.pdf . Burungale–Kobayashi–Ota, JIMJ 23 (2024), §3.3.1 and Corollary 4.11(i), https://doi.org/10.1017/S147474802300021X . The physical Gaussian transforms, the full $B_p$, the adapted trace and the original full-Sha implication are those of R295 and R303.

## 53. 真实循环同源球面的全Witt整坐标与原周期精确尺度

**状态：本节所列恒等、整性及比较已证明；原指定读数的独立非零或目标估值上界仍未证明。**

Fix the good inert $p,Q=p^2,d=p+1,H=E_{p-1}$, and the real fine marked $A$-disk and its $d$ marked neighbours as in the preceding notes. Write $u$ for the Fourier parameter. All forms used in the norms in the first part have level one. The individual toric theta forms later have their original fixed tame level and normalization.

### 53.1. Cyclic norms and a Frobenius congruence with its full precision

For a classical level-one form $F$ of weight $h$ with Fourier constant 1 set
$$
 T_n(F)(E,\omega)=
   \prod_{\substack{D\subset E[p^n]\\D\ \mathrm{cyclic},\ |D|=p^n}}
       F(E/D,(\varphi_D^*)^{-1}\omega),\qquad
 S_n(F)=T_n(F)/T_n(F)(\infty),\quad S_0(F)=F .
$$
We use the characteristic-zero cyclic correspondence for this product. For a Tate quotient whose kernel has multiplicative part $p^a$, the pullback of the standard multiplicative differential has multiplier $p^a$. Put $b=n-a$. Its remaining branches give the usual Fourier parameters $\zeta_{p^b}^{\,t}u^{p^{a-b}}$; require $p\nmid t$ when both $a,b>0$, and keep all $t\bmod p^b$ for $a=0$, with the single branch for $b=0$. This lists all cyclic subgroups, of total number $p^{n-1}d$. In particular
$$
 T_n(F)(\infty)=p^{h e_n},\qquad
 e_n=n+\sum_{a=1}^{n-1}a(p^{n-a}-p^{n-a-1})
        =1+p+\cdots+p^{n-1}.
$$
Dividing by this constant divides each Fourier factor by its own differential multiplier $p^{ah}$. The remaining finite product of integral Fourier series has integral coefficients, integral powers of $u$ and constant 1, by Galois symmetry and full periodicity. The generic product is a genuine holomorphic modular form: the quotients and complete set of kernels are algebraic, and regularity at the cusp follows from these expansions. The integral $q$-expansion principle gives the stated good-prime integral models. Let $N=S_1$, so $B_1=N(H)$ is the original full Hecke norm, with its factor $p^{-(p-1)}$.

For $n=1$ put $m_n=d$; for $n\ge2$ put $m_n=p$. When composing one isogeny with a nonbacktracking length-$n$ path, every length-$(n+1)$ endpoint occurs once and every length-$(n-1)$ endpoint occurs $m_n$ times. In the latter case the actual composition includes multiplication by $p$. Hence it transports the differential from the shorter endpoint by an additional $p^{-1}$, giving an extra $p^h$ per such path. Before normalization the product formula is
$$
 T_1(T_n(F))
 =p^{h\,m_n\,|\mathrm{Sph}_{n-1}|}\,
       T_{n+1}(F)\,T_{n-1}(F)^{m_n}
$$
where $|\mathrm{Sph}_0|=1$. There is no tame diamond since $F$ has level one. Dividing each side by its actual just-computed Fourier constant gives the exact identity
$$
                         N(S_n(F))=S_{n+1}(F)S_{n-1}(F)^{m_n}.
\tag{A}
$$
Multiplication of normalized forms is compatible with $N$. In particular $N^3H=S_3(H)B_1^{\,2p+1}$, including all central differential factors through the normalization.

Define
$$
                   B_r=\prod_{j=1}^r S_{2j-1}(H),\qquad B_0=1 .
$$
Their weight is $Q^r-1$, since $S_{2j-1}(H)$ has weight $(Q-1)Q^{j-1}$. In particular $B_2=N^2(B_1)/B_1^{2p}=B_1S_3(H)$ is holomorphic of weight $Q^2-1$. Each $B_r$, $r\ge1$, vanishes at every actual $Q_C$ since $B_1$ does. Its coefficients have no new denominators at $p$.

On Fourier series let $Vf(u)=f(u^p)$ and $Uf(u)=\sum_n f_{pn}u^n$, so $UV=1$. The actual Tate product for any normalized form gives $\log N(F)=(V+pU)\log F$. The normalized logarithms here converge as formal series, and $\log H\in p\mathbf Z_p[[u]]$ because $H(u)\equiv1\bmod p$ and its constant is 1. Put $M=V+pU$. From (A), the operator taking $\log H$ to $\log S_n(H)$ satisfies the spherical recursion $S_2=M^2-(p+1)$, $S_{n+1}=MS_n-pS_{n-1}$ for $n\ge2$. For the sum $S_n+S_{n-2}+\cdots$ of these log operators the recursion starts with $1,M,M^2-p$ and continues with the same Hecke recursion. Since $UV=1$, induction gives $\sum_{i=0}^n p^i V^{n-i}U^i$ for it. Hence
$$
   \log B_r=\sum_{i=0}^{2r-1}p^i V^{2r-1-i}U^i\log H .
$$
Subtract $V^2\log B_{r-1}$. For $r\ge2$ the only survivors have $i=2r-2,2r-1$. Exponentiation yields
$$
       B_r(u)\equiv B_{r-1}(u^Q)\pmod {p^{2r-1}}\quad(r\ge2),
       \qquad B_1(u)\equiv1\bmod p.                       \tag{B}
$$
At a cusp of any of the fine tame covers the level-one substitution has the form $u\mapsto\epsilon t^w$, up to the compatible choice of Tate parameter. The Frobenius lift on the new expansion applies $\sigma_p^2$ to the prime-to-$p$ coefficients and sends $t\mapsto t^Q$, so it sends $\epsilon t^w$ to $\epsilon^Q t^{wQ}$. Thus the same precision holds on every such chart, without assuming the marker is itself fixed by Frobenius.

### 53.2. Integral polynomial coordinates and their exact value on the neighbours

For a homogeneous symbol $X$ of weight one form recursively
$$
 W_0(X)=X,\qquad
 p^r W_r(X)=XB_r-\sum_{j=0}^{r-1}p^j W_j(X)^{Q^{r-j}}\quad(r\ge1).
                                                               \tag{C}
$$
The resulting polynomial has coefficients in the ring of rational modular forms on the generic fibre, with possible powers of $p$ downstairs; every term has homogeneous weight $Q^r$. The integrality being asserted is after substituting a physical Fourier lattice label $X=x/\sqrt{b_0}$ or its conjugate, with fixed positive rational determinant $b_0$ prime to $p$. These labels belong to order unramified at $p$ of residue degree at most two at the chosen place, apart from the fixed prime-to-$p$ lattice denominator. In particular they are fixed by $\sigma_p^2$.

To see the asserted integrality, write $Y_r=XB_r$, $\phi(f)(u)=\sigma_p^2(f)(u^Q)$ in the chosen tame expansion, and $Y_0=X$. From (B), $Y_r\equiv\phi(Y_{r-1})\bmod p^r$. Suppose $W_i(X)$ has integral Fourier coefficients for all $i<r$; then $\phi(W_i)\equiv W_i^Q\bmod p$. Raising this congruence to the power $Q^{r-1-i}$ gives divisibility by $p^{1+2(r-1-i)}$, by successive binomial expansion (an exponent zero here means that one starts with the first-power congruence). Multiplication by $p^i$ consequently gives at least $p^r$. Apply $\phi$ to the defining ghost equality in degree $r-1$, including the term with index $r-1$, and substitute these congruences. What remains is exactly the numerator in (C) modulo $p^r$. This proves the induction. It uses the full congruence of the modular sphere norms, not an integrality assumption on a formal Frobenius quotient at a supersingular point.

If $v_p(X)=s\ge0$, the same formula and induction show
$$
 v_p(W_r(X))\ge\max(s-r,0),\qquad
          W_r(p^r y)\equiv y\bmod p .
\tag{D}
$$
For $s\ge r$ use $v_p(p^jW_j^{Q^{r-j}})\ge j+(s-j)Q^{r-j}\ge s+1$ for $j<r$. This also gives the stated reduction since $B_r\equiv1\bmod p$. For smaller $s$, integrality was just proved.

On every physical $Q_C$ all $B_i$ with $i\ge1$ are zero as genuine global sections. Homogeneously specializing (C) gives $W_r(X)=\lambda_r X^{Q^r}$ in that fibre, where
$$
 \lambda_0=1,\qquad
 \lambda_r=-p^{-r}\sum_{j=0}^{r-1}p^j\lambda_j^{Q^{r-j}},\qquad
 v_p(\lambda_r)=-\frac{Q^r-1}{Q-1}.                       \tag{E}
$$
Indeed the summand at $j$ has valuation $j-(Q^r-Q^{r-j})/(Q-1)$ by induction. Its difference in passing from $j$ to $j+1$ is $1-Q^{r-j-1}<0$ whenever $j<r-1$. Thus the last summand alone has minimum valuation. The entire rational $\lambda_r$, not just its valuation, is retained in the toric normalization.

For comparison one may use a slightly different integral polynomial in the second step with no rational unit ambiguity at a neighbour: $Z_1=(X^Q-B_1X)/p$, $C=(B_2-B_1^{Q+1})/p$, and $Z_2=(Z_1^Q-B_1^Q Z_1+CX)/p$. Here $C$ is integral modular of weight $Q^2-1$, and $C(Q_C)=0$. If $b=(B_1(u)-1)/p$, (B) shows $C\bmod p=b^Q-b$. Since $Z_1\bmod p=(X^Q-X)/p-Xb$ and the first term belongs modulo $p$ to $\mathbf F_Q$, $Z_2$ is integral after each lattice substitution. At the neighbours $Z_2=X^{Q^2}/p^{Q+1}$. Formulas (C)–(E) give one consistent choice at all depths.

### 53.3. Actual modular forms and the depth of the physical finite reader

Keep the full fixed tame Weil transform of the preceding finite-difference proof. For the original plus projected model write its Fourier expression as $\sum\Phi(x)X^m u^{Nx/b_0}$, allowing a fixed finite sum and reading $X$ in its actual orientation. For $c\equiv1\bmod24,\ c\ge25$, apply its linear theta construction to
$$
 {\cal F}_{j,r,c}(u)=p^r\sum_{x\ne0}\Phi(x)X^{-1}W_r(X)^c u^{Nx/b_0}.
                                                               \tag{F}
$$
This is an honest weight-$cQ^r$ modular form on the fixed tame cover, not merely a formal series: expand the polynomial (C); all powers of $X$ occurring in $W_r$ are $1\bmod Q-1$ and positive. Thus every needed harmonic monomial after dividing by $X$ has positive degree congruent to $c-1\bmod Q-1$, hence a multiple of 24 as required for the fixed projected theta family. Its coefficient is a modular form of exactly the complementary weight, with at worst a $p$-power rational denominator before taking the sum. Apply (D) coefficientwise: for $s=v_p(X)<r$ the prefactor has valuation at least $r-s$, and for $s>r$ the entire summand has valuation at least $(c-1)(s-r)$. The $s=r$ terms are integral. The omitted origin has zero contribution in the polynomial theta expression. The $q$-expansion principle then proves integrality. The full original phase under $x=p^r y$ is $\kappa(p)^r\sigma_p^{2r}\Phi(y)$, by iterating the checked tame finite Weil generators and keeping the good $p$-component integral. Thus the surviving layer of (D) gives, in the same weight,
$$
       {\cal F}_{j,r,c}\equiv \kappa(p)^r(h^{j,+}_{c-1})^{Q^r}\pmod p .
\tag{G}
$$
There is no residual marker or coefficient conjugation in this identity; $\sigma_p^{2r}$ is the $Q^r$-power on the residue coefficients. On each original physical neighbour one has the exact characteristic-zero equality
$$
         {\cal F}_{j,r,c}(Q_C)=p^r\lambda_r^c h^{j,+}_{cQ^r-1}(Q_C).
\tag{H}
$$
In particular use in the negative-ray proof its single Néron frame $E'$, parameter $x$, and $w$ with $x(Q_C)=\xi_C w=\varphi_C^*E'(Q_C)/\omega_*$. All the following are genuine radial averages:
$$
  \widehat P_{j,r,c}=\frac{p^r\lambda_r^c}{d\,w^{cQ^r}}P_{j,cQ^r}
     =\frac1d\sum_C({\cal F}_{j,r,c}/E'^{\,cQ^r})(Q_C).
$$
When the fixed lower-weight reference is a unit at $A$, (G) implies $\widehat P_{1,r,c}$ is a unit for every $r\ge1$ at this same prime. The resulting absolute valuation of $P_{1,cQ^r}/(d w^{cQ^r})$ is exactly $c(Q^r-1)/(Q-1)-r$. This includes the full cancellation of a growing $p$-denominator, beyond existence of nonzero in a local line.

For the auxiliary lower angular sum $\widehat Q_{\ell,c}=Q_{\ell,c}/(d w^c)$ use the second disk and the original normalized test $h'_{\ell,c-1}$. If $J_p'(0)=0$, the un-divided two-square equality from the previous note now imposes simultaneously
$$
    v_p(\widehat P_{17,r,c}\widehat Q_{1,c})\ge
                      2(1+2r+v_p(c))
              \qquad(c\equiv1\bmod24,\ c\ge25,\ r\ge1).
\tag{I}
$$
For a prescribed precision $M$ the actual test uses the coefficients on the two disks with $(u,v)\ge0,\ u+v<M$ at indices $(du,dv)$ in the physical frames $E'^{\,cQ^r}\boxtimes E'^{\,c}$, with factor $(w^d)^{u+v}$. Formula (I) is a consequence of the original central order combined with all the integral spherical Witt constructions. No extra divisibility or an upper bound at the target is claimed. In particular (G) alone cannot decide the first positive coefficient on that axis, since $h^{17,+}_{c-1}(A)=0$ already in characteristic zero.

The geometric inputs for these integral computations are the full Tate isogeny norm and the actual fine marked neighbours, the strict physical Hodge frame, and the finite Weil transforms proved in the preceding R295 notes. The conversion of the measured order to usual full Sha is R303; the needed two-square and Kato comparisons and the precise arithmetic $\xi^{-c}$ are in the multiple-angle note.

## 54. A common Hasse frame for the first decisive digit at the actual opposite neighbours

Write \(H=E_{p-1},d=p+1,Q=p^2,B=N(H)\) for the previous full Hecke norm and \(p\equiv23\bmod144\). Work over a finite unramified extension \(R/\mathbf Z_p\) containing the good tame markings, the chosen unitary coefficients and \(\mu_d\); enlarge it unramified if necessary. All valuations have \(v(p)=1\). Write \(A_*\) for the true inverse-Frobenius marking, \(A\) for the reduction/lift on the original equianharmonic disk, \(\omega_*\) for its source differential, and \(Q_C\) for the quotients of \(A_*\) by its \(d\) lines with the induced tame marking. The extension \(L/\operatorname{Frac}R\) of one line is totally tamely ramified of degree \(d\), the other lines are its cyclic conjugates, and the tangent characters of the quotient-line orbit are precisely the \(\xi_C\) of the original negative-ray reader. A choice of base line sets its character to 1. The goal is a single integral target Hodge frame \(E\), constant in weight, such that
\[
     \alpha_C=\varphi_C^*E(Q_C)/\omega_*
         =\xi_C w\,U_C,\qquad U_C\in1+p\mathcal O_L
\tag{1}
\]
for one eigenuniformizer \(w\). A uniform scalar in \(R^\times\) may change \(w\); it never changes the \(\xi_C\).

### The divided full Hecke norm

Let \(\mathscr D=(B-H^d)/p\), an integral level-one section of weight \(Q-1\). Integrality follows by the actual norm at the Tate cusp and the integral expansion principle. More precisely, put \(h=(H(q)-1)/p\); the norm formula \(\log B=(V+pU)\log H\) of the all-sphere note gives \(B(q)\equiv1+p h(q^p)\bmod p^2\). Thus \(\mathscr D(q)\equiv h(q^p)-h(q)\bmod p\). In the reduction the coefficient of \(h\) at \(n>0\) is \(a_p\sigma_{p-2}(n)\), where \(a_p=-2(p-1)/(pB_{p-1})\) is a unit by von Staudt--Clausen. At \(p\nmid n\), \(n\sigma_{p-2}(n)=\sigma_1(n)\) modulo \(p\); at \(p\mid n\) the theta operator gives zero. The normalized Eisenstein series \(E_{p+1}\) has \(q\)-expansion \(E_2\) modulo \(p\) (the usual Bernoulli congruence). Also \(\sigma_1(pn)=\sigma_1(n)\bmod p\). Comparing these expansions in the *same* weight \(Q+p\) gives
\[
      \Theta_{Q-1}\mathscr D
       =\gamma_p\left(E_{p+1}^{\,p}-\mathrm{Ha}^{\,d}E_{p+1}\right),
        \qquad \gamma_p=-a_p/24\ne0
\tag{2}
\]
in characteristic \(p\). Here \(\Theta_k\) is the Katz theta of weight shift \(p+1\). The Hasse invariant \(\mathrm{Ha}\) is the reduction of \(H\). Equation (2) is on the level-one moduli space and pulls back to the chosen fine component; it assumes no trivial Frobenius action on the finite theta tests.

### The cubic symmetry on the actual fine-level disk

Take a primitive cubic CM multiplier on \(A_*\) acting by \(a\in\mu_3\) on \(\omega_*\). In its prime-to-\(p\) full level basis it acts by one fixed invertible matrix \(M\). Pass to a sufficiently fine fixed full prime-to-\(p\) cover if the original test is written at a quotient level. The map sending the target basis to that basis times \(M^{-1}\) is a deck action (one may use the inverse convention for basis columns and invert both occurrences). This action on the points \(Q_C=(A_*/C,\varphi_C\eta_*)\) sends \(Q_C\) to \(Q_{aC}\): the canonical isomorphism
\[
       i_C:A_*/C\longrightarrow A_*/aC,\qquad
       i_C\varphi_C=\varphi_{aC}[a],
\]
identifies the corrected basis \(\varphi_C\eta_* M^{-1}\) with \(\varphi_{aC}\eta_*\). At the special CM point the target endomorphism is the Frobenius transform of \([a]\), of tangent multiplier \(a^p\). It also lifts on the equianharmonic target \(A\), and has the same matrix in its actual tame basis there (prime-to-\(p\) level lifts uniquely). Consequently the deck action stabilizes this one formal disk. Its linearization on the Hodge line, expressed as a pullback by \(i_C\) on the orbit, has scalar \(a^p\) at the center. Since 3 is invertible, averaging any local generator with its cubic eigencharacter yields an integral unit frame \(E\) on the disk with
\[
                         i_C^*E(Q_{aC})=a^p E(Q_C).
\tag{3}
\]
This construction concerns the local Hodge frame. It does not assert cubic invariance of an entire projected modular form on a fixed fine component.

Use \(t=H/E^{p-1}\) as uniformizer; the zero of \(\mathrm{Ha}\) is simple. Moreover \(t(A)=0\) already in characteristic zero by the weight \(p-1\not\equiv0\bmod3\). In this coordinate the action sends \(t\) to \((a^p)^{1-p}t\), a primitive cubic rotation. Write \(\mathrm{KS}(E^2)=u(t)\,dt\), with the Kodaira--Spencer normalization of the Tate \(q\) derivative. Since \((a^p)^2=(a^p)^{1-p}\), \(u\) is a unit series in \(t^3\). By rescaling and allowing an unramified extension, first normalize \(u(0)=1\bmod p\): a change \(E\mapsto A E\) changes this constant by \(A^{p+1}\) for a constant \(A\). Modulo \(p,t^{p-1}\) a further replacement \(E\mapsto S(t)E,\ S(0)=1,\ S\in k[[t^3]]^\times\), sends the parameter to \(t S\) to the required degree and sends the differential to \(S^2u\,dt\). To impose coefficient 1 solve
\[
                        V-tV'=u,\qquad V=S^{-1}.
\]
The coefficient of \(t^n\) is multiplied by \(1-n\). The only resonance up to \(p-2\) is \(n=1\), where the given series has zero coefficient. We can choose \(V\) supported on multiples of three. Lift the resulting finite unit polynomial in \(t^3\) to obtain an integral cubic eigenframe, still denoted \(E\), with \(u\equiv1\bmod(p,t^{p-1})\).

Put \(D=\mathscr D/E^{Q-1}\). In this frame the exact local characteristic-\(p\) formula is
\[
 (\Theta_k f)/E^{k+p+1}=
        \big(t\,d(f/E^k)/dt -k(f/E^k)/(p-1)\big)/u.
\]
It follows either by the Serre-derivative cancellation or by differentiating the ordinary Igusa trivialization. For \(k=Q-1\) the second term is \(-D\). The right side of (2), in the frame, is a constant modulo \(t^{p-1}\): the \(p\)-th power has no variable term there and \(t^d\) is zero there. It follows that \((t\partial_t-1)D\) is a constant to this order. The potential coefficient at \(t^1\) is zero because \(D\) has trivial cubic character. We obtain
\[
                      D(t)\equiv D(0)\pmod{(p,t^{p-1})}.
\tag{4}
\]
The actual equation of the \(d\) neighbours is \(t_C^d=-pD(t_C)\), since \(B(Q_C)=0\). Each \(t_C\) is a uniformizer by the original ordinary-to-supersingular degeneration of this isogeny fibre (equivalently its Eisenstein equation); hence \(D(0)\) is a unit. Hensel's lemma on principal units gives
\[
 w_C^0=t_C\big(D(0)/D(t_C)\big)^{1/d},\qquad
 (w_C^0)^d=-pD(0),\qquad w_C^0/t_C\in1+\mathfrak m_L^{p-1}.
\tag{5}
\]
The \(w_C^0\) are the actual cyclic conjugates of the base-line root. Their ratios are the original \(\xi_C\): the first-order ratios are those of the physical quotient uniformizers, independent of replacing a uniformizer by an integral unit times it, and reduction is injective on \(\mu_d\).

### The source fibre in the two actual components

Use the Deligne--Rapoport local special fibre of the fine good tame \(\Gamma_0(p)\) correspondence. Its completed strictly local ring is \(k[[x,y]]/(xy)\); the two branches are the moduli of Frobenius and Verschiebung with the prescribed prime-to-\(p\) marking. On the Verschiebung branch use as parameter \(x\) the *target* parameter \(t\); the source is its relative Frobenius, with the corresponding level transport. On the Frobenius branch take \(y\) to be the source parameter. If \(s\) is an integral coordinate at the source vanishing at the fixed \(A_*\), in the special nodal ring it therefore restricts to \(y\) on the Frobenius branch (after the choice of \(y\)), and to \(\ell(x^p)\), \(\ell(0)=0,\ell'(0)\ne0\), on the Verschiebung branch. This follows from the actual degeneracy maps, even when the coefficient field/marking is Frobenius-conjugated. Since an element in the nodal ring is uniquely its two restrictions agreeing at the origin, the image is **exactly**
\[
                        s=y+\ell(x^p).
\tag{6}
\]
In the fixed-source special fibre it follows that \(y=-\ell(x^p)\) and \(x^{p+1}=0\) up to an invertible factor. Modulo \(x^p\) the map from the nodal ring therefore factors through the actual Verschiebung branch \(y=0\); it has not been deduced just by setting \(xy=0\). Similarly the target parameter is \(x+\ell'(y^p)\) for a series \(\ell'\) vanishing at zero, hence equals \(x\) in this truncation. The special fibre of the physical local line ring has length \(d\) and \(t_C\) is its uniformizer, so this computation describes exactly its quotient by \(\mathfrak m_L^p\).

On that branch the source elliptic curve is the relative Frobenius twist of the target, and the isogeny is Verschiebung \(V\). On Hodge lines \(V^*E=t E^{(p)}\), by the very definition of the Hasse invariant in the given frame. Relative to any integral frame extending \(\omega_*\) on the source, \(E^{(p)}\) differs at the target by an invertible series in \(x^p\), since both are pulled along this Frobenius map with the fixed residue-field conjugation. It is a nonzero constant on the truncation just proved. Thus for one lift \(c_0\in R^\times\), at all conjugate physical lines,
\[
                   \alpha_C\equiv c_0 t_C\pmod{\mathfrak m_L^p}.
\tag{7}
\]
The constant belongs to the unramified field of the fixed marked data. This is a calculation in characteristic \(p\) because \(\mathfrak m_L^p\) contains \(p\).

### The two extra graded pieces and the trace

Equations (5),(7) show \(\alpha_C/(c_0w_C^0)\in1+\mathfrak m_L^{p-1}\). By (3) and \(i_C\varphi_C=\varphi_{aC}[a]\) one has \(\alpha_{aC}/\alpha_C=a^{p-1}\). This is exactly the change of \(\xi_C\) on the line orbit. It also follows from (5) and \((a^p)^{1-p}=a^{p-1}\) in \(\mu_3\). Therefore this ratio is invariant under the order-three subgroup on the *actual* conjugate lines. In the cyclic totally ramified field its action on the \(n\)-th graded piece is a primitive cubic root to power \(n\), by (5). The two powers \(n=p-1,p\) are nontrivial, because \(p\equiv2\bmod3\). Invariance gives \(\alpha_C/(c_0w_C^0)\in1+\mathfrak m_L^{p+1}=1+p\mathcal O_L\). This proves (1) with \(w=c_0w_{C_0}^0\).

Finally let \(k\) be any of the matched original weights, \(s=v_p(k)\), and \(f=H_k/E^k\) the disk function of an actual integral weight-\(k\) test section, with zero reduction at the marked \(A\). At every physical neighbour \(f(t_C)\in\mathfrak m_L\). By (1), \(U_C^k-1\in p^{s+1}\mathcal O_L\). The average is invariant under the whole Galois group, and \(d\) is a unit. Consequently
\[
 \frac1d\sum_C U_C^k f(t_C)
       \equiv \frac1d\sum_C f(t_C)\pmod {p^{s+2}R}.
\tag{8}
\]
The left side is the true normalised \(\xi^{-k}\) toric reader. This applies to the original integral Witt tests at all depths: their zero at the reduction of \(A\) follows from their proven Frobenius reduction and \(h^{17,+}_{c-1}(A)=0\). It also applies to the integral uncorrected tests at \(k=p(p-B_0)\) with fixed \(B_0\) divisible by 24. Thus the digit \(p^{s+1}\) which could separate minimal rank from higher order is read by the unweighted whole trace in this one frame, on the original disk. Higher digits require the actual frame or a stronger calculation. No nonzero value of this digit across primes follows from (8).

Primary geometric source: P. Deligne and M. Rapoport, [“Les schémas de modules de courbes elliptiques”](https://www.math.uni-bonn.de/people/rapoport/myalggeom/preprints/Lesschemas.pdf), Ch. V, §1.15 (the identity/Frobenius degeneracy maps), Théorème 1.16 (the two transverse components), §§1.17–1.18 (the fine full-level version, including the level transport under the square of the involution), and §§1.19–1.20 (the regular integral node). Ch. VI, Théorème 6.9 also describes the coarse-model automorphism exponent; here the fine level has trivial automorphisms, so the exponent is one. This is the elliptic-curve model itself. The Katz theta/Hasse and the physical finite normalization are those of the preceding original papers.

**状态：本节只付原邻点的共同框及首判别位比较；原第三/四位的独立非零尚未证明。**

## 55. The Hodge root of the divided norm and the third digit on the original fixed angle

We use the fixed tame fine marking and its true inverse-Frobenius source \(A_*\), the actual \(d=p+1\) neighbours \(Q_C\), \(Q=p^2\), and the complete physical angle \(\xi_C\) with the base value 1. Work over an unramified DVR \(R\) containing the chosen marked data and roots of unity, extending unramified when needed. Put \(H=E_{p-1}\), \(N(H)=B_1\), and \(\mathscr D=(B_1-H^d)/p\), of weight \(Q-1\). We take the inert progression of §54, \(p\equiv23\bmod144\), outside the fixed exceptional primes.

### 1. One specified root frame

On the open set of the integral fine curve where \(\mathscr D\) is invertible, the frames \(E_D\) satisfying \(E_D^{Q-1}=\mathscr D\) form a finite étale torsor: \(Q-1\) is a unit. The preceding flat Hasse frame calculation gives invertibility at the specified \(A\). Choose one such root on its complete formal disk by fixing the value in the residue field after an unramified enlargement; this states the whole normalization ambiguity explicitly. Write
\[
                         t=H/E_D^{p-1},\qquad \mathrm{KS}(E_D^2)=u(t)\,dt.
\]
Then \(t^d=H^d/\mathscr D\) is a *global* weight-zero rational function, without the root ambiguity, and \(t(Q_C)^d=-p\) at every original neighbour. In the cubic eigenframe \(E\) constructed in the previous paper, \(\mathscr D/E^{Q-1}=D_0+O(p,t_E^{p-1})\), \(D_0\) a unit. The ratio \(E_D/E\), normalized by its center constant, is therefore \(1+O(\mathfrak m_L^{p-1})\) at each line, where \(L/\operatorname{Frac}R\) is the true line extension of degree \(d\). The root with that center constant is cubic invariant as a frame *ratio*, since the cubic character of \(D\) has exponent \(Q-1\). As in the previous paper the two nontrivial cubic graded pieces of exponents \(p-1,p\) improve this to \(1+p\mathcal O_L\). Thus the physical frame estimate applies also to \(E_D\). More explicitly, choose \(z=t(Q_{C_0})\), so \(t(Q_C)=\xi_C z\) by the first-order label and \(z^d=-p\). There is one common \(c_*\in R^\times\), independent of weight and line, such that in the new frame
\[
   \alpha_C=\varphi_C^*E_D(Q_C)/\omega_*
       =c_*\xi_C z\,U_C,\qquad U_C\in1+p\mathcal O_L.
\tag{1}
\]
Indeed the old \(w_C^0\) of the previous paper was \(t_E(C)(D_0/D(C))^{1/d}\); the new \(t(Q_C)\) is exactly \(t_E(C)D(C)^{-1/d}\), with the compatible roots. Hence these are proportional by *one base constant*, and the change of the Hodge frame has the indicated constant residue. One does not set \(c_*=1\) unless it actually is so for the chosen source differential. Put \(w=c_*z\).

For any physical matched weight \(k\), \(s=v_p(k)\), write \(f=h/E_D^k\) for the disk series of an integral section. If \(f(0)\equiv0\bmod p\), the original weighted sum \(P_h=\sum_C\xi_C^{-k}\alpha_C^k f(t_C)\) satisfies
\[
      \frac{P_h}{d\,w^k}\equiv
      \frac1d\sum_C f(\xi_C z)=\sum_{\ell\ge0}(-p)^\ell f_{\ell d}
                 \pmod {p^{s+2}R}.
\tag{2}
\]
All errors are in \(p^{s+1}\mathfrak m_L\) before averaging and in \(p^{s+2}R\) after Galois descent. This digit consequence is independent of the residue-root choice if \(E_D,t,z,w,c_*\) are changed together. In particular it is the original toric reader with its source Néron factor. The condition at the center is needed for the last extra digit.

In this root frame the level-one equation for the divided norm proved in §54 becomes an exact equation for the reduced Kodaira--Spencer function. Set \(e(t)=E_{p+1}/E_D^{p+1}\), \(\gamma_p=-a_p/24\) for the unit \(a_p=-2(p-1)/(pB_{p-1})\). Since the coefficient of \(\mathscr D\) is identically 1, the local Katz formula gives
\[
                 \bar u=-\gamma_p^{-1}/(\bar e^{\,p}-t^d\bar e).
\tag{3}
\]
Bars denote reduction in the entire local series. In particular \(\bar e(0)\ne0\) and \(\bar u(0)\ne0\). The full root frame is cubic equivariant, so \(e(t)\in R[[t^3]]\) (weight \(p+1\)). Hence \(\bar u(t)=\bar u(0)\bmod t^d\). These statements about \(u\) in characteristic \(p\) do not replace its true integral lift when a coefficient is divided by \(p\).

### 2. A same-angle comparison with a fixed companion

Choose a positive multiple \(B\) of 24, fixed independently of \(p\), so that the reference auxiliary \(h'_{1,B}(A)\) is nonzero. One may take \(B=24\cdot7^h\) for a sufficiently large fixed \(h\) on the simultaneous nonzero rank-zero Katz branches of the preceding multi-angle proof. Omit the prime divisors of this one fixed algebraic normalized evaluation and take \(p>B+4\). Set
\[
                c=B+1,\qquad b=p-B,\qquad k=pb,\qquad m=k-1.
\]
Then \(24\mid m\), \(k\equiv c\bmod d\), \(v_p(k)=1\), and \(\Theta^c\eta^{-1}\eta^{-m}=\Lambda^k\) literally. Use the same two-square identity and Kato tensor calculation as the simultaneous-angles paper: its only required exponents here are \(k\equiv c\bmod d,\ k\equiv1\bmod24\). Indeed \(\Theta_j^{-k}=\Theta_j^{-c}\), \(\lambda_{17,k}/\lambda_{1,k}=\rho^{-1}\), and \(\bar\lambda_{j,k}N^{1-k}=\psi_j\Lambda^k\); the common constant is \(\nu_j\Theta^c\eta^{-1}\) in both squares. All finite tests, primitive periods and the actual opposite torus are retained. The fixed low reference auxiliary sum divided by \(d w^c\) is a unit by reduction at \(A\) (the frame unit is the same in the ratio). The opposite high reference and target auxiliary are integral. Thus if the normalized high target \(\widehat P_{17,k}=P_{17,k}/(d w^k)\) is nonzero at valuation 2, it contradicts the lower bound 4 forced by \(T^4\mid\mathcal A\). This proves the original usual-full-Sha implication, not an implication at an altered finite angle.

Use a common-determinant true projected pair with minus monomial \(X^n\), plus monomial \(\bar X^n\), the same finite Schwartz \(\Phi\), and \(X=x/\sqrt{b_0}\) for the fixed rational determinant factor. This is the pair of the Gaussian proof: the rational orthogonal conjugation intertwines the inducing tests with each other and commutes with the entire finite Weil transform, with the same actual tame torus weights. A fixed \(1/\sqrt{b_0}\) common prefactor can be kept in \(\Phi\). Calculations can be performed at any one determining fine cusp; other component charts use the same orthogonal relation and conjugated marked data. No Frobenius is applied to \(\Phi\) in the next calculation. Put \(\epsilon=(\frac{b_0}{p})\). For a \(p\)-unit lattice label, \(\bar X^p\equiv\epsilon X,\ X^p\equiv\epsilon\bar X\). The \(q\)-derivative multiplies by \(N x/b_0=X\bar X\), with the fixed cusp width retained if fractional powers are used. Therefore exact comparison of expansions in the same weight gives
\[
 \Theta_k \bar h^{17,+}_{k-1}
       =\epsilon^b\,\mathrm{Ha}^{b+1}\bar h^{17,-}_{b+1},
 \qquad
 \Theta^{[B-1]}\bar h^{17,-}_{b+1}
       =\epsilon\,\mathrm{Ha}^{B}\bar h^{17,+}_{B}.
\tag{4}
\]
Every positive-degree monomial here vanishes on \(p\)-nonunits in the reduction. The first harmonics use \(X\bar X^{pb}=\epsilon^b X^{b+1}\), the second \(X^p\bar X^{B-1}=\epsilon\bar X^B\). The raises in iterates are the actual \(p+1\), and both displayed Hasse powers follow by comparing the original weights.

### 3. The third digit with its full connection

Let \(D_\ell^{\rm Ser}\) denote the Serre derivative and set
\[
 L_\ell h=H D_\ell^{\rm Ser}h-\frac{\ell}{p-1}hD_{p-1}^{\rm Ser}H,\qquad
 G=\big(L_k h^{17,+}_{k-1}
            -\epsilon^b H^{b+1}h^{17,-}_{b+1}\big)/p .
\tag{5}
\]
The first equation of (4) proves that \(G\) is an integral modular form of weight \(k+p+1\). Locally put \(f=h^{17,+}_{k-1}/E_D^k,\ g=h^{17,-}_{b+1}/E_D^{b+2},\ G_E=G/E_D^{k+p+1}\). Cancellation of the two connection terms in \(L_k\) and the definition of \(t\) give, in characteristic zero,
\[
       t f'=\epsilon^b t^{b+1}u g
                   +p\big(uG_E+b f/(p-1)\big).
\tag{6}
\]
At the cusp the same cancellation gives \(L_kh=H\theta h-kh\,\theta H/(p-1)\). If \(h_0(q)=(H(q)-1)/p\) and
\(\delta_X=(\bar X^p/(\epsilon X)-1)/p\) for unit \(X\), expansion of (5) modulo \(p\) gives
\[
 \bar G(q)=\epsilon^b b
       \sum_{p\nmid X}\Phi(x) X^{b+1}
                       \big(\delta_X-h_0(q)\big)q^{Nx/b_0}.
\tag{7}
\]
Terms from \(k\,\theta H/(p(p-1))\) vanish modulo \(p\), and the nonunit terms of the original difference are zero after division since \(b>1\). The fixed Weil coefficients remain exactly \(\Phi\). In particular this one divided difference contains both the norm and anti-norm parts: \(2\delta_X\equiv((N X)^{p-1}-1)/p+((\bar X/X)^{p+1}-1)/p\bmod p\), by squaring its defining unit. Numerators here always mean the actual \(p\)-adic lattice labels before reduction.

The central value \(f(0)=0\) holds in characteristic zero from the plus toric factor \(L(\psi_{17},1)=0\). We explain integrality of the quotient needed below. By (3), through local degree \(B<d\) every successive operator on the second expression in (4) has indicial factor \((n+2-B+i)/\bar u(0)\), \(0\le i<B-1\), on coefficient of degree \(n\). At \(n=B-1,B\) their products are nonzero in \(k\). The right hand side has both coefficients zero: the lower one by its power \(t^B\), the higher one by \(h^{17,+}_{B}(A)=0\). Hence \(\bar g_{B-1}=\bar g_B=0\) and \([t^B]u g\in pR\). Equation (6) at degree \(d\) now gives \(f_d\in pR\). Use (2) through \(p^3\), for which the frame error is strictly beyond the displayed digit. At degree \(2d\) equation (6) gives \(2d f_{2d}=\epsilon^b[t^{d+B}]u g\bmod p\); at \(d\) divide (6) by \(p\), keeping its \(G_E\) contribution. This gives the residue in the original fixed angular branch
\[
 \boxed{\
 \frac{\widehat P_{17,k}}{p^2}
 \equiv \frac{\epsilon^b}{2d}[t^{d+B}]u g
       -\frac{\epsilon^b}{d\,p}[t^B]u g
       -\frac1d[t^d]uG_E\pmod p .
 }\tag{8}
\]
The base constant \(c_*\) in \(\widehat P_{17,k}\) is the one in (1); the \((-p)^\ell\) on the right of (2) comes from \(z\), not \(w^d\). In the middle term one must evaluate \(u g\) to precision \(p^2\) in the actual chosen lifted root frame. In the other terms the explicit characteristic-\(p\) formula (3) applies. A successful nonzero residue at infinitely many primes would prove the original conclusion. No nonvanishing of (8) is inferred from a central value on the minus axis or from a nonmatched angular coefficient.

Sources and original interfaces: §54 for the true Verschiebung fibre and the norm equation, the Gaussian paper for the common projected finite transform, the simultaneous-angles paper for the CST squares, the primitive Kato comparison and the fixed auxiliary rank-zero progressions, and R303 for the signed coefficient and the usual-full-Sha implication.

**状态：共同根框、实际权k=p(p−B)的第三位公式及原Sha充分门已付；该三项完整剩余式的独立非零仍未证明。**

## 56. A fixed original angular block and integral radial derivatives

Assume the true \(c=B+1\) and \(p>B+4\) of the preceding root-frame paper, \(d=p+1,Q=p^2,H=E_{p-1}\). All true weights in this note are \(1\bmod24\) and \(c\bmod d\), and all have the identical \(\Xi_c=\Theta^c\eta^{-1}\) and fixed unit auxiliary reference. If \(J'_p(0)=0\), the original Kato and two-square comparison forces, for integral normalizations of every such target weight \(k\),
\[
             v_p(\widehat P_{17,k})\ge2(1+v_p(k))
\]
provided the reference at the same normalization is integral. The zero convention remains in force. We use \(E_D,t,z,w,\alpha_C\) of the preceding paper; in particular \(t_C=\xi_C z,\ z^d=-p,\ \alpha_C=\xi_C w U_C,\ U_C\in1+p\mathcal O_L\) and write \(\tau(g)=d^{-1}\sum_C g(t_C)\). For any integral test \(g\) whose central value is zero modulo \(p\), physical and unweighted averages agree through \(p^{v_p(k)+2}\).

### True angular moments and the third-sphere unit

Let \(B_1=N(H), B_2=B_1S_3(H)\). In any one true tame theta expansion use \(\bar X=\bar x/\sqrt{b_0}\), with the same physical finite Weil factor \(\Phi(x)\) as before, and write \(q^N\) for \(q^{Nx/b_0}\). For any positive \(m_0\equiv0\bmod24,\ m_0+1\equiv c\bmod d\) and \(0\le v<m_0\), form
\[
 T_v^{(m_0)}=\sum_{x\ne0}\Phi(x)\bar X^{m_0}
       \left(\frac{\bar X^{Q-1}-B_1}{p}\right)^v q^N .
\tag{1}
\]
Here the symbol in parentheses has weight \(Q-1\). Expanding yields a genuine modular form at the original fixed tame level, of weight \(k=m_0+1+v(Q-1)\). Each Fourier term for a \(p\)-unit is integral since \(B_1(q)\equiv1\bmod p\), \(\bar X^{Q-1}\equiv1\bmod p\). For a \(p\)-nonunit its valuation is at least \(m_0-v>0\). The origin has zero contribution, including after polynomial expansion. This proves integrality via the expansion principle. The statement holds in both target and reference models. Every original target (1) vanishes at the marked central \(A\) over characteristic zero: every positive-degree harmonic occurring after expansion is an original plus-row value and has the fixed factor \(L(\psi_{17},1)=0\). In the physical target frames at the neighbours, (1) is *exactly* \(p^{-v}h^{17,+}_{k-1}\) because \(B_1(Q_C)=0\). Thus, under original bad, \(\tau(T_v^{(m_0)}/E_D^k)\in p^2R\), even at \(v_p(k)=0\), with no unrestricted \(p\)-unit assumption on the high reference. Stronger physical divisibilities may be read at \(v_p(k)>0\) to the accuracy of the physical frame comparison.

There is a holomorphic, integral level-one form of weight \(Q(Q-1)\)
\[
                     K_0=\frac{S_3(H)-B_1^Q}{p}.
\]
Indeed \(B_2\equiv1\equiv B_1^{Q+1}\bmod p\) as expansions, so \(S_3=B_2/B_1\equiv1\bmod p\) at the Tate cusp and \(K_0\) is integral. If \(b_1=(B_1(q)-1)/p\), the all-spheres identity \(B_2(q)\equiv B_1(q^Q)\bmod p^3\) gives
\[
             \bar K_0(q)=b_1(q)^Q-b_1(q).
\tag{2}
\]
Equivalently \(B_1K_0=(B_2-B_1^{Q+1})/p\) as *integral* modular sections. In particular the right side of (2) has a representative whose value at the original supersingular disk is a unit.

Here is the direct finite-valuation proof of this last assertion. At the maximal \(p\)-adic CM source \(A\), every cyclic group \(D\subset A[p^n]\) of order \(p^n\) gives \(v(\mathrm{Hdg}(A/D))=1/(dp^{n-1})\) in a Néron frame, by Andreatta--Iovita, Lemma 3.1(b), printed p.659. The modulus \(p\) Hasse lift in this statement may be taken to be \(H\) since the displayed valuation is less than one. The exact pullback multiplier \(\alpha_D\) between Néron frames for the quotient has
\[
       v(\alpha_D)=\sum_{i=0}^{n-1}\frac1{d p^i}.
\]
Indeed in the source strict Lubin--Tate parameter each exact \(p^\ell\)-torsion parameter has valuation \(1/((Q-1)Q^{\ell-1})\), by the Newton polygon of the height-two Lubin--Tate series. There are \((p-1)p^{\ell-1}\) such points in \(D\). The formal quotient isogeny has Weierstrass degree \(p^n\): on the supersingular special elliptic curve its kernel is connected of full degree, so the reduced isogeny is purely inseparable of degree \(p^n\). The prepared monic polynomial has as roots the \(p^n\) distinct characteristic-zero formal parameters of \(D\); the remaining factor is a unit. Its linear coefficient therefore has valuation the sum of the valuations of the nonzero roots. This is exactly the valuation of the Hodge multiplier. The original product \(T_n(H)(A)\) has \(p^{n-1}d\) factors each of valuation \(1/(dp^{n-1})+(p-1)v(\alpha_D)\), for a total valuation \(p^n\). Dividing by the physical cusp constant \(p^{p^n-1}\) proves
\[
                           v(S_n(H)(A))=1\quad(n\ge1).
\tag{3}
\]
In particular \(K_0(A)\) is a unit since \(v(S_3(A))=1,\ v(B_1(A)^Q)=Q\). Its value is a unit at all the actual \(Q_C\), which specialize to the same point. This argument does not use interpolation on the conductor-\(p\) edge.

On \(p\)-unit labels define \(Y_X=(\bar X^{Q-1}-B_1)/p\), \(R_X=(\bar X^{Q-1}-1)/p\bmod p\) in \(\mathbf F_Q\). Then \(Y_X\bmod p=R_X-b_1(q)\). Thus for \(v+Q<m_0\) the following *same-weight* identity holds between integral original modular sections:
\[
   T_{v+Q}^{(m_0)}-B_1^{Q-1}T_{v+1}^{(m_0)}+K_0T_v^{(m_0)}
                              \equiv0\pmod p.
\tag{4}
\]
Indeed on each unit the reduction is \(Y_X^v(Y_X^Q-Y_X+b_1^Q-b_1)=0\); on nonunits all three original contributions vanish modulo \(p\) by the stated bound. This uses the actual Fourier labels, not an angular conjugation. In \(E_D\) on the physical disk we have \(B_1/E_D^{Q-1}=t^d+p\); equation (4) therefore gives
\[
 \bar f_{v+Q}(t)\equiv-\bar k_0(t)\bar f_v(t)\pmod{t^{d(Q-1)}},
 \qquad k_0=K_0/E_D^{Q(Q-1)},\quad k_0(0)\in R^\times .
\tag{5}
\]
Thus the sphere coefficient remains a unit in the entire low jet. The resulting polynomial at the center is \(Y^Q+\bar k_0(0)\), with one purely inseparable nonzero root. It does not give \(Q\) distinct residue roots. The bound \(v+Q<m_0\) is genuine. One can take arbitrarily long finite angular blocks by increasing \(m_0\) by a multiple of \(Q-1\), not by claiming that a single fixed \(m_0\) makes all moments integral.

### Actual divided radial derivatives on the same scale

Put \(a_j=cQ-jpd,\ n_j=c-1-j,\ 0\le j\le c-1\), and \(m_j=a_j-1=m_0(j)+n_j(Q-1)\). The positive integer \(m_0(j)=c-1+(p-1-j)d\) is strictly greater than \(n_j\). Put
\[
    L_k h=H D_k^{\rm Ser}h-\frac{k}{p-1}hD_{p-1}^{\rm Ser}H,\qquad
 P_j=\frac{H^{jd}}p
     \left(L^{[j]}h^{17,+}_{a_j-1}
           -\epsilon^j H^{(c-j)d}h^{17,+}_{c-1}\right).
\tag{6}
\]
All weights are \(cQ\) and the forms are integral by the unit-label \(q\) relation
\((X\bar X)^j\bar X^{a_j-1}/\bar X^{c-1}
 =(\bar X^{Q-1})^{c-j}(X/\bar X^p)^j\equiv\epsilon^j\bmod p\).
The actual running weight in \(L^{[j]}\) is \(a_j+i d\). The \(x=0\) and \(p\)-nonunit contributions vanish modulo \(p\).

In the root frame let \(I=(p,t^d)\), \(g_j=h^{17,+}_{a_j-1}/E_D^{a_j}\). Expanding \(\bar X^{m_0(j)}(\bar X^{Q-1})^{n_j}=\bar X^{m_0(j)}(pY_X+B_1)^{n_j}\) gives
\[
 g_j(t)=\sum_{\ell=0}^{n_j}{n_j\choose\ell}
                  p^{n_j-\ell}(p+t^d)^\ell C_{j,\ell}(t),
\tag{7}
\]
where \(C_{j,\ell}=T_{n_j-\ell}^{(m_0(j))}/E_D^{a_j-\ell(Q-1)}\) is an integral physical coefficient function. All these functions have zero central value over characteristic zero and their angular exponent is the same \(c\). In particular \(g_j\in I^{n_j}\). Under original bad, (1) and its fixed low companion give \(\tau(C_{j,\ell})\in p^2R\) for every \(\ell\), so
\[
                     [t^d]C_{j,\ell}=0\bmod p .
\tag{8}
\]
Indeed \(\tau(C)=-p C_d+p^2 C_{2d}+\cdots\) when \(C(0)=0\). This uses a separate original arithmetic weight at each lower coefficient. A vanishing value of \(g_j\) by itself would not imply (8).

For clarity, any finite composition and sum of the operators \(t\partial_t\) and integral multiplications \(U(t)\) with \(\bar U(t)\) constant modulo \(t^d\) takes such a \(C\) to another \(C^*\) with \(C^*(0)=0,\ \bar C^*_d=0\). Differentiation is diagonal on coefficients. A multiplier can only introduce an additional degree-\(d\) coefficient from the constant of \(C\), already zero, since its degrees \(1,\ldots,d-1\) vanish in the reduction. Hence \(\tau(C^*)\in p^2R\). This applies to \(u^{-1}\) and every \(t\partial_t\) derivative of it by the root-frame equation (3) of the preceding paper, and to every weight-dependent integer in \(L_{a_j+i d}\).

Now expand \((p+t^d)^\ell\) as \(\sum_{h=0}^\ell{\ell\choose h}p^{\ell-h}t^{dh}\). Applying any \(L^{[j]}\) to \(t^{dh}C\), first remove \(t^{dh}\), then replace each remaining logarithmic derivative by \(t\partial_t+dh\). This only changes the displayed integral constants in the preceding observation. On the actual root orbit \(t^{dh}=(-p)^h\). It follows term by term from (7),(8) that
\[
       \tau\!\left((L^{[j]}h^{17,+}_{a_j-1})/
                      E_D^{a_j+jd}\right)\in p^{n_j+2}R .
\tag{9}
\]
The other term of (6) contributes a multiple of \(p^{(c-j)+2}\) after removing \(H^{jd}\), since \(h^{17,+}_{c-1}(0)=0\) and \(\tau(h^{17,+}_{c-1}/E_D^c)\in p^2R\) by the low-weight source comparison. Finally \(H^{jd}/E_D^{(p-1)jd}=(-p)^j\) on the actual orbit. We obtain the common necessary condition
\[
             \tau(P_j/E_D^{cQ})\in p^{c}R\qquad(0\le j<c).
\tag{10}
\]
Here \(n_j+j=c-1\) and (6) has its actual denominator \(p\). The source return is fully paid in (8); no derivative was inferred merely by differentiating the zero of a different weight. (10) is for the unweighted whole trace of auxiliary expressions (6). These expressions need not themselves be the original automorphic toric period.

For comparison their exact first congruences at the \(q\) cusp can be specified. Put \(h_0=(H(q)-1)/p,\ F_\ell=\sum_{p\nmid X}\Phi(x)(X\bar X)^{-\ell}\bar X^{c-1}q^N\); write \(F_R,F_J\) for the similarly weighted \(F_0\) with factors \(R_X\) and \(J_X=(X/(\epsilon\bar X^p)-1)/p\) before reduction. Formal \(q\)-theta is denoted \(\theta\). At fixed \(j\),
\[
 \epsilon^{-j}\bar P_j(q)=
    (c-j)F_R+jF_J+(2j-c)h_0 F_0+
    2\sum_{\ell=1}^{j-1}{j\choose\ell+1}(\theta^\ell h_0)F_\ell.
\tag{11}
\]
Indeed \(L_k=H\theta-k(\theta H)/(p-1)\), with \(k=a_j+i d\equiv i\bmod p\). At precision \(p^2\) its \(j\)-fold composition has first correction
\(j h_0\theta^j+2\sum_{\ell=1}^{j-1}{j\choose\ell+1}(\theta^\ell h_0)\theta^{j-\ell}\).
For \(\ell\ge1\), the terms differentiating \(h_0\) contribute \(\sum_i {j-1-i\choose\ell}={j\choose\ell+1}\), and those from \(i\,\theta h_0\) contribute \(\sum_i i{j-1-i\choose\ell-1}={j\choose\ell+1}\). The two label contributions come from the exact unit ratio preceding (7); the Hasse factor inside the difference contributes \(-(c-j)d\,h_0F_0\). Nonunit terms vanish at this precision. Consequently the \(N\)-th finite difference in \(j\) at 0, for \(2\le N<c\), has expansion \(2(\theta^{N-1}h_0)F_{N-1}\bmod p\) in weight \(cQ\). Formulas (10) and (11) have *different precisions*. A first-order equality of \(q\)-expansions cannot be used as an equality modulo \(p^c\) of their values at the marked CM point. Nor does the existence of the fixed unit (3) show that the matched central derivative is nonzero.

Primary geometric source: F. Andreatta and A. Iovita, “Katz type p-adic L-functions for primes p non-split in the CM field”, Comment. Math. Helv. 99 (2024), Lemma 3.1 on p.659, https://ems.press/content/serial-article-files/48931?nt=1 . Other inputs are the original integral spherical products, the marked root Hodge frame, the fixed-rank-zero companion and the R303 original Selmer comparison established in the preceding notes.
