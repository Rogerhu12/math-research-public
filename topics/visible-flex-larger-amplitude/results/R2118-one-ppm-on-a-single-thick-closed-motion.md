# R2118. A uniform one ppm bound on a thick closed motion with large material displacement

**Computer-assisted proof for one finite motion.** There is a continuous path in the $C^2$ topology of embeddings $P_t:S^2\longrightarrow\mathbb R^3$, $0\le t\le1$. For $g=P_0^*e$, with $e$ Euclidean, it satisfies simultaneously
$$
 \begin{aligned}
 (1-\epsilon)g&\le P_t^*e\le (1+\epsilon)g,\qquad \epsilon=.99999\cdot10^{-6},\\
 D_0&<3.3068,\qquad \inf_t {\rm reach}(P_t)\ge .3308>.1 D_0,\\
 \delta_{\rm mat}&>.6649>.2D_0,\qquad \delta_E>.0666 .
 \end{aligned}
$$
The first line is a quadratic form comparison in **all** directions. This settles the uniform tolerance and geometry tests together for this motion. It leaves the fixed-metric convergence requirement open.

## Exact object

Start from [R2114](R2114-interpolate-the-curvature-constrained-nodes-with-the-same-initial-form.md) section 0, 12 updates. Use [body.py](../scripts/r2118/body.py) with SECTION 0, run 48822680241 at 6efc81b46ec21f95812c5dacb36a829822308b79. As in [R2074](R2074-a-uniform-operator-bound-on-the-thick-degree-twelve-closed-motion.md), each script linked here prints a complete program to be used as coupled.py. Use the R2114 environment with NumPy 2.2.6, SciPy 1.15.3, python-flint 0.8.0 and mpmath. Use one BLAS thread for the producer, three for the checks. The C++17 kernels disable fast math and contraction.

The motion file coupled-state.npz has SHA256 99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6 inside uncommitted ZIP 16543322183 with SHA256 ebbae2b69afa2132ad617b2dc6773b6df560281108322727570ef6e013d74f60. Both checks read precisely this file. If Actions storage expires, generate the preceding states in order and supply the local archives to the readers. The controls, knots and weights in the file, interpreted as exact dyadics, define the object. A different rounded file requires checking again.

Use material coordinates from the waist to the shoulder rim and from the pole out to that rim. There are 352 and 224 radial cells. With $v=j/N$ multiply the respective lengths by $v-.58\sin(2\pi v)/(2\pi)$ to generate the knots. For the disk the resulting stored knots are in physical radius. Extract harmonics of order 0 through 25 on 64 angles at each of the 26 time nodes, using cosines for $X,Z$ and sines for $Y$. The stored arrays consist of position and its first two physical radial derivatives. Interpolate these by quintic Hermite polynomials on every cell. Define the last shoulder jet from the disk jet $(f,f',f'')$ as
$$
       (f,\ \alpha f',\ \alpha^2 f''+\beta f')
$$
with the two stored seam numbers $(\alpha,\beta)$, ignoring the redundant rounded jet. The first number is negative. This defines a $C^2$ seam using a collar coordinate with those transition derivatives.

Here is the time conversion. For the old time nodes use the collocation matrix $B$ of the degree-25 Bernstein polynomials and the diagonal matrix $D$ of old denominator values. For each of the intervals cut by $0,1/4,3/4,1$, let $S$ evaluate the same polynomials at the affine images of the old nodes in that interval. Compute $T=B^{-1}SB^{-1}D$ at 70 decimal digits, round $w=T{\bf1}$ and the rows of $\operatorname{diag}(w)^{-1}T$ to binary64, and apply the latter to the nodal arrays. Copy endpoint and junction rows as in the producer. The stored weights lie between .83968 and 3.82025. With $b_i$ the degree-25 Bernstein polynomials on each rescaled interval, use the combination of its 26 jet rows with coefficients $w_i b_i/\sum w_j b_j$. The two adjacent dehomogenized endpoint rows agree exactly.

Only odd horizontal and even vertical frequencies occur. Reflect in the waist to complete the other half. Horizontal first derivatives and vertical values and second derivatives vanish at the waist. At the pole the zeroth, first and second jets have respectively orders $0$, $1$ and $0,2$ only. Consequently the quadratic Taylor part is a Cartesian polynomial and every remaining term of order at least three has derivatives through order two tending to zero after subtracting that polynomial. The disk is $C^2$ there. The two disks with intervening annuli form a connected closed sphere. Since the matching conditions hold on each time row and the dependence on time is continuous in a finite spatial basis, this gives the asserted strong continuity. Both vertical mirrors and the waist reflection are independent symmetries.

## Tube and initial diameter

Use [hull.py](../scripts/r2118/hull.py), run 48824740366 at 4bee5adf1eae994da8bc6e7a81d7ef2ed6d5d3ab. Apply the exact radial conversion and full joint control test of [R2046](R2046-the-normal-tube-and-two-displacements-of-a-single-rational-sphere.md). In particular the polar first derivative pair is $(P_r,P_q/r)$, and the second derivatives are expressed in the orthonormal polar frame. The first disk cell cancels the powers of radius exactly before forming controls. Other disk cells use common positive radial denominator $r^2$ and degree seven. The shoulder and first disk cell use degree five. All seam operations here and below use rationals.

On the first quadrant use $q=2\arctan u$, with twelve equal subintervals of $[0,1]$. The numerator for harmonic $m$ comes from $(1+iu)^{25+m}(1-iu)^{25-m}$ with common denominator $(1+u^2)^{25}$. Thus time, angle and radius have a common positive tensor representation for all six vector jets including position. Subdivide as in R2046. On every leaf apply [R2034](R2034-a-convex-full-jet-test-for-the-moving-normal-tube.md) with $W=\operatorname{diag}(1,1,.12)$, $\rho=.3308$, $k=3.022$. Check squared norm below $1.6534^2$ on every initial face. The section is the radial cell index modulo four, on both charts and all three time intervals.

| Section | Roots | Leaves | Depth | Lower determinant of $L$ | Lower multiplied Schur determinant | Support surplus above | Unresolved |
|---|---|---|---|---|---|---|---|
| 0 | 5184 | 5372 | 4 | .04241 | .00000125 | .1323 | 0 |
| 1 | 5184 | 5337 | 3 | .04238 | .00000230 | .1323 | 0 |
| 2 | 5184 | 5333 | 3 | .04238 | .00000177 | .1323 | 0 |
| 3 | 5184 | 5368 | 6 | .04240 | .00000236 | .1323 | 0 |

Squared tilt is below .115 and squared initial radius below 2.73130. For the radius conclusion it already suffices that the slightly weaker threshold in the test passed. R2034 bounds both absolute principal curvatures by $k$ and gives positive weighted support for every signed offset with $|s|\le\rho$. Since $\rho k<1$, each offset is immersed. Projection along the flow of $W$ to the unit sphere is a local diffeomorphism and hence a one-sheeted covering. At fixed projected point the flow coordinate increases with the offset, by the positive normal component of the flow velocity. Thus offsets are mutually disjoint embeddings and any point of distance less than $\rho$ has a unique nearest point.

For rounding, use the vertex arithmetic of R2046. Write $u_0=2^{-53}$. There are 26 angular terms, with radial coefficients of modulus below 200 and normalized angular factors below 2. The absolute product sum is below 10401. With the initial divisions and 60 steps along the summation path the coordinate allowance is $8\cdot10^{-11}$. The joint weights lie between $10^{-12}$ and $10^{10}$ and the starting coordinates have modulus below 100. Even allowing 18 splits with 50 pair averages each gives
$$
  8\cdot10^{-11}+101u_0\sum_{\ell=0}^{899}(35+5\ell)< 2.4\cdot10^{-8}.
$$
This fits the $5\cdot10^{-8}$ input enlargement. The unit normal enclosure, scalar balls, inverse determinant test, tilt and support reserves are as in R2046. All checks include the axis limits.

## Displacements

The producer compares cardinal-angle sums of exact rationals. At the waist labels $0,\pi$ the two positions are opposite. The first one's squared radii initially and finally are approximately 1.890989 and .504288, strictly above $1.3751^2$ and below $.7102^2$ respectively. Their chord loses more than twice .6649. By the triangle inequality this bounds the maximum material registration error below by .6649 for every Euclidean alignment, including translations and reflections. The final shoulder knot 299 at $q=\pi/2$ has squared radius 3.192353 to six decimals, strictly above $1.72^2$. Central inversion supplies its antipode. The final diameter is therefore greater than 3.44, giving the claimed image bound by half the difference of diameters.

## A single relative Gram comparison

Use [matrix.py](../scripts/r2118/matrix.py), run 48827338493 at 6701dd2b608a6cec457492db64a497da247572fd. On each slab let $A_{ia}(q)$ be the two-column derivative controls after the rational radial conversion, in the same regular frame as above. Use the positive time and radial weights $w_i,y_a$, and radial degree $d$ as above. For
$$
 t_i=\binom{25}i w_i,\quad r_a=\binom da y_a,\quad
 U_k=\sum_{i+j=k}t_it_j,\quad V_h=\sum_{a+b=h}r_ar_b
$$
form
$$
 G_{kh}(q)=\sum_{i+j=k,\ a+b=h}
 \frac{t_it_jr_ar_b}{U_k V_h} A_{ia}(q)^T A_{jb}(q).
$$
Both orders occur. These are symmetric degree $(50,2d)$ controls for the Gram matrix with the squared denominators. Put $H_h=G_{0h}$ **from the first slab**, also when working in the second or third slab. The final radial combination uses weights $V_h/\binom{2d}h$ independent of the time and slab. Write $C_h$ for the time combination of $G_{kh}$ with weights $W_k=U_k/\binom{50}k$.

For every radial index and every one of 4096 equally spaced angles, use a time subdivision of the homogeneous pair $((G_{kh}-H_h)W_k,W_k)$. Symmetry reduces to the 1025 angles including both axes. Reflection conjugates the matrices by $\operatorname{diag}(1,-1)$. At a fixed radial index let $T$ be the largest computed $\operatorname{tr}H_h$ on that angular grid plus $10^{-6}$. At each control, for the current homogeneous pair $(Z,w)$, test both signs of
$$
 \epsilon H_h\pm Z/w-(.00075\cdot10^{-6}T+1.5\cdot10^{-9})I .
$$
Require both diagonals positive and determinant greater than $10^{-19}$. If needed split only in time, keeping the original $H_h$ and the same $T$.

Sections take both charts by radial cell index modulo six. Counts include all three time intervals. The last column counts unresolved cell-interval pairs. No early exits occurred.

| Section | Cell-interval pairs | Time tree visits including parents | Max depth | Upper trace | Unresolved |
|---|---|---|---|---|---|
| 0 | 291 | 3761549 | 1 | 8.9890 | 0 |
| 1 | 291 | 3773247 | 1 | 9.4560 | 0 |
| 2 | 288 | 3726946 | 1 | 7.6130 | 0 |
| 3 | 288 | 3727396 | 1 | 7.8917 | 0 |
| 4 | 285 | 3694545 | 1 | 8.2108 | 0 |
| 5 | 285 | 3694319 | 1 | 8.5752 | 0 |

Here are the rounding bounds. The rational radial coefficients for each derivative component have absolute sum below 18.001 by the check on the converted values. The angular sine and cosine evaluations are checked with Arb at 128 bits to within $10^{-15}$. With 60 steps per path for the 26 terms the coordinate error is below $2\cdot10^{-13}$. Computed magnitudes are below 12, giving dot product error below $2\cdot10^{-11}$. Binomials are exact by the integer recurrence through order 50, whose intermediate integer products are below $6.4\cdot10^{15}$. Each normalization sum has at most 26 positive terms, and the control has at most $26\cdot8$ ordered terms. Including both weight ratios and the final accumulation, a factor of $350u_0/(1-350u_0)$ on the sum of absolute weighted products, below 433, gives total Gram entry error below $6\cdot10^{-11}$. Hence $T$ is an upper trace bound. The relative error of $W_k$ is below $50u_0$.

For clarity, the error on a homogeneous numerator entry is bounded in units of its own exact positive weight. The initial difference has magnitude below 870. Including subtraction, product and weight error, the entry allowance is
$$
 2(6\cdot10^{-11})+870(60u_0)<1.3\cdot10^{-10}.
$$
The observed depth one requires at most 50 successive pair averages. Averaging positive weights carries the larger relative allowance forward plus rounding. Averaging signed numerators carries the larger weight-scaled absolute error forward plus at most $871(2u_0)$ in the same units per step. Thus the final relative weight error is below $160u_0$ and the numerator error below $1.5\cdot10^{-10}$ in these units. The divisions and signed entry tests cost in total less than $3\cdot10^{-10}$ per entry including the original errors. As in [R2050](R2050-an-all-time-relative-operator-bound-on-the-thick-large-motion-sphere.md), weights stay in normal range and subnormal additive errors contribute below $10^{-260}$. For shifted diagonals $a,c$ the two opposite signs and trace checks bound them by .01. The rounded product comparisons imply $b^2\le (1+8u_0)ac+10^{-300}$ on a pass. This costs less than $10^{-14}$ in the lower eigenvalue. Twice the entry allowance plus this last loss and scalar shift rounding fits the reserved $1.5\cdot10^{-9}$.

Accordingly at every grid angle, for every time, the matrices $S^\pm=\epsilon H_h\pm(C_h-H_h)$ strictly exceed $.00075\epsilon T I$ by positivity of the subdivided weights. Their sum is $2\epsilon H_h$, so $H_h$ is positive there and $S^\pm<(2-.00075)\epsilon T I$. For a fixed unit vector $v$, the scalar $v^T S^\pm v-\epsilon T$ has angular degree at most 50. The equally spaced trigonometric estimate in [R2026](R2026-a-rational-phase-grid-for-the-full-space-time-relative-gram-operator.md) bounds its absolute maximum by the grid maximum times $\sec(50\pi/4096)$. Since this factor is below $1.00075$, the absolute maximum is less than $\epsilon T$. This proves the two inequalities at every angle. Take the common positive radial combination and use the polar limits. This argument uses the initial metric without changing it at any time, angle or chart boundary.

## Scope and output archives

The three calculations concern a single finite film. They establish no sequence converging to zero error for this same $g$. Nor would increasing the resolution of the enclosure change the intrinsic error of a fixed map. The next correction must be to the actual maps while preserving the metric input, material domain and interval. The meshes are for visualization and independent checks only.

Uncommitted Actions ZIPs in section order, given as artifact ID and SHA256.

**Hull**

- 16544084301  cad85aaf24f01ed9c77be3774c623a03056e4b55e9975be4e896790c8b562e53
- 16544139383  5d0231d7f8af466e40f55ae953db543dc44133561f308e06305d868f67f3027e
- 16542474741  9a45f9fc064713a5a436a5d5a3b89b7cb4108d879ead7a35285e41e1bf771994
- 16544866507  715a44d41d14ff884357da84b893e39eea63e8fffbd065caf3d8cee4fbc1f9f9

**Matrix**

- 16545432674  e3d0c83ba2eebc052d356d0983b1402a45d7a1a9b874cb38b419a96bd0048611
- 16547400184  bee58603c5c04b47b4272dbe5fe0cedf99df502b1a26167c791709b0ac8e8a6a
- 16546586519  a8da65a262022b902428d2abb9ee02c27a5b55e017d79272b278105065f25e4b
- 16546636232  5c57f1d34863cf5e243cef4a4464abca6b8e9c18d5692bf5a3deeeb09a20643d
- 16545102992  c8906ae4267110e697510210683f169118b955419a22c79cf4ef5cb91d2088b9
- 16546716011  24b05115c309c4b040a173c1cbeac8a39500633fca5985fbd05765bde6bb4084
