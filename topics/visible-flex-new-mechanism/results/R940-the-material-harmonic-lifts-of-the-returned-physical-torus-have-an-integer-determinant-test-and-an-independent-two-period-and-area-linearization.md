# Periodic material lifts and the derivative of the physical period return

The input is the five-step torus after its two marked affine period corrections and its separate special-conformal change and area normalization. The first family in this report changes its material registration. The second variation also changes world positions. They have separate arrays and error measurements.

## A material atlas on the whole time interval

At each selected time, let $D_{ia}=\partial_i U^a$ denote the numerical harmonic one-forms with torus periods $\delta_{ia}$. Their periodic potentials use zero mean. For spatial Fourier index $k\ne0$ their coefficients are
$$
\widehat p^a(k)=\frac{\sum_i k_i\widehat{(D_{ia}-\delta_{ia})}(k)}{2\pi i |k|^2}.
$$
The comparison uses the explicit material map $x\mapsto x+p_t(x)$. Its two potential components are centered periodic quintic cardinal splines. The control integers have common denominator $2^{32}$. Adjacent time controls use the same monotone smoothstep and a separate time-dependent translation. The sign of its Jacobian is certified for every convex combination of the adjacent time controls. This includes the entire time segment.

On a spatial cell with initial grid index $i$, six one-dimensional adjacent controls have indices $i-2,\ldots,i+3$. The six Bernstein control rows of the cardinal basis, with denominator 120, are
$$
\begin{pmatrix}
1&26&66&26&1&0\\
0&16&66&36&2&0\\
0&8&60&48&4&0\\
0&4&48&60&8&0\\
0&2&36&66&16&0\\
0&1&26&66&26&1
\end{pmatrix}.
$$
Taking the tensor product and first differences gives four integer Bernstein arrays for $I+Dp$, with denominator $14400\cdot 2^{32}$. The time direction has degree one in the mixing weight. A positive lower bound for $ad-bc$ follows from interval products of the four Bernstein hulls. Unresolved boxes use midpoint de Casteljau subdivision in the two spatial axes and the time weight. The routine raises the common denominator exactly. Passing every box proves that the explicit torus lift is a local diffeomorphism everywhere. Its degree is one by its periodic displacement homotopy, hence it is a global diffeomorphism. The determinant result concerns the saved explicit material map. Numerical harmonic solves approximate the underlying harmonic coordinates.

At the same material coordinate $u$, world positions are evaluated at $x=Q_t^{-1}(u+\beta_t)$, with $Q_t(x)=x+p_t(x)$. The tensors under comparison are
$$
(DQ_t(x))^{-T}G_t(x)(DQ_t(x))^{-1}.
$$
The comparison field is a positive spline exponential times the initial determinant-one flat tensor. The two orthogonal displacement signs are tested separately on the same material coordinates. The terminal phase is selected jointly with the metric. The finite weighted witnesses can differ between the two rigid signs.

## Response to a physical deformation

The reference torus carries $C=\sqrt{\det G}\,G^{-1}$. Write $D$ for the two harmonic gradients and $H=\int D^TCD$. Integration against periodic test potentials removes the $\delta D$ terms in the first variation of $H$. Thus
$$
\delta H=\int D^T\delta C D,\qquad
\delta C=\sqrt{\det G}\left[\tfrac12\operatorname{tr}(G^{-1}\delta G)G^{-1}-G^{-1}\delta G G^{-1}\right].
$$
A local two-column world affine return is chosen from the six-dimensional derivative of $(\log H_{00},H_{01})$. The two coordinates admit one prescribed common first variation across times. The actual harmonic material response solves
$$
-\operatorname{div}(C\nabla\delta p^a)
=\operatorname{div}(\delta C D_{\cdot a}),\qquad \int\delta p^a=0.
$$
For the special-conformal denominator $q=1-2b\cdot X+|b|^2|X|^2$ the physical area is $A=\int q^{-2}\sqrt{\det G}$. The first variation of the final similarity satisfies $2\delta\log s=\delta\log A_0-\delta\log A_t$. Both endpoints may move. The physical world derivatives, the period-correcting affine derivative, the two harmonic potentials and the physical area enter the final three-component metric. The variation of inverse query position at fixed registered $u$ is $\delta x=(DQ_t)^{-1}(\delta\beta_t-\delta p_t)$. Its contribution is included before taking material derivatives or measuring the metric.

## Three independently recomputed physical responses

The physical derivative was evaluated at times $0$, $3/8$ and $1$ on 221 common material points. The common first variation prescribed to $(\log H_{00},H_{01})$ was $(.013,-.009)$. Each displaced world surface was used to solve the two affine period equations again. Its two harmonic Poisson equations and its area were also recomputed before retrieving the deformed physical jets at the same material coordinates. The initial surface and its area varied as part of the experiment.

With centered step $2^{-15}$, the maximum absolute errors in the three-component metric derivative were $7.70\times10^{-8}$, $1.23\times10^{-7}$ and $8.07\times10^{-7}$, compared with derivative peaks $75.42$, $59.80$ and $158.15$. The corresponding harmonic-spline tangent errors were below $1.30\times10^{-10}$, the affine tangent errors below $6.96\times10^{-10}$, and the physical area derivative errors below $3.93\times10^{-9}$. The positive input metrics and the area integrals in this check use the same 35 by 43 physical quadrature in every difference. The test supports local derivatives on the finite discretization. It does not certify a common metric or the geometric tube on the full family. [Physical derivative calculation](../scripts/r940_differentiate_both_marked_period_returns_the_positive_harmonic_atlas_and_the_true_normalized_metric_of_the_same_world_torus.py) · [Run 48230043657](https://github.com/Rogerhu12/math-research-public/actions/runs/48230043657), job 148051297019, artifact 16248702930, SHA-256 `a5aecc3a3c6ffe591d89a36b5494401276c621d00ac98ecfe24bd7a965fbb023`.

The atlas determinant test above is an executable certificate method. The derivative experiment tested the three spatial charts at its selected times. A complete spacetime atlas certificate on the next geometrically admissible family will have its own integer controls and accepted cells. [Integer lift and full physical field](../scripts/r940_register_the_new_physically_period_corrected_torus_by_complete_periodic_harmonic_lifts_and_reprice_for_both_signed_motion_witnesses.py).

## The physical twenty-site quadratic recovery

The material construction was evaluated on the locally corrected torus in [the physical contact calculation](R940-moving-quadratic-world-patches-recover-the-independent-both-sided-torus-contacts-before-the-harmonic-material-registration.md). The integer determinant test accepted all 24,080 time-by-space cells at the original harmonic displacement amplitude. Its directed lower bound exceeded $.96866378$. The initial and terminal harmonic translation selected by the two-sign and metric tests was zero. Both signed witnesses tested again in this atlas exceeded $.30334146D_{\rm cap}$ and $.46671457D_{\rm cap}$ on the numerical area scales. The original 17-point witnesses alone gave $.30325189D_{\rm cap}$ and $.46597220D_{\rm cap}$.

One positive spatial tensor was evaluated on 41 times and 2,193 independent sites per time. Its measured generalized eigenvalues ranged from $.58876867$ to $1.41008290$. The positive material atlas is global, but the physical embedding and normalized tube still require a continuous certificate, and this particular tensor remains far from one ppm. [Physical local-patch atlas](../scripts/r940_evaluate_the_complete_marked_harmonic_material_lifts_on_the_same_local_quadratic_world_torus_with_its_actual_initial_diameter.py) · [Run 48231816123](https://github.com/Rogerhu12/math-research-public/actions/runs/48231816123), job 148057255472, artifact 16250043205, SHA-256 `2e50943d797fa24d1159c8a0b6251f5c403746fca5b72e952367f05e852957b5`.

## Seventeen identical material points after the change of atlas

The nonperiodic degree-one lifts are fixed by the saved dyadic quintic controls. At each endpoint the seventeen labels themselves are the binary material coordinates stored in the atlas. For each label, the physical point is found by adding the endpoint translation, solving the two scalar lift equations and then evaluating every actual physical map. A two-coordinate interval Krawczyk inclusion found every root with coordinate radius below $6.69\times10^{-61}$. Uniqueness is global because the integer determinant certificate already proves that these maps give degree-one diffeomorphisms throughout the movie.

At terminal scale $s$, direct weighted Procrustes on the true registered sites gives a quadratic lower bound for each determinant sign. The positive-sign quadratic exceeds $(.30D_{\rm cap})^2$ whenever $s>.98704407936714$. The negative-sign quadratic exceeds it for every positive scale. The actual terminal curvature on the same physical object forces $s>.99925473562028$ under the required reach. For every such scale the two registered material lower bounds exceed $.30217150945647 D_{\rm cap}$ and $.46448620224260 D_{\rm cap}$, and the unmarked image lower bound exceeds $.08458872749595$ in absolute units. Each bound follows from the specified seventeen material coordinates in the new atlas. [Certified inverse registrations and world coordinates](../scripts/r940_certify_the_terminal_marked_motion_after_the_complete_positive_integer_harmonic_registration_of_the_quadratic_world_torus.py) · [Run 48233436989](https://github.com/Rogerhu12/math-research-public/actions/runs/48233436989), job 148062632541, artifact 16250642431, SHA-256 `939523ad6bf59aef7117bb0f2047c4d0d21d40254b9f0897caa085f45e211817`.
