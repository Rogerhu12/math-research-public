# The full three-component torus target satisfies both intrinsic curvature tests

For the specific positive $9\times11$ quintic tensor and its analytic positive conformal density used in the seven physical steps, the entire marked torus satisfies
$$
 (.263486453)^2\sup|K|<.999999336,\qquad \int_{T^2}K_+\,dA>14.86131865>4\pi .
$$
The radius in this test exceeds one tenth of the proved upper bound for the initial diameter. The determinant and all three entries of the target vary over the material torus. [Definition, code for the tensor and working-bank fit](R940-an-enclosed-terminal-principal-curvature-excludes-the-eight-step-torus-and-a-local-physical-correction-restores-the-same-missed-point.md).

## Global curvature

Write $g=f\bar g$, where $\bar g=S(I+\sum B_i C_i)S$ is the full nonconformal spatial tensor and $u=\log f-\mathrm{constant}$ is the stored trigonometric polynomial. For $E,F,G$ the components of $\bar g$, let $d=EG-F^2$ and let $p,q,h$ denote the two-vectors of lowered Christoffel symbols for the $11,12,22$ index pairs. In the stored coordinates,
$$
p=(E_x/2,F_x-E_y/2),\quad q=(E_y/2,G_x/2),\quad h=(F_y-G_x/2,G_y/2).
$$
Writing $I=\bar g^{-1}$ gives
$$
R_{1212}=F_{xy}-\tfrac12(E_{yy}+G_{xx})+q^TIq-p^TIh,\qquad
K_g=f^{-1}(R_{1212}/d-\tfrac12\Delta_{\bar g}u).
$$
The last Laplacian uses the full first derivatives of $\bar g$. All stored controls are interpreted as their exact binary rationals, including the congruence $S$. Each cardinal basis derivative is a partition-of-unity average of the appropriate periodic differences of controls times grid-size powers. The code evaluates the basis at each dyadic cell center with outward arithmetic and expands to its entire square by the next derivative control hull. For $u$ it evaluates sine and cosine at the exact rational center and bounds the remainder by coefficient magnitudes and frequency sums. Its exponential quadrature encloses both the precise normalizer and the stored midpoint convention. The package encloses each primitive arithmetic operation, determinant and division outward. Only cells with an upper bound strictly below one leave the list. The pressure radius used in the inequality is rounded upwards.

The dyadic search finished with 388,033 certified leaves and zero unresolved cells, with largest accepted upper endpoint $.999999335853436$. [Global comparison-tensor calculation](../scripts/r940_enclose_the_full_curvature_and_positive_gauss_image_of_the_three_component_spatial_metric_on_the_corrected_torus.py). Run [48214318027](https://github.com/Rogerhu12/math-research-public/actions/runs/48214318027), job 147998131809, artifact 16243115073, SHA-256 075a16b5dd89c59cecd1e23666fc2764a917b17c600c74effe76a1dc0ac4ef74.

## Positive curvature mass from oriented edges

For any fixed material region $A$, $\int K_+\,dA_g\ge\int_A K\,dA_g$. Choose 501 of the $32^2$ grid squares using the signs of the center curvature. No sign assumption within an individual square is needed. Use the global oriented coframe
$$
\theta^1=\sqrt f\bigl(\sqrt E\,dx+(F/\sqrt E)\,dy\bigr),\qquad
\theta^2=\sqrt f\sqrt{d/E}\,dy .
$$
For $\omega=\omega_x\,dx+\omega_y\,dy$ defined by $d\theta^1=-\omega\wedge\theta^2$, $d\theta^2=\omega\wedge\theta^1$, direct differentiation gives
$$
\begin{aligned}
\omega_x&=\frac{E_y/2-F_x+F E_x/(2E)-Fu_x/2+Eu_y/2}{\sqrt d},\\
\omega_y&=\frac{F}{E}\omega_x-\frac{\sqrt d}{2E}\left(\frac{d_x}{d}-\frac{E_x}{E}+u_x\right).
\end{aligned}
$$
Here $d\omega=K_g\,dA_g$. Shared edges cancel with opposite orientations, including across the two periodic seams. The remaining 154 horizontal and 142 vertical edges are subdivided into intervals of length $1/512$. Outward interval bounds on $\omega$ from the enclosing closed squares give
$$
14.861318654021787\ \le\ \oint_{\partial A}\omega\ \le\ 26.846891967281618 .
$$
This proves the stated positive curvature mass. It uses the connection of this exact three-component target and requires no approximation to its positive-curvature set. [Connection integral](../scripts/r940_integrate_the_orthonormal_connection_around_a_material_cell_union_to_bound_the_full_positive_gauss_curvature_mass.py). Run [48214792627](https://github.com/Rogerhu12/math-research-public/actions/runs/48214792627), job 147999756172, artifact 16243145239, SHA-256 c57b51381135973163d216f07d0cc74ccf700de27ad3f670f80f2ab9b92a19d8.

The physical surface must still realize this fixed metric to the required accuracy. Both inequalities above are intrinsic necessary tests and apply to the stored target alone.
