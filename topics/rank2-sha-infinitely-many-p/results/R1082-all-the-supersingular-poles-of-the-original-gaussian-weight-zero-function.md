# The weight-zero split genus digit as an explicit sum over all supersingular flags of level 32

**已证明。** 在 $K=\mathbf Q(\sqrt{-23})$ 的拆素构造中，原 $E_{219}$ 的带符号一阶读数在模 $p$ 后可直接用 $X_0(32)$ 上的有理函数计算。该函数在全部 $4(p-1)$ 个超奇异带标点各有一个简单极。极的系数与加法核都可由模曲线的 Hasse 不变量、标准微分和群法则给出。等式保留每个最大类、两条 $3$ 下降、全部 $73,q$ 下降与指定 $32$ 旗。折回原点对数时出现一次真正的剩余 Frobenius。此处没有得到该总和在无穷多个研究素数上非零。

## The actual Gaussian form of weight $p-1$

Write $X=X_0(32)$, with origin its cusp $\infty$. Let $f=\sum a_nQ^n$ be the normalized form of $E_1:y^2=x^3-x$ and let $\omega=f\,dQ/Q$ be the resulting differential on $X$. A fixed isogeny in the parametrization $X\longrightarrow E_1$ is harmless if its differential is retained: choose the differential on $E_1$ to pull back to $\omega$. Thus the two genus-one curves need not be identified as marked Weierstrass models. Exclude the fixed primes of bad integrality of these choices.

Take the ordinary split study primes of the split cubic-reference construction: $p>137$, $p\equiv1\bmod12$, $p$ split in $K$. Also retain its nonanomalous condition $a_p^6\ne1\bmod p$. Write $k=\overline{\mathbf F}_p$, $a=\bar a_p\in\mathbf F_p^\times$, and let $A$ be the Hasse invariant with expansion $1$ at $\infty$. If $\psi$ is the primitive Gaussian Hecke character of type $(1,0)$ for $f$, put $f_{p-1}=\theta(\psi^{p-2})$. The odd exponent $p-2\equiv-1\bmod4$ keeps the primitive dyadic conductor and the rational weight-$p-1$ form of trivial nebentypus. Set
$$
                  G=\overline{f}_{p-1}/A,\qquad
                  U=A/\bar f^{(p-1)/2}.
$$
Both are rational functions on the coarse curve $X_k$. In the Fourier variable $Q$, for $p\nmid n$ the coefficient of $Q^n$ in $G$ is $\bar a_n/n$. Indeed $\psi(\mathfrak a)^{p-2}$ reduces to $1/\psi(\mathfrak a)$ at the selected split Gaussian place; multiplication by $n$ changes this to the conjugate Gaussian generator, with the same full ideal sum. At $p$ the unit Euler root of the high form reduces to $a^{-1}$ and its other root reduces to zero. It follows at every Fourier index that
$$
    G(Q)=\sum_{j\ge0}\sum_{p\nmid n}a^{-j}
                    \frac{\bar a_n}{n} Q^{p^jn}.
                                                        \tag{1}
$$
In particular $G-a^{-1}G^p$ has exactly the $p$-depleted inverse-derivative Fourier series of the original weight-two form. Differentiating (1), its nonzero-index unit coefficients are those of $f$ at $p\nmid n$; the good-$p$ recursion gives $\bar a_{pn}=a\bar a_n$. The $Q$-expansion principle for differentials, equivalently the weight-$2p$ Katz theta identity $\theta\bar f_{p-1}=A^2\bar f-a\bar f^p$, gives on $X_k$
$$
                        dG=(1-a/U^2)\omega .
                                                        \tag{2}
$$
The same series computation shows, for every prime $r\nmid 2p$, that the sum of the values of $G$ at all $r+1$ cyclic quotients of an ordinary marked source is $a_r G$ at that source. Indeed with quotient differentials transported by pullback the Hasse invariant is preserved, and the sum on the numerator is $rT_r f_{p-1}$. Here $r\,a_r(f_{p-1})\equiv a_r(f)\bmod p$. This identity uses the entire set of cyclic kernels.

## The poles and their genus-one kernel

The curve $X$ has genus one, eight cusps, and no noncentral elliptic stabilizers. The eight cusps also follow from the cusp-width classification at $2^5$, with counts $1,1,2,2,1,1$. The divisor of a weight-two cusp form generating regular differentials is the simple cusp divisor as a section of the weight-two sheaf, by Kodaira–Spencer. The Hasse invariant has simple zeros at the supersingular points on a fine prime-to-$p$ cover; descent here does not change their multiplicity since the only stabilizer is the common ineffective $\{\pm1\}$. The degree of the weight-two sheaf is $\deg\Omega^1_X(\mathrm{cusps})=8$. Thus $A$ has $4(p-1)$ distinct geometric zeros, denoted $\mathcal S$. Since $f$ has no noncuspidal zero, each is a simple zero of $U$. By the defining quotient $G$ has at most a simple pole at each such point and no other poles. Equation (2) has a double pole on the right at each of them. Consequently every possible pole of $G$ occurs. [Hasse invariant and simple vanishing, Katz, *$p$-adic properties of modular schemes and modular forms*, §4.3, the simple-zero assertion in the proof of Igusa's Theorem 4.3 (printed p. 148; also the proof of Lemma 3.11.4)](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf)

Fix coordinates on $X_k$ with $y^2=4x^3-g_2x-g_3$, origin $\infty$, and $\omega=dx/y$. For any rational function $b$ put $\partial_\omega b=db/\omega$. For $S\in\mathcal S$ define
$$
   r_S=\frac{a}{(\partial_\omega U(S))^2},\qquad
   C(P,S)=\frac{y(P)+y(S)}{2(x(P)-x(S))}.
$$
In a parameter $t$ at $S$ with $dt|_S=\omega|_S$, (2) gives $G=r_S/t+O(1)$. In particular each $r_S$ is nonzero. The residue theorem applied to $G\omega$ gives $\sum_S r_S=0$. As a function of $P$, $C(P,S)$ has simple poles only at $P=S,\infty$, and $C(P,S)\omega(P)$ has residues $+1,-1$. The formula at a two-torsion $S$ follows either by expansion with $y$ a local parameter or by the same tangent computation. At $\infty$, in the odd parameter $-2x/y$ all these functions have a common leading term $-1/t$ and zero constant term. Thus principal parts, followed by the normalization $G(\infty)=0$, give the exact equality
$$
                         G(P)=\sum_{S\in\mathcal S} r_S C(P,S).
                                                        \tag{3}
$$
Away from its poles the expression denotes its regular extension; for example a displayed $0/0$ at $P=-S\ne S$ is removable.

## The marked first digit and the true study Frobenius

Let $\mathcal D=\sum_i w_i[P_i]$ be either full one-flag row in the split construction: all three maximal classes, all $q-1$ nonhorizontal lines over each parent, both descending $3$-lines and all $72$ descending $73$-lines for the original target. The coefficients include their prescribed two quadratic genus signs and the original proper Artin digit, reducing that digit modulo $p$. The cubic reference uses its fixed class projection and its own full row. Equivalently use the corresponding actual linear combination of the two $32$ orientations with its twisting constants. The following formula is linear on the original Gaussian rows before any change of elliptic differential; after a quadratic twisting isomorphism its known differential factor must be applied to the result. Study Frobenius acts on such a factor too. No components of a class or an auxiliary Hall fiber are singled out. [Original signed three-isogeny comparison](R1082-the-two-signed-descending-three-isogenies-for-the-twist-from-E73-to-E219.md)

Write $Z=\sum_i w_i\Phi(P_i)$ for the actual point (or its completed coefficient combination) on $E_1$, with $\Phi(\infty)=0$. Use fixed integer lifts of the digits and, for a cubic coefficient, its chosen embedding into $\mathbf Z_p$. Each $P_i$ is a canonical lift since its endomorphism field is $K$, split at $p$, and its CM order has conductor prime to $p$. Its ordinary reduction cannot have $j=0,1728$ because its endomorphism algebra is $K$, different from the two corresponding imaginary quadratic fields. The finite signed point after its Hall trace belongs to the local projected lattice of the original construction. The genus part can be realized over residue degree dividing $6p^a$ (likewise the cubic part before its projection), where $a^6\ne1$ excludes residue $p$-torsion. Equivalently, one can first take each proper Hall orbit sum and then make the remaining prime-to-$p$ linear combinations. Therefore $W=\log(Z)/p$ on this lattice is integral. There is no need for the separate $\log(\Phi(P_i))/p$ to be integral in their larger point fields.

For clarity the normalization can be read directly in Buium–Poonen. In their (3.12)–(3.14), $p u$ is the nonunit root of $X^2-a_pX+p$ and $\bar u=a^{-1}$. For a canonical-lift target, Theorem 3.17(iii) identifies the reciprocity function by its cusp expansion $-u f^{(-1)}_{[u]}$, in which the series before the factor $-u$ is precisely (1) modulo $p$. Their construction gives $\Phi^\dagger(P_i)=\psi(\Phi(P_i))$ at the canonical lifts and (4.8) gives the additive character $\psi=(\phi-pu)\log/p$. Pull back to $X_1(32)$ if a generator of a cyclic subgroup is desired: both the Gaussian form and (1) descend under diamonds to $X_0(32)$. The expression for $\psi$ extends from formal points to the given finite unramified points by multiplying by a common nonzero integer into the formal group and using additivity in characteristic zero before reducing. These assertions are valid for sufficiently large study primes. [Buium–Poonen, *Independence of points on elliptic curves arising from special points on modular and Shimura curves, II: local results*, Compositio Math. 145 (2009), Theorems 3.5, 3.17(iii), 4.4 and equation (4.8)](https://doi.org/10.1112/S0010437X09004011)

Let $\operatorname{Fr}$ be the residue $p$-power automorphism at the chosen place. The coefficients $w_i$ considered above are fixed by this scalar Frobenius. Reducing the sum of the preceding exact identities at the integral $W$, one obtains
$$
 \boxed{\ 
 \operatorname{Fr}(\bar W)=
    -a^{-1}\sum_i\bar w_i G(\bar P_i)
    =-a^{-1}\sum_{S\in\mathcal S}r_S
                            \sum_i\bar w_i C(\bar P_i,S).\ }
                                                        \tag{4}
$$
In particular (4) neither drops the actual Frobenius of the point field nor replaces the $p$-depleted complex modular form by an undepleted one without its inverse Euler factors. If digit lifts are changed by multiples of $p$, choose lifts constant on each true Hall orbit as in the original row; reduction of the signed row identity gives the same right side and the same reduced logarithm.

There is also a Miller expression for the same sum. For an integral degree-zero divisor $\overline{\mathcal D}=\sum_i n_i[\bar P_i]$ on $X_k$ with support away from $\mathcal S$, put $Q=\operatorname{AJ}(\overline{\mathcal D})$ and choose any $Q'$ with $[p]Q'=Q$. Choose $H_{\mathcal D}$ with
$$
    \operatorname{div}(H_{\mathcal D})=
                     \overline{\mathcal D}-p[Q']+p[\infty].
$$
If necessary subtract the degree at $\infty$, where $G=0$. At every $S$ the logarithmic differential of this function is regular, even if $Q'=S$, since the possible valuation there is a multiple of the characteristic. Applying the global residue theorem to $G\,d\log H_{\mathcal D}$ gives
$$
    \sum_i\bar n_iG(\bar P_i)
            =-\sum_{S\in\mathcal S} r_S
                    (\partial_\omega H_{\mathcal D}/H_{\mathcal D})(S).
                                                        \tag{5}
$$
At ordinary supports the residues on the left count the complete signed multiplicities modulo $p$. A different $Q'$ changes $d\log H_{\mathcal D}$ by a holomorphic differential, hence by a constant times $\omega$; its total effect on (5) is zero because $\sum r_S=0$. Apply (5) linearly to coefficient rows. This supplies a finite exact expression for the weight-zero target. Its nonvanishing still requires the full scalar in (4) or (5): nonzero $r_S$ at each supersingular flag and the unit row of the distinct cubic reference alone do not establish it.
