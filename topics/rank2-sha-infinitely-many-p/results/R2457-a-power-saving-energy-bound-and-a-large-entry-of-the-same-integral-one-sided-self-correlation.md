# R2457 — A power-saving energy bound and a large entry of the same integral one-sided self-correlation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-power-saving-energy-bound-and-a-large-entry-of-the-same-integral-one-sided-self-correlation.md)。以下保留全部证明正文。

# A power-saving energy bound and a large entry of the same integral one-sided self-correlation

Use $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $\psi=\psi_E$, $f=90$, and the [one-sided marked orbit](../notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md). Take $2/3<\beta<0.6759$. Write $X<q\le 2X$ for good split primes with $r=P^+(q-1)>X^\beta$, and $(\lambda)$ for either prime above $q$. On the order-$r$ quotient let $d$ be the actual marked element for $E$ with only the new ramified Euler factor omitted, and set
$$
                      S=\lambda d^\iota d .
$$
Its coefficients lie in $K$ on one rational line from a fixed finite list, with a common fixed denominator. Index them by $i\in\mathbf Z/r$. The trivial Fourier coefficient is zero.

**Theorem.** For every fixed $\epsilon>0$ there is $\eta>0$ such that outside $O_{\epsilon,\beta}(X^{1-\eta})$ rational primes in the interval the following hold simultaneously at both primes over $q$:
$$
       \max_i |S_i|\gg_E\sqrt q,\qquad
       \sum_i|S_i|^2\ll_{E,\epsilon,\beta}q^{1+\epsilon}(q/r)^{1/3}.       \tag{1}
$$
In the lower bound it suffices to take the larger of the entries indexed by $1$ and $h_0=1+90\sqrt{-3}$ in multiplicative notation. In particular for sufficiently small $\epsilon$ the energy divided by $r$ is $o(\sqrt q)$. This estimate is on the self-correlation of the rank-two curve, including every entry in every projected fiber.

## An eighth moment over one-sided conductors

Put $\nu=\bar\psi/\mathrm N^{1/2}$. For $L_\theta=L(\nu\theta,1/2)$ and any $\epsilon_1>0$ we have
$$
 \sum_{\substack{(\lambda)\text{ of prime norm}\\X<\mathrm N\lambda\le 2X}}
 \ \sum_{\substack{\theta\ne1\\ \theta\bmod\lambda,\ \theta|_{\mu_6}=1}}
                        |L_\theta|^8\ll_{\epsilon_1,E}X^{2+\epsilon_1}.   \tag{2}
$$
Here the outer sum counts ideals once. We include the argument to specify the conductor and the averaging range.

For coefficients $a_\alpha$ supported on $|\alpha|\le R$ in $\mathcal O_K$, one has
$$
  \sum_{(\lambda)}\ \sum_{\theta\ne1\bmod\lambda}
       \left|\sum_\alpha a_\alpha\theta(\alpha)\right|^2
         \ll (X^2+R^2)\sum_\alpha|a_\alpha|^2                         \tag{3}
$$
over the same moduli, allowing all nontrivial multiplicative characters extended by zero. Expand by the additive Gauss sum of absolute value $\sqrt q$ and use multiplicative orthogonality, enlarging to all characters after expansion. This bounds the left by the sum of squared additive Fourier polynomials at the nonzero fractions $b/\lambda$ modulo $\mathcal O_K$, using the trace pairing divided by a generator of the different. Distinct such fractions, also from conjugate prime ideals, have torus distance $\gg X^{-1}$, since a nonzero integral numerator has modulus at least one and $|\lambda\lambda'|\le2X$. In fixed Euclidean coordinates the perfect trace pairing distorts the distances by at most fixed factors. For completeness majorize the disk of coefficients by a constant times a nonnegative Schwartz weight $W(\alpha/T)$ with $T=C(X+R)$ and Fourier transform supported in the unit disk. Such a weight is the square modulus of an inverse transform of a small smooth bump with positive integral, positive near zero. In the dual estimate, Poisson summation removes all off-diagonal pairs by separation for large $C$. The diagonal is $O(T^2)$ times the squared norm of the dual coefficients. Duality proves (3).

Apply the symmetric approximate functional equation directly to $L_\theta^4$. Its completed conductor is $\asymp q^4$, since the new ideal is just $(\lambda)$, and the old conductor, discriminant and archimedean type are fixed. Both sums have length scale $c q^2$ with fixed $c>0$, coefficients $\nu(\mathfrak a)\tau_4(\mathfrak a)/\sqrt{\mathrm N\mathfrak a}$ or their conjugates and character factors $\theta(\mathfrak a)$ or their inverses. The ideal divisor function $\tau_4$ counts ordered factorizations into four ideals. The dual phase has modulus one. The formula follows by integrating the fourth power of the completion shifted by $s$ against $e^{s^2}/s$ and shifting the contour, as in the two-factor formula in the cited one-sided proof. The individual conductor factors at $(\lambda)$ are already removed by extending the character by zero.

Truncate at $\mathrm N\mathfrak a\le X^{2+\xi}$ for any small fixed $\xi>0$ with error $O_{\xi}(X^{-10})$ by rapid decay. Separate the weights by Mellin inversion on $\Re s=\xi$. The common Mellin kernel is absolutely integrable there by the Gaussian and gamma factors, and the remaining modulus factor is $O(X^{2\xi})$. For each imaginary part apply (3) with one generator of each ideal and $R=X^{1+\xi/2}$. This use of generators is legitimate because the characters originally summed are trivial on units. The coefficient squared sum is bounded by $\sum_{\mathfrak a}\tau_4(\mathfrak a)^2/(\mathrm N\mathfrak a)^{1+2\xi}<\infty$, as follows from the Euler product. The triangle inequality in the space of square-summable families gives (2) upon taking $5\xi<\epsilon_1$. The inverse characters have exactly the same bound.

## Returning to the prime-order orbit

On the original nontrivial order-$r$ characters write $\mathbf E$ for the probability average. For any $\kappa>0$, (2) with $\epsilon_1<\kappa/2$ excludes $O(X^{1-\kappa/2})$ rational primes to ensure at both places
$$
                   \mathbf E|L_\theta|^8\ll X^\kappa q/r.
$$
Indeed a failure costs at least a constant times $X^{1+\kappa}$ in the total moment. In the one-sided proof the direct and dual slope estimates applied to the absolute square give $\mathbf E|L_\theta|^2\ll_\beta\log q$ outside another power-saving exceptional set. Hölder now gives
$$
       \mathbf E|L_\theta|^4
           \le(\mathbf E|L_\theta|^2)^{2/3}(\mathbf E|L_\theta|^8)^{1/3}
           \ll_\beta(\log q)^{2/3}X^{\kappa/3}(q/r)^{1/3}.
$$
At each nontrivial character $S(\theta)=\lambda L_\theta L_{\theta^{-1}}/\Omega_E^2$. Parseval with Cauchy–Schwarz on the opposite characters gives the upper bound in (1) on taking $\kappa$ sufficiently small.

For the lower bound apply the direct and dual slope proof of equation (3) of the one-sided note with **both** slots equal to $E$. The fixed diagonal constant is now $D=L^{(f)}(\bar\psi^2,2)\ne0$ by the nonvanishing on the line one for the nontrivial angular character $\bar\psi^2/\mathrm N$ (the same positive Euler-product argument). Both old conductors are still $f$, the root phase $w_\lambda$ is common, and the off-diagonal argument there only uses the modulus of the coefficients, hence has the same power saving. With $M_h$ denoting the $1/r$ sum of $L_\theta L_{\theta^{-1}}\overline{\theta(h)}$ over the nontrivial orbit, we get
$$
    M_1=D+w_\lambda\bar D+o(1),\qquad
    M_{h_0}=D/h_0+w_\lambda\bar D/\bar h_0+o(1).
$$
Here the old finite character at $h_0$ equals one. Consequently $M_{h_0}-M_1/\bar h_0$ tends to the nonzero $(1/h_0-1/\bar h_0)D$. Fourier inversion identifies the two entries with $\lambda M_h/\Omega_E^2$, proving (1). Finally $q^{1+\epsilon}(q/r)^{1/3}/r\ll X^{4(1-\beta)/3+\epsilon}$ with $4(1-\beta)/3<1/2$, giving the last assertion.
