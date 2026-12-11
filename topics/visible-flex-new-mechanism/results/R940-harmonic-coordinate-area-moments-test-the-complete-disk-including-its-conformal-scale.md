# A mixed energy bound for moments of two moving disks and an explicit ray constant

**Proved.** This specializes the [registered harmonic disk criterion](./R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md) and [physical moment adjoints](./R940-two-global-adjoint-potentials-give-the-full-physical-shape-pressure-and-a-zero-defect-stationarity-criterion.md) to comparisons of different, generally nonconformal harmonic maps on the moving oval. The bound below uses the two physical energy norms separately, needs no first Dirichlet eigenvalue for this chart and allows nonzero residuals in either solve. Both disks use the same material boundary marking.

## A necessary condition independent of interior registration

Let $M_i$ be the physical metrics pulled to the common disk by any proposed markings. On the boundary prescribe $e^{i\psi}$ once. In the physical arclength coordinate $\phi=\psi+\pi t/2$ use $e^{-i\pi t/2}$ times the physical pair of cosine and sine, including for area moments. Write $\mu_i$ for area measure, $A_i$ for total area and
$$
 E_i(V,W)=\int\langle dV,dW\rangle_{M_i}\,d\mu_i,\qquad E_i(V)=E_i(V,V),
$$
summing components. Let $Z_i$ be harmonic extensions of the common boundary pair, with $E_i(Z_i,v)=0$ for every zero-boundary test. Assume regular compact disks and the Dirichlet inequalities $\|v\|_{L^2(\mu_i)}\le C_i\sqrt{E_i(v)}$. A direct constant is given below. Take a smooth extension of the boundary pair and solve for a zero-trace correction in the energy completion. The completion embeds in $L^2$ by this inequality and the inner product against the extension is bounded in energy, giving existence and uniqueness. The pair takes values in the closed unit disk. For a unit direction $n$ test the scalar harmonic equation with $(n\cdot Z_i-1)_+$. The energy of this positive part vanishes, so the function vanishes. A countable dense set of directions suffices.

Suppose $(1-e)g\preceq M_i\preceq(1+e)g$ for $i=s,t$, with $0\le e<1$. Put
$$
 \lambda=(1+e)/(1-e),\qquad \beta=\sqrt\lambda-1/\sqrt\lambda=2e/\sqrt{1-e^2}.
$$
For every Lipschitz $P$ on the closed unit disk we have
$$
 \left|\int P(Z_s)d\mu_s-\int P(Z_t)d\mu_t\right|
 \le(\lambda-1)A_t\|P\|_\infty+
 \operatorname{Lip}(P)\sqrt{A_s}\,C_s\,\beta\sqrt{E_t(Z_t)}.       \tag{1}
$$
Use the better of the two orders. For equal area subtract any constant from $P$ on the right. For real or imaginary parts of $z^j\bar z^k$ take $\|P\|_\infty\le1$ and $\operatorname{Lip}(P)\le j+k$.

In any common coordinates use $D_i=\sqrt{\det M_i}\,M_i^{-1}$. The relative metric eigenvalues lie in $[1/\lambda,\lambda]$. Thus $d\mu_s/d\mu_t$ lies in this interval and so do the relative conductivity eigenvalues, since those are square roots of the two ratios of the metric eigenvalues. In a simultaneous basis with $D_t=I$ and $D_s$ diagonal use $|1-d|/\sqrt d\le\beta$ for each diagonal entry. Cauchy–Schwarz gives
$$
 |(E_t-E_s)(u,v)|\le\beta\sqrt{E_t(u)E_s(v)} .
$$
Take $u=Z_t$, $v=Z_s-Z_t$. The left hand side equals $E_s(v)$, so $\sqrt{E_s(v)}\le\beta\sqrt{E_t(Z_t)}$. First replace $Z_s$ by $Z_t$ at measure $\mu_s$ using the Dirichlet inequality, then change measure by its ratio bound. This proves (1). Each integral can be evaluated on its physical disk separately because the boundary data move with the labels.

For $X(u,a)$ from waist $u=0$ to pole $u=1$ set $W=|X_u\times X_a|$, $D=|X_u|^2$. One usable choice is
$$
 C^2=\sup_a\int_0^1 W(u,a)\int_0^u D(v,a)/W(v,a)\,dv\,du.
$$
Integrate $f_u$ from the waist, using $|f_u|\le\sqrt D|\nabla f|$ and Cauchy–Schwarz with weight $W$. Bound the resulting gradient energy along a ray by its integral over the whole ray before integrating in $u,a$. This works first for smooth zero-boundary functions and then by completion. The constant is finite for bounded $D$ and $W$ uniformly comparable to $1-u$. In the horizontal support chart $W=\rho\sqrt{z_u^2+h_u^2}$ and $D=z_u^2+h_u^2+h_{ua}^2$.

For an approximate extension $Y_i$ with exact trace suppose $|E_i(Y_i,v)|\le r_i\sqrt{E_i(v)}$ for zero-boundary tests. Subtraction gives $\sqrt{E_i(Y_i-Z_i)}\le r_i$. Use $E_t(Y_t)$ in (1) and add $\operatorname{Lip}(P)\sum_i\sqrt{A_i}C_i r_i$ if the left hand side uses $Y_i$ projected to the closed unit disk. Projection cannot increase distance to $Z_i$. In an oriented chart each component flux $D_i dY_i^k$ can be compared to a rotated gradient $(b_a,-b_u)$ of a regular single-valued scalar. The rotated gradient pairs to zero with zero-boundary differentials by integration by parts. Thus one may take $r_i^2$ equal to the sum over components of squared $D_i^{-1}$ norms of the differences, integrated in coordinate measure. Minimizing only on a finite test subspace does not by itself give this estimate.

## Choice of moments in the solver

We use the [established characterization](./R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md#comparing-genuinely-different-physical-disks-at-two-or-more-times) in the following normalization. In the radial conformal case the total energy of the cosine and sine pair is $2\pi$ here, twice the half-energy used there. Off-diagonal moments must vanish, and diagonal moments must agree between clocks, including total mass. The real disk polynomials in the present calculation are finite linear combinations of those moments. For nonconformal charts the full exact characterization there also uses the three energy measures. Inequality (1) applies to the mass test without assuming conformality on either side.

## Physical adjoints

Write $Z$ as a real pair. For smooth variations of the conductivity and area at fixed boundary parameter and smooth $P$, differentiate $I=\int P(Z)d\mu$ with the zero-trace vector adjoint
$$
 E(B,v)=\int \nabla P(Z)\cdot v\,d\mu .
$$
The right side is bounded in energy by the same Dirichlet inequality. The differential, valid also for a fixed conforming Galerkin space with fixed boundary lift, is
$$
 I'=\int P(Z)d\mu'-\int (dB)^T D'dZ.
$$
The last integrand denotes the sum over components, integrated in coordinate measure. Differentiation gives $E(Z',v)=-\int(dv)^TD'dZ$. Insert $Z'$ in the adjoint equation and $B$ in this differentiated equation. Energy differentiability follows in regular coordinates by subtracting the uniformly coercive equations, dividing by the step and bounding the residual by the sup norm error of the conductivity difference quotients. For homogeneous basis functions one just differentiates a positive definite system. In a constrained shape solve this covector is then composed with the differential of the corrected physical support.
