# R2048 — A harmonic lift of the original unary to one weight-seven CM form and its norm twists

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-harmonic-lift-of-the-original-unary-to-one-weight-seven-cm-form-and-its-norm-twists.md)。以下保留全部证明正文。

# A harmonic lift of the original unary to one weight-seven CM form and its norm twists

Use the degree $d=90$ unary $C=a_{225}$ in its holomorphic CM frame, with lattice $\Lambda=\omega_0\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$. Write $\mathscr A=\operatorname{area}(\mathbf C/\Lambda)$, $c=\pi d/\mathscr A$, $\tau_* =i/(2d\sqrt3)$, $\tau(t)=\tau_*(1+ct)/(1-ct)$ and $u_n=C^{(n)}(0)$. The Hermitian norm and the magnetic translations are those of [the mixed weight-one numerator](../notes/2026-12-11-the-original-divided-inert-coefficient-in-a-mixed-weight-one-theta-series-with-a-fixed-algebraic-numerator.md). Define
$$
 h(a)=\langle T_{\omega_0a/d}C,C\rangle,\quad
 \Psi_s(\tau)=\sum_{a\in\mathcal O_K} a^s h(a)e^{2\pi i\tau N(a)},\quad
 N_s(t)=\sum_{n\ge0}u_n\overline{u_{n+s}}\,t^n/n!.
$$
For $s=0$ take $a^0=1$ at the origin. For any $s\ge0$ divisible by six there is an exact identity
$$
 N_s(t)=\left(\frac{-\pi\omega_0}{\mathscr A}\right)^s
                    (1-ct)^{-s-1}\Psi_s(\tau(t)).                     \tag{1}
$$
At $s=6$ the modular form on the right consists entirely of Dirichlet twists and old forms of a single conductor-three weight-seven newform. Its coefficient at each positive sixfold index in the centered expansion $N_6$ is nonzero in characteristic zero. At the simultaneous inert index $r=p+1$ it tests exactly the original first divided digit, with a unit comparison factor:
$$
 [t^{p+1}]N_6(t)\equiv
     -\overline{7\gamma_p u_6}\,\frac{u_{p+1}}p\pmod p.                \tag{2}
$$
Here $\gamma_p$ is the genuine unary supersingular curvature and the prime is outside the fixed old exceptions. The finite-place bar acts on the algebraic coefficient before passage to the specified place. All the weights of every term in (1) retain the same original $C$ in both slots.

## The differentiated Gaussian and its constants

Set $\Phi(z)=e^{-c|z|^2}|C(z)|^2$ on the complex plane. This is a smooth periodic function. Its Fourier term of frequency $\lambda_a=i\omega_0 a/\mathscr A$, with the convention $e^{2\pi i\operatorname{Re}(\bar\lambda_a z)}$, has coefficient
$$
 \exp(-\pi^2|\lambda_a|^2/(2c))\,h(a).
$$
This is the one-variable magnetic coefficient formula of the mixed numerator with the two arguments both equal to $C$. A simultaneous reversal of the frequency and displacement conventions leaves (1) unchanged because $s$ is even. Take $\partial_{\bar z}=(\partial_x+i\partial_y)/2$. On each Fourier term this multiplies by $\pi i\lambda_a$. The Gaussian decay of the Fourier coefficients allows every fixed number of differentiations.

For a positive real $b$ average $\partial_{\bar z}^s\Phi(z)$ against $e^{-|z|^2/b}/(\pi b)$ over the plane. On the Fourier side this supplies $e^{-\pi^2 b|\lambda_a|^2}$. On setting $t=b/(1+cb)$ the two exponential factors combine into $e^{2\pi i\tau(t)N(a)}$. The differentiated multiplier is exactly $(-\pi\omega_0/\mathscr A)^s a^s$. Alternatively integrate by parts $s$ times. The transferred derivatives give $z^s/b^s$ times the initial Gaussian and the remaining exponential is $e^{-|z|^2/t}$. In the Taylor product for $|C|^2$ the angular integral retains precisely the indices $(n,n+s)$. Its radial integral, including $1/(\pi b^{s+1})$, equals $(n+s)!\,t^{n+s+1}/b^{s+1}$. Consequently the same average equals $(t/b)^{s+1}N_s(t)$. Angular integration can first be performed on bounded disks, then on the whole plane for small $b$: the compact theta norm bounds $|C(z)|$ by a constant times $e^{c|z|^2/2}$, and the absolute sums of the Taylor series have the same Gaussian type with an arbitrarily small enlargement by Cauchy's estimates. These bounds also dispose of the boundary terms. Since $t/b=1-ct$, analytic continuation of the germs proves (1). In particular its left denominator is $n!$, with no $(n+s)!$ remaining.

## The finite character at all the old places

The degree-$90$ Weyl displacement is periodic modulo $M=180$, including the sign at two. The full old norm-one group acts on $C$ by a unit scalar. In the self matrix coefficient the two scalars cancel. Thus $h(ba)=h(a)$ for every old norm-one residue $b$, with the full signed displacement modulo $M$. This uses the effective full torus, including the separate old sign at the ramified prime three, established in [the finite torus calculation](../notes/2026-12-11-the-physical-mixed-theta-is-entirely-dihedral-cuspidal-and-its-first-norm-shell-gives-the-horizontal-exponent.md). In particular $h(\bar a)=h(a)$: at each old prime write $a=\varpi^j u$ if the residue is nonzero; the quotient $\bar\varpi^j\bar u/(\varpi^j u)$ is a norm-one local unit. Here $2,5$ are inert and $3$ is ramified. At a zero residue any norm-one lift acts trivially. The Chinese remainder theorem combines the choices. The ratio $h(a)/h(0)$ is algebraic with a fixed denominator, by the finite theta group and its invariant Hermitian pairing. All coefficient congruences for the Fourier forms below use this common algebraic normalization.

To spell out the Hecke content, separate $\mathfrak d=((a),M\mathcal O_K)$ and choose $(\Delta)=\mathfrak d$ by class number one. The remaining element $a/\Delta$ is a unit modulo $(M)/\mathfrak d$. Expand its weight by multiplicative characters on that finite unit group. Every surviving character lifts on $(\mathcal O_K/M)^\times$ to one trivial on the entire kernel of the norm to $(\mathbf Z/M)^\times$, by the preceding invariance. It is therefore $\nu\circ N$ there: extend the resulting character of the norm image to the finite abelian group $(\mathbf Z/M)^\times$. The fixed factor $\Delta^s$ and dilation $N\mathfrak d$ must be retained. Where $\mathfrak d$ contains the whole power of an old prime, the remaining variable is unrestricted at that prime. Its primitive Hecke character is obtained by omitting that local piece of $\nu\circ N$ and restoring its Euler factor if included in a depleted sum. This is unambiguous because the inflated local character was already trivial there; the local rational Dirichlet extension can be chosen trivial there. The other imprimitive Euler deletions at $2,3,5$ are ordinary finite linear combinations of old degeneracies. The six generators of each nonzero ideal give the same summand since $6\mid s$. Thus for $s>0$ the entire sum lies in the old span of the twists by $\nu$ of
$$
 g_{s+1}(\tau)=\tfrac16\sum_{a\in\mathcal O_K}a^s e^{2\pi i\tau N(a)}
     =\Theta\bigl((a)\longmapsto a^s\bigr)(\tau).
$$
The theta character has conductor one in $K$ and infinity type $s$, so its newform has rational level $3$ and nebentypus $\chi_K$. At $s=0$ the same argument gives genus Eisenstein series, including the actual constant $h(0)$. The old coefficients and degeneracy operations in the full $\Psi_s$ remain necessary even when the underlying primitive newform is unique.

There is an explicit expression for the primitive carrier at $s=6$. With $\vartheta_{A_2}=\sum_{a\in\mathcal O_K}q^{N(a)}$ one has
$$
           g_7=\eta(\tau)^6\eta(3\tau)^6\vartheta_{A_2}(\tau).
$$
The two eta-criterion sums are both $24$, and the character of the weight-six eta product is trivial since $3^6$ is a square. It vanishes at both cusps, by its positive initial exponent and the eta transformation under the Fricke involution at three. The lattice theta has weight one and character $\chi_K$. Both sides therefore lie in $S_7(\Gamma_0(3),\chi_K)$. Through order two they both equal $q+0q^2$: the initial $-6q$ in the eta product after its leading $q$ cancels the $6q$ in $\vartheta_{A_2}$, and no element of the hexagonal lattice has norm two. The Sturm bound is $\lfloor7\cdot4/12\rfloor=2$, giving the identity. The eta criterion in these conventions is proved in [Savitt's elementary proof of Newman's theorem](https://math.jhu.edu/~savitt/papers/pdfs/newman.pdf).

## One additive filter in every harmonic weight, with simultaneous support

There is a function $H$ on $\mathbf Z/M^2\mathbf Z$ with $h(a)=H(Na)$ exactly. One may set it to zero on residue classes never represented. We verify the modulus including its nonunit faces. At $\ell=2,5$ inert let $\ell^e\parallel M$ and suppose the two old norms are congruent modulo $\ell^{2e}$. Either both elements are zero modulo $\ell^e$, or both valuations equal $k<e$. The quotient $u$ of their unit parts has $Nu\equiv1\bmod\ell^{2(e-k)}$. In the unramified quadratic extension the norm from $1+\ell^b\mathcal O_{K,\ell}$ onto $1+\ell^b\mathbf Z_\ell$ is surjective for $b\ge1$, also at two: lift one digit at a time using the surjective residue trace, since $N(1+\ell^b t)\equiv1+\ell^b\operatorname{Tr}(t)\bmod\ell^{b+1}$. Correct $u$ without changing it modulo $\ell^{e-k}$ to get a norm-one unit transporting the two elements modulo $\ell^e$. At three the required modulus on norms is $3^4$ and that on elements is $\delta^4$, $\delta^2=-3$. When the common element valuation $k$ is less than four, $Nu\equiv1\bmod 3^{4-k}$, since $v_3(Na)=v_\delta(a)$. The rational unit $(Nu)^{-1/2}$ congruent to one modulo $3^{4-k}$ corrects the norm without changing the required residue of $u\bmod\delta^{4-k}$. For $k\ge4$ both elements are zero in the old ring. Thus the full old torus transports the elements at every place, proving the assertion.

Put $L=M^2=32400$ and $\widehat H(j)=L^{-1}\sum_{m\bmod L}H(m)e^{-2\pi i jm/L}$. For every positive harmonic order $6\mid s$ there is the same fixed additive operator
$
 \Psi_s(\tau)=6\sum_{j\bmod L}\widehat H(j)\,
                         g_{s+1}(\tau+j/L),\qquad
 U_L\Psi_s=6M^s h(0)\,g_{s+1}.                                        \tag{5}
$
For the second identity $U_L$ takes the coefficients of indices $Ln$ to index $n$. At those indices $H(Ln)=h(0)$ and the elements of norm divisible by $M^2$ are precisely the elements divisible by $M$ because none of the old primes splits. For $s=0$, replace $6g_{s+1}$ by $\vartheta_{A_2}$ in both formulas, including its constant. Both assertions are exact on Fourier expansions.

Moreover the nonzero positive Fourier indices of $\Psi_s$ are independent of $s$ over all nonnegative multiples of six. For every represented $m>0$, the unweighted harmonic sum over its norm shell is nonzero. For $s=0$ this is the representation number. For positive $s$, divide by six and factor by unique ideal factorization. At a split prime with exponent $k$ the local factor is
$
 \sum_{i=0}^k\lambda^{si}\bar\lambda^{s(k-i)}
 =\frac{\lambda^{s(k+1)}-\bar\lambda^{s(k+1)}}
              {\lambda^s-\bar\lambda^s}.
$
The ratio $\lambda/\bar\lambda$ has nonzero valuations at the two distinct prime ideals, so the denominator and numerator are both nonzero. At inert primes the represented exponent is even and yields one nonzero term. At three the ramified prime also yields one nonzero term. Restoring the scalar $H(m)$ proves the simultaneous support claim, with the first positive supported index at most $M^2$ since $h(0)>0$. In particular the first nonzero Fourier coefficient here never disappears by angular cancellation at another harmonic weight. These Fourier indices concern the fixed cusp; (2) concerns the centered expansion at the fixed CM point.

## The original local unit and an integer-power period quotient

For every sufficiently large inert $p$, the [actual curvature recurrence (3)](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) gives
$$
             u_{s+p+1}\equiv(s+1)\gamma_p u_s\pmod p
                        \qquad (s\ge0).
$$
In particular $u_{p+1}\equiv0$ by $C(0)=0$ and $u_{p+7}\equiv7\gamma_p u_6$. The known original $u_6=35\cdot6!$ makes the second factor a unit at all the indicated inert primes. Also $p/(p+1)!\equiv-1\bmod p$. Substitution into (1) proves (2). Over characteristic zero the same curvature paper, equation (4) at the good split prime 19, proves $u_{6k}\ne0$ for every $k>0$, hence $[t^{6k}]N_6\ne0$ for every such $k$. In particular its true zero at the center has order exactly six.

For a fixed coefficient version use $v$, $x=\rho v^3$, $\rho=-4/27$, $A(x)$, $K(v)=vB(x)$ and $\alpha$ exactly as in the mixed numerator. Thus $t=\alpha K/A$ and $AK'-A'K=1/(1-x)$ in $v$. Define $f_6(v)=N_6(\alpha K/A)/A^7$. By (1) and weight seven this is a fixed scalar times the classical algebraic weight-seven form on the same finite old level evaluated on the curve with differential $dx_E/(2y)$. Indeed $A(1-ct)=I_1(v)/\omega_0$, so the analytic period and constant are explicit. The Fourier expansion principle gives algebraicity up to one scalar on the fixed cover. The scalar is algebraic in the normalization of this germ by comparing its first nonzero Taylor coefficient with the algebraic original $u_6\overline{u_{12}}/6!$ times $\alpha^6$. In the same normalization $f_6(v)=v^6 f_{6,0}(x)$, for $f_{6,0}$ algebraic and regular at zero: the two period series are functions of $v^3$ after removing the one $v$ in $K$, and $N_6$ is supported at multiples of six. With
$$
              J_6(x)=\frac{f_{6,0}(x)A(x)^7}{(1-x)B(x)^2}
$$
the residue change of variable first gives, exactly,
$$
 \alpha^n[t^n]N_6=[v^n]\,
 f_6(v)\frac{A(x)^7}{(1-x)B(x)^2}
                          \left(\frac{A(x)}{B(x)}\right)^{n-1}.        \tag{3}
$$
For $n=p+1$ the last power reduces to one throughout the necessary degrees at most $p-5$ in $v$. The regular differential system gives $p$-integrality of $A$ through $v$-degree $p-1$ and of $B=K/v$ through degree $p-2$; the initial $v^6$ pays the whole boundary. It follows that $\rho^{(p-5)/3}[x^{(p-5)/3}]J_6$ reduces to $\alpha^{p+1}$ times the right side of (2). Its numerator and denominator are products of algebraic series and integer powers of fixed hypergeometric series, so the exponential common prefix denominator and quadratic logarithmic Hankel determinant denominator bound proved for the mixed numerator apply here as well, using numerator $f_{6,0}A^7/(1-x)$ and unit denominator $B^2$ in the same two Toeplitz multiplications.

## A full Fourier congruence to twice the local precision

Let $\theta=q\,d/dq$, let $p$ be an inert prime outside the fixed denominator, and set $b=p^{j-1}$ and $r=(p+1)b$ for $j\ge1$. For $0\le s\le r$ divisible by six, coefficientwise on the entire Fourier series with normalized $h$,
$$
       \Psi_{r+s}+\theta^s\Psi_{r-s}
            \equiv(\theta^b+\theta^{pb})\Psi_s\pmod {p^{2j}}.          \tag{4}
$$
In particular $2\Psi_r\equiv(\theta^b+\theta^{pb})\Psi_0\bmod p^{2j}$ with the fixed Eisenstein $\Psi_0$, and $s=6$ on the right gives the weight-seven physical sum. To see this fix a nonzero $a$ with $m=Na$ a $p$-unit. The inert Frobenius yields $a^{p+1}\equiv m\bmod p$ and hence $a^r\equiv m^b\bmod p^j$, also for $\bar a$. The product of their two differences belongs to $p^{2j}$, whereas $a^r\bar a^r=m^{(p+1)b}$. On dividing the product by $m^b$ this gives
$$
             a^r+\bar a^r\equiv m^b+m^{pb}\pmod {p^{2j}}.
$$
On each norm shell the original $h$ is unchanged under $a\leftrightarrow\bar a$. Therefore the sum on the left in (4) is the sum with factor $(a^s+\bar a^s)(a^r+\bar a^r)/2$. In the terms on its right one may likewise replace $a^s$ by $(a^s+\bar a^s)/2$. If $p\mid m$, inertness implies $p\mid a$, and the terms vanish to order at least $2j$ since $2b\ge2j$ and $r\ge2j$. The zero-frequency contribution is also zero, including $s=r$ because $\theta^r$ then kills the constant. This proves (4) without a depletion or a choice of a new prime-specific old weight. It is a Fourier congruence between the displayed different weights. Evaluating it at the supersingular CM center with a common integral weight frame would require a separate comparison. Equations (2) and (3) give the original unit criterion there, and characteristic-zero nonvanishing alone does not decide that congruence.
