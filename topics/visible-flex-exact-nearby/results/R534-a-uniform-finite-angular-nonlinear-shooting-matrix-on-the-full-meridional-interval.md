# Uniform meridional shooting coefficients for the nonlinear physical angular equations

Fix the R516 physical point and the frozen-profile nonlinear row of [R517](R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md). In the real, reflection-even material angular space $j=0,\dots,m$, solving at one material time for the unknown coefficients of the meridional acceleration has inverse norm
$$
 \|G_3^{-1}\|_2<10.459032,\qquad \|G_7^{-1}\|_2<10.502721 .
$$
This holds at **every** time from the southern raw cut to the northern raw cut, including both turning circles, throughout the real $10^{-5}$ ball below. The basis is the $L^2(d\theta/(2\pi))$ orthonormal family $1,\sqrt2\cos(3j\theta)$. The assertion is about the nonlinear R501 row with its angular flow acting on the field before projection. It supplies a second-order ordinary differential equation with an explicit acceleration solve, including on traces with a nonzero Gauss residual. The two-ended shooting equations, rotation, caps and the high angular modes are additional equations.

**Input ball.** Write $v=v_*+z$, $g=e^{2\gamma}g_*$ with $\gamma$ radial and $\epsilon=10^{-5}$. Bound $|z|$, both components of its unit gradient, $|z_\tau|/w_*^2$, $|z_\theta|/w_*^2$, and $|(z_{\theta\theta}+u_*z_\tau)/w_*^2|$ by $\epsilon$. Require $|\gamma|,|\gamma'|/w_*\le\epsilon$. These are quantities in the [R510 physical jet norm](R510-a-material-weak-remainder-for-the-annular-self-adjoint-newton-step.md). The proof does not put a prior bound on $z_{\tau\tau}$. The other lower-order data, including $z_{\tau\theta}$, $\gamma''$ and the auxiliary value, enter the right-hand side.

### Actual projected coefficient

Let $\Psi$ be the frozen-generator R501 time-one map and $\mu$ its positive exponential multiplier at this field increment. Write $C=B_{\theta\theta}$ and $W=2v-|\nabla_g v|^2$. The only occurrence of $z_{\tau\tau}$ in the Gauss determinant is $w_g^{-2}Cz_{\tau\tau}$. The denominator $W$ and the angular weight $l=(-C)^{-\chi}$ are independent of $z_{\tau\tau}$; the same is true of $\Psi,\mu$ and the frozen auxiliary. The radial area factor cancels $w_g^{-2}$ even after the angular composition. Thus, up to the sign convention already fixed in R517, the nonlinear highest matrix is the compression of
$$
                   p\longmapsto a(\theta)p(\Psi(\theta)),\qquad
 a=\mu\frac{(-C\circ\Psi)^{1-\chi}(-C_*)^\chi}{(W\circ\Psi)^{3/2}}.
$$
Both the weight and argument are those of the actual changed field. No projection has been commuted across $\Psi$.

On this annulus the [R506 correlated-coefficient certificate](R506-the-completed-continuous-green-signed-source-and-complex-coefficient-certificate.md) gives $D_b=-C_b/W_b^{3/2}>.1005324$. The R516 scalar shift and southern metric shift transfer this to $.10052<D_*<15.1$; explicitly $|c_*|<8.959390\,10^{-11}$, $|\nu_*d|<.313(7.861\,10^{-10})$, $|\nu_*d'|/w_b<1.108(7.861\,10^{-10})$. The conformal tensor formula gives $|C_*-C_b|<6\,10^{-9}$ and $|W_*-W_b|<1.5\,10^{-9}$. The upper bound also follows from $|C_*|<7.53$, $W_* >.6314$. The R496 real and $.045$ Möbius-strip results similarly give $-C_* >.388$, $|M_*|<1.142$, $|p_*|/w_*<1.512$, $|v_{*,\theta}|/w_*<.513$, $w_*<1.723$, and $|\partial_\theta C_*|<1262$. For the last bound apply Cauchy on the full strip, where $|C_*|<7.53$, and multiply by $|dy/d\theta|<7.527$ on the real circle.

The generator is $X=-\chi z_\theta/(w_*^2 C_*)$. Hence $|X|<2.578\,10^{-5}$ and $|X_\theta|<.083881$, using $|z_{\theta\theta}|/w_*^2\le2\epsilon$. Its flow has displacement at most $\chi\epsilon/.388$, and its density and inverse density are bounded by $\exp(.083881)$. The true multiplier satisfies $|\log\mu|<.020984$ since its exponent is $\chi u_*z_\tau/(w_*^2C_*)+\chi(1-\chi)(C_*)_\theta z_\theta/(w_*^2 C_*^2)$.

For the upper and lower relative weights use the conformal identities at the new field and $\delta_s=2.00003\epsilon$:
$$
 \begin{aligned}
 |\Delta C|&\le \delta_s(7.53+1)+(1+\delta_s)(1+1.512+\epsilon)\epsilon=:c_0,\\
 |\Delta W|&\le 2\epsilon+2.55\delta_s+(1+\delta_s)
               [2(1.512+.513)\epsilon+2\epsilon^2]=:w_0 .
 \end{aligned}
$$
The angle change adds at most $1262\chi\epsilon/.388$ to the $C$ difference. Its logarithm in $a$ has factor $1-\chi$, so the numerator in the corresponding mean-value bound is at most $c_0+1262\epsilon/(4\cdot.388)$. For $W$ use $(W_*)_\theta=-2(p_*M_*+v_{*,\theta}C_*)$. Combining these estimates with $\mu$ gives
$$
               |\log(a/D_*)|<.045868,\qquad .0959094<a<15.82589.
$$
The [scalar calculation](../notes/2026-12-07-e68bc6c3-R487-finite-meridional-shooting-prices.py) keeps the unrounded numbers in both bounds.

For any trigonometric polynomial in this sector, integration along the flow gives
$$
 \|p\circ\Psi-p\|_2
 \le 3m\,\|X\|_\infty e^{\|X_\theta\|_\infty/2}\|p\|_2 .
$$
Here one composes $Xp_\theta$ at each intermediate time, changes variables in its squared integral, and uses the exact material Fourier Bernstein inequality. Consequently
$$
 \langle p,G_m p\rangle
 \ge\|p\|_a^2
 \left[1-\sqrt{a_{\max}/a_{\min}}\,3m\,\|X\|_\infty e^{\|X_\theta\|_\infty/2}\right].
$$
The subtracted quantities are below $.003111$ and $.007257$. Cauchy--Schwarz in the real material Hilbert space now bounds the smallest singular value from below and yields the stated inverse norms. No self-adjointness of the changed compression is assumed.

### Nonsingularity at every finite angular order

At a fixed time the orientation-preserving odd circle flow fixes the endpoints of the half-period. Write $x=3\theta$ there, $\Phi(x)=3\Psi(x/3)$, and $d=\inf\Phi'>0$. Expand the determinant of the cross Gram of $1,\cos x,\ldots,\cos(mx)$ and the same functions at $\Phi(x)$ by permutations, and symmetrize over the $m+1$ integration variables. The integral becomes $1/(m+1)!$ times the product of the two evaluation determinants and the $m+1$ positive weights. Each determinant is a fixed positive leading coefficient times the Vandermonde in the corresponding ordered cosine values. Since $\Phi(0)=0$, $\Phi(\pi)=\pi$ and $\Phi'\ge d$, concavity of sine on each half of the interval gives $\sin\Phi(x)\ge d\sin x$. The derivative of $\cos\Phi(x)$ with respect to $\cos x$ is therefore at least $d^2$. All ordered pair differences in the second Vandermonde have the same sign as in the first and absolute ratio at least $d^2$. Comparing with the identity flow and unit weight in the **orthonormal** basis proves
$$                      \det G_m\ \ge a_{\min}^{m+1}d^{m(m+1)}>0 .
$$
This last inequality permits a separate finite acceleration solve at each angular order. The bound deteriorates with $m$ and provides no infinite-angular inverse or global two-point existence result.

[Directed fixed-point output at 180 fractional bits](../notes/2026-12-07-e68bc6c3-R487-finite-meridional-shooting-receipt.json) · [Two actual full-radial phase borders](R528-two-full-radial-borders-with-the-actual-physical-rotation-row.md)
