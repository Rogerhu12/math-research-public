# Global weak radial equations for the frozen dihedral sphere

**Status: proved as a reduction.** On the R1600 sphere, all three metric equations, including their regularity across the mirror waist, can be imposed using whole-sphere quadratic integrals of the first derivatives of one scalar. A change of variables gives equations with no division by a vanishing temporal step. The construction below retains the unchanged physical metric and the exact two endpoint immersions. The existence of a finite, continuous zero set connecting them is open.

Write $M=S^2$, $g=g_e$, $K=K_g$, $dA=dA_g$, $\phi=|F|^2/2$, $p^2=2\phi-|d\phi|^2$, and use the sign $II=-N\cdot\nabla^2 F$. Define

$$
{\cal R}(\phi)=\det_g(g-\nabla^2\phi)-K(2\phi-|d\phi|^2),
\qquad
C_w=\nabla^2w-(\Delta w)g+3Kwg,\quad \ell_w=\Delta w+2Kw .
$$

For any twice continuously differentiable real fields $w,\phi$ on this closed surface the exact identity is

$$
\int_M w{\cal R}(\phi)\,dA=
\int_M\left[w-\ell_w\phi+\tfrac12 C_w(\nabla\phi,\nabla\phi)\right]\,dA. \tag{1}
$$

Indeed, for smooth functions the divergence of $(\Delta\phi)\nabla\phi-(\nabla^2\phi)^\sharp\nabla\phi$ is $2\det_g\nabla^2\phi-K|d\phi|^2$. Multiply it by $w$ and integrate. Integrating the first term containing $\Delta\phi$ once more yields $\nabla^2w(\nabla\phi,\nabla\phi)$ and twice $\nabla^2\phi(\nabla\phi,\nabla w)$. The latter integral equals $-\int(\Delta w)|d\phi|^2$. Expand $\det_g(g-\nabla^2\phi)=1-\Delta\phi+\det_g\nabla^2\phi$ to obtain (1). Smooth approximation gives the stated finite regularity. The right side remains continuous in the spatial $C^1$ norm for fixed $w$. For a $C^2$ field, vanishing for a dense family of smooth tests in $C^2$ gives vanishing for every smooth test, hence $\mathcal R=0$ pointwise. A finite family alone gives finitely many necessary equations.

The test $w=1$ fixes the additive constant precisely. For a provisional field $\psi$ write

$$
c(\psi)=\frac{1}{8\pi}\int_M(1-2K\psi+\tfrac32 K|d\psi|^2)\,dA.
$$

Then $\phi=\psi+c(\psi)$ obeys the first test, using Gauss--Bonnet $\int K\,dA=4\pi$. Thus all other tests may be taken with $\int K w\,dA=0$. This does not depend on the sign of $K$. It fixes a scalar degree of freedom for the radial field around the chosen origin.

Use the actual endpoint scalar fields $\phi_\pm=|F_{\pm e}|^2/2$, let $d=\phi_--\phi_+$, and let $\lambda\in[0,1]$. For any twice continuously differentiable field $v$ let

$$
L_w(v)=\int(-\ell_w v+C_w(\nabla\phi_+,\nabla v))\,dA,\qquad
Q_w(a,b)=\int C_w(\nabla a,\nabla b)\,dA .
$$

Both endpoints solve the actual full equations, so $L_w(d)=-Q_w(d,d)/2$ for every $w$. For

$$
\psi_\lambda=\phi_++\lambda d+\lambda(1-\lambda)b_\lambda
$$

the remaining tests, divided in the interior by $\lambda(1-\lambda)$, are exactly

$$
-\tfrac12Q_w(d,d)+L_w(b_\lambda)+\lambda Q_w(d,b_\lambda)
+\tfrac{\lambda(1-\lambda)}2 Q_w(b_\lambda,b_\lambda)=0,
\qquad \int Kw\,dA=0 .                                         \tag{2}
$$

Here $\phi_\lambda=\psi_\lambda+c(\psi_\lambda)$ and the endpoint values of that constant are zero. All four terms in (2) have finite limits at the two ends if $b_\lambda$ stays bounded in $C^1$. An arbitrary merely continuous exact path is not required to have that endpoint behavior. Conversely any continuous $C^2$ family $b_\lambda$ solving all the tests, with a positive support root throughout, suffices for exact metric development. Enforcing $\sigma^* b_\lambda=b_{1-\lambda}$ for the quarter shift $\sigma$, along with the original two mirrors and equator reflection, gives the adjacent symmetry at the midpoint. This normalization is meaningful for the actual physical endpoints, where the original squared radii differ by the true quarter shift. The factor $\lambda(1-\lambda)$ retains both given endpoints at every trial degree. No integration in a discretized time variable is involved in this identity.

For a finite spatial expansion and temporal polynomial coefficients in $b_\lambda$, (2) is polynomial in $\lambda$. If the largest temporal degree is $d_*$, it has degree at most $2d_*+2$. All its coefficients can therefore be computed from $2d_*+3$ distinct interior samples, or directly by polynomial multiplication. The constant $c$ is itself quadratic in the provisional coefficients. Uniformly small time-polynomial weak residuals at increasing spatial resolutions only imply the exact PDE after suitable compactness and density have been proved.

For clarity at $C^2$ regularity, on the oriented bundle $TM\oplus\mathbb R$ use the metric connection
$
D_X(v,a)=(\nabla_Xv+a\,II^\sharp X,\;X(a)-II(X,v)),
\qquad Z=(\nabla\phi,p),\quad II=(g-\nabla^2\phi)/p .
$
The identities $p\,dp=(g-\nabla^2\phi)(\nabla\phi,\cdot)$ and $D_XZ=(X,0)$ hold before imposing the equation. For smooth fields the torsion-free property and symmetry of $II$ give $R^D(X,Y)Z=0$, so the skew curvature operator has axis $Z$. Its tangential Gauss component is $K-\det II=-\mathcal R(\phi)/p^2$. In an oriented orthonormal frame this determines it completely:
$
R^D(X,Y)v=\frac{\mathcal R(\phi)}{p^3}\,dA(X,Y)\,Z\times v .
$
For an exact $C^2$ solution with $p$ bounded below, approximate in $C^2$ by smooth fields. Their connections converge uniformly, and their curvature bounds tend uniformly to zero by the displayed identity. The change in parallel transport round a contractible loop is bounded by the curvature supremum times the area of a fixed smooth filling, by the parallel-transport variation formula and the isometric character of the connection. Passing to the limit gives trivial holonomy for every piecewise smooth loop on the simply connected sphere. The resulting global parallel trivialization sends $Z$ to a position with the prescribed isometric first derivatives. These derivatives have continuous first derivatives by the connection equations. Thus the developed position is genuinely $C^2$.

The position construction from R1553 and R1630 is global here. If a $C^{2,\beta}$ field $\phi$ solves (1) with $p>0$, the metric $k=(g-d\rho^2)/\rho^2$, $\rho=\sqrt{2\phi}$, has unit spherical curvature in its development, equivalently the continuous frame with $II=(g-\nabla^2\phi)/p$ is flat. Its development on the entire sphere takes the form $F=\rho n$ with $n$ locally a diffeomorphism, since $p>0$ and the reconstructed tangent map is isometric. The domain is compact and the target $S^2$ is simply connected, hence $n$ is a global diffeomorphism. This gives a closed embedded sphere. The normalized frame equations give strong spatial $C^2$ continuity along a continuous family in $C^{2,\beta}$. Reflection symmetries of the scalar and metric develop as ambient orthogonal motions after fixing the origin. Hence an exact family reaching the prescribed adjacent mirror inherits the R1600 full-Euclidean material and image conclusions for the same closed initial shape.

One direct sufficient test for the quantitative normal reach at a given phase consists of $p>R$ and $R\max|\operatorname{eig}_g II|<1$ everywhere. For $|s|\le R$, the map $F+sN$ is an immersion, its oriented normal is $N$, and its support around the same origin is $p+s>0$. Its spherical radial projection is consequently a local diffeomorphism and a global diffeomorphism by compactness and simple connectedness. Along any fixed spatial ray of unit direction $\omega$, write the offset as $r_s(\omega)\omega$. Differentiating the position with the material point chosen on that ray gives $(\partial_s r_s)N\cdot\omega=1$, because the additional material derivative is tangent to the offset. Thus all these embedded offsets are pairwise disjoint, and the full signed normal cylinder is embedded. Every closest point at smaller distance belongs to that normal cylinder, proving $\operatorname{reach}(F)\ge R$. More general tube checks can be used whenever these strict local inequalities are too strong. This sufficient test has not been certified on an exact family connecting the physical endpoints.

There is also a computable first-order displacement lower bound from any test. If $\phi$ is exact and $z=\phi-\psi$, then for every test

$$
\left|\int w{\cal R}(\psi)\,dA\right|
 \le \|\ell_w\|_1\|z\|_\infty
 +\left(\|C_w(\nabla\psi,\cdot)\|_1+\tfrac12\|C_w\|_1\|dz\|_\infty\right)\|dz\|_\infty .
$$

The coefficient norms are computed in $g$. This follows by exact quadratic expansion of (1). It applies even if no second-derivative bound on the difference is available. It does not by itself convert a small computed residual into existence.

## Density without temporal differentiability

There is no a priori smoothness assumption on the physical clock in the following density assertion. Suppose a strongly spatial-$C^2$ continuous family of strictly star-shaped isometric embeddings already exists from the given initial to the adjacent mirror, extended by the shifted reversal. Choose a fixed common star origin and normalize so the scalar fields have the specified two material mirrors and waist reflection. This assumption singles out one sufficient class. Write $\Phi(\lambda)$ for its scalar radius in the Banach space $C^2(M)$. Its Bernstein polynomial in time is
$$
 B_n\Phi(\lambda)=\sum_{i=0}^{n}{n\choose i}\Phi(i/n)\lambda^i(1-\lambda)^{n-i}.
$$
Uniform continuity gives convergence in $C([0,1];C^2(M))$ by the usual binomial variance estimate, which works for Banach-space-valued functions by the triangle inequality. Both endpoints and the quarter-shift reversal symmetry are exact. The difference between this polynomial and $(1-\lambda)\Phi(0)+\lambda\Phi(1)$ has the polynomial factors $\lambda$ and $1-\lambda$. Hence it has the representation used in (2), even when the corresponding quotient for the original movie has no endpoint limit. Smooth spatial coefficients are dense in $C^2$, and averaging each approximation over the two mirror generators and waist reflection preserves their symmetries. On the smooth rotational material sphere, finite real even Fourier sums regularized at the pole are dense among these smooth fields. For each fixed harmonic $k$, its smooth coefficient is a smooth function of the squared polar radius times that radius to power $k$ near the pole. At the waist a smooth even coefficient is a smooth function of squared signed latitude. Smooth radial cutoffs between these neighborhoods, or successively refined $C^2$ cubic splines in the corresponding regular variables, give the same density. Keep the two actual endpoint functions exact. Choosing paired coefficients by the quarter shift preserves their time-reversal identity. The test-$1$ constant $c(\psi)$ tends uniformly to zero for these approximations, by (1). The recovered unnormalized **strong** residuals converge uniformly because the determinant depends continuously on the full spatial two-jet. Derivatives in time need not converge. Decay of residuals divided by $\lambda(1-\lambda)$ up to the time endpoints is a stronger condition than this density assertion.

Conversely, suppose a sequence of such symmetric fields has a common spatial $C^{2,\beta}$ bound, is equicontinuous in time in $C^2$, and its support roots satisfy $p_n\ge c_0>0$. Suppose the two endpoints are fixed and every test in a fixed $C^2$-dense list has $\sup_\lambda|I_w(\phi_n)|\to0$. Spatial compactness and Arzelà--Ascoli give a subsequential limit in $C([0,1];C^2)$. The weak identities pass even with only $C^1$ convergence, positivity persists, and on the $C^2$ limit the scalar equation holds pointwise. Developing this limit gives the exact closed movie by the preceding argument. Uniform margins in the stated sufficient normal-cylinder bounds yield the quantitative tube as well. Finite quadrature and a finite collection of stopping tolerances alone do not establish the needed modulus or any of these limiting assertions.
