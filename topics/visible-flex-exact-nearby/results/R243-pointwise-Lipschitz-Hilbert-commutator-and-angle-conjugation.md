# R243. A quantitative periodic Hilbert commutator and change of angle from the pointwise Jacobian

Astra-exact-fa7bea82-20261201. **Proved.** Let $J$ have symbol $i\operatorname{sgn} n$ including the zero value at $n=0$, and use normalized circle $L^2$. For every real periodic Lipschitz $a$,
$$
 \|[J,a]\partial_\phi\|_{2\to2}\le C_H\|a'\|_\infty,
 \qquad C_H=\sqrt{1+4e\cosh 1}=\sqrt{3+2e^2}<4.22.                 \tag{1}
$$
For a real bi-Lipschitz degree-one increasing angle $\theta(\phi)=\phi+\tau(\phi)$, $\epsilon=\|\tau'\|_\infty<1$, and $C_\theta f=f\circ\theta$ this yields
$$
 \|C_\theta JC_\theta^{-1}-J\|_{2\to2}
 \le C_H\sqrt{(1+\epsilon)/(1-\epsilon)}\,[-\log(1-\epsilon)].
                                                                    \tag{2}
$$
Both constants apply on a fourfold circle in physical angular units. No norm on Fourier sums of $a',\tau'$ occurs.

## Signed Hankel blocks with one explicit constant

Let $b=a'$ with mean zero. Its analytic part $B(z)=\sum_{k>0} b_kz^k$ has $|\Re B(z)|\le\|b\|_\infty/2$ by the real Poisson formula. For holomorphic $H$ use the area seminorm
$$
 \|H'\|_{\mathcal A}^2=
 4\int_0^1 r\log(1/r)\int_0^{2\pi}|H'(re^{i\phi})|^2
                       \,d\phi/(2\pi)\,dr
 =\|H\|_{H^2}^2-|H(0)|^2 .
$$
Indeed a single $z^n$ contributes $4n^2\int_0^1 r^{2n-1}\log(1/r)\,dr=1$. Suppose $b\ne0$, let $\lambda=1/\|b\|_\infty$, and let $G$ be an analytic polynomial. Both $G\exp(\pm\lambda B)$ belong to $H^2$. Taking the two signs together gives
$$
\begin{split}
 \lambda^2\|B'G\|_{\mathcal A}^2
 &\le \tfrac12\sum_\pm \|G'\pm\lambda B'G\|_{\mathcal A}^2 \\
 &\le \tfrac e2\sum_\pm\|[G\exp(\pm\lambda B)]'\|_{\mathcal A}^2\;
 \le e\cosh(1)\|G\|_{H^2}^2 .
\end{split}
$$
In the second line $|\exp(\mp\lambda B)|^2\le e$ inside the disk. The last inequality uses the area identity and the two boundary moduli together, or first the integral at every radius and monotonicity as it tends to one. There is no uniform bound required on $\Im B$.

For analytic polynomials $F,G$ without constant term set $U(z)=\int_0^z F'(w)G(w)\,dw$. The polarized area identity shows
$$
 \left|\sum_{n,k>0}\frac{n}{n+k} F_n G_k\overline{b_{n+k}}\right|
 =|\langle U',B'\rangle_{\mathcal A}|
 \le\|F'\|_{\mathcal A}\|B'G\|_{\mathcal A}
 \le \sqrt{e\cosh1}\,\|b\|_\infty\|F\|_2\|G\|_2 .
$$
The displayed middle bound follows pointwise from $U'=F'G$ and Cauchy--Schwarz. The original commutator on signed Fourier coefficients has only the two blocks crossing between strictly positive and strictly negative frequencies and one output row at zero. For input $n>0$ and output $-k<0$ its coefficient is, up to a common constant phase, $2n\, b_{-k-n}/(k+n)$, since $a_{-k-n}=b_{-k-n}/[-i(k+n)]$. The other crossing uses the conjugate real coefficient. These two blocks have orthogonal input and output spaces and hence their joint norm is at most twice the displayed Hankel bound. Input zero is killed by the derivative. Output zero is one row of coefficients of absolute value $|b_{-n}|$ over all $n\ne0$, of norm $\|b\|_2\le\|b\|_\infty$. Orthogonality of this output proves (1). Polynomial density in the input defines the bounded extension, and general real Lipschitz $a$ follows directly by Poisson smoothing or the displayed analytic projection argument. The Fourier quotient $n/(k+n)$ is unchanged under passage to frequencies $4\mathbb Z$.

## Physical angular conjugation

First use smooth real $\tau$ and a smooth test. Put $\theta_s={\rm id}+s\tau$, $a_s=\tau\circ\theta_s^{-1}$. Differentiation of composition and its inverse gives
$$
 \frac{d}{ds}(C_{\theta_s}J C_{\theta_s}^{-1})
       =C_{\theta_s}[a_s\partial_\phi,J]C_{\theta_s}^{-1}.
$$
Here $\|a_s'\|_\infty\le\epsilon/(1-s\epsilon)$ and the product of the two composition norms is at most $\sqrt{(1+s\epsilon)/(1-s\epsilon)}$. Integrating (1) and bounding this last ratio at $s=1$ gives (2). For Lipschitz angles, periodic smoothing of $\tau$ preserves the derivative bound, the uniform positive lower of all Jacobians, and uniform convergence of the maps and inverses. The composition operators and their inverses converge strongly on $L^2$ by continuous approximation and these uniform bounds. This proves (2) as stated. In particular for $\epsilon\le10^{-6}$ the constant in (2) is less than $4.23\epsilon$.

## The original full signed drift

At fixed radius on the actual positive sector the symmetric multiplier $S$ in the [original complete positive matrix](R150-finite-actual-complete-positive-physical-inverse-with-mean-and-selected-height.md), its [signed-circle extension](R150-nonlinear-uniform-full-positive-inverse-and-both-root-charts-on-a-true-neighbourhood.md), and [R156 mean multiplier](R156-positive-root-mean-charge-and-whole-source-dual.md) has the two adjoint $J$ off-diagonals up to signs, zero in the odd diagonal, and $b_*P_\perp+q\Pi$ in the even diagonal. Here $0\le b_*<1/512$, $0\le q<.826$ and $\|S\|\le9/8$. For real scalar $a$,
$$
 (a\partial)^*S+S a\partial
   =[S,a]\partial-a'S,\qquad
 \|(a\partial)^*S+S a\partial\|
       \le (4.22+.826+9/8)\|a'\|_\infty<6.18\|a'\|_\infty.          \tag{3}
$$
Indeed the operator in the diagonal commutator is $(q-b_*)[\Pi,a]\partial$ and $[\Pi,a]\partial f=-\Pi(a'f)$ has norm at most $\|a'\|_2$. The two off-diagonals together have the bound of (1). The full scalar mean is included in both contributions. This establishes a bound for the different scalar drift on the original signed space, including its compression on the reflected subspace. Its use on the actual oriented difference does not assert coercivity of an arbitrary raw-background differential.
