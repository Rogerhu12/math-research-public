# A physical Dirichlet flux gap can validate one signed complete-disk shape step

Fix a true smooth material disk $(D,h)$, a genuine circle-valued boundary trace, its harmonic extension $U$, and a compactly supported physical vector variation $V$. Set $\gamma=2\operatorname{sym}\langle dF,dV\rangle$ and $\gamma^\circ=\gamma-\tfrac12(\operatorname{tr}_h\gamma)h$. All tensor norms and integrals in this statement use the actual material metric. It gives an upper bound on the discrepancy between an evaluated shape derivative and the continuous derivative.

Take a conforming trial $\tilde U$ with the exact boundary trace, image in the closed unit disk, and a divergence-free two-component comparison flux $j$. The metric identifies a gradient and a flux via $h$. Orthogonality of zero-boundary gradients to divergence-free fluxes gives
$$
 \|\nabla\tilde U-\nabla U\|_2^2+\|j-\nabla U\|_2^2=\|\nabla\tilde U-j\|_2^2=:e_U^2 .
$$
For example, globally single-valued scalar stream potentials produce divergence-free fields $*d\psi$ componentwise, including on curved material elements with the true Hodge star. The same identity gives the primal/dual bounds $\int_{\partial D} U\,(j\cdot\nu)-\tfrac12\|j\|_2^2\leq E(U)\leq\tfrac12\|\nabla\tilde U\|_2^2$. Boundary integration uses the prescribed trace. Let $C_P$ be a verified Poincaré constant for the zero Dirichlet condition. Then $\|U-\tilde U\|_2\leq C_Pe_U$.

For the exponentially weighted area moments with fixed $A_*$, let $\Phi$ be the true smooth measure potential and let $\tilde\Phi$ be a computed approximation. Define
$$
 e_0\geq\|\Phi(U)-\tilde\Phi(\tilde U)\|_1,\qquad
 e_1\geq\|\nabla_z\Phi(U)-\nabla_z\tilde\Phi(\tilde U)\|_2 .
$$
Here $\nabla_z$ is the ordinary gradient in the output disk. Both bounds can be evaluated without knowing $U$: for any monomial $z^p\bar z^q$ of total degree $n$, its moment changes by at most $n\,\sqrt{\operatorname{area}(D)} C_Pe_U$ between the two maps. Its value is bounded by one and its first and second real directional derivatives are bounded by $n$ and $n(n-1)$ on the closed disk. Incorporate interval quadrature errors in each retained moment. For any cutoff degree $N$, absolute tails of the potential and its first two derivatives are bounded using the sums $\sum_{n>N}(n+1)(1+n)^b4^{-n}$ for $0\leq b\leq2$, multiplied by $\beta\,\operatorname{area}(D)/A_*^2$ and the corresponding fixed Euclidean component norm constants. These componentwise bounds, together with the Lipschitz constant of the computed polynomial, give $e_0,e_1$.

Let $Z$ be the zero-trace adjoint to the measure term satisfying $-\Delta_h Z=\nabla_z\Phi(U)$. Take a zero-trace trial $\tilde Z$ and a flux $q$ with computable divergence. The energy estimate for the adjoint equation yields
$$
 \|\nabla Z-\nabla\tilde Z\|_2
 \leq \|\nabla\tilde Z-q\|_2+C_P\big(e_1+\|\operatorname{div} q+\nabla_z\tilde\Phi(\tilde U)\|_2\big)=:e_Z .
$$
Testing on zero-boundary errors suffices; $q$ need not have zero boundary normal component.

Evaluate the continuous two-adjoint shape formula with these three trials, writing the result as $\tilde j$. With $j_{\rm true}=D\mathcal J_h[\gamma]$ an explicit conservative bound is
$$
 |j_{\rm true}-\tilde j|
 \leq \frac12\|\operatorname{tr}_h\gamma\|_\infty e_0+
 \|\gamma^\circ\|_{\mathrm{op},\infty}
 \left[
 \frac{(2\|\nabla\tilde U\|_2+e_U)e_U}{2\pi}
 +e_U(\|\nabla\tilde Z\|_2+e_Z)+\|\nabla\tilde U\|_2e_Z
 \right] .
$$
This is the polarization estimate for the two trace-free quadratic terms. It also applies when the variation has a tangential component; no extrinsic curvature or finite-dimensional stationarity assumption is required. Add any certified integration error in the evaluated $\tilde j$ and sum the two disk errors. A negative upper endpoint proves a genuine descent direction for the continuous full-sphere objective if the variation has two-sided geometry room. It gives a sufficiently small accepted physical step by differentiability, without prescribing a numerical step size. The ability to bound the true physical charts, the flux divergences, the boundary registration, and the Poincaré constant remains an explicit requirement. Small algebraic residuals on a planar triangulation with a polygonal output boundary do not pay those quantities.
