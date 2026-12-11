# One strict differentiability point at the pole of a compact graph problem

**Proved.** One can change the objective in the [bounded-Hessian stress test](./R940-a-strict-pointwise-second-jet-suffices-for-the-stress-test-even-with-dense-active-curvature-constraints.md) so that a *single* point where the graph gradient is differentiable with strict budget suffices. No Hessian bound strictly below budget on any open set, or even at a dense set of points, is used. The price is a special choice of moment tests at the pole. This result applies to an attained minimum. It does not give differentiability with strict budget at the fixed point of an arbitrary $C^{1,1}$ minimizer.

## Setting

Use a physical disk with a half-turn preserving its area, acting as a half-period translation on the prescribed boundary angle. Take the harmonic coordinate pair $U$ with this unit-circle boundary data, with energy $E=\int |dU|_h^2dA_h$ for the induced metric $h$. Assume $U$ is a diffeomorphism onto the unit disk, $C^{1,\alpha}$ with invertible differential at the fixed pole, for some $0<\alpha<1$. Assume the uniform ellipticity and zero-boundary Dirichlet inequality of the [disk comparison](./R940-harmonic-coordinate-area-moments-test-the-complete-disk-including-its-conformal-scale.md). The half-turn acts by $U\mapsto-U$ by uniqueness. Thus $U=0$ exactly at the pole.

Use tangent-plane coordinates $y$ there with the half-turn $y\mapsto-y$. The actual graph is $(y,f(y))$ with $f$ even and $\nabla f(0)=0$. Use the graph hypotheses of the [single-jet replacement](./R940-a-strict-pointwise-second-jet-suffices-for-the-stress-test-even-with-dense-active-curvature-constraints.md) at the pole, with $\operatorname{Lip}(\nabla f)\le B$ and
$$
 \nabla f(y)=Ty+o(|y|),\qquad \|T\|<B .
$$
Require admissibility for the even replacements there, or a small fixed convex fraction of them, including any other budgets and the global geometry. No interior labels other than the pole constrain the reparametrization of the test disk. For a pair of mirror disks one can make the same variations in both. The conclusion is that **at a local minimum of the objective below, the marked disk has an exact radial conformal metric in its harmonic coordinates**. It also holds for one disk of a sum if this disk can be varied separately.

## A countable objective with the same zero set

List real and imaginary parts of the off-diagonal monomials $z^p\bar z^q$ with $p+q$ even, $p\ne q$, $p,q\ge0$, each repeated infinitely often, as $Q_j$. For $j\ge1$ set
$$
 P_j(z)=Q_j(z)+2^{-j}\cos((2j+2)\arg z),\qquad P_j(0)=0 .
$$
All are even and bounded on the disk. Put $L=E-2\pi$ and, with a fixed area scale $A_*>0$,
$$
 R_j=L+A_*^{-1}\int P_j(U)\,dA_h,\qquad
 \mathcal F=\tfrac12\sum_j \omega_j R_j^2 .
$$
Take strictly positive weights, for example $\omega_j=2^{-j}(1+j+p_j+q_j)^{-12}$. They ensure uniform summability including angular derivatives through order four and all derivatives through order three of the polynomial parts. Relative to the original moment objective the common scalar $L$ is included **inside** the residuals.

If all $R_j$ vanish, use the subsequence for any given polynomial $Q$. The angular term tends uniformly to zero. Thus $L+A_*^{-1}\int Q(U)dA_h=0$ for every such test. Take real parts of $z^{2k}$ as $k\to\infty$. Their integrals tend to zero by dominated convergence since the boundary has zero area. Hence $L=0$, and all off-diagonal moments vanish, including odd total degrees by the half-turn. By the [disk criterion](./R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md) the marked metric is radial conformal. Conversely that metric gives $L=0$ and zero averages for all test functions. The value assigned at zero does not affect the integral.

## The localized variation at the singular point

Keep the coefficients $R_j$ of the first variation at the base state. Put
$$
 c=\sum_j\omega_jR_j,\qquad
 \Phi=A_*^{-1}\sum_j\omega_j R_jP_j,\qquad
 \Phi_0(\theta)=A_*^{-1}\sum_j\omega_j R_j 2^{-j}\cos((2j+2)\theta).
$$
The regular part of $\Phi$ is $O(|z|^2)$. The homogeneous part $\Phi_0$ has zero circular mean and each $R_j$ has its own frequency. In the real coordinate pair, $|\nabla P_j|\le C_j/|z|$, $|\nabla^2 P_j|\le C_j/|z|^2$ with $C_j=O((1+j+p_j+q_j)^2)$. All sums used below converge with these losses.

Odd $H^1$ functions satisfy the local estimate
$$
 \int_{|y|<a}|v|^2/|y|^2\le \int_{|y|<a}|\nabla v|^2 .
$$
Indeed their circular means vanish, so apply the angular Poincaré inequality on each circle. Since $|U(y)|$ is comparable to $|y|$ near zero and bounded away from zero elsewhere, the zero-boundary adjoint
$$
 \int dZ:d v\,dA_h=\int\nabla\Phi(U)\cdot v\,dA_h
$$
exists in energy by this estimate and the Dirichlet inequality. It is odd. On a general test use its odd part by symmetry. We use the $h$ inner product on the left.

For the even graph replacements of radius $r$ in the single-jet result the material metric change $\gamma$ has size $O(r^2)$ on that ball and vanishes outside. If $\tilde U$ is the new pair, $V=\tilde U-U$ is odd with zero boundary and $\|V\|_{H^1}=O(r^3)$ by the subtracted Dirichlet equations and local boundedness of $dU$. Both maps stay in the closed disk. For $z\ne0$ the expansion of $P_j(z+v)$ about $z$ has absolute remainder at most $C'_j |v|^2/|z|^2$, using the Hessian for $|v|\le|z|/2$ and boundedness and the gradient estimate otherwise. Thus the integrated remainder is $O(C'_jr^6)$ by the odd-function estimate. The mixed area-change term has the same bound by Cauchy–Schwarz using $\|\gamma\|_2=O(r^3)$. Each moment changes by $O((1+C'_j)r^3)$, so squaring the residuals introduces only $O(r^6)$ further error.

Consequently
$$
 \mathcal F(\tilde h)-\mathcal F(h)=\tfrac12\int S:\gamma\,dA_h+o(r^4),
$$
$$
 S=\Phi(U)h-2c(dU^TdU)^\circ+2\operatorname{sym}(dU^TdZ)^\circ ,
$$
using covariant components, trace-free part relative to $h$, and both indices raised for the contraction. To see the error in eliminating $V$, test the subtracted equation by $Z$. The product of the coefficient change and $dV$ paired with $dZ$ is at most $O(r^2)O(r^3)\|dZ\|_2$, and the quadratic coefficient remainder against the old bounded $dU$ and $dZ$ is $O(r^5)\|dZ\|_2$. The energy term uses harmonicity in the same way. Differentiating $\sqrt{\det h}\,h^{-1}$ gives the displayed traceless terms as in the [two-potential variation](./R940-two-global-adjoint-potentials-give-the-full-physical-shape-pressure-and-a-zero-defect-stationarity-criterion.md). In particular the singular test has introduced no boundary source at the origin.

## Expansion of the adjoint under dilation

Here and below write $F_0(z)=\Phi_0(\arg z)$ and $A=dU(0)$. In the graph coordinates $h=I+O(|y|^2)$ and $U(y)=Ay+O(|y|^{1+\alpha})$. In coordinate Lebesgue measure the source in the adjoint equation is
$$
 \sqrt{\det h}\nabla\Phi(U(y))=|y|^{-1}g(y/|y|)+O(|y|^{\alpha-1}),
 \qquad g(\theta)=\nabla F_0(A\theta)
$$
where $\theta$ in this formula denotes a unit vector. This follows by the bound on the second derivatives of $F_0$ on rays and invertibility of $A$. The periodic function $g$ is smooth. Split it into the projection $G\theta$ onto the first circular harmonics and its orthogonal complement. The equation $-(b+b'')=g-G\theta$ has a smooth periodic solution by division of Fourier coefficients off these two harmonics. Thus
$$
 Z_0(y)=|y|b(\theta)-\tfrac12G y\log|y|
$$
solves $-\Delta Z_0=g(\theta)/|y|$ in the ball, distributionally also at zero since its radial flux on a shrinking circle is $O(r|\log r|)$ in absolute integral.

For completeness, $d(Z-Z_0)(r\,\cdot)$ converges in $L^2$ on the unit ball to a constant matrix. Locally its negative Laplacian (for the potential $Z-Z_0$) has the form $f_1+\operatorname{div}F_1$ with $f_1=O(|y|^{\alpha-1})$ and $|F_1|\le C|y|^2 |dZ|$. Use the plane logarithmic fundamental solution on these data cut off in a small ball. The remaining harmonic term has smooth gradient. For the scalar source the gradient integral at zero is absolutely convergent since the kernel is bounded by $C/|y|$. At $|x|\le r$ the part $|y|\le2r$ is $O(r^\alpha)$ uniformly, by rescaling and Hölder with $|y|^{\alpha-1}$ in some $L^p$, $p>2$. The outer part converges uniformly to its value at zero by the same integrability and separation, splitting first at a fixed small radius.

For the divergence term, the map from vector data to the gradient of the inverse Laplacian of their divergence has $L^2$ norm at most one by its Fourier multiplier. Therefore the data on $|y|\le2r$ contribute at most $Cr\|dZ\|_2$ to the rescaled $L^2$ norm. The outer gradient kernel is bounded by $C/|y|^2$ for $|x|\le r$, $|y|>2r$, giving an integrable majorant $C|dZ|$ and the same uniform convergence argument. This proves the assertion. In particular, for a smooth angular matrix $D$ (including a constant part),
$$
 dZ(rz)=-\tfrac12G\log r-\tfrac12G\log|z|+D(z/|z|)+o_{L^2}(1).
$$

Substitution into the stress formula gives, in the unit ball,
$$
 S(rz)=S_1\log r+S_1\log|z|+S_0(z/|z|)+o_{L^2}(1),
$$
where $S_1$ is constant and traceless, $S_0$ continuous, and
$$
 \operatorname{tr} S_0(\theta)=2F_0(A\theta).
$$
Indeed $O(r^\alpha|\log r|)$ vanishes and the two gradient products are traceless in the limiting frame. The same expansion holds after raising indices and multiplication by $\sqrt{\det h}$. Both angular tensors are even by the half-turn symmetry.

## The minimum forces every coefficient to vanish

For an even smooth compactly supported $\psi$ in the ball of radius $1/2$ use the two graph replacements of the [pointwise jet lemma](./R940-a-strict-pointwise-second-jet-suffices-for-the-stress-test-even-with-dense-active-curvature-constraints.md). They can be chosen even by averaging the two reflected extensions before the convex fraction is taken. Their jets are unchanged on the prescribed inner and outer sets. At the horizontal tangent point no normal reparametrization is needed. In the original coordinates
$$
 \gamma_++\gamma_-=2a^2 r^2 d\psi(y/r)\otimes d\psi(y/r)+o(r^2)
$$
uniformly for a fixed positive amplitude $a$ depending on the test, with the differentials evaluated in the rescaled variable. This uses $\nabla f=O(r)$, the two opposite leading gradients and the uniform $o(r)$ gradient errors.

Add the two minimum inequalities and first divide by $r^4|\log r|$. The expansion gives $\int (-S_1)(d\psi,d\psi)\ge0$ for every such test. Localizing an oscillatory test in any ball disjoint from its negative and adding its reflection gives $-S_1\succeq0$ by the same averaging as in the pointwise lemma. The trace is zero, so $S_1=0$. There is now **no logarithmic loss** multiplying the unknown rate of differentiability of the physical graph. Divide the same inequalities by $r^4$ and let $r\to0$ again. We obtain
$$
 \int S_0(z/|z|)(d\psi,d\psi)\,dz\ge0 .
$$
Disjoint reflected tests and continuity off zero give $S_0(\theta)\succeq0$ in every direction. In particular $F_0(A\theta)\ge0$. The invertible $A$ covers every direction after normalization, so $\Phi_0$ is nonnegative everywhere. It has zero circular mean and is continuous, hence vanishes. Orthogonality of the distinct cosines gives $\omega_jR_j2^{-j}=0$ for every $j$. By the zero-set calculation this proves the conclusion.

## What this reduces

Only the single strict quadratic expansion is needed in the bounded-Hessian class, in place of strict sites dense on a registered annulus. A nonzero minimum in this setting must fail at least one of the point hypotheses, for instance actual second differentiability at the specified pole, strictness of its Hessian there, or freedom for these particular localized replacements. A prescribed value and gradient at the pole are retained if $\psi$ vanishes near zero, which suffices in both localization arguments. A replacement need not preserve any prescribed higher jet, modulus of continuity or extra active integral constraint. The compactness of a class of $C^{1,1}$ graphs supplies neither second differentiability at its distinguished center nor an everywhere $C^2$ embedding after solving the intrinsic equations. These are substantive remaining issues for the large-displacement sphere, in addition to a usable geometry class and its full spatial checks.
