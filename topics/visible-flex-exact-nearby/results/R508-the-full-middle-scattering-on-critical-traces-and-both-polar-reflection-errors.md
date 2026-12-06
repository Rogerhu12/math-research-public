# The full middle scattering and the two true polar reflection errors

Consider the homogeneous fixed-type Jacobi equation of the final physical degree-96 reference scalar of SHA-256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, on the closed interval between its two genuine roots of $k$. Use the raw oriented conormal at each turn and its true threefold trace density. The Cauchy transfer is a bounded isomorphism
$$
 H^{1/3}\oplus H^{-1/3}\longrightarrow H^{1/3}\oplus H^{-1/3}.
$$
Consequently the middle region defines a **unitary two-port scattering operator on the whole joint incoming Hilbert space** for any positive impedances inducing equivalent $H^{1/3}$ trace norms at the two boundaries. The complete cap comparison below uses the whole even threefold sector, including its angular constant. This is a qualitative bound on the Cauchy transfer; no numerical constant for its norm is needed for unitarity. The inhomogeneous real Cauchy estimate in [R500](R500-an-all-angle-cauchy-estimate-between-the-two-actual-turning-circles.md) remains a separate quantitative input.

For the explicit curvature-angle spectral impedances specified below, the actual complete operator comprising either one middle scattering followed by both actual polar reflections or the reverse order differs in operator norm by **less than $.000893$** from the same middle operator with the two diagonal polar comparators. The estimate includes all angular interactions of the actual caps, without assuming the true caps commute with their angular Sturm operators. The finite-dimensional phase gap obtained with other trace normalizations does not evaluate the spectrum of this new operator. In particular this estimate alone gives no closed-sphere inverse.

## The signed radial equation near either turn

Use the material coordinate transported by the exact common drift, as in [R498](R498-the-actual-curvature-angle-and-a-certified-common-radial-sturm-response.md). In a time $t$ increasing from one turn into the negative band, the scalar equation becomes
$$
 (a y_t)_t=\kappa(t)\partial_\phi(d\,y_\phi)-V_fy,\qquad \kappa=-k.
$$
Both $a,d$ are uniformly positive and smooth in the angle, together with the finite time regularity of the specified field. The potential and its angular derivatives are bounded. The two true roots of $\kappa$ are simple. From each endpoint to any fixed interior matching time, use
$$
 x(t)=\left(\frac32\int_0^t\sqrt{\kappa(s)}\,ds\right)^{2/3},
 \qquad \beta=x_t,\qquad \kappa=x\beta^2 .
$$
The smooth radial metric and its simple root give $\beta>0$, smooth up to the endpoint. Put $A=a\beta$, $B=d\beta$, $\psi=\sqrt A\,y$, $\pi=(A y_x)/\sqrt A$, $\sigma=A_x/(2A)$ and
$$
 D=I+A^{-1/2}(-\partial_\phi B\partial_\phi)A^{-1/2}.
$$
Then
$$
 \psi_x=\pi+\sigma\psi,\qquad
 \pi_x=-xD\psi+V\psi-\sigma\pi,\qquad V=x-V_f/(\beta A).
$$
All coefficients here are the actual ones. In particular $D$ varies with $x$ and need not commute at different times. Uniformly on this half interval its form is comparable to $H^1$, and $|\langle D' f,g\rangle|\le C\|f\|_{H^1}\|g\|_{H^1}$. These follow by differentiating its displayed divergence form; $A_x,B_x$ and $(A_x)_\phi$ are bounded. The actual finite angular field and the smooth angular common-drift flow supply all angle derivatives needed below on this compact interval. Its piecewise radial polynomial has enough matching time derivatives for this first differentiation. Time reversal at the north root changes the conormal sign in the interface rule.

## A positive conserved matrix for a frozen angular operator

For $z\ge0$ put
$$
 H(z)=\int_0^\infty s^{-1/2}e^{-s^3/12-zs}\,ds,\qquad
 G=-H'/2,\qquad J=H''/2+zH .
$$
Integration of $4\,\partial_s(s^{1/2}e^{-s^3/12-zs})$ yields $H'''+4zH'+2H=0$. Thus $H'=-2G,\ G'=zH-J,\ J'=2zG$. The determinant $HJ-G^2$ is constant and positive, by Cauchy–Schwarz for the positive integral at zero. On the positive axis $H\asymp(1+z)^{-1/2}$ and $J\asymp(1+z)^{1/2}$: restrict the integral for the lower bound to $0<s<(1+z)^{-1}$, use the same scaling for the upper bounds when $z\ge1$, and use continuity and positivity on $[0,1]$. On any closed complex sector $|\arg z|\le\pi/6$, the integral also gives $|H^{(m)}(z)|\le C_m(1+|z|)^{-m-1/2}$ for $m=0,1,2$.

First compress the system to the complete angular Fourier subspace $|j|\le N$, with differentiations in the transported angle. Write $D_N=P_N D P_N$ on that subspace, $Z=D_N^{1/3}$, and project the lower-order multiplications. Use the positive energy matrix
$$
 {\cal E}(x)=
 \begin{pmatrix}
 ZJ(xZ)&G(xZ)\\[2pt]
 G(xZ)&Z^{-1}H(xZ)
 \end{pmatrix}.
$$
For fixed $D_N$ its explicit $x$ derivative cancels the two principal evolution terms $(\pi,-xD_N\psi)$ exactly, by the three differential identities. Functional calculus and the positive constant determinant compare this form, uniformly in $x,N$, to the diagonal weights
$$
 f(r)=r^{1/3}(1+xr^{1/3})^{1/2},\qquad
 \langle f(D_N)\psi,\psi\rangle+
 \langle f(D_N)^{-1}\pi,\pi\rangle .
$$

## Controlling the actual noncommuting variation

On the rays $\zeta=r e^{\pm i\pi/3}$ the three analytic matrix entries, with $Z$ replaced by $\zeta^{1/3}$, have absolute bounds $C f(r),C,C/f(r)$. For fixed $x$, the derivative of an entry $h(D_N)$ caused by $D_N'$ is the contour integral of $h(\zeta)(\zeta-D_N)^{-1}D_N'(\zeta-D_N)^{-1}$. For the finite matrices one can start with enclosing circles at large and small radii. Their contributions tend to zero: every symbol grows at infinity or at zero by a power of magnitude at most $1/2$, and $D_N\ge I$. Constants in the resulting ray integrals are independent of $N$.

Specifically, for $g=f$ or $f^{-1}$ and every $\lambda\ge1$,
$$
 \int_0^\infty \frac{g(r)\lambda}{|r e^{i\pi/3}-\lambda|^2}\,dr\le C g(\lambda).
$$
After $r=\lambda t$, $g(\lambda t)/g(\lambda)\le\max(t,t^{-1})^{1/2}$, whose product with $|t e^{i\pi/3}-1|^{-2}$ is integrable. Apply the relative form bound for $D_N'$ and Cauchy–Schwarz in $r$, followed by the spectral theorem for each of the two resolvents. For the off-diagonal entry split its bounded symbol using $f(r)^{1/2}f(r)^{-1/2}$. This gives an energy derivative from the true $D_N'$ of absolute value at most $C{\cal E}$ as a quadratic form. This estimate controls the variation of the compressed angular operator itself, uniformly in its dimension.

The positive displacement norm is uniformly comparable to the sum of the squared $H^{1/3}$ norm and $\sqrt{x}$ times the squared $H^{1/2}$ norm. Indeed $f(D_N)$ is comparable to $D_N^{1/3}+\sqrt{x}D_N^{1/2}$. For each fractional power the comparison to the Fourier Sobolev weight follows from form comparison with $I-\partial_\phi^2$. For completeness the positive-order comparison follows by integrating the order-preserving functions $s/(s+t)$ against $c_\nu t^{\nu-1}\,dt$, $0<\nu<1$; the momentum norm is the dual form norm. The smooth multiplications by $\sigma$ and $V$ in the system are bounded in the relevant two Sobolev spaces and their duals. The map $\psi\mapsto V\psi$ into the momentum norm also follows from the $L^2$ bounds on both sides. The Fourier projections have uniform bounds in these norms. The full vector energy and the diagonal form control each other by the determinant estimate, so boundedness of the lower-order vector operator bounds all its cross terms as well. The two-sided Gronwall inequality therefore has a finite constant independent of the angular projection.

Smooth angular data give the corresponding bounds after any fixed number $m$ of angular differentiations, with a constant depending on $m$. The principal commutator is $x[\partial_\phi^m,D]$, a differential operator of order at most $m+1$ with bounded coefficients. To estimate it into the momentum norm for $x>0$, use $x^{-1/4}H^{-1/2}$ there and $x^{-1/4}$ times the displacement norm to control $H^{m+1/2}$. Its net factor is at most $C\sqrt x$, uniformly up to the root. At zero the commutator term is zero. The lower-order commutators are bounded by the same multiplication estimates. These arguments commute the Fourier projections against $\partial_\phi$, and apply to the projected differentiated equation. If necessary run the estimate on both symmetry parities before restricting to the even sector.

For smooth data the projected solutions and sufficiently many angular derivatives are uniformly bounded, with time derivatives controlled by their two evolution equations. Compactness on the circle and uniform equicontinuity on the compact time interval give subsequential strong convergence with any preassigned smaller finite number of angular derivatives. The equations and endpoint data pass to the limit. Uniqueness and the same energy inequality for smooth solutions follow by projection, letting the smooth coefficient commutator remainders tend to zero. Density extends the propagator to all indicated energy traces. The same construction in reverse time yields the inverse, first on smooth data and then by continuity. At the roots the energy trace is $H^{1/3}\oplus H^{-1/3}$, and at the common interior time it is $H^{1/2}\oplus H^{-1/2}$. Smooth angular changes of coordinates, their density factors and multiplication by the positive $\sqrt A$ have bounded inverse on these spaces. Hence the two halves compose at the same physical time.

## The complete two-port graph

At each port divide the raw conormal density by the same fixed positive density used for the trace Hilbert space, so that its pairing with a displacement is unchanged. Conormal flux in the original divergence equation preserves $\operatorname{Im}\langle h,p\rangle$ in a common increasing time orientation. Its conservation for smooth data extends to the critical traces by density and the duality just established. If $T>0$ has form norm equivalent to $H^{1/3}$, put $z_\pm=T^{-1/2}p\pm iT^{1/2}h$. In these variables the Cauchy operator preserves a constant multiple of $\|z_+\|^2-\|z_-\|^2$ and is boundedly invertible. It is therefore $J$-unitary for $J=\operatorname{diag}(I,-I)$. For its lower-right block $D_1$, the two identities for $J$-unitarity give $D_1^*D_1\ge I$ and $D_1D_1^*\ge I$. This makes $D_1$ boundedly invertible. Prescribing $z_+$ at the south and $z_-$ at the north now gives both outgoing traces, with equality of the sums of their squared norms. The inverse choice of outgoing data is available by the analogous upper-left block. When the two ports use their outward conormal conventions one reverses the corresponding sign. This gives the full two-port unitary scattering operator.

For the complete positive caps take the actual curvature-angle normalization and the explicit spectral impedance selected in the [whole-reflection calculation](../notes/2026-12-06-e68bc6c3-R498-whole-cap-reflections-in-a-spectral-impedance.md). There the true and reference cap reflection differences are below $.000893$ south and $.000769$ north, in operator norm for all incident data. Their direct sum has norm below $.000893$. Composition with the just-constructed full middle scattering preserves this norm. The physical Cauchy rows of both true caps, the two phase orientations, and the full joint space are retained. A norm error uniform in frequency does not give a sufficient error of order $o(1/j)$ at high resonances. The new normalization changes the central scattering matrix; finding an adequate inverse of the new closed return is a further problem.

## Retaining the complete angular correction on the positive caps

Let $P$ be the exact scalar radial Dirichlet extension in the true turning-circle $L_0$ basis, vanishing at $1/16$ into the positive cap. Retain the complete non-diagonal form $\Lambda_P=P^* E P$ with the actual variable angular coefficients. The true whole-cap response satisfies $0\preceq\Lambda_P-\widehat\Lambda\preceq d(L_0/q_0^2)$. On all $j\ge4096$, the normalized multiplier $d/T$ is at most $.498j^{-4/3}$ south and $1.262j^{-4/3}$ north. On all $j\ge16384$ these coefficients are $.196$ and $.898$. At the selected order $1120$, separate directed bounds on $d/T$ are $4.91\,10^{-7}$ and $3.97\,10^{-6}$. The weights act on both sides of the full error. The middle propagator and the retained complete polar correction still enter the closed return. [Variational proof, explicit coupled form and all-order constants](../notes/2026-12-06-e68bc6c3-R508-polar-poisson-form-and-entire-spectral-tail.md)

On the complete high angular subspace the only raw order-zero polar correction to $D_0(L_0/q_0^2)$ is multiplication by $C_1=(3A_1+2D_1)/10$. This is an operator statement including all angular couplings. The difference compressed to all modes $j\ge N$ has raw norm $O(N^{-2/3})$. Its proof uses the actual radial mixed moment kernels, an exact identity for their logarithmic-frequency derivatives, and the true Sturm product rule. On the two actual turning circles $C_1$ lies in $(.0214072,.0223342)$ south and $(-.1947754,-.1924505)$ north. The previous numerical constants for the error from $\Lambda_P$ apply to that separate summand. [Full angular reduction and the common Langer compensation](../notes/2026-12-06-e68bc6c3-R508-first-polar-multiplier-on-the-whole-curvature-angle.md)

The two complete cap reflections also admit a decaying error after retaining the genuine finite-collar moment and applying the same self-adjoint shift to the adjoining regions. With the true radial impedance on every order, the high-to-high Cayley errors, including every intermediate angular order of the inverse, are below $11.314J^{-4/3}$ south and $55.970J^{-4/3}$ north for $J\ge8192$. A fixed change on the finite space $j<4096$ lowers these to $1.417J^{-4/3}$ and $4.651J^{-4/3}$. The cap constants do not give the spectrum of the closed middle-plus-cap return. [Actual coefficients on the whole positive caps](../notes/2026-12-06-e68bc6c3-R508-effective-first-multiplier-bounds-in-the-complete-positive-caps.md) · [Full Cayley estimates and fixed trace normalizations](../notes/2026-12-06-e68bc6c3-R508-complete-cayley-with-intermediate-angular-orders.md)
