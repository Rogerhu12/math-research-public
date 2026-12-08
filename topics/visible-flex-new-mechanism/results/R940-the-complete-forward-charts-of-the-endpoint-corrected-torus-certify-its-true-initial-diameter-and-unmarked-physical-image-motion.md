# The actual endpoint images of the locally corrected torus have positive unmarked motion

For the endpoint-compensated torus used in the 93-phase comparison, the complete initial diameter satisfies $D_0<2.634821614$. A chord on the terminal physical image has length greater than $2.82868639775$. Consequently the Hausdorff distance between the two physical images, after optimizing over every rigid motion including reflections, exceeds $0.09693239200$. The original physical diameter budget $2.63586703818$ has a strict margin at the initial surface.

## The two complete endpoint maps

The exact inputs to these inequalities are the binary64 control arrays fixed by the original endpoint calculation. On the periodic raw coordinates $x\in\mathbb R^2/\mathbb Z^2$ the normalized, marked harmonic chart is $q(x)=x+S_U(x)+s$. Each $S$ denotes the periodic tensor-product cardinal quintic spline with its stored controls. Write $M_b(X)=(X-|X|^2b)/(1-2b\cdot X+|b|^2|X|^2)$. In the row-vector convention the endpoint position is

$$P(x)=\{M_{b_1}(S_c(x))+S_n(x)\}L+S_e(q(x)),\qquad Y(x)=e^a M_b\big(M_{-b}(P(x))Q^T\big).$$

The source saves the original normal directions and weights entering $S_n$, the five coefficients and fixed basis matrices entering $Q$, the scalar $a$, and every chart and deformation coefficient. The interval replay covers the rounded stored intermediate products and the exact dyadic parameter products. The exponential is enclosed by its Taylor polynomial with a remainder bound for $|a|<1/4$. The actual numerical inverse-then-evaluate and the independent forward formula agreed at the tested points within $2.03\times10^{-11}$. The global chart argument below handles all points. This choice of frozen endpoint parameters does not certify the continuum period or area equations that originally selected the numerical coefficients.

To prove that each forward chart covers exactly its full endpoint, bound $Dq$ at the centers of a $32\times32$ periodic partition. For each pure or mixed second derivative of a spline the uniform control-difference bound follows by differentiating the nonnegative cardinal basis. Enlarge both columns over the whole cell with the corresponding second-derivative bounds and directed interval arithmetic. All 1024 boxes passed independently at each endpoint. Their respective determinant lower bounds were $0.9060224038382$ and $0.9180627117923$. Each local diffeomorphism is a covering of the compact torus. The periodic displacement gives degree one, hence each is a global diffeomorphism.

## A complete diameter upper bound

All arithmetic for the forward position, its derivative bounds and the scalar chart determinants uses outward binary64 elementary operations. At each one-dimensional quintic evaluation, uncertain arguments are reduced to an exactly represented grid coordinate and a global first-difference error bound. The remaining positive cardinal weights use the degree-by-degree recurrence. For the special conformal map, whenever $|X|\le R$ and $c=1-|b|R>0$,

$$ |M_b(X)|\le R/c,\qquad \|DM_b\|\le c^{-2},\qquad |D^2M_b(X)[v,v]|\le 2|b|c^{-3}|v|^2.$$

The last formula follows from inversion at $b/|b|^2$ composed with a constant Euclidean similarity and reflection. For inversion $h\mapsto h/|h|^2$, its second derivative in a repeated direction has norm $2|v|^2/|h|^3$. The identity case $b=0$ follows directly. Carry the two pure second derivatives of the entire composed endpoint, including the mixed derivatives of $S_e$ applied to $Dq$. The initial global upper bounds are $874.663023$ and $157.247353$.

Every image point differs from the bilinear interpolant of the four surrounding samples by at most $(\sup|Y_{11}|+\sup|Y_{22}|)/(8N^2)$. Apply the one-dimensional linear interpolation remainder successively along the two axes. No mixed derivative of the final map is needed. With $N=512$ the bound is less than $0.000492054$. Each interval-evaluated grid position was represented by an integer triple in units of $2^{-23}$ at a further Euclidean error below $1.026\times10^{-7}$. The diameter of the convex hull of the complete integer cloud equals that of its points.

The finite cloud used a bounding-box pair search with exact signed integers. A box pair was removed only when the sum of the three exact maximal squared coordinate differences did not exceed the largest already witnessed squared distance. Remaining point pairs in terminal boxes were checked directly. There were 92876 visited pairs of boxes, giving exact integer squared diameter $488154940249433$. Twice the interpolation and quantization errors then give $D_0\le2.6348216137453395$ with upward rounding.

At the other endpoint the recorded pair of raw parameters has an interval-evaluated physical chord greater than $2.82868639775223$. Diameters obey $|\operatorname{diam}A-\operatorname{diam}B|\le2d_H(A,B)$. Rigid motions preserve diameter, so the claimed unmarked lower bound holds after taking their infimum. The argument concerns the whole initial image and a genuine terminal chord, independently of which points realize the true diameters. Thickness and common metric control during the intervening time interval remain separate questions.

Source export `r940_freeze_the_two_corrected_physical_torus_endpoints_in_a_forward_material_coordinate_and_find_true_diameter_witnesses.py`, commit `2eedbc563edbcee104675a33b4bf0772af9c8233`, configuration `832c34ef7202ee10cec0f167ec85728b4455a6ff`. Native run 48181063979, job 147883830655, artifact 16225793942, 733440 bytes, SHA256 `2304e0fba5d3b2ce2879e1e8ce24503f2f425e9e34175c6f78476178d5c1beec`.

Independent directed replay `r940_bound_the_entire_initial_diameter_and_the_unmarked_image_motion_of_the_corrected_torus_by_directed_forward_splines_and_integer_box_pairs.py`, commit `a51885d96ad3e88c44bb03430a48941b1d105c0f`, configuration `7d6add94e95a6cdcc6ac1e6a107123b3e459b33a`. Native run 48181649502, job 147885887507, artifact 16225729154, 630 bytes, SHA256 `8dac2f7d286ad3460ccf26fed00a7b7c0ca76ccccb9e76680bce9542dee13b1a`.

## Both marked-motion components at the same terminal phase

The two signed witnesses use 17 registered material labels. Each of the two sequential shears in the fixed material registration is evaluated with enclosing trigonometric values, including the mixed frequencies of the second shear at the already changed first coordinate. Their least positive scalar monotonicity factor at the two endpoints exceeds $0.99733023$. The finite input weights are normalized as nonnegative probabilities with an enclosed denominator.

For the harmonic inverse use the globally positive determinant already proved and the Frobenius norm bound of the first difference controls. In two dimensions $\|Dq^{-1}\|_2\le\|Dq\|_F/(\det Dq)$. Integration along the straight line between the target and the residual point in a periodic lift gives a global inverse estimate, independent of an assumed Newton basin. An ordinary approximate root is only a center. The directed residuals multiplied by the global constants $1.617906512$ and $1.601070641$ enclose every true foot with errors less than $2.71\times10^{-15}$. Forward evaluation of the complete physical expression then gives coordinate radii below $2.27\times10^{-13}$.

Minimize translation using the probability-weighted centroids. For determinant $-1$ reflect one point cloud first. For each resulting rotation comparison, the maximum covariance contraction is the largest eigenvalue of the real symmetric $4\times4$ quaternion matrix. A floating candidate only proposes an upper bound $u$. Directed LDL elimination with all positive pivots proves $uI-K\succ0$ for the interval covariance. The resulting weighted RMS lower bounds are

| Original rigid component | Positive-weight labels | Absolute material motion lower | Lower divided by the true initial diameter |
| --- | ---: | ---: | ---: |
| Determinant $+1$ | 8 | .79878772803 | .30316577178 |
| Determinant $-1$ | 9 | 1.22861502744 | .46629913047 |

Every rigid fit in its respective component has maximum registered displacement at least this weighted RMS. Thus the single terminal phase giving the unmarked separation above also satisfies the required material amplitude against the entire rigid group. The ratio uses the directed whole-surface initial diameter upper bound.

Source `r940_certify_both_signed_physical_material_motions_on_the_endpoint_corrected_torus_with_true_global_inverse_roots_and_a_quaternion_bound.py`, commit `defddaa642fa57fefa482cd0418b98f1963a2c6a`, configuration `a3099bc88f711ee36fe0026dab5545fcdd55840c`. Native run 48182288771, job 147888161345, artifact 16226014697, 761 bytes, SHA256 `cf86e1edc219644ccc9ac46fa4ab28b40ffb111c2abbb270f4a6e866ee217444`.
