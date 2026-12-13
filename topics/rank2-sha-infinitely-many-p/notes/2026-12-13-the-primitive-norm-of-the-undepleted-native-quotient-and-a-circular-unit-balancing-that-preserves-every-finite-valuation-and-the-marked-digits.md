# The primitive norm of the undepleted native quotient and a circular-unit balancing that preserves every finite valuation and the marked digits

Take the undepleted quotient $A(\theta)$ of the true first-layer derivatives on $E:y^2=x^3+225$ and the positive fixed calibration with $C^6\in\mathbf Q$ of the [sixth-power normalization](2026-12-13-a-finite-euler-deletion-preserves-the-exact-native-denominator-and-makes-the-archimedean-height-of-the-primitive-reading-tend-to-zero.md). Set
$$
 e=p-1,\quad F=K(\mu_e)=\mathbf Q(\mu_e),\quad
 X_p=A(\theta)^6/C^6,\quad
 M_p=\frac1{[F:\mathbf Q]}\log|N_{F/\mathbf Q}X_p|.
$$
The marked valuation is $-6m$. For every sufficiently large ordinary prime, of either orientation,
$$
        |M_p|\ll\frac{\log\log\log p}{\log\log p}
                    +\frac{\log\log p}{\sqrt{\varphi(p-1)}}.            \tag{1}
$$
The average of $|M_p|$ over split primes $Y\le p\le2Y$ is $Y^{-1/2+o(1)}$ as an upper bound. Consequently for each $\epsilon>0$ the estimate $|M_p|\le p^{-1/2+\epsilon}$ holds on a relative density-one set. This is the primitive norm itself, with no finite Euler deletion in $X_p$.

For any integer $r\ge1$ and $0<\eta\le1$, there are $n$ prime to $p$, a circular unit $u\in F$ and a choice of $v=u^{1/n}$ such that
$$
 \begin{split}
 n&\ll 1+p^r\varphi(e)\log(2p)/\eta,\\
 |\log|\sigma(vX_p)|-M_p|&\le\eta
                  \qquad(\sigma:F(v)\hookrightarrow\mathbf C).
 \end{split}                                                             \tag{2}
$$
The chosen marked embedding extends to $F(v)\hookrightarrow\mathbf Q_p$ with $v\equiv1\bmod p^r$. All finite valuations of $vX_p$, normalized on the base field, agree with those of $X_p$, including the entire original marked denominator. Equivalently one can stay in $F$ and take $uX_p^n$, with every finite valuation multiplied by $n$ and the archimedean inequalities (2) multiplied by $n$. These assertions concern a choice of units for each prime.

## The complete primitive orbit and the short Euler sum

Write $\mathcal P=\{\theta^j:(j,e)=1,\ j\equiv1\bmod6\}$ and $|\mathcal P|=\varphi(e)/2$. The other embeddings are the complex conjugates of these. The real part of the difference between the two averages of the undepleted $\log L_d(1,\chi)$ over $\mathcal P$, multiplied by six, is $M_p$. Use the logarithm branch and smoothing $0\le W_J\le1$ of the [full-coset Euler estimate](2026-12-13-the-full-unnormalized-product-of-the-unit-matched-original-first-layer-quotients-has-polylogarithmic-archimedean-size-in-both-directions.md). The subseries on powers of norm $\ge p/16$ has unnormalized Fourier coefficients $O(\log\log p)$ at every angular label, by the uniform shifted-disc sieve. Parseval on the full coset followed by Cauchy–Schwarz on $\mathcal P$ bounds its primitive average by $O(\log\log p/\sqrt{\varphi(e)})$. The Taylor remainder is $O(p^{-3})$.

For the short terms write $\gamma=\alpha^k$ for a generator of a prime power ideal of norm $T=N(\gamma)<p/16$. The absolute bound for its primitive average, apart from its $1/(kT)$ weight, is
$$
               \left|\frac1{|\mathcal P|}\sum_{\chi\in\mathcal P}
                              \chi(\gamma)\right|\le\frac{2}{\varphi(d)},
             \qquad d=\operatorname{ord}_{(\mathcal O_K/\rho)^\times}\gamma .
                                                                            \tag{3}
$$
Indeed over $K$ all primitive $d$-th roots occur equally often if $3\nmid d$, giving the usual Möbius sum. If $3\mid d$, retain the class of primitive exponents fixed modulo three. The $3$-primary sum vanishes if $9\mid d$ and is one root of unity if $3\Vert d$. The prime-to-three sum is the same ordinary Möbius sum. Changes of generator by a six-unit rotate the primitive mean by a unit and do not affect its absolute value.

For the pointwise bound let $Y_0=\exp(B\log p/\log\log p)$ with a sufficiently large fixed $B$. On $Y_0\le T<p/16$ each generator residue occurs at most once among the chosen prime powers: two congruent generators of absolute value $<\sqrt p/4$ coincide. The sum of $1/\varphi(\operatorname{ord}a)$ over $a\in\mathbf F_p^\times$ is $\tau(e)$. The contribution here is $O(\tau(e)/Y_0)=o((\log p)^{-1})$, by the elementary divisor bound $\tau(e)\le\exp(O(\log e/\log\log e))$.

For $T<Y_0$, divisibility of $\gamma^d-1$ by $\rho$ implies $d\gg\log p/\log T$. For all sufficiently large $p$ this lower bound exceeds a constant times $\log\log p$. The standard inequality $\varphi(d)\gg d/\log\log(3d)$ and monotonicity of $\log\log(3x)/x$ at large $x$ show that
$$
          1/\varphi(d)\ll
              (\log T/\log p)\log\log\log p .
$$
The sum of $\log T/(kT)$ over these powers is $O(\log(2Y_0))$ by the Chebyshev bound for the fixed field. Together these prove (1).

For the prime average, fix any nonunit $\gamma$ of norm at most $2Y$. Among the two possible marked prime ideals over a split $p\in[Y,2Y]$, the number having order of $\gamma$ at most $D$ is at most
$$
              O\big(D^2\log(2N\gamma)/\log Y\big).
$$
This follows by taking norms of $\prod_{j\le D}(\gamma^j-1)$; primes dividing $\gamma$ can be omitted. Compared to the number of split primes in this interval, dyadic summation in $d$ up to $\sqrt Y$ and the bound $1/d\le1/\sqrt Y$ above it give average $O(Y^{-1/2}\log(2N\gamma))$ for $1/d$. The corresponding $1/\varphi(d)$ average is at most a further $O(\log\log Y)$ times this. This bound is uniform for $N\gamma\le2Y$ and remains valid if one arbitrarily chooses just one of the two marked ideals at each $p$. Sum it over all short prime powers with weights $\le1/(kT)$, enlarging the cutoff to $2Y$ by positivity and choosing one generator for each ideal independently of the study prime. The result is $Y^{-1/2+o(1)}$. The long-power estimate has the same upper bound. Markov's inequality proves the density statement.

## Balancing with ray units of bounded logarithmic size

The archimedean coordinates are indexed by $\operatorname{Gal}(F/\mathbf Q)/\{1,\text{conjugation}\}$. The log absolute-value vectors of the circular units
$$
                      (1-\zeta_d^a)/(1-\zeta_d),\qquad d\mid e,\quad
                      d>1,\quad (a,d)=1,
$$
and their Galois conjugates span the real hyperplane of coordinate sum zero. For completeness, each nontrivial even character of the embedding group is induced by a nontrivial primitive even Dirichlet character $\psi$ on its conductor $d$. The Fourier coefficient of $\log|1-\zeta_d^b|$ against that character on the units is a nonzero Gauss sum times $L(1,\psi)$ or its conjugate, by radial expansion of $\log(1-z)$ and the nonvanishing of the Dirichlet value. Taking a difference with an $a$ such that $\psi(a)\ne1$ removes the constant while retaining this coefficient. Translation and Fourier inversion yield the claimed span. Each displayed ratio is a unit since the conjugate cyclotomic factors generate the same ideal, or by geometric summation in both directions. Each log coordinate has absolute value $O(\log(2e))$ by the elementary lower bound on $|1-\zeta_d^b|$.

Choose $g-1$ independent vectors of this kind with $g=\varphi(e)/2$. Their powers with exponent $M=(p-1)p^{r-1}$ are $1\bmod p^r$ at all primes over $p$, because $p$ splits completely in $F$. These vectors still form a real basis. Put $w_\sigma=\log|\sigma X_p|-M_p$. Express $-nw$ in this last basis and round each coefficient to a nearest integer. The resulting circular unit $u$ is $1\bmod p^r$ at all marked and unmarked places over $p$ and satisfies
$$
       \max_\sigma|\log|\sigma u|+nw_\sigma|
                       \ll Mg\log(2e).
$$
Choose $n$ prime to $p$ just above a constant times $Mg\log(2e)/\eta$. In the marked copy of $\mathbf Q_p$, Hensel's lemma gives a root of $v^n=u$ congruent to $1\bmod p^r$. Adjoin that root using this embedding. It is a unit at every finite place and all its complex absolute values are prescribed by the $n$-th roots of those of $u$. This proves (2). The construction changes the algebraic degree if the root lies outside $F$.
