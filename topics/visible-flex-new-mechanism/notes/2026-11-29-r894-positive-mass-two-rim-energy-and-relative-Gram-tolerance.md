# R894. A two-rim energy test at the actual relative Gram tolerance

Consider the entire registered physical cap with its actual named arclength angle on the entrance curve and its actual polar mark on the stationary end disk. Both angles increase in the material orientation. Write the pullback of the complete spatial metric as $h=dY^\mathsf{T}dY$ on $[0,1]\times\mathbb S^1$, with a uniform positive metric and genuine boundary charts. A relative Gram tolerance $0\le\eta<1$ means the form inequalities $(1-\eta)M\le h\le(1+\eta)M$ in some registered material chart, for a single positive metric $M$ invariant under the simultaneous translations $(u,\phi)\mapsto(u,\phi+\theta)$. Crossed radial-angular coefficients are permitted. An interior reparametrization can be arbitrary subject to the two prescribed boundary marks. Separate constant choices of angular origins commute with the translation action.

Take any real pair of boundary functions $f=(f_0,f_1)$ in the trace space, any fixed mass $\mu>0$, and write $f_\theta=(f_0(\cdot+\theta),f_1(\cdot+\theta))$. Measure
$$
 E_h^\mu(f)=\inf_{U|_{\partial}=f}\int
  \big(\nabla U^\mathsf{T}A_h\nabla U+\mu\rho_h U^2\big)\,du\,d\phi,
 \qquad \rho_h=\sqrt{\det h},\qquad A_h=\rho_h h^{-1}.
$$
The test applies in any coordinates that read both actual boundary functions with the same prescribed marks. A smooth interior change of variables preserves this value by the Dirichlet principle. In a conformal chart, the first summand takes its flat form, while the mass term still has the actual area density. Choose a nonzero trace for a positive denominator.

Put $a=\sqrt{1-\eta^2}$, $N=aM$ and $k=\sqrt{(1+\eta)/(1-\eta)}$. At each point the eigenvalues $e_1,e_2$ of $h$ relative to $N$ satisfy $k^{-1}\le e_i\le k$. The relative area density is $\sqrt{e_1e_2}\in[k^{-1},k]$. In an orthonormal $N$-frame the gradient density has relative eigenvalues $\sqrt{e_2/e_1}$ and $\sqrt{e_1/e_2}$, also in $[k^{-1},k]$. This rescaling controls both terms with the same two constants at the same mass, independently of the unknown radial profile. The rotation invariance of $N$ gives $E_N^\mu(f)=E_N^\mu(f_\theta)$. Taking the two infima proves
$$
 \frac {E_h^\mu(f)}{E_h^\mu(f_\theta)}\le
 k^2=\frac{1+\eta}{1-\eta}.
 \tag{1}
$$
In particular, if the source energy has a rigorously established lower bound $L>0$ and the rotated energy has an upper bound $0<U<L$, every such registered fit has $\eta\ge (L-U)/(L+U)$. It suffices for rejection at $10^{-6}$ to prove $999999L>1000001U$. This uses the two entire physical rims and remains valid when the interior material chart and the candidate free metric have yet to be selected. A family of thresholds at multiple angular shifts and masses can be tested one pair at a time.

## Two independent admissible fields

For $U_*\in H^1$ with the exact rotated pair of boundary traces, its energy is an upper bound on $E_h^\mu(f_\theta)$. For a periodic real vector density $J=(J^u,J^\phi)\in H(\mathrm{div})$, take the scalar
$$
 2\int_0^{2\pi}(f_1J^u(1,\phi)-f_0J^u(0,\phi))\,d\phi-
 \int \left[J^\mathsf{T} A_h^{-1}J+
       \frac{(\partial_uJ^u+\partial_\phi J^\phi)^2}{\mu\rho_h}\right]du\,d\phi.
 \tag{2}
$$
It bounds $E_h^\mu(f)$ from below. For any admissible potential of trace $f$, subtract (2) from its energy and integrate by parts. The result is the sum of the squares with residuals $A_h\nabla U-J$ in the $A_h^{-1}$ norm and $\mu\rho_h U-\operatorname{div}J$ in the $(\mu\rho_h)^{-1}$ norm. At the true solution both vanish. The signs at the rims follow from their opposite outward conormals. A discontinuous tangential flux across a radial element face is allowed if the normal flux is continuous. The implemented vector fields have both component traces continuous there.

The two finite fits use one Bernstein space with shared endpoint values on every radial panel and periodic real Fourier modes, including independent data on each rim. At each actual quadrature label the metric comes from the three-dimensional $Y_u,Y_\phi$. The primal and dual system factorizations are shared among all boundary vectors for their respective forms. Fourier integration on the named rims gives $2\pi$ for the constant and $\pi$ for each sine or cosine; only the $u$-component of the flux enters the boundary loading, with opposite signs. The lower response matrix on the original data and the upper matrix on the simultaneously rotated data yield a candidate pair by a generalized eigenproblem. For the finite quadrature solve, stationary differentiation on fixed hard traces yields $C^\mathsf{T}\dot K C$ on the primal side and $-H^\mathsf{T}\dot S H$ on the dual side, where $C,H$ are the computed coefficients and $K,S$ are their two distinct forms. Both derivatives include the variation of the physical area. One world shape column contributes both true tangents, at the same registered quadrature labels used in each original solve.

## Whole-domain verification

For strict comparison use the stored binary coefficients as exact rationals for the interior of the primal test and everywhere for the independent dual test. At the two primal boundaries install the exact jointly rotated coefficients. The supplied exact rotation can be any rational point of the unit circle, including a quarter-turn; the higher shifts follow by powers of that same point. The testing rows then have the exact physical boundary traces by construction. On any material cell, restrict the true radial Bernstein controls to the subinterval, bound the entire real Fourier factor and both derivatives there, and use a genuine enclosure of both tangents of this same registered physical cap. If $X=Y_u,T=Y_\phi,\rho=|X\times T|$, the two gradient terms can be evaluated as physical sums of squares,
$$
  \nabla U^\mathsf{T}A_h\nabla U=|U_u T-U_\phi X|^2/\rho,
 \qquad J^\mathsf{T}A_h^{-1}J=|J^u X+J^\phi T|^2/\rho .
$$
Our certifier counts the Jacobian of the angular coordinate once: the mesh parameter runs in turns, the two tangents and both Fourier derivatives use radians, and cell area carries the factor $2\pi$. All uncovered positive-area tests and cells where positive area cannot be enclosed remain unresolved. Only a true entire-domain enclosure tied to one fixed world and its two named rims permits the rigorous comparison (1). Finite quadrature, the discrete generalized eigenvalue and its derivatives are useful search rows with independent grid and cost identities. A passed necessary test does not certify the three actual Gram entries, the full marked motion, reach or the complete change of whole images.
