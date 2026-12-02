# A certified global Gram bound for the received degree62 state

This is a **single small-load state**, not a solution of the main large-flex problem.

Let $X:S^2\to\mathbb R^3$ be exactly the original square-root octic reference of the archived H106 input, let $g=X^*e$, and let $R$ be the degree62 Cayley rotation whose actual .036 coefficients are retained in [the selected actual endpoint states](../computations/r935-actual-degree62-endpoint-coefficients-20261202.json). With the original denominator one, put $\omega=R\,dX$ and define the mean-zero global Hodge position $F=\Delta^{-1}\delta\omega$ componentwise, in the sign convention of the [full global Hodge theorem](R935-a-global-Hodge-Gram-bound-on-the-unchanged-square-root-octic.md).

**Corollary.** Under the explicit IEEE arithmetic enclosure hypotheses proved and checked by that theorem and its certificate source, this exact smooth global position is an immersion and
$$
 \sup_{p\in S^2}\|g^{-1/2}(F^*e-g)g^{-1/2}\|_{\rm op}
 <5.344\,10^{-8}<10^{-6}.
$$
Consequently each of the three normalized Gram components is bounded by the same constant.

**Proof.** The frozen double coefficient literals define an exact finite Cayley field; its denominator $1+|N|^2$ is everywhere at least one. No approximate square root replaces $X$ in $\omega$ or $g$. The degree61 polynomial reference is used only to enclose the curl numerator. Its exact rational square-residual envelopes and the original octic positivity give $P_{\min}>.3464520632966998$, the global material lower singular-value bound $m_X>.6161102965266996$, and a numerator transfer allowance at most $1.390909480430126\,10^{-15}$.

The numerator has degree at most184. A rationally parameterized spherical net has coverage radius at most .002740723958087394; the already proved exact parities cover the remaining two hemispherical sectors. The 532512 evaluated net values, with explicit roundoff enclosures, give net numerator norm at most $2.596445523475145\,10^{-9}$. Since $184h<1$, the Bernstein argument yields
$$
 \|C\|_\infty\le5.237869739289006\,10^{-9},\qquad
 \|\star d\omega\|_\infty\le1.047573947857802\,10^{-8}.
$$
The global Green-kernel estimate proved in the linked theorem has $L^1$ gradient norm $\pi/2$; therefore
$$
 e:=\|dF-\omega\|_\infty\le1.646187632347974\,10^{-8}.
$$
Since $R$ is orthogonal, the least singular value of $\omega$ is at least $m_X$. Thus $dF$ has positive least singular value $m_X-e$ and defines an immersion. Expanding $dF=\omega+(dF-\omega)$ gives
$$
 \|g^{-1/2}(F^*e-g)g^{-1/2}\|_{\rm op}
 \le 2e/m_X+(e/m_X)^2<5.344\,10^{-8}.
$$
All statements hold over the entire material sphere, including the poles, not only at net nodes.

The reproducible run46890132191/job143491666851 used source blob d1cee6150169a977bb7e2225bd28f4f04f767dc6, SHA256 77ed076bf13b114a1f391e97a9f246f719baab0a8b3732df4e6649415dee83aa. Its summary hash is 69cbc08bde332c7278b1dbcf931f938c8076ba58cd1a1249944a388286906c39 and its exclusive scientific cost is43661420311ns. The [actual certificate](../computations/r935-degree62-global-certificate-20261202.json) retains all bounding values; the [actual-return note](../notes/2026-12-02-global-certificate-free-polar-and-general-material-returns.md) records archive hashes.

This proof does not establish injectivity, a global reach lower bound, all-time bounds, exact isometry, or the required registered material movement. Those remain in [open](../open.md).
