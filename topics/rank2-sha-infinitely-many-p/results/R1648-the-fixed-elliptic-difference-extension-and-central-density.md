# R1648 — A fixed elliptic difference extension and the exact central spectral density

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-fixed-elliptic-difference-extension-and-the-exact-central-spectral-density-of-the-coefficient-225-section.md)。以下保留全部证明正文。

# The fixed elliptic difference extension and the exact central spectral density of the coefficient-225 section

Let $C=s_{225}$, $\lambda=4+\omega$ of norm 13, $\alpha=1+2\sqrt{-3}=-\omega^2\lambda$, $u=\alpha/\bar\alpha$ and $\sigma f(z)=f(uz)$. Use the canonical primitive $Z$ in [the native congruence calculation](../notes/2026-12-10-the-gaussian-spectrum-on-each-native-congruence-class-of-the-original-hermite-indices.md), normalized by $(\sigma+\sigma^{-1}-2)Z=108C$. Define $Y=(1-\sigma^{-1})Z$.

Let $\mathcal K$ denote the union of the fields of elliptic functions for the period lattices $13^j\Lambda$ of $E_1$, with complex constants. The automorphism $\sigma$ and its inverse act on this union. We prove that $C,Y,Z$ are algebraically independent over $\mathcal K$. They satisfy one fixed linear difference system
$$
  \sigma C=aC,\qquad \sigma Y=Y+108C,\qquad
                 \sigma Z=Z+Y+108C.                                  \tag{1}
$$
The coefficient $a$ is defined over $K=\mathbf Q(\sqrt{-3})$ on a degree-thirteen isogeny cover. For the disk mean $v_0=\lim_R\|C\|_R^2$ of the preceding calculation, the normalized spectral measure of $\sigma$ on each nonempty native congruence sector has the same Poisson density. Its value at the central angle is $4/7$.

## The algebraic coefficient and both primitive classes

Write $P$ for the original degree-fourteen polynomial, so $C(z)=\sigma_E(z)^{90}P(x(z)^3)$ in terms of the reduced Weierstrass sigma function $\sigma_E$. For $\beta\in\mathcal O_K$ let $\psi_\beta(z)=\sigma_E(\beta z)/\sigma_E(z)^{N\beta}$, the CM division function with leading coefficient $\beta$. Since $N\alpha=N\bar\alpha$, we have
$$
 a(\bar\alpha z)=
 \frac{\psi_\alpha(z)^{90}P(x([\alpha]z)^3)}
      {\psi_{\bar\alpha}(z)^{90}P(x([\bar\alpha]z)^3)}.                \tag{2}
$$
The division functions and isogenies are defined over $K$. Formula (2) is an identity of meromorphic functions, including at the finitely many division points by continuation. Equation (1) follows immediately from the definitions.

First $C$ is transcendental over $\mathcal K$. Otherwise its lattice translates by a period lattice for its minimal polynomial would permute only finitely many meromorphic roots. A finite-index lattice would fix $C$, impossible for this nonconstant entire function on the plane.

Suppose next $Y$ algebraic over $\mathcal K(C)$. The resulting finite extension is preserved by $\sigma$ and $\sigma^{-1}$ by (1). Dividing its trace by its degree gives $B(C)\in\mathcal K(C)$ with $\sigma B(C)-B(C)=108C$. Take the coefficient of $X$ in the formal Laurent expansion of $B(X)\in\mathcal K(X)$ at $X=0$. Since $C$ is transcendental and $\sigma C=aC$, that coefficient $b\in\mathcal K$ satisfies $a\sigma b-b=108$. Thus $\sigma(bC)-bC=108C$. It follows that $bC-Y$ is constant: the only meromorphic germs invariant under $z\mapsto uz$ are the constants, by their Laurent series and the infinite order of $u$. The global meromorphic function $bC$ is therefore entire. Its section multiplier on a sublattice gives a bounded Gaussian-normalized absolute value and hence a bounded critical disk mean square.

This contradicts $\sigma(bC)-bC=108C$. Indeed $\|\sum_{j=0}^{m-1}\sigma^j C\|$ in the plane mean is bounded below by a positive constant times $\sqrt m$ by the [magnetic Gram bound](../notes/2026-12-10-concentrating-the-original-integral-double-difference-in-one-cm-direction.md), whereas a telescoping difference of the bounded-mean function $bC$ has norm at most twice its bound. This proves transcendence of $Y$ over $\mathcal K(C)$.

Finally, if $Z$ were algebraic over $\mathcal K(C,Y)$, the same normalized trace would give $B\in\mathcal K(C,Y)$ satisfying $\sigma B-B=Y+108C$. Treat $C,Y$ as independent variables. The derivation $\partial_Y$ over $\mathcal K(C)$ commutes with $\sigma$ because $\sigma Y=Y+108C$ and $\sigma$ preserves $\mathcal K(C)$. Hence $\sigma(\partial_YB)-\partial_YB=1$. On substituting the actual germs this is impossible: $\partial_YB$ is meromorphic at zero, and subtracting its Laurent series from its rotation gives zero constant coefficient. This proves the asserted algebraic independence.

## The actual old trace

Let $\Pi$ be the projection to the old degree-90 sections on $\Lambda$. For the commensurate rotation $\sigma^k C$, $k\ge0$, it is the average of the magnetic translates by $\Lambda/(\Lambda\cap u^{-k}\Lambda)$, a group of order $13^k$. Indeed those translates give a genuine action of the quotient on this vector: the old degree is even, and $C$ has trivial lattice sign. Averaging gives the orthogonal projection for the common-lattice plane mean. In the unitary frame the phase of $T_v f$ is the factor $\exp(-\pi i\,90[v,z])$ in the [oriented unary correspondence](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). Thus the average is $13^{-k/2}T_{u^k}C$, with the *positive* square-root normalization of that correspondence. The unary formula (1) there applies to $\alpha^k$, which is prime to its conjugate and the old level, and gives
$$
       \Pi\sigma^k C=\left(\frac{w_C(\alpha)}{\alpha}\right)^kC
          =\xi^k C,\qquad \xi=-\lambda^{-1}.                          \tag{3}
$$
Here the [trace-fiber calculation on the physical sections](../notes/2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md) gives $w_C(\lambda)=-1$. Multiplying by $\epsilon=-\omega^2$ does not alter the ratio $w_C(\lambda)/\lambda$, since $W(\epsilon)=\epsilon U_{\epsilon^2}$ and $C$ is fixed by $\mu_6$. For negative $k$ the trace is $\bar\xi^{|k|}C$, either by using the conjugate prime and the old character or by taking adjoints of the averaging operator.

For $6\mid a,d$ let $P_{d,a}$ project to the Taylor indices $n\equiv a\bmod d$. The mean pairing of the projected vector with its $k$-th rotation, divided by $6v_0/d$, is $\xi^k$ for $k\ge0$ and $\bar\xi^{|k|}$ for $k<0$, by (3) and the exact sector identity in the [native congruence calculation](../notes/2026-12-10-the-gaussian-spectrum-on-each-native-congruence-class-of-the-original-hermite-indices.md). The probability measure with these moments is therefore
$$
       \frac{1-|\xi|^2}{|e^{i\theta}-\xi|^2}\,\frac{d\theta}{2\pi}.
$$
Its density relative to normalized Lebesgue measure at one equals
$$
                \frac{1-|\xi|^2}{|1-\xi|^2}
                      =\frac{12}{N(5+\omega)}=\frac47 .              \tag{4}
$$
In particular this number is unchanged on every simultaneous admissible native progression.

For $0<t<1$ the series $A_t=\sum_{k\ge1}k t^{k-1}\sigma^k C$ converges in the mean norm and on compact disks. Formula (3) gives $\Pi A_t=\xi(1-t\xi)^{-2}C$, where $\Pi$ acts in the mean-norm completion. Its scalar at $t=1$ by rational continuation is $-\lambda/(1+\lambda)^2$. The coefficients of $A_t$ tend on compact disks to those of $Z/108$ as $t\uparrow1$: on positive indices the geometric moment is $u^n/(1-tu^n)^2$, dominated for $t\ge1/2$ by twice $|1-u^n|^{-2}$, which has polynomial growth by the two-logarithm bound. For the quadratic norm, the Poisson density and (4) give
$$
   \lim_{t\uparrow1}(1-t)^3\,\frac{\|P_{d,a}A_t\|_{\rm mean}^2}
                                      {6v_0/d}
             =\frac14\frac47=\frac17 .                                \tag{5}
$$
Indeed $|1-te^{i\theta}|^{-4}$ has total normalized integral $(1+t^2)/(1-t^2)^3$. After division by this integral its mass concentrates at one. This uses $t<1$ in the mean completion before taking the limit. The limiting canonical primitive itself has divergent critical mean.

The old projection in (3) and its rational continuation return a scalar multiple of $C$. Applying an original local derivative after this return therefore retains the derivative of $C$. The nonzero constants (4) and (5) are values of the fixed complex spectral distribution. They do not evaluate the $p$-adic local derivative. Finally at every prime of good reduction away from 13, the geometric correspondence $u$ itself has infinite order on the elliptic isogeny function field: the specialization of CM endomorphisms is injective, and $(\alpha/\bar\alpha)^k\ne1$ for $k>0$. Its finite order on the residual tangent line alone does not give a finite-order action on that function field.
