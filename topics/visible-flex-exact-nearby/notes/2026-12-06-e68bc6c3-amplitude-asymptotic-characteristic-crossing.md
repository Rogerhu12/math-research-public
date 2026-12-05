# The gripped disk crosses a zero of the angular curvature on a finite nonsingular negative annulus

Take the same macroscopic gripped donor of R435–R436. Cut its R436 band at the fixed rational conformal time \(t_*=14901177/500000000\), inside its last certified time slab. There is a further exact \(C^2\) extension with an embedded nonempty open grip on the same donor. Its terminal full material circle has both signs of \(Q=w\,II(V,V)\), including a point with \(Q<-.001\) and positive \(Q\) on the mirror meridians. The added part has strictly negative Gaussian curvature and absolute principal curvature below \(4.30\). The whole extended disk satisfies the ordered two-point surface-normal ball inequality of radius \(.120\). The new end is available for a subsequent bridge. These bounds do not establish a closed sphere.

## The intrinsic metric and variables through the apparent pole

Use material arclength \(s\), \(ds=w\,d\tau\), \(u=w_s,\ k=-u_\tau,\ Q=w\,II(V,V),\ P=w\,II(U,V),\ S=w\,II(U,U)\), with \(U=F_s,V=F_\theta/w,N=U\times V\). In the R436 nominal input the intrinsic state is \(u_0=1/\sqrt{3.4}+.39^2 t_*\), \(w_0=1.55\exp(t_*/\sqrt{3.4}+.39^2t_*^2/2)\). Set \(q_r=\sqrt{1-u^2}\), \(c_0=.39/q_r(0)\), \(x_0=u_0/q_r(0)\), \(y_0=c_0/q_r(0)\). On the new part use \(\chi\) with \(d\chi=c\,d\tau\) and
\[
 x=x_0\cos\chi+y_0\sin\chi,\quad y=y_0\cos\chi-x_0\sin\chi,\quad
 q_r=(1+x^2)^{-1/2},\quad u=xq_r,\quad c=yq_r,\quad w=w_0y_0/y .
\]
It follows by differentiation that \(u_\tau=c^2q_r^2,\ w_\tau=uw\), \(c_\tau/c=-u(1+c^2)\). Write \(\kappa=cq_r>0,\ k=-\kappa^2,\ g=uc\). The data match the previous \(w,u,k\) at \(\chi=0\), so the full initial second form matches as well. This radial metric is the metric of a one-sheeted hyperboloid. The actual outer annulus below is its nonaxisymmetric isometric immersion. All physical circles \(0\le\chi\le T=.030\) will be included. Throughout this interval \(c>.43\), \(u>.54\), \(1.5753619<w_0<1.5753621\), and consequently \(\Delta\tau<.070\). The width estimate for \(w_0\) follows from the displayed exponential, for example by its Taylor series through degree six and a positive geometric tail.

When \(Q>0\), start with \(A=(P+\kappa)/Q,\ B=(P-\kappa)/Q\) and \(\alpha=\arctan(A/c),\ \beta=\arctan(B/c)\). The two Codazzi equations are \(Q_\tau=P_\theta+uS,\ P_\tau=S_\theta-uP\). Gauss is \(QS-P^2=-\kappa^2\). Substituting \(A=cX,B=cY\) gives
\[
 X_\chi=Y X_\theta+gY(1-X^2),\qquad Y_\chi=X Y_\theta+gX(1-Y^2).
\]
Thus, with \(e_t=(\cos t,-\sin t)\) on the \((\chi,\theta)\) plane, \(e_\beta\cdot\nabla\alpha=f_\beta,\ e_\alpha\cdot\nabla\beta=f_\alpha\), where \(f_\beta=g\sin\beta\cos(2\alpha)\), \(f_\alpha=g\sin\alpha\cos(2\beta)\). Unlike the tangent variables, the angle equations extend regularly across \(\cos\alpha=0\) or \(\cos\beta=0\).

In characteristic foot coordinates take \((\chi,\theta)_\xi=r e_\beta,\ (\chi,\theta)_{-\eta}=v e_\alpha\). Along \(\xi=\eta=\theta\), initialize the two angles from the true input and set \(r=\cos\alpha/\sin(\alpha-\beta),\ v=\cos\beta/\sin(\alpha-\beta)\). The advancing region has \(\xi\ge\eta\). With \(\Delta=\alpha-\beta\), the mixed-coordinate compatibility gives
\[
 \alpha_\xi=r f_\beta,\quad \beta_{-\eta}=v f_\alpha,\quad
 r_{-\eta}=rv g V_*,\quad v_\xi=rv g W_* ,
\]
\[
 V_*=2\sin\alpha\cos\Delta\sin(\alpha+\beta)+\cos\alpha\cos(2\alpha),\quad
 W_*=2\sin\beta\cos\Delta\sin(\alpha+\beta)+\cos\beta\cos(2\beta).
\]
Indeed, \(gV_*=(f_\alpha\cos\Delta-f_\beta)/\sin\Delta\) and \(gW_*=(f_\alpha-f_\beta\cos\Delta)/\sin\Delta\), and the trigonometric formulas cancel these denominators. The closed coordinate one-forms recover the same real \(\chi,\theta\) on the whole characteristic strip. In particular \(\chi_\xi=r\cos\beta,\ \chi_{-\eta}=v\cos\alpha\). The inverse shape formulas on it are
\[
 Q={2q_r\cos\alpha\cos\beta\over\sin\Delta},\qquad
 P={\kappa\sin(\alpha+\beta)\over\sin\Delta},\qquad
 S={2q_r c^2\sin\alpha\sin\beta\over\sin\Delta}.
\]
They satisfy Gauss identically and extend the Codazzi identities by smooth substitution. One may check the latter on the open angle-coordinate sets where both cosines are nonzero by the preceding computation; as identities in the angles and their characteristic derivatives their numerator identities extend to every \(\sin\Delta\ne0\). No assertion that \(P^2-\kappa^2\) may be divided by zero is used.

## Validated characteristic cells

The small JavaScript input generator reads the R436 source with its checked SHA-256, evaluates the thirteenth Chebyshev row expansion at the exact \(t_*\), and rounds its 289 complex coefficients towards zero in units \(2^{-62}\). Specifically the last slab has normalized coordinate \((4000t_*-121)/11\), and \(T_j(n/d)d^j\) is computed by an integer two-term recurrence. A Fourier component loses less than one integer unit in each coordinate. The sum of all such errors is below \(600\,2^{-62}\). The R436 theorem already encloses the actual full \(A\) within \(10^{-5}\) of its slab polynomial, and \(B(\theta)=-A(-\theta)\). The fixed slice digest is `218855c38e03444bcce864afb0e2d0a453f73d05ec39310cc63757fe11d733a6`.

On 65536 uniform fine cells in \(\phi=4\theta\), the reused dyadic integer Fourier kernel encloses the slice value and its first derivative at each left endpoint. A coefficient sum bounds its second derivative everywhere. Taylor expansion across the *entire* fine cell uses length at most \(7/65536\); the generator adds \(1/99000+600\,2^{-62}\) to cover the inherited solution and slice-rounding errors. The 4096 nonuniform characteristic mesh intervals are unions of consecutive fine cells. Approximate curvature selects their integer endpoints; the actual node is exactly \(\theta_i=\pi j_i/(2\cdot65536)\). Consequently the proof needs no inverse of a numerically fitted coordinate change. Both true \(A,B\) are enclosed throughout every initial material interval. The file of integer boxes has SHA-256 `5ccc0b48089e51847db8ba14eb60758e0f042c13080361fde83f9e360e136c1e`.

In each initial box let \(d_A=\sqrt{A^2+c_0^2},\ d_B=\sqrt{B^2+c_0^2}\). Initialize \((\sin\alpha,\cos\alpha)=(A,c_0)/d_A\), \((\sin\beta,\cos\beta)=(B,c_0)/d_B\), \(r=d_B/(A-B),v=d_A/(A-B)\). This acts on the true R436 intervals, so the arctangent and true initial error are paid directly. The C++ verifier propagates the sine and cosine pairs by differentiating the angle equations. It uses signed dyadic intervals in units \(2^{-40}\), 128-bit multiplication, outward division, checked square-root endpoints and outward rounding. Values used to select nonuniform nodes and decimal output are excluded from the interval induction. On the verified \(|\chi|\le .3\) boxes, the degree-seven sine and degree-eight cosine Taylor formulas have their errors covered by \(256\,2^{-40}\). In the source \(g=xy/(1+x^2)\).

The degree-zero cells are triangles above \(\xi=\eta\). At level \(l\ge1\) a rectangle uses \(\eta\in[\theta_j,\theta_{j+1}]\), \(\xi\in[\theta_{j+l},\theta_{j+l+1}]\), with periodic node translation. It takes the true enclosures of \((\sin\alpha,\cos\alpha,v,\chi)\) from the left edge and \((\sin\beta,\cos\beta,r,\chi)\) from the upper edge. For each transported component, a candidate whole-cell box is tested by adding its source interval times \([0,h_\xi]\) or \([0,h_\eta]\) to the entering enclosure. A whole-cell box is accepted only when this inclusion holds; sine and cosine are intersected with \([-1,1]\), which their exact rotation equations preserve. On a full outgoing edge the appropriate increment has its exact positive step, enclosed outward; diagonal triangles use the interval from zero to the step. The two compatible integrations for \(\chi\) may be intersected. This induction encloses every point of each cell. Local existence and uniqueness follow from the integral equations for two sets of semilinear characteristic transports, for example by successive approximation on sufficiently short subrectangles in each bounded source box. Boundedness across the verified compact strip permits continuation. Smooth initial data give smooth solutions there by differentiating the integral equations.

The final outer staircase at level \(288\) has \(\chi>.0300432\) on **both** kinds of edge; the initial circle has \(\chi=0\). Throughout the filled periodic strip \(\sin\Delta>.085\), and both scale factors remain positive by their scalar equations. Thus the physical coordinate map is a local diffeomorphism. It is equivariant under translation of both foot labels by \(\pi/2\), which translates physical \(\theta\) by \(\pi/2\). It covers the entire cylinder \(0<\chi\le T\) once: for any interior point between these two boundaries the boundary degree is one, and every preimage has the same nonzero local degree. Compactness rules out escape within this range. The argument uses the true map and does not substitute a finite angular sampling. Smoothness extends down to the original initial circle.

For every physical \(0\le\chi\le T\), the verified bounds are
\[
 Q>-.015,\qquad S^+<.304,\qquad |S|<4.196,\qquad |P|<1.418,\qquad k_*<4.30 .
\]
For \(k_*\) the verifier uses the shape trace and the everywhere negative determinant, namely \(2wk_*=|Q+S|+\sqrt{(Q+S)^2+4\kappa^2}\). The interval scan finds a full physical preimage box below \(T\) with \(Q<-.00174\). More importantly, the source also follows consecutive rectangles along a *fixed* characteristic foot on which the uniform upper bound \(Q<-.001\) holds. An entering edge on that chain has \(\chi<T\); an outgoing edge has \(\chi>T\). Continuity gives the same strict negative sign on the exact circle \(\chi=T\). At a reflection meridian \(P=0\), so the strictly negative Gauss product prevents \(Q\) from crossing zero on that meridian. Its initial sign is positive. This gives a genuinely sign-changing final trace.

## Reconstruction, embeddedness and normal balls

The Gauss–Weingarten frame with this shape reconstructs the immersion from the actual incoming position and frame. The two compatibility equations are exactly Gauss and Codazzi. Angular monodromy and translational closure agree with their incoming values, since starting one material period later gives the same initial frame and position and the full coefficient fields are periodic. The quarter rotations and mirror meridians extend by uniqueness. The limiting immersion matches the initial \(C^2\) jet. For the actual R435 gripped donor, shrink its true hole and the two fixed transition widths if necessary: the R436 incoming full data at \(t_*\) converge to these nominal values, and one starts its hyperboloid using its *own* \(w_0,u_0\) and \(\kappa=.39\). The semilinear integral equations on this fixed compact strip depend continuously on those initial data and constants. The strict coverage, negative sign and geometric bounds persist with an arbitrarily small loss. Compact subintervals and the strict witness chain allow the same upper endpoint \(T\). The existing open grip is part of this construction.

Let \(U_z,V_z,n=N_z\) be vertical components. The actual old entrance has \(U_z>.55,\ |V_z|<.327,\ n>.3941\) by R436 and R443. The meridian frame equations are \(\partial_\tau U_z=S n,\ \partial_\tau V_z=P n,\ \partial_\tau n=-S U_z-P V_z\). On the added band \(U_z>.55-.070(4.196)>.256,\ |V_z|<.327+.070(1.418)<.427\). While \(U_z>0\),
\[
 n>.3941-.070(.304+1.418\cdot .427)>.330.
\]
The numerator of the horizontal tangent's turning rate along the material parallel is \(u n+Q U_z>.54(.330)-.015>0\). Each parallel has the same turning number one as the old rim, hence its horizontal projection is a simple strictly convex curve. Positive \(n\) gives outward normal motion in the projected plane and nesting of all such curves. Together with the old disk this yields a single embedded graph on a strictly convex planar domain, even though the angular normal curvature has both signs near its outer boundary.

Old–old ordered pairs use R443. Chords at least \(.240\) are immediate for radius \(.120\). The projected straight segment of a shorter chord lifts to a path of length less than \(.240/.330\). The compact disk has an intrinsic minimizer, and its strictly convex outer boundary \(u/w>0\) keeps this geodesic in the interior apart from possible endpoints. A pair with a new point has one endpoint above height \(1.37\), by R436 and \(U_z>0\) on the extension; the other lies above \(1.13\). A route through the old positive cut, whose height is below \(.627\), would have length greater than \(1.24\); the minimizer therefore stays on the old exterior shoulder, negative layer and new controlled band. There \(k_*<4.30\) for the actual chosen donor. Since \(4.30(.240/.330)<\pi\) and \(4.30(.120)<1\), the R437 short-geodesic normal-ball lemma proves the claimed ordered inequality on the entire extended disk. This does not transport the old radius \(.1722\) to all new pairs.

The sources are [the exact physical-angle input enclosure](2026-12-06-e68bc6c3-amplitude-asymptotic-characteristic-input.mjs) and [the characteristic cell verifier](2026-12-06-e68bc6c3-amplitude-asymptotic-characteristic-cells.cpp). Their normal commands from this notes directory use a disposable input file and binary.

```sh
node 2026-12-06-e68bc6c3-amplitude-asymptotic-characteristic-input.mjs 4096 65536 /tmp/characteristic-boxes.dat
g++ -std=c++20 -O2 2026-12-06-e68bc6c3-amplitude-asymptotic-characteristic-cells.cpp -o /tmp/characteristic-cells
/tmp/characteristic-cells /tmp/characteristic-boxes.dat 375
```

The C++ final line has level \(288\), upper-sheet width range \([.0300432,.0586942]\) as printed, minimum separation \(.0854623\), curvature upper \(4.29738\), terminal crossing flag \(1\), \(Q\) lower \(-.0146822\), \(S^+\) upper \(.303464\), \(|P|\) upper \(1.41796\), and \(|S|\) upper \(4.19508\). The code tests strict comparisons in dyadic arithmetic. The new trace does not supply the required full solution joining it to the R448 waist.