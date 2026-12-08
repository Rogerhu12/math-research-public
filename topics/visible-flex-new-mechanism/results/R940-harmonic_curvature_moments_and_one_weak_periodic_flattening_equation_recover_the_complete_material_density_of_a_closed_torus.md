# Curvature measures recover the complete marked-torus metric and give a finite Fourier remainder

Let $F$ be a regular $C^2$ embedding of the oriented marked torus. Use an actual degree-one marked harmonic coordinate map $U$ to the period-one flat torus, allowing the additive origin to move. The [two-period chart identities](../notes/2026-12-08-actual-positive-harmonic-charts-and-a-translation-through-the-complete-dynamic-radius-torus.md) give $g_U=\rho H^{-1}$ with $\det H=1$, constant positive $H$ and $\int\rho=A$. Here $A$ is the physical area and the flat coordinate area is one. Put $\ell=\log\rho$ and let $\mu=U_*(K\,dA)$. The conformal curvature equation on the flat torus gives the distributional identity
$$
 \mu=-\tfrac12\operatorname{div}(H\nabla\ell)\,dy.
$$
Thus the Fourier coefficient of $\ell$ for $k\ne0$ is the true world integral
$$
 \widehat\ell(k)=\frac{\int_M e^{-2\pi i k\cdot U}K\,dA}{2\pi^2 k^THk}.
$$
On the torus the zero coefficient of $\mu$ is zero. Choosing the additive constant of $\ell$ to give $\int e^\ell=A$ determines it uniquely. Hence the two marked periods, the area, and the complete pushed curvature measure on a common translated chart characterize the full common metric. This statement assumes the actual harmonic coordinates. An approximate chart may be used to compute a candidate and requires independent control of its harmonic-coordinate error.

### A uniform tail using the physical curvature bound

Suppose $|K|\le B$ and $\rho\le P$ on the true chart. The density of the signed measure $\mu$ has $L^2(dy)$ norm at most $B\sqrt{A P}$. On a square Fourier cutoff $|k|_\infty\le L$, $L\ge1$, Cauchy–Schwarz and Parseval give
$$
 \left\|\sum_{|k|_\infty>L}\widehat\ell(k)e^{2\pi i k\cdot y}\right\|_\infty
 \le \frac{\|\mu\|_2}{\pi^2\lambda_{\min}(H)L}.
$$
Indeed $\sum_{|k|_\infty>L}|k|^{-4}\le 8\sum_{j>L}j^{-3}\le4/L^2$. The finite low coefficients and this tail control the oscillatory part in the uniform norm without differentiating measured curvatures. If two translated oscillatory parts differ by at most $e$, direct integration of their exponentials traps their constants to within $e$ of the log area ratio. Equal areas then give $\|\ell_t(\cdot+b_t)-\ell_0\|_\infty\le2e$. When the two period matrices differ as well, add their maximum absolute relative log eigenvalue to get a bound on the full metric log spectrum. A certified finite calculation must include bounds for $B,P,H$, the coordinate maps, and every used moment.

### World variations use first derivatives of the displacement

In positively oriented material coordinates $(s,u)$ choose $N=F_s\times F_u/|F_s\times F_u|$. The Gauss map pulls the oriented area form of the unit sphere back to $K\,dA$. For a smooth world variation, set $\alpha_i=N\cdot(\dot N\times N_i)$. Cartan's formula and integration by parts on the closed torus give
$$
 \frac{d}{d\tau}\int_M\phi K\,dA
 =\int_M\dot\phi K\,dA-\int_M(\phi_s\alpha_u-\phi_u\alpha_s)\,ds\,du.
$$
With tangent rows $T$ and $B_{ij}=N\cdot F_{ij}$ one has $N_i=-(B G^{-1}T)_i$ and $\dot N=-T^TG^{-1}\dot T N$. The curvature term on the right therefore uses only the first derivative of the perturbing world field. The variation of a Fourier test function also includes the two periodic harmonic-coordinate responses. This is a statement for smooth variations of the shapes and does not require a derivative of the problem's original movie in time.

### A scalar periodic equation before choosing the material origins

An independent intrinsic implementation solves $\Delta_g v=K$ in the raw material coordinates with $\Delta=\operatorname{div}\nabla$, then takes $v$'s constant to satisfy $\int e^{2v}\,dA=1$. The metric $e^{2v}g$ is flat and has area one, so $-2v=\ell\circ U$. Write $C=J G^{-1}$ with $J=\sqrt{\det G}$. In a conforming periodic discretization $L$ has the bilinear form $\int d\psi^TC\,dv$ and $Lv$ is the load $-\int\psi K\,dA$. The linearized equation has test load
$$
 \int(\psi_s\alpha_u-\psi_u\alpha_s)-\int d\psi^T\dot C\,dv.
$$
Finally differentiate the area-one normalization. These formulas give a second recovery of the log density from the actual physical two-jet and avoid differentiating a numerical inverse-chart determinant. The chart still enters when comparing different physical surfaces at the same material point. Neither a finite moment test nor a finite flattening solve supplies an immersion of a prescribed metric by itself.
