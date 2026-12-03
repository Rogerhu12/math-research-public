# A single weight-three Kato class generates the non-Artin mixed Hom direction

**Proved intermediate result.** Put $a=137$, $b=219$, $K=\mathbf Q(i)$, $D=ab$, $\eta=\chi_D$, $\xi=\eta\chi_K$ and $V_d=T_p(E_d)\otimes\mathbf Q_p$. Let $B_p$ be the two-dimensional complement of $\eta\oplus\xi$ in $\operatorname{Hom}(V_a,V_b)$ supplied by CM. Finite conditions away from $p$ and unrestricted cohomology at $p$ define $H^1_{\rm rel,p}$. Its $B_p$-summand maps isomorphically to its one-dimensional singular local quotient by [R1, equation (2)](R1-full-mixed-finite-selmer-and-relaxed-hom.md).

There is one fixed rational weight-three CM newform $g$ and one fixed rational Betti marking $\gamma^+$, both independent of $p$, with the following property. For every $p\nmid 2D$ Kato's zeta element specialized at $k=3,r=2$, trivial finite character, gives a class $z_p\in H^1_{\rm rel,p}(\mathbf Q,B_p)$ spanning this global line. In Kato's normalized de Rham line $S(g)=\mathbf Qg$,
$$
 \exp_g^*(\operatorname{loc}_p z_p)=
 c_g\,\frac{p^2-a_p(g)+\chi_K(p)}{p^2}\,g,\qquad c_g\in\mathbf Q^\times .
 \tag{1}
$$
The integer $p^2-a_p(g)+\chi_K(p)$ is prime to $p$ for every such $p\ge11$. Thus, outside the finite set of prime divisors of the numerator and denominator of $c_g$, the coefficient of $g$ in (1) has valuation exactly $-2$. The normalization here is the fixed rational differential and the stated Betti marking. It does not identify an integral lattice in an individual elliptic Selmer group.

## The shared CM constituent and Kato's convention

Let $\psi=\psi_1$ be the CM Hecke character of $E_1:y^2=x^3-x$, in the homological convention in which $\psi\psi^c$ is cyclotomic on $p$-adic realizations and the complex unramified roots at good degree-one primes have absolute value the square root of the norm. The CM characters of $E_d$ are $\psi\chi_d$ and its conjugate. Put $\Psi=\psi^2\eta|_{K}$, taking the primitive Hecke character, and let $g$ be its normalized primitive theta newform. This is the same degree-two factor occurring in the Rankin factorization [#17 R18, section on the complex value](../../Astra-ShaPair-4ec5e805-20261203/results/R18-original-beilinson-flach-intersection-and-cross-unit.md). The infinity type $(2,0)$ gives weight three. Its level is supported on primes dividing $2D$. Its determinant in the homological convention is $\chi_K\chi_{\rm cyc}^2$, since on inducing from $K$ the two characters multiply to $\chi_{\rm cyc}^2$, and complex conjugation has determinant $-1$. Thus its nebentype is $\chi_K$. The Fourier coefficients are rational: the Hecke eigenvalues away from $2D$ are sums of conjugate Gaussian-integer values for split primes and zero for inert primes. The primitive newform and its coefficientwise conjugate agree there and hence everywhere by strong multiplicity one. In fact all coefficient-field conjugates fix these good Hecke polynomials, so the coefficient field is $\mathbf Q$.

After extension of scalars the off-diagonal CM constituent of the original Hom is
$$
 B_p=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\big((\psi/\psi^c)\eta|_K\big)
 =\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}(\Psi)(-1).
$$
The trace pairing identifies $B_p^\vee=B_p$. The displayed description descends to $\mathbf Q_p$ since both sides afford the given absolutely irreducible representation. Indeed the inducing character and its conjugate have distinct labeled weights, and the automorphism interchanging the two embeddings exchanges the lines. In Kato's cohomological convention $V_{\mathbf Q_p}(g)$ uses cohomology of the modular curve with the cohomological symmetric power of the universal elliptic curve (§8.3, §9.2 and (14.10.2)–(14.10.3), pp. 240–41). It is the dual of the above homological representation of the newform (conjugating $g$ makes no difference here). Equivalently, geometric Frobenius at good primes on $V_{\mathbf Q_p}(g)$ has the good Hecke polynomial of $g$. The same is true on $\operatorname{Ind}(\Psi)^\vee$, which identifies the representations by Chebotarev and irreducibility. Consequently $V_{\mathbf Q_p}(g)(1)=B_p$. The filtration jumps after the twist are $-1,1$, also as required for the actual off-diagonal Hom. Use this comparison to regard the specialized Kato class as a mixed Hom class, and use the modular realization for the de Rham coefficient in (1).

## Explicit reciprocity at the fixed critical value

K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), §12, Theorem 12.5(1), pp. 221–22, assigns an Iwasawa zeta class to the Betti vector $\gamma$. Twist by $k-r=1$ and take the base field $\mathbf Q$. The theorem also applies to CM newforms; their proof is supplied in §15. Remark 12.8 distinguishes the additional large-image assertion. The large-image assumption in part (4) concerns a different integral assertion. Fix any nonzero $\gamma^+\in V_{\mathbf Q}(g)^+$; use the same Betti vector for every $p$. At $n=0$ and trivial finite character the sign is $(-1)^{k-r-1}=+1$, the factor $(2\pi i)^{k-r-1}$ equals $1$, and the period map gives
$$
 \operatorname{per}_g(\exp_g^*(\operatorname{loc}_p z_p))^+
 =L_{\{p\}}(g^*,2)\,\gamma^+ .
$$
Here $g^*=g$. The reciprocity law takes values, before this period comparison, in the rational line $S(g)$ for rational $\gamma^+$ at $n=0$. [Kato, Theorem 12.5(1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf)

For nonvanishing put $\nu=\Psi/N$. Then $L(g,2)=L_K(\nu,1)\ne0$. This is the same unitary angular character used in #17 R18: its complex conjugate equals its conjugate by the nontrivial automorphism of $K$, so either version there has the same Hecke $L$-function. This nonvanishing is also stated in Kato (14.10.5), p. 241. Directly, for $s>1$ the Euler products give
$$
 \zeta_K^S(s)^3\,|L_K^S(\nu,s)|^4\,|L_K^S(\nu^2,s)|\ge1
$$
for a common finite set $S$ containing the ramified primes. Termwise in the logarithm the inequality is $3+4\cos t+\cos(2t)=2(1+\cos t)^2\ge0$. The nontrivial angular types of $\nu,\nu^2$ make both Hecke functions holomorphic at $1$ by Hecke's analytic continuation; $\zeta_K^S$ has a simple pole. A zero for $L_K^S(\nu,1)$ would force the left side to tend to zero. Reinstating the omitted local factors preserves nonvanishing.

The full good $p$-Euler removal multiplies this nonzero value by
$$
 E_p=1-a_p(g)p^{-2}+\chi_K(p)p^{-2}.
$$
It never vanishes because the two Hecke roots have complex absolute value $p$. Writing $\operatorname{per}_g(g)^+=\Omega_g^+\gamma^+$, reciprocity at any one good prime gives $\Omega_g^+\ne0$ and $c_g=L(g,2)/\Omega_g^+\in\mathbf Q^\times$: the coefficient of $g$ supplied by that theorem is rational and $E_p$ is rational and nonzero. The same identity for every good $p$ proves (1). Since a dual exponential annihilates $H_f^1$, the class has nonzero singular localization. Its global class satisfies the required conditions away from $p$. Indeed for each $\ell\ne p$, local duality and the unramified dimension formula give
$$
 \dim H_s^1(\mathbf Q_\ell,B_p)=\dim H^0(\mathbf Q_\ell,B_p^\vee(1))=0 .
$$
For the last equality, $B_p^\vee(1)$ is a summand of $V_a\otimes V_b$. After a finite extension at $\ell$ both elliptic curves have good reduction since their $j$-invariant is integral. On the tensor, a Frobenius at that extension has complex absolute values equal to its residue cardinality or its reciprocal. Neither is one. Consequently every global Kato class at this twist is finite at the other finite places. By the global localization isomorphism for $B_p$, $z_p$ generates precisely the original relaxed angular Hom line.

## The integral numerator for every good splitting type

At $p$ inert in $K$, $a_p(g)=0$ and $\chi_K(p)=-1$, so the numerator in (1) is $p^2-1$. At a good split $p$ choose the Frobenius Gaussian integer $\pi=x+iy$ of $E_1$ with $x^2+y^2=p$. Both coordinates are nonzero. The Hecke coefficient is
$$
 a_p(g)=\eta(p)(\pi^2+\overline{\pi}^2)=2\eta(p)(x^2-y^2).
$$
If $a_p(g)\equiv1\bmod p$ then $4x^2\equiv1\bmod p$ when $\eta(p)=1$, and $4y^2\equiv1\bmod p$ when $\eta(p)=-1$. Thus one of $2|x|,2|y|$ is congruent to $1$ or $-1$. Each is an even integer at least $2$ and at most $2\sqrt p<p-1$ for $p\ge11$. This excludes both congruences. Since $\chi_K(p)=1$ here, the required coprimality follows. This completes the proof.

The class in (1) gives a fixed arithmetic normalization of the full non-Artin relaxed direction. Its dual exponential has now been evaluated at every good research prime, independently of the ranks of the two usual Selmer groups. A return to the individual curves would require a proved relationship between this class and the two original single-source Selmer defects.
