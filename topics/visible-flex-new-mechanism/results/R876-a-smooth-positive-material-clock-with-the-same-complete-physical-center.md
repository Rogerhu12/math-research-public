# R876. A smooth positive radial clock with the original full material surface at a specified center

The original R862 finite search used a polygonal speed, its true inverse, and a piecewise quintic Cartesian interpolant. The 18 R862 attribution records on the completed 106-, 198- and 506-column models located discrepancies in the part of the map that prepares the clock. Its direct finite-secant follow-up retains its own coefficients, costs and qualification tests. This construction defines a different preparation map. The observations and registered material representatives below specify which objects can be inherited if a completed parent is supplied. A numerical qualification or an accepted new step requires actual execution.

## 1. Positive speed on the entire interval

At a fixed one of the odd, registered angular control labels take the original increasing material abscissae \(s_i\), gaps \(h_i>0\), and positive speed values \(v_i\). Write \(u=(t-s_i)/h_i\) and set
$$
 S(u)=10u^3-15u^4+6u^5,\quad Q(u)=\tfrac52u^4-3u^5+u^6,\qquad
 V(t)=v_i+(v_{i+1}-v_i)S(u).
$$
Here \(S'=30u^2(1-u)^2\), \(Q'=S\), \(Q(1)=1/2\). Thus \(V\) lies between its actual endpoint values. Its first two derivatives vanish on both sides at every interior node. The cumulative integral \(C\) is \(C^3\); on this cell its increment from the left is \(h_i[v_i u+(v_{i+1}-v_i)Q(u)]\). In particular *every* cell has precisely its trapezoidal mass. This last identity compares interpolants with the **same** endpoint speed values. The new Cartesian preparation can change those values and a new root must then be computed. The positive inverse \(T=C^{-1}(\ell)\) is unique. Bisection with the enclosing whole cell gives it without division by a speed difference, also for constant speed.

The actual finite target mass uses the original material design and the same positive cell quadrature and central normalization. After choosing the height root, multiply the measured speeds by \(L/C(1)>0\) as a single common normalization at this angular label, storing the original signed root residual and scale. This gives \(C(0)=0,C(1)=L\) in the real formulas. Inserting the exact finite target \(\ell\), \(m\) and \(m'\) at each output label gives the point, first and second radius data
$$
 T,\qquad u_1=m/V(T),\qquad u_2=(m'-V'(T)u_1^2)/V(T).
$$
The last two expressions prescribe material jets of the *output controls*. A discrete mass normalization need not make \(m\) the derivative of its nodal interpolant. Between output nodes one exports the single finite position interpolant of §3 and differentiates that interpolant.

## 2. Moving third traces in the Cartesian source

Fix the stage's radial and angular control tables, the complete real raw physical field, and its three ordered radial traces at each control. For each real or complex Fourier coefficient on each radial cell let \(P_5(u)\) be its two-ended quintic Hermite interpolant. Use the following degree-seven polynomial, independently in all three Cartesian components:
$$
 P_7=P_5-\frac{P_5'''(0)}{6}u^3(1-u)^4
           +\frac{P_5'''(1)}{6}u^4(1-u)^3 .
$$
Derivatives here are in \(u\). The first bump has third derivative 6 at zero and vanishes to fourth order at one; the second has third derivative \(-6\) at one and vanishes to fourth order at zero. Values and both radial derivatives at each endpoint agree with the original data; both third derivatives are exactly zero. This is a \(C^3\) function on the entire radius, including genuine knots of the original piecewise field. No third derivative of the raw physical field was assumed. Fourier differentiation commutes with this construction at every order available from the finite angular series.

Replace the compact cubic-order bump inside the preparation alone by \(\chi(t)=256[y(1-y)]^4\) on \(0<y=(t-t_0/8)/(3t_0/4)<1\), and zero elsewhere. This height bump and its first three derivatives join at both support ends. Use \(P=P_7\) and solve at each angular control for the strictly positive root of
$$
 H(a)=\sum_i w_i\left|P_t(s_i)+a\chi'(s_i)e_z\right|=L
$$
with the same positive composite trapezoidal weights as the mass table. On the selected branch require \(H(0)<L\), positive transverse speed, at least one active nonzero bump slope, an actual bracket of the root, and \(H_a>0\). Convexity gives at most one crossing on \(a>0\) under these inequalities: the secant from \(0\) to a crossing has positive slope. It also gives positivity of \(H_a\) there. The minimum of finitely many strict margins is positive. The entire angular control table selects this branch together, or together takes the unchanged all-zero correction. At any boundary between choices a two-sided validation must retain the branch change and declare that pair ineligible. No differentiability across the choice is claimed.

The normalized \(v_i\) and the output \(\ell_j\) depend smoothly on the finite physical parameters on a fixed regular branch. At a moving evaluation point \(T\), let overdots denote variations at fixed material output label. With \(C_i=C(s_i)\), \(d_i=v_{i+1}-v_i\), the actual variation is
$$
 \dot T=\{\dot\ell-\dot C_i-h_i[\dot v_i u+(\dot v_{i+1}-\dot v_i)Q(u)]\}/V(T).
$$
At an exact node either neighboring cell gives the same formula. In particular \(\dot T=0\) at the fixed endpoints. Write \(\partial_q V=\dot v_i+(\dot v_{i+1}-\dot v_i)S(u)\), \(\partial_q V'=(\dot v_{i+1}-\dot v_i)S'(u)/h_i\), so \(dV=\partial_q V+V'\dot T\), \(dV'=\partial_q V'+V''\dot T\),
$$
 \dot u_1=(\dot m-u_1\,dV)/V,\qquad
 \dot u_2=(\dot m'-dV'u_1^2-2V'u_1\dot u_1-u_2\,dV)/V.
$$
The normalization contributes both the original nodal speed derivative and its common scale derivative. Differentiate the full height root by \(H_a\dot a=\dot L-\sum_i w_i n_i\cdot\dot P_t(s_i)\), where \(n_i\) is the unit vector of the bumped velocity. All Cartesian source variations then include \(\dot a\chi^{(d)}\). For \(Y=P+a\chi e_z\) put \(D_d=\dot Y^{(d)}(T)+Y^{(d+1)}(T)\dot T\) for \(d=0,1,2\). The moving three controls have derivative
$$
 D_0,\qquad D_1u_1+Y'\dot u_1,\qquad
 D_2u_1^2+2Y''u_1\dot u_1+D_1u_2+Y'\dot u_2.
$$
All terms are continuous as \(T\) crosses a true knot. The fixed-label unbumped \(P,P',P''\) and their variations are subtracted when forming the correction. The coefficient map and its two physical world jets are \(C^1\) in the finite parameters throughout either open, regular branch. Floors on evaluation precision or cancellation from small \(h_i\) are still numerical issues. This proof does not certify a specific numerical Jacobian.

## 3. Identity of the entire installed center and its two true ends

The output triple at the inner hard node and each node at or beyond the registered positive deep cut is set to zero, including its two radial derivatives at every angular control. The material representative of each correction table is the original fixed-label quintic Hermite interpolation of these three radial traces and the real complete finite Fourier evaluation in the material angle. Denote this *linear operator on a whole table* by \(E_k\), where \(k\) specifies its actual knot and mode tables. Thus \(E_k\) is \(C^2\), identically zero throughout the protected tail, has identically zero material two-jet at either hard end, and joins the closed core and static cap through the identical original hard positions. The zero-angular-polynomial assertions follow from all angular coefficients of the corresponding zero tables. The raw material, its designs, and any true widths and derivative error records remain on their original definitions.

Suppose the actual paid center \(\bar q\) has exported signed tables \((k_i,A_i,e_i)\), including all inherited transfers. If \(B(q)\) is the new output on table \(k\), install the single fixed physical difference
$$
 {\cal A}(t,\phi)=\sum_i e_i E_{k_i}A_i(t,\phi)-E_k B(\bar q)(t,\phi).
$$
Define \(F(q)=F_{\rm raw}(q)+{\cal A}+E_k B(q)\). At \(q=\bar q\) the last two new tables cancel as whole functions; the identity holds at every material \((t,\phi)\) and for each of their true derivatives, not only at two observation grids. Keep both old lists of physical tables and their knots, modes, normalizations and signs; combining arrays of unlike knots has no such interpretation. A byte-equal anchor path may use just the old list at the exact parameter, avoiding cancellation when evaluating the center. Its derivative is taken from the neighborhood formula just given. Offsets with a nonzero hard trace, a different raw geometry, or an unproved stage-transfer identity must be kept as new physical data and evaluated. When the q labels, retained shape basis or analytic raw target differ, do not substitute an old observation. The prescribed old target metric at this center agrees only when the raw design map and design parameters genuinely agree.

For an old physical row \(R(F,m,D)\) and a fixed actual choice of feature and sign at the common center, the finite raw derivative is the chain rule. With the old installed correction \(H(q)\) one has formally
$$
 J^{\rm new}_j=J^{\rm old}_j+D_FR\,[E_k\partial_j B-E_{k_{\rm old}}\partial_j H].
$$
This identity requires both old and new directional rows to have used the same underlying raw derivative and the same row derivative, including the geometry selectors, branches, normalization and active sets. If the old piecewise evaluation at a crossing supplied only a prescribed *one-sided algebraic column* \(C_j\), the same cancellation is valid **for that stored algebraic decomposition** provided the matching previously stored \(\partial_j H\) is recovered with its actual chosen side, and the original linear row map is verified. Such an old \(C_j\) need not be a derivative of the old nonlinear map. The new direction is compared with independent signed variations of the new position on both actual grids. At a physical metric/curvature hinge, tied feature or changed branch, retain the original signed rejection tests. Every new complete column and its correction, new full spectrum, both independent directions, old costs and full true trial positions are distinct entries. A spectrum computed before changing the derivative cannot be used as the spectrum of the new system. Finite equality of a center alone gives no global equality of perturbed surfaces.

The whole physical target still includes all three metric coefficients, both complete physical shells, their curvature and two signed normal-ball tests, and the actual macroscopic image comparison. The endpoint Pythagorean and positive-tail checks keep their original tolerances. This choice of representation resolves an analytic ambiguity of the preparation derivative. Whether it changes the outcome of the physical differential test and whether an actual trial improves the two grids are decisions for the subsequent scientific allocation.

## 4. A finite, independent check in the new physical neighborhood

Take the two actual endpoints \(q_-,q_+\) of one registered test at step \(h\), and write \(\delta f=(f_+-f_-)/(2h)\). Both roots, their signs and normalized finite interpolation data are measured at those endpoints. The secant of the Euclidean speed uses \((w_++w_-)\cdot\delta w/(|w_+|+|w_-|)\). Applying it to the complete quadrature equation determines the finite positive-root difference by the secant slope of the height residual. A nonpositive finite slope is retained as a failed validation. At the left inverse point \(t_-\), the change \(\delta C(t_-)\) is an explicit nodal primitive of the speed difference. Strict positivity yields
$$
 \delta T=\frac{\delta\ell-\delta C(t_-)}
 {\displaystyle\int_0^1 V_+(t_-+s(t_+-t_-))\,ds}.
$$
For the speed value, its slope, or one of the three bumped source jets \(f\), use \(\delta f(t_-)+\delta T\int_0^1 f'_+(t_-+s(t_+-t_-))\,ds\). The derivative in the slope formula is \(V''\), continuous at every speed knot. The highest polynomial degree of these integrands is seven, from the derivative of the degree-eight bump. Split at **every** intervening genuine radial knot and both bump endpoints. Four-point Gaussian integration is exact on each resulting open interval in real arithmetic even when distinct inverse points straddle several cells. An interval of zero length uses the actual common derivative. Extended-precision implementation, endpoint residuals and physical comparisons remain numerical. No original infinitesimal column enters these finite formulas.

Apply the real Fourier transform to the output triples at both endpoints and to their divided difference. Subtract the same globally installed anchor function from each endpoint. The target entries use the genuine two design values, with the exponential difference written using the centered hyperbolic sine. For each of the two registered physical grids, polarize every original Gram, signed curvature minor and selected geometric row. The numerator and denominator contributions, the changes of the unit normals and the two signs of the original ball rows all remain in the comparison. The two endpoint positions are separately compared in all seven material readings with the ordinary world evaluator. Those comparisons and both independent seed directions have the original tolerances. A trial still requests the original complete search for witnesses, extrema and normal pairs of its own shape on each grid. These statements give a validation procedure; neither the existence proof for a preparation root nor the operator identities furnish a pass on that procedure.
