# Rational 3-primary torsion on the nonsplit normalizer

Let $p>37$, $X=X_{\rm ns}^+(p)$ and $J=\operatorname{Jac}(X)$. Write $e=(p-1)/2$, $d=12/\gcd(12,p+1)$, and $D=d\theta'(1)$ for the integral derivative in the Carlucci formula of [the exact cuspidal invariants calculation](R2119-the-rational-cusp-invariants-including-two-and-three.md), using a primitive residue $a$ and the degree-$<e$ representative of the Stickelberger element $\theta$. The derivative is taken on the polynomial before evaluating at one. Use the inverse-power convention in that formula.

**Theorem (proved).** The group $J(\mathbf Q)[3^\infty]$ equals the rational 3-primary cuspidal subgroup. It is cyclic of order the 3-part of $\gcd(e/d,D)$. Together with [the exclusion at the coefficient prime](R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared.md) and [the prime-to-six result](R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal.md), this gives equality of **all odd rational torsion** with the odd rational cuspidal subgroup.

The prime 3 requires two modifications to the arguments for larger primes. The first concerns the exponent, and the second concerns differential descent at the elliptic point in characteristic three.

## 1. Excluding the last power by the Hasse invariant

As in the rational torsion proof away from $6p$, rational torsion of order $3^b$ gives a good-Hecke quotient with $T_q=q+1$ modulo $3^b$, including $q=3$ by torsion-freeness of the kernel of reduction over $\mathbf Q_3$. If $p\equiv-1\bmod 3$, the odd-order finite cuspidal character calculation there excludes every system in this localization, so there is no such torsion. Assume $p\equiv1\bmod3$ and write $m=3^{a_0}$ for the exact 3-part of $e$, with $m'=m/3$.

Consider any such quotient of the full Hecke algebra. The trace polynomial argument gives $b\le a_0$. We show
$$
                           b\le a_0-1.                               \tag{1}
$$
Suppose $3^b=m$. Work on the good integral curve $X_1(p)$ with coefficients in $\mathcal O=\mathbf Z_3[\zeta_p]$. The averaged-twist argument (2)–(3) in [the full Merel obstruction](R2119-the-full-merel-obstruction-on-the-original-good-hecke-algebra.md) uses only that two is invertible. Thus there is an integral weight-two cusp form $F$ on $X_1(p)$ whose positive Fourier coefficients coincide modulo $m$ with those of
$$
                 E_0=\frac{p-1}{24}
                          +\sum_{p\nmid d,\ k\ge0}\sigma_1(d)q^{p^kd}.
$$
This is the normalized logarithmic derivative of $\Delta(pz)/\Delta(z)$ on $X_0(p)$. The constant $c_0=(p-1)/24$ has 3-valuation $a_0-1$. For the projection $\pi:X_1(p)\to X_0(p)$ the logarithmic differential
$$
                       (F-\pi^*E_0)/m'
$$
is integral by its expansion at infinity. Its reduction has expansion consisting of the nonzero constant $-c_0/m'$. By the expansion principle it equals $(-c_0/m')$ times the characteristic-three weight-two Hasse invariant, under Kodaira–Spencer. The Hasse invariant has constant expansion one at every Tate cusp in the Tate differential, so as a logarithmic differential its residues are the cusp widths. These are $1,p$, equal modulo three. But $F$ has zero residues and $E_0$ has residues $c_0,-c_0$ at infinity and zero on $X_0(p)$, with no ramification on pullback to the corresponding cusps of $X_1(p)$. The two residues of the reduction must be opposite and nonzero. This proves (1).

## 2. Removing one inertia order and using the étale tower

Let $L(t)=\log_a(t)\bmod m'$. Define
$$
                 D'=-\frac1{4p}\sum_{t=1}^{p-1}(t^2-pt)L(t)
                            \quad\bmod m'.
$$
We claim that $3^{b-1}\mid D'$ for $b\ge1$. The assertion is vacuous if $b=1$. For $b\ge2$ restrict the localized characteristic-zero support to the systems of inertia order dividing $m'$. The only discarded order is $m$. Let $P_m$ be the trace polynomial of a primitive $m$-th root and $T$ the simultaneous trace of a tame generator in the integral localized good-Hecke algebra. For any element in the kernel of restriction to the retained systems, multiplication by $P_m(T)$ is zero by the coordinate embedding. Under the original quotient $P_m(T)$ maps to $P_m(2)=3$. Hence the quotient reduced modulo $3^{b-1}$ factors through the retained image.

Use the intermediate diamond cover $Y\to X_0(p)$ with group $\Gamma=C_{m'}$. It is étale also on the integral model over $\mathcal O$. Indeed, on $X_1(p)$ all cusp stabilizers for the diamond group are trivial. The image of an interior stabilizer in the full diamond group has 3-part of order at most three, including on the characteristic-three fibre, since the automorphism group of an elliptic curve there has order dividing twelve. Every such stabilizer maps trivially to $\Gamma$, since the kernel contains the unique order-three subgroup as well as all prime-to-three factors. Equivalently, after dividing by that kernel the residual constant group $\Gamma$ acts freely. Formation of the geometric orbit set of a finite quotient commutes with this base change. The resulting cover is a finite étale torsor over the good $X_0(p)$.

Apply §§2–4 of the full Merel obstruction using only the retained systems, with $m'$ in place of $m$ and $n=3^{b-1}$. The trace argument still gives the integral differential $G=(\pi^*E_0-F)/n$, since $n\mid m'$ and $m'\mid c_0$ in $\mathcal O$. In $R=\mathcal O[\Gamma]/(N_\Gamma)$ write $\delta=\gamma-1$ for the generator associated to $a$. For the universal character $\chi(t)=\gamma^{L(t)}$ the constant of $E_{2,1,\chi}$ in this ring is
$$
                     c=-\frac1{4p}\sum_{t=1}^{p-1}(t^2-pt)\chi(t).
$$
Indeed $\sum_t\chi(t)=0$ identically, so no denominator three occurs in this formula. Its value at the trivial character before imposing the norm relation is $(p^2-1)/24$, divisible by $m'$ in $\mathcal O$. Since $m'/\delta\equiv-\binom{m'}2=0\bmod\delta$, we have $c\in\delta R$ and $c/\delta=D'\bmod\delta$. The residual differential from §4 of that proof has residues $((m'/n)D',0)$ over $\mathcal O/m'$. The residue theorem gives $n\mid D'$, as asserted.

## 3. Comparison with the integral cusp derivative

We show
$$
                           D\equiv 2pd D'\pmod {m'}.                   \tag{2}
$$
Here $v_3(d)=1$. In the inverse-power convention of the integral cusp calculation, let $D_0$ be a quadratic nonresidue. We use
$$
          D=-\frac{dp}{4}\sum_{(x,y)\ne(0,0)}
                    B_2(x/p)\,L_0(x^2-D_0 y^2)\pmod {m'},
$$
where $L_0$ is the logarithm modulo $e$, reduced modulo $m'$ in each term. The expression $dB_2(x/p)$ is 3-integral. The constant term of $B_2$ contributes zero because the labels of the nonzero norm vectors modulo signs occur equally often and the sum $e(e-1)/2$ is divisible by $m'$. The remaining terms at $x=0$ vanish. For $x\ne0$ one has
$$
  \sum_y L(x^2-D_0y^2)=2pL(x)+2L(2)
$$
by $\prod_{y\in\mathbf F_p}(1-D_0y^2)=4$. The contribution from $2L(2)$ is $d(p^2-1)L(2)/12$, divisible by $m'$ in $\mathcal O$. The term $2pL(x)$ is exactly (2). Changing the generator convention by inversion changes the displayed logarithms by a common sign.

By (1) and §2, $3^b\mid m'$ and $3^{b-1}\mid D'$, whence $3^b\mid D$. This bounds the rational exponent by the 3-part of $\gcd(e/d,D)$, attained by the invariant cuspidal subgroup.

## 4. Cyclicity in characteristic three

Use the proof of cyclicity away from $6p$ with $s=3$. The projective full marking curve $\mathscr Y$ still has a good smooth model. At interior points the projective basis kills elliptic automorphisms modulo signs, and at the cusps the projective unipotents have order $p$. Equivalently one works with the finite étale projective marking over the rigidified elliptic moduli stack in the interior and the usual tame compactification. The nonsplit normalizer has order $2(p+1)$ prime to three, and the subgroup $U'$ of the Borel and the reduction of the Steinberg module obey exactly the same conditions as there. The second-difference argument and the socle calculation therefore apply once we check $V^G=0$ and $\dim V^B\le1$ despite the wild interior stabilizers.

A $G$-invariant regular differential on the full marking descends as a rational differential on the $j$-line, since the function field extension on each component is separable. Its only possible pole is at $j=0$ in characteristic three. The cusp ramification is tame. At the exceptional interior point one can measure ramification in a Legendre parameter since marking two-torsion and projective $p$-torsion both give étale local charts of the rigidified stack. Here
$$
                  j=\frac{(\lambda+1)^6}{\lambda^2(1-\lambda)^2},
                          \qquad \operatorname{ord}_{\lambda=-1}(dj)=7 .
$$
Thus a pole downstairs has order at most $\lfloor7/6\rfloor=1$. There is no nonzero differential on the projective line with at most a single simple pole, proving $V^G=0$.

For $B$-invariants the argument on the $q$-expansion uses only the cusps, where the descent is tame. An invariant regular differential also descends to a regular differential on the intermediate quotient **stack** in the interior, the rigidified moduli stack of cyclic $p$-isogenies. The atlas is étale even at wild stabilizers because the constant finite marking group is étale. Duality $w_p$ is an automorphism of that stack. In particular pulling back along the opposite forgetful map followed by $w_p$ gives a differential regular on $\mathscr Y$ in the interior, and also at the cusps by the usual tame formulas. Hence the argument with a form supported only on multiples of $p$ again produces a $G$-invariant regular differential and forces zero. This proves the required dimension bound on the Borel invariants and completes the proof.
