# A harmonic flux controls the area Fourier coefficients of a moving physical torus

Take a smooth torus in its fixed marked coordinates $x\in\mathbb R^2/\mathbb Z^2$. Write $g$ for its positive first fundamental form, $\rho=\sqrt{\det g}$, $A=\int\rho\,dx$, and $C=\rho g^{-1}$, which has determinant one. For $k\in\mathbb Z^2$, the period-$k$ harmonic coordinate $u_*=k\cdot x+p_*(x)$ minimizes $\int du^T Cdu$. Additive constants multiply its normalized complex area moment by a unit complex number. The magnitude of that moment therefore makes sense without fixing an origin.

## Bounds from one trial and one exact periodic flux

Let $u=k\cdot x+p$ be any periodic-potential trial and take a divergence-free periodic flux $\sigma$, allowing a constant flux. For example one can rotate the weak gradient of a linear function plus a periodic Lipschitz stream potential. Orthogonality to gradients of periodic functions gives the identity
$$
 \int |C^{1/2}du-C^{-1/2}\sigma|^2
 =\|d(u-u_*)\|_C^2+
 \int |C^{1/2}du_*-C^{-1/2}\sigma|^2 .
$$
Call the square root of the left member $B$. If $C\succeq cI$ and $\rho\le m$, subtraction of the Lebesgue mean of the lift difference, the sharp periodic Poincaré constant $1/(2\pi)$, and the Lipschitz constant $2\pi$ of the complex exponential yield
$$
 \big|\,|\textstyle\int e^{2\pi i u}\rho/A|-|\textstyle\int e^{2\pi i u_*}\rho/A|\,\big|
 \le L B,\qquad L=\sqrt{m/(Ac)} .
$$
All integrals here use the normalized unit coordinate square. The physical test can enclose a nonnegative square directly. For $T_i=\partial_iX$, $n=(T_1\times T_2)/\rho$, the flux defect density is
$$
 \rho^{-1}\big|(u_1T_2-u_2T_1)\times n-(\sigma^1T_1+\sigma^2T_2)\big|^2 .
$$
The identity follows by expressing the physical gradient in the tangent plane. The positivity of this squared residual is helpful when the two fields nearly agree.

## Comparing two actual phases

Suppose that a single registered metric has relative Gram error at most $\epsilon<1$ at both phases and set $K=(1+\epsilon)/(1-\epsilon)$. Pull phase one back to phase zero by the assumed registration. It has the same material period $k$ for a marking transported continuously from the first time. For a specified different homology identification, transform $k$ by that same identification. The relative matrices for both the pullback conductivity and metric have spectra in $[1/K,K]$. Pointwise
$$
 \|C_0^{-1/2}(\widetilde C_1-C_0)\widetilde C_1^{-1/2}\|
 \le \sqrt K-1/\sqrt K.
$$
Indeed the squared singular values are $(\lambda-1)^2/\lambda$ for the two generalized eigenvalues of the conductivities. Subtracting the weak harmonic equations and testing with the periodic difference of their properly lifted potentials gives
$$
 \|d(\widetilde u_{1,*}-u_{0,*})\|_{C_0}
 \le(\sqrt K-1/\sqrt K)\sqrt{E_1(k)} .
$$
Any true trial Dirichlet upper bound may replace $E_1(k)$. The relative area densities lie in $[1/K,K]$. Their normalized probability measures have $L^1$ difference at most $2(K-1)/(K+1)=2\epsilon$: for a weight in $[a,b]$ with mean $\mu$, the absolute deviation of the normalized weight is bounded by $2(b-\mu)(\mu-a)/[\mu(b-a)]$, maximized at $\sqrt{ab}$. Consequently, for two trials with their own $L_i,B_i$, their measured moment magnitudes obey the necessary inequality
$$
 \big|\,|m_{1,\mathrm{trial}}(k)|-|m_{0,\mathrm{trial}}(k)|\,\big|
 \le L_0 B_0 + L_1 B_1+
   L_0(\sqrt K-1/\sqrt K)\sqrt{E_1(k)}+2\epsilon .
$$
The reverse argument gives the second admissible comparison using $L_1,E_0$. This deals with a continuous choice of material registration, not only a chosen numerical harmonic chart. The magnitude of one mode loses phase information, so satisfying this family of inequalities is necessary. Any numerical exclusion needs actual oriented interval enclosures of the moments, flux residuals and constants on the two complete physical images.

## A full density objective on the physical fields

For the canonical two-coordinate map $U$, convolve $U_*(\rho\,dx/A)$ with a positive product Fejér kernel at frequency order $m$, adding a fixed positive uniform component. The zero coefficient is exactly one. On each target location, take the soft temporal maximum and minimum of the logarithm of the resulting density, then take a soft maximum of their difference over the target torus. The common pointwise central density is free. Two periodic Poisson adjoints differentiate all frequencies of the kernel together at each phase. Increasing its order approximates the whole pushed-forward density on smooth maps. Its gradients acting on the three true world components and on the free origin translation can be checked independently against changes of the physical fields. A fixed positive floor merely changes density differences by a known common factor.

The [density objective](../scripts/r940_compare_the_full_smoothed_pushforward_densities_of_actual_torus_harmonic_coordinates_and_differentiate_their_maximum_time_range.py) computes this finite quantity and its derivatives. A finite match at some bandwidth would leave high frequencies, the two periods, the total area, the real physical geometry and the required refinement to verify. The equations above are rigorous estimates. They do not assert a measured positive Fourier obstruction on a physical candidate until its full flux and moment integrals have been enclosed.
