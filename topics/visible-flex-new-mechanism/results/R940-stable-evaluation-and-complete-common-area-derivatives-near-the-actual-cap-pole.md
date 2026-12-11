# Stable evaluation of the same angle equations near a regular cap pole

Let $\Phi$ be the actual area potential, $A$ its pole value, and $\delta=A-\Phi$. Set $r=\delta/A$. The relative norm and angle equations use $Q/W$, $W'/W$ and $\sqrt{\det g}/W$. Their evaluation therefore requires the small positive quantity $\delta$ and the common-parameter derivatives without subtracting order-one terms.

## The unchanged common profile

The common profile used in the current cap families can be written exactly as
$$
 W=2\delta-\kappa_p\delta^2+\sum_{j=3}^5P_j(A)r^j+S(r),
$$
where $S(r)$ is the same free spline evaluated in reversed coordinates. For the horizontal cap $\kappa_p=H^2/P^4$. For the free Cartesian profile take $\kappa_p=0$ here, and retain its actual quadratic pole contribution in $S$.

Writing $C$ for the waist scale and $K_0$ for the waist Gaussian curvature gives
$$
\begin{aligned}
 P_3&=10C^2-K_0A^2-12A+3\kappa_pA^2,\\
 P_4&=-15C^2+2K_0A^2+16A-3\kappa_pA^2,\\
 P_5&=6C^2-K_0A^2-6A+\kappa_pA^2.
\end{aligned}
$$
These expressions follow by expanding the original quintic endpoint Hermite basis. Reversing the knots and coefficient rows of its free B-spline gives $S$ with exactly the same coefficients.

Its first two derivatives with respect to the potential value are
$$
\begin{aligned}
 W'&=-2+2\kappa_p\delta-\sum_{j=3}^5\frac{jP_j}{A}r^{j-1}-\frac{S_r}{A},\\
 W''&=-2\kappa_p+\sum_{j=3}^5\frac{j(j-1)P_j}{A^2}r^{j-2}+\frac{S_{rr}}{A^2}.
\end{aligned}
$$

## The complete common-area derivative

Let $U=\partial_A\Phi$ for the actual affine potential representation. The regular pole expansion supplies $U-1$ directly as a polynomial vanishing through order three in the physical polar radius.

At fixed $\delta$, define
$$
\begin{aligned}
 T_0&=\sum_{j=3}^5(P_j'-jP_j/A)r^j-rS_r/A,\\
 T_1&=-\sum_{j=3}^5(jP_j'/A-j^2P_j/A^2)r^{j-1}
              +(S_r+rS_{rr})/A^2.
\end{aligned}
$$
The complete derivative, including the potential's change with $A$, is
$$
 \dot W=T_0+W'(U-1),\qquad
 \dot W'=T_1+W''(U-1).
$$
This uses $\partial_A\delta=1-U$. The free coefficients are fixed in these local formulas. If a Cartesian pole condition expresses one of them in terms of other unknowns, its existing exact chain derivative is applied afterward.

Put $\beta=W'/W$ and $R=\Delta_g\Phi-\beta Q$, with the physical surface fixed during this particular derivative. Then
$$
 \dot R=\Delta_g U-\beta\,2\langle\nabla\Phi,\nabla U\rangle
            -Q\,(\dot W'-\beta\dot W)/W .
$$
For the signed curl density $-\sqrt{\det g}R/W$, the derivative includes the further term $-R\dot W/W$ inside the common factor. The full physical-position Jacobian retains the change of $\sqrt{\det g}$ as well.

## Exact endpoint evaluation of the potential

Write $\rho=1-u$. Before the horizontal waist-third-jet correction, the common-area coefficient is
$$
 U=1-15\rho^4+24\rho^5-10\rho^6.
$$
Its remaining radial potential part, with waist scale $CD$ and polar tangent scale $P$, is
$$
 -\tfrac12P^2\rho^2
 +(5CD+3P^2)\rho^4
 -(9CD+4P^2)\rho^5
 +(4CD+\tfrac32P^2)\rho^6.
$$
The horizontal waist-third-jet correction adds its already prescribed angular coefficient times
$$
 \rho^5(1-\rho)^3/6
$$
and subtracts 120 times that polynomial from $U$. All value, first-derivative and second-derivative evaluations use these same polynomials.

The code computes $\delta$ from the small terms directly. The coefficient of $A$ uses $U-1$ directly. The standard endpoint basis is evaluated in the coordinate nearest its endpoint. These changes preserve the exact functions, all prescribed jets, all unknown coefficients and the physical time family.

## Implementation and scope

The [actual angle-equation implementation](../scripts/r940_control_the_complete_material_metric_by_the_potential_norm_and_angular_curl.py) uses these formulas. Its [physical-cap derivative audit](../scripts/r940_audit_the_stable_polar_equations_on_the_last_actual_horizontal_cap.py) reads the saved accepted cap.

The [normal-equation solver](../scripts/r940_couple_the_true_material_fourier_tensor_to_a_global_cubic_family_of_physical_caps.py) scales by the square roots of its diagonal, forms a fresh damped matrix, and increases damping when a Cholesky factorization fails. Accepted physical coefficients are atomically saved after every accepted step by the actual family drivers.

These algebraic identities and numerical safeguards supply neither a small metric residual nor a certified all-time tube. Those quantities continue to require evaluation on the resulting actual fields.
