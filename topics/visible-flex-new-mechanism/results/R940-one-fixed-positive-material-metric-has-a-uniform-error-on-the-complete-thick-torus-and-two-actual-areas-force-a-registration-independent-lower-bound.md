# Relative material Gram bounds for a fixed target on the composite spline torus

The [eight-update closed torus](R940-the-eight-physically-altered-torus-fields-have-one-certifiably-thick-closed-family-on-the-exact-union-of-all-knots.md) has the parametrization
$$
F_t(y)=X_t(x),\qquad U_t(x)=y+\chi_t(y).
$$
A single periodic quintic tensor $g(y)$ is specified by its $81\times73$ triples of binary64 coefficients. Each triple is read as exact dyadic data for the entries $g_{00},g_{01},g_{11}$ of one symmetric matrix. Positivity of the two leading principal minors was checked by exact rational arithmetic on every control matrix. The nonnegative partition of unity of the spline then gives a positive tensor on the entire material torus.

For a joint raw space and time box let $I_U$ enclose the actual lifted values of $U_t(x)$ in this box. Choose a dyadic material point $y_0$ by three approximate fixed-point iterations. The choice of approximation affects computational work only. Bound $e=I_U-y_0-\chi_t(y_0)$ using the actual time segment and the tensor Bernstein control ranges. The proved inequality $\|D\chi_t\|_2<0.219477$ implies
$$
 |y-y_0|\le \|e\|_{\max}/0.78,\qquad
 y-y_0\in e+[-0.22\|e\|_{\max}/0.78,\,0.22\|e\|_{\max}/0.78]^2 ,
$$
where $\|e\|_{\max}$ is an upper bound on the Euclidean norm over the residual box. The first inequality follows by subtracting $\chi_t(y)-\chi_t(y_0)$. The second then follows component by component. Wrapped material boxes are split at every rational cell boundary. On each cell enclose the same $g(y)$ and $B=I+D\chi_t(y)$ by Taylor's formula about the true cell center, bounding second derivatives with the entire control net.

Let $J=D_xU_t$. For any fixed $3\times2$ matrix $T$,
$$
 DF_t(y)=\{T+D_x(X_t-TU_t) J^{-1}\}B .
$$
The two derivatives in the residual are taken as paired differences of the physical and chart Bernstein controls before bounding their ranges. Orthogonal change of world frame aligns the first two axes with the trial tangent plane. An interval determinant test bounds $J^{-1}$. The local spatial derivative scale cancels between $D_xX_t$ and $J^{-1}$ even on nonuniform cells. In a fixed shear of the two material coordinate axes, exact strict positivity of the leading minor and determinant of each of $G-(1-e)g$ and $(1+e)g-G$ then bounds the ordinary relative metric error. Each leaf records the largest certified threshold it needed. A time interval is accepted for a given threshold only when every one of its spatial cells passes. A failure to verify a cell is recorded with its dyadic address.

The first independent target interpolation stopped because one raw prefiltered matrix had a negative eigenvalue (minimum approximately $-0.16412638$). No target was saved in [that run](https://github.com/Rogerhu12/math-research-public/actions/runs/48058071030). The replacement tested five coefficient sets. At each knot the interpolating control was whitened using the local positive fiber-center matrix. Eigenvalues of the whitened control were restricted to $[c,1/c]$, and the candidate with the best held ordinary relative error was selected. The retained $c=0.05$ target has little-endian binary64 SHA256 **5dee54b936db8608aa624663e18ff3db2c0817fd34dc2acb968e2b5e3cb41296**. Rational determinant-over-trace bounds on the 5,913 coefficient matrices give a uniform lower eigenvalue above 0.11835. On a separate 137-time, 4,697-material-point grid its ordinary relative error was 0.37801580. At the original 69 by 5,913 finite sample the unconstrained pointwise target radii reached 0.37728816.

Across all 68 time segments and all 7,216 raw spatial patches per segment the interval checker visited 1,194,294 boxes. It accepted 842,491 terminal boxes and left none unresolved. This proves over the entire family
$
             0.35\,g(y)\prec DF_t(y)^T DF_t(y)\prec 1.65\,g(y).
$
The fixed material registration already requires ordinary error above 0.37638302445 against *every* common target. The 137-time sample does not give a uniform upper bound at 0.37801580.

## Registration-independent area test

The physical area of a fixed phase is the integral of $|\partial_1X_t\times\partial_2X_t|$ over all 7,216 cells of the common rational partition. First estimate the minimum and maximum across the 69 time knots to select two candidate phases. Their true integrals use the outward four-by-four Gauss rule. For each coordinate separately bound its eighth derivative on the entire cell by differentiated Bernstein control ranges. The product quadrature remainder is bounded by the sum of the two one-dimensional errors because both one-dimensional rules have nonnegative weights summing to one. If a cell needs finer bounds, subdivide it in the coordinate with the larger error estimate.

Any material registration preserves the area of each physical image. If $(1-\epsilon)g\preceq G_t\preceq(1+\epsilon)g$ for a common tensor field, then $(1-\epsilon)dA_g\le dA_{G_t}\le(1+\epsilon)dA_g$ pointwise. Hence $A_{\rm hi}/A_{\rm lo}\le(1+\epsilon)/(1-\epsilon)$. Directed lower and upper bounds on those two areas suffice to obtain a necessary relative error, without assuming any common homotopy class of registrations.

The two complete integrals were enclosed in $[14.785138791993081,14.785139634666488]$ and $[14.812421278546226,14.812421869775599]$. The resulting lower bound is $\epsilon>0.00092175306730$, or more than **921.753 ppm**, even if the physical surfaces receive arbitrary independent material coordinates. A common metric at one ppm therefore requires changing these particular physical images. The 2,636.58 ppm lower bound for the original pre-update pair used different surfaces.

[Unified area, target and relative metric run 48062075578](https://github.com/Rogerhu12/math-research-public/actions/runs/48062075578), job 147462454024, trigger 0e6e7c83b5f51c3a5691b7b4427f949fd200a67d. The [positive target construction](../scripts/r940_preserve_positive_quintic_control_matrices_while_freezing_the_common_tensor_of_the_changed_torus.py) is f7402b2cde816eb92860c3798d251ce995e99d43. The [outward verification](../scripts/r940_enclose_both_relative_metric_inequalities_of_one_fixed_tensor_on_every_registered_world_spline_through_time.py) is 6e97c992f93cfb957bdcbbe0e39c1ad272e49d53. Artifact 16167453910, 428,309 bytes, SHA256 **0590638bc294759fd67dbebf630b530b476ae919b1fa7dafde6aa5bd7344bb34**.

The selected phases were $t=0$ and $t=47/64$. A follow-up used the saved target to test the stricter relative threshold 0.40. It closed 5,571,531 terminal boxes and left 887,877 boxes unresolved across 12,428,128 visits. The uniform proved upper bound remains 0.65. [Run 48062856742](https://github.com/Rogerhu12/math-research-public/actions/runs/48062856742), job 147465149295, [source](../scripts/r940_tighten_the_proved_uniform_relative_error_of_the_same_whole_time_bour_torus_and_its_frozen_positive_quintic_tensor.py) 30527fd5b01e9a8367ed0baa37d2062c337fc207, artifact 16168980822, 3,811,400 bytes, SHA256 **c8d25eba32810db8aedfb117806766f488d626dd9686ee9cf5641de3247616ee**.
