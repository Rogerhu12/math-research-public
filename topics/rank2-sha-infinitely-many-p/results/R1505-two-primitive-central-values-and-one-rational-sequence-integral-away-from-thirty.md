# R1505 — 原中心Hecke值与仅含固定坏素分母的全权有理数列

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md)。以下保留全部证明正文。

# Two central Hecke values and a sequence integral away from thirty for the quadratic Robert residue

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $\psi$ be the Grössencharacter of $E:y^2=x^3+225$ for the action of arithmetic Frobenius. Fix the invariant differential $\omega=dx/(2y)$. Write $E(\mathbf C)=\mathbf C/\Lambda$, $\Lambda=\Omega\mathcal O_K$, using the uniformization for which $\omega=dz$ and the original old marking is $\Omega/90$. Put $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi$. The old modulus is $(90)$ and the orbit $\mathcal A$ consists of the 648 points $u\Omega/90$ with $u$ in the kernel $\Delta$ of the finite character on $(\mathcal O_K/90)^\times$. Each ideal prime to $90$ has exactly one generator whose reduction belongs to $\Delta$. That generator is $\psi(\mathfrak a)$. We keep both the marking and the choice of arithmetic Frobenius throughout.

For $n\ge0$ define
$$
 B_n=\frac{90}{\Omega}
  \left(\frac{\bar\Omega}{\Omega A_\Lambda}\right)^n
  L^{(90)}(\bar\psi^{\,2n+1},n+1).
 \tag{1}
$$
The superscript omits every Euler factor at $90$, including if raising the finite character to a power lowers its conductor. The $L$-value is defined by continuation. Choose $u_0\in\mu_6$ so that $u_0\Omega$ is purely imaginary, and put
$$
 I_n=\frac{n!}{\delta u_0^{2n+1}}B_n.
 \tag{2}
$$
With this convention $I_n\in\mathbf Z[1/30]$ for every $n$. The two permissible choices of $u_0$ negate the entire sequence. For every sufficiently large prime $p\equiv-1\bmod90$, let $r=p+1$ and let $s_p$ be the valuation of the quadratic coefficient of the signed Robert series for $E$ in the integral basis of [the actual local derivative](../notes/2026-12-09-the-local-quadratic-derivative-of-the-actual-robert-products-and-four-honda-coefficients-at-an-inert-prime.md). Then
$$
 \begin{gathered}
 I_r,\ I_{2r}\in p^2\mathbf Z_{(p)},\\
 s_p=0\quad\Longleftrightarrow\quad
 I_{2r}-8a_p^2 I_r\not\equiv0\bmod p^3,\qquad
 a_p=\binom{(p-1)/2}{(p-2)/3}225^{(p+1)/6}\pmod p .
 \end{gathered}
 \tag{3}
$$
Any integral lift of $a_p$ gives the same test. In particular the two coefficients in (3) come from one fixed rational sequence with a fixed set of possible denominator primes.

## The periods along the specified horizontal line

Let $e_0,e_1$ be the horizontal extensions of $\omega,\eta=x\omega$ at the marked curve. The fixed weight-one function used in [the comparison with the first anticyclotomic trace](../notes/2026-12-09-two-characteristic-zero-horizontal-coefficients-for-the-first-quadratic-robert-residue.md) evaluates
$$
 \mathcal F_{\mathfrak l}(E',\omega')=
 \sum_{A\in\mathcal A'}(d\log f_{\mathfrak l}'/\omega')(A),
 \quad
 \operatorname{div}f_{\mathfrak l}'=H_{\mathfrak l}'-s[O],
 \quad s=N\mathfrak l,
$$
at the Hodge vector $\omega'=e_0+w e_1$. Here $H_{\mathfrak l}=E[\mathfrak l]$ is the actual odd-order smoothing subgroup and is transported as part of the marking. The same construction will also be used for $H=E[a]$ and $s=a^2$ for two specified rational integers $a$. We write $h_n=[w^n]\mathcal F_{\mathfrak l}(E_w,e_0+w e_1)$.

On the original fibre $x=\wp(z)$, $2y=\wp'(z)$ and $\eta=d(-\zeta(z))$. If $\zeta(z+\ell)-\zeta(z)=\eta_\Lambda(\ell)$, then $\eta_\Lambda(\ell)=\bar\ell/A_\Lambda$. In fact $\zeta(\omega_3z)=\bar\omega_3\zeta(z)$ for the actual order-three unit $\omega_3=(-1+\delta)/2$, by the normalized Laurent series or the lattice definition of $\zeta$. This forces the real-linear period map $\eta_\Lambda$ to be a multiple of complex conjugation. The Legendre relation on a positively oriented basis gives the indicated multiple. Along the horizontal Hodge vector the periods therefore vary by the real-linear map
$$
                 M_w(v)=v-w\,\bar v/A_\Lambda.
 \tag{4}
$$
For small complex $w$, $\mathbf C/M_w\Lambda$ with differential $dz$ and all old torsion labels $M_w(v)$ realizes this very marked family. Indeed the integrals on the transported basis of cycles are exactly the integrals of $e_0+w e_1$, and the ratio of the two periods is a local coordinate on the complex fine modular curve. These periods fix the scalar of the differential as well. This identifies its analytic Taylor coefficients with the characteristic-zero formal coefficients above. No multiplication by a nonreal smoothing generator is asserted on the varying fibres.

## Expanding the truly marked smoothing before continuing the ideal sums

Choose opposite lifts $C,-C$ for $H$ in $\mathbf C$, and lift its identity to zero. If $\zeta_w$ denotes the Weierstrass zeta function of $M_w\Lambda$, its logarithmic derivative expression for the smoothing is
$$
 (d\log f'/dz)(z)=\sum_{C\in H}\zeta_w(z+M_w C)-s\zeta_w(z).
 \tag{5}
$$
The two sides have the same polar parts. The sum on the right is elliptic and odd. The divisor of $f'$ is preserved by negation, so its logarithmic derivative is odd too. Their holomorphic constant difference is zero. In the absolutely convergent defining expansion of $\zeta_w$, the subtractions that are constant and linear in the argument cancel on each lattice translate, since there are $s$ terms and the chosen lifts $C$ sum to zero.

Here is a continuation argument for every Taylor coefficient separately. Fix representatives of the old points $A$ and put
$$
                   K_{n,t}(v)=\frac{\bar v^n}{v^{n+1}}|v|^{-2t}.
$$
There is no zero argument among any of the marked translates occurring below. By expanding $1/M_w(v)$, its coefficient at degree $n$ is exactly $A_\Lambda^{-n}K_{n,0}(v)$. There is no factorial in this coefficient. For fixed $n$, the smoothed sum
$$
 \mathcal S_n(t)=\sum_{A\in\mathcal A}\sum_{\ell\in\Lambda}
 \left(\sum_{C\in H}K_{n,t}(\ell+A+C)-sK_{n,t}(\ell+A)\right)
 \tag{6}
$$
is locally uniformly convergent for $\operatorname{Re}t>-1/2$. Indeed the zeroth and first displacement terms in $C$ both vanish. The second real partial derivatives on translates of a large $v$ are $O_{n,\mathcal K}(|v|^{-3-2\operatorname{Re}t})$ for $t$ in a compact subset $\mathcal K$ of this half-plane. The same estimate for $1/M_w(v)$ is uniform on a sufficiently small closed complex $w$-disk, since $|M_w(v)|\ge(1-|w|/A_\Lambda)|v|$. Thus (5) gives $h_n=A_\Lambda^{-n}\mathcal S_n(0)$. There is no exchange of two nonsummable lattice series at $t=0$.

Take first $\operatorname{Re}t>1/2$, where the individual sums converge absolutely. Write $\rho=\psi(\mathfrak l)$, a generator of $\mathfrak l$ whose residue lies in $\Delta$. Then $\rho\mathcal A=\mathcal A$ on $E[90]$. In the first term of (6) the sum over $C$ enlarges the lattice to $\rho^{-1}\Lambda$. Multiplication by $\rho$ returns exactly the same old orbit. The kernel scales as
$$
 K_{n,t}(\rho^{-1}v)=\rho^{n+1}\bar\rho^{-n}s^t K_{n,t}(v).
$$
In the remaining sum the identification $\ell+A=(\Omega/90)\psi(\mathfrak a)$ is a bijection with the integral ideals prime to $90$, by the generator property of $\Delta$. For such a generator $\beta$,
$$
 K_{n,t}(\beta)=\bar\beta^{2n+1}/(N\mathfrak a)^{n+1+t}.
$$
Consequently
$$
 \mathcal S_n(t)=\bigl(\rho^{n+1}\bar\rho^{-n}s^t-s\bigr)
  \frac{90}{\Omega}\left(\frac{\bar\Omega}{\Omega}\right)^n
  \left(\frac{90}{|\Omega|}\right)^{2t}
  L^{(90)}(\bar\psi^{2n+1},n+1+t).
$$
Continuation to zero proves the exact relation
$$
                    h_n=(\rho^{n+1}\bar\rho^{-n}-s)B_n .
 \tag{7}
$$
The factor in parentheses is nonzero since its first term has absolute value $\sqrt{s}$ and $s>1$. The continuation in (6) itself supplies a regular continuation of the ideal sum near this point. For $6\mid n$ the finite part of the inducing character is unchanged because it takes values in $\mu_6$. The conductor is the original $(90)$ and the $L$-value in (1) is primitive. In particular $B_0=0$ by the known vanishing at the rank-two centre.

## A fixed integral function and its derivatives

Choose $a=91$ or $a=181$. Both are odd and $a=1\bmod90$. On the entire marked Weierstrass family use the odd division polynomial $\Psi_a$, with divisor $[a]^*[O]-a^2[O]$. This uses the multiplication-by-$a$ morphism on every fibre. Substituting $H=E[a]$, $s=a^2$ and $\rho=a$ into (5) and (6) gives the coefficient $(a-a^2)B_n$ along the same Hodge line. Equivalently, write $\eta_w$ for the zeta quasiperiod on the moving lattice. At an old point represented by $z=M_w(A)$ one has the exact formula
$$
 (d\log\Psi_a/dz)(z)=a\zeta_w(az)-a^2\zeta_w(z)
       =(a-a^2)\bigl(\zeta_w(z)-\eta_w(90z)/90\bigr).
 \tag{8}
$$
The first equality follows from the division function expressed by $\sigma_w(az)/\sigma_w(z)^{a^2}$, with a scalar irrelevant for its logarithmic derivative. For the second, $(a-1)z$ is a lattice period and $\eta_w$ is additive on periods. Thus the characteristic-zero horizontal expansion of the same fixed function
$$
           \mathcal U=\frac{1}{a-a^2}\sum_{A\in\mathcal A'}
                 (d\log\Psi_a/\omega')(A)
$$
has coefficients exactly $B_n$ in either construction. These are algebraic over $K$ by its de Rham construction. They belong to $K$ because the full orbit $\mathcal A$ is stable under $G_K$ and all the curves, classes and differentials at the original point are defined over $K$.

We give the integral calculation of its ordinary derivatives before division by $n!$. Over the ring where $6$, the discriminant and the indicated levels are invertible, use the Weierstrass family
$$
      Y^2=X^3+D X+B,\qquad
      \omega_0=\frac{dX}{2Y},\qquad \eta_C=(X+C)\omega_0 .
$$
The original marked point has $(D,B,C)=(0,225,0)$. Consider the derivation
$$
 \mathcal R(D)=6B-4DC,\qquad
 \mathcal R(B)=-4D^2/3-6BC,\qquad
 \mathcal R(C)=-C^2-D/3.
 \tag{9}
$$
It differentiates the discriminant by $-12C$ times that discriminant. For the Gauss–Manin connection,
$$
           \nabla_{\mathcal R}\omega_0=\eta_C,\qquad
           \nabla_{\mathcal R}\eta_C=0 .
 \tag{10}
$$
For verification let $P=X^3+DX+B$. Differentiating at fixed $X$ gives the class of $-(\mathcal R(D)X+\mathcal R(B))\omega_0/(2P)$ for the first derivative. Subtracting $(X+C)\omega_0$ makes this exact, equal to $d((-X^2+CX-2D/3)/Y)$. For the derivative of $X\omega_0$, subtract $(D/3-CX)\omega_0$ and the remainder is $d((CX^2+(D/3)X+B)/Y)$. These follow by $d(J(X)/Y)=(2PJ'-P'J)\omega_0/P$. Combining with $\mathcal R(C)$ gives (10). Along the characteristic-zero integral curve of (9) with its given initial data, (10) says that $\eta_C=e_1$ and $\omega_0=e_0+w e_1$ in the horizontal trivialization, with $w$ the time variable. Hence on this curve $[w^n]\mathcal U=(\mathcal R^n\mathcal U)(0)/n!$.

Away from the primes of $6\cdot90\,a(a-1)$ and the discriminant, adjoining a full $90$-marking is finite étale. The derivation (9) lifts uniquely over this ring extension: differentiating the étale equations solves for the derivatives of every level coordinate with invertible Jacobian. At the sections of $\mathcal A'$ the division function has neither zeros nor poles on any of these smooth fibres, since every section has exact order $90$ and $(a,90)=1$. Its logarithmic differential and $\mathcal U$ are integral regular functions along the section of the marked base. Iterating an integral derivation introduces no new primes in their denominators. Equivalently, in each such local ring regular germs are closed under this derivation by the quotient rule. Every prime dividing the discriminant of the given curve divides $30$. Thus each $n!B_n$ is integral away from $2,3,5,7,13$ using $a=91$, and away from $2,3,5,181$ using $a=181$. Since the functions agree by (8), $n!B_n\in\mathcal O_K[1/30]$.

The passage from this statement to the rational sequence (2) preserves the original marking. Complex conjugation preserves the period lattice, so $\bar\Omega/\Omega\in\mu_6$. The full $E[\delta]$ is rational over $\mathbf Q$, generated by $(0,15)$. Conjugating the point represented by $\Omega/\delta$ therefore gives $-\bar\Omega/\Omega\equiv1\bmod\delta$. It follows that $-\bar\Omega/\Omega$ belongs to $\mu_3$. Taking $u_0^2=-\bar\Omega/\Omega$ gives a unit with $\overline{u_0\Omega}=-u_0\Omega$. The expression (1) calculated with $u_0\Omega$ in place of $\Omega$ is precisely $u_0^{-(2n+1)}B_n$. This is a scalar normalization after computing the coefficients with the actual marking. The Hecke series in (1) has real coefficients grouped by rational norm since conjugating ideals conjugates the CM Frobenius generator. Continuation implies its value at a real argument is real. For the purely imaginary period the expression (1) is purely imaginary for every $n$. Since $B_n\in K$, this says that (2) is rational. The factor $\delta u_0^{2n+1}$ is a unit away from $3$, proving the claimed $\mathbf Z[1/30]$-integrality.

## The local criterion and its Euler factor

At $p\equiv-1\bmod90$ take $r=p+1$. The residue of $\rho/\bar\rho$ has norm one in $\mathbf F_{p^2}^\times$, so at both $n=r$ and $n=2r$ the multiplier in (7) reduces to $\rho-s$ modulo $p$. This is a unit outside a fixed finite set. The horizontal comparison cited above proves $h_r\in p\mathcal O$, $h_{2r}\in\mathcal O$, and
$$
                 s_p=0\quad\Longleftrightarrow\quad
                  h_{2r}+2a_p^2 h_r/p\ne0\bmod p .
$$
Thus $B_r/p$ and $B_{2r}$ are integral and the common factor in (7) can be divided out modulo $p$. The factors $u_0^{2r+1}$ and $u_0^{4r+1}$ both equal $u_0$, as $6\mid r$. On setting $b_n=I_n/n!$ we obtain $s_p=0$ precisely when $b_{2r}+2a_p^2 b_r/p\ne0\bmod p$. Wilson's congruence on the blocks between multiples of $p$ gives
$$
     r!/p\equiv-1\bmod p,\qquad (2r)!/p^2\equiv4\bmod p .
$$
Combining with $b_r\in p\mathbf Z_{(p)}$ and $b_{2r}\in\mathbf Z_{(p)}$ gives (3).

For clarity, the primitive Euler factor at the inert study prime is present throughout. Its ideal has norm $p^2$ and $\psi((p))=-p$, so the local factor at the centre in (1) equals $(1+1/p)^{-1}=p/(p+1)$. If $B_n^{(p)}$ denotes the value with this Euler factor removed, then $B_n^{(p)}=(1+p^{-1})B_n$. In that normalization the test in (3) before factorials uses $pB_{2r}^{(p)}+2a_p^2 B_r^{(p)}\bmod p$. The established integrality is for $pB_{2r}^{(p)}$ and $B_r^{(p)}$ at these two indices. Formula (3) provides a criterion for the unit value of the original local coefficient. Establishing that its displayed difference is nonzero for infinitely many primes remains an additional arithmetic question.
