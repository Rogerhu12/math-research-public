# Harmonic energies of the complete smaller saddle and a length bound for new transverse sections

Use the [closed smaller receiver](R940-all-smooth-core-balls-and-both-edge-fans-against-the-lower-solid-close-for-the-smaller-saddle.md), including the actual marked Enneper radius \(q=.8352\), height \(H=2.0048\), and stationary flat aperture \(a=.9416\). Its [five finite spatial junctions](../scripts/r940_sew_the_five_actual_spatial_junctions_of_the_smaller_enneper_lobe_under_its_strict_diameter_and_reach_budget.py) give an actual stationary trial for the entire annulus between these two circles. The data below concern physical boundary markings. All interior material charts may change.

## One annular response with physical material on the hard disk

For the induced metric \(I\), let \(E(f)\) be its harmonic Dirichlet energy with trace \(f(u)\) on the original Enneper rim and zero on the stationary aperture. The circumference coordinate \(u\) is the actual Enneper material angle. If some registration of the rotated upper lobe and fixed lower socket gives metrics in \([(1-\epsilon)g,(1+\epsilon)g]\) for a common \(g\), then for the phase \(t\),
\[
 \frac{E(f\circ R_t)}{E(f)}\le \frac{1+\epsilon}{1-\epsilon}.
\]
Indeed each frame's conductivity density \(\sqrt{\det I}\,I^{-1}\) differs from that of \(g\) by a factor in \([1/k,k]\), \(k=\sqrt{(1+\epsilon)/(1-\epsilon)}\). Minimize each energy over all extensions and apply the two bounds in succession. The opposite registration convention exchanges \(t\) with \(-t\); at a quarter turn the physical annulus has half-turn symmetry. The same estimate applies to any interior material diffeomorphism respecting these boundary traces. If the initial physical metric itself is redesigned into an exactly phase-invariant one, with pointwise maximum dilatation \(K=\sup\sqrt{\lambda_{\max}/\lambda_{\min}}\) relative to \(I\), the upper bound on the old energy ratio is \(K^2\). Arbitrary positive pointwise scalar multiples of a metric preserve its full response. This identifies a required change in the marked conformal geometry.

The [whole-annulus source](../scripts/r940_measure_the_two_rim_dirichlet_response_of_the_complete_smaller_smooth_saddle_with_primal_and_stream_function_trials.py) restores the actual five physical junctions and the selected widths from run 47645421587. Write \(A=\sqrt{\det I}\,I^{-1}\) in each (radial, angular) material chart. Trial Dirichlet potentials interpolate linearly between radial stations and use the unsampled trigonometric functions \(1,\cos(mu),\sin(mu)\). Their boundary traces are exact. Periodic stream functions in the same continuous space, with an unrestricted extra term \(c u\), supply the flux \(j=(\psi_u+c,-\psi_x)\). The two traces of the tangential derivative of a continuous stream function agree across a radial interface, so this is a divergence-free flux on the entire annulus. Thus
\[
 2\int_{\partial M} f\,j\cdot n-\int_M j^\top A^{-1}j
 \ \le\ E(f)\ \le\ \int_M dh^\top A\,dh
\]
for every such pair of trial fields. The dual energy integral is the same stiffness form for \(\psi+cu\) since \(\det A=1\). Solving the two complete linear systems gives symmetric trial matrices \(L,U\) on the specified Fourier traces. The selected test maximizes \(f^\top R_t^\top L R_t f/(f^\top U f)\). Both inequalities are exact for the corresponding continuum integrals. The following integrals used numerical quadrature; the reported values retain that qualification.

| Angular modes | Radial cells | True physical integration points | Largest tested lower/upper ratio, at \(\pi/2\) | Corresponding relative discrepancy |
|---:|---:|---:|---:|---:|
| 5 | 71 | 18,639 | 3.17969615394755 | .521496317833754 |
| 8 | 111 | 54,236 | 3.39639492248694 | .545081814699976 |
| Fixed five-mode test evaluated on the independent eight-mode grid | 111 | 54,236 | 3.38920974148138 | .544337109001998 |

The corresponding fine-grid required dilatation estimate is \(1.8429\). The largest high/low energy ratio on this finite trial space is \(1.75655\), so these computations leave a sizeable variational gap. The largest assembled primal and stream linear residuals on the fine system were \(8.74\,10^{-11}\) and \(1.31\,10^{-10}\). The independent integrations used 57 and 91 shifted angular nodes, third and fourth order radial Gauss rules, and explicitly split the physical sewing clocks and actual quarter-roll knees. The available strict displacement/reach certificates and the independent hard-distance obstruction have their own proofs. This energy measurement supplies a second diagnosis and a scale-free target for spatial redesign.

Run **47646340389**, job **146072051258**, source commit **7c42302a2620b9682376e0d4bad3f1a6282ec6f5**, blob **7d6159ae1dee31db6e19d52a3f0d800cd82b531a**. Artifact **15986785062**, 10,102,312 bytes, SHA-256 **0db4651c430e035358bd6128dc141fdde93a6294c046f9423845bd39be4d77ed**. The two matrix files retain their radial grids, full primal and stream coefficient arrays and the extremal boundary traces. In **fine.npz**, reshape \(\mathrm{primal}[:,0]\) into (112,17) to read the harmonic potential with upper trace one and lower trace zero. Angular indices run \(1,\cos u,\ldots,\cos8u,\sin u,\ldots,\sin8u\). Native \(x\)-derivatives are one-sided at the piecewise linear trial nodes. Each **fine-actual-piece-\(i\).npz** stores the integration point coordinates, cell ranges, weights, true Cartesian six-jets and the complete conductivity for that piece, \(i=1,\ldots,5\). These also suffice to differentiate both trial energies under a new finite-dimensional spatial deformation without solving for an additional physical chart.

## A hard test for redesigned starting surfaces

The initial free surface may instead change arbitrarily. Keep the two hard pieces and their prescribed terminal relative pose. Set \(A=q^2,\ x=q-q^3/3,\ v_0=(1-q^2)/(1+q^2),\ s_0=2q/(1+q^2)\). For any proposed closed solution put \(r=D_0/10\). In fact \(r>.43\) already follows from one strong upper mark and one true lower point. At \((x,0,H+A)\), one of the two closed radius-\(r\) tangent balls is on the bounded side and lies in the convex hull of the closed surface. The true flat bottom contains \((-\ell,0,-2g-e)\), since its footprint contains the radius-\(\ell\) disk. With \(d=x+\ell,\ Z=H+A+2g+e\), this implies
\[
 9r\ge \min_{\sigma=\pm1}\sqrt{(d-\sigma r s_0)^2+(Z+\sigma r v_0)^2}.
\]
The square on the right is \(d^2+Z^2+r^2-2r|d s_0-Zv_0|\). Inserting \(r_s\le g\le r_s+.0001\) gives \(d>1.5835,\ Z>3.6428,\ |d s_0-Zv_0|<.911\). If \(r\le.43\), the square exceeds \(1.5835^2+3.6428^2-.86(.911)>3.87^2\), a contradiction. This argument allows either choice of the interior normal at the upper mark.

Suppose the vertical plane of the positive weak axis has a regular connected intersection arc from its actual upper hard label to the corresponding actual positive aperture point. Use the **signed horizontal coordinate in this plane**, and follow the arc from the upper mark outward through its known hard limiting tangent, arriving at the aperture with tangent pointing radially outward along the true open flat. The signed horizontal increment is \(a-x\). If the true unit surface normal makes an angle with the plane such that its component perpendicular to the plane has absolute value at most \(m<1\) on this arc, its unsigned plane curvature is at most \(1/b\), for \(b=r\sqrt{1-m^2}\). This follows by taking the normal component of the plane acceleration. No material symmetry or geodesic assumption on the intersection is needed.

Let \(u_+\) be the total upward vertical travel of this directed arc. Its total vertical variation is \(V=H-A+2u_+\). With \(l\) its arclength, \(h(l)=\int_0^l |z'(\ell)|d\ell\), and \(v\) its signed horizontal component of unit tangent, the tangent-angle equation gives \(|v'|\le |z'|/b\), including at horizontal tangencies. Its two end values are \(v_0\) and \(1\). Therefore
\[
 v(l)\ \ge\ \max\{v_0-h(l)/b,\ 1-(V-h(l))/b\}.
\]
Use any smaller \(b\) as well. When \(v_*=(1+v_0-V/b)/2>-1\), a horizontal segment can contribute only with \(v=1\). The identity \((1-v)dl=\sqrt{(1-v)/(1+v)}\,dh\), integrated against the two affine bounds, gives
\[
 L\le a-x+b\{F(v_0)+F(1)-2F(v_*)\},
 \qquad F(v)=\arcsin v+\sqrt{1-v^2}.
\]
Feasible endpoint values imply \(V\ge b(1-v_0)\), placing the intersection of the two affine bounds in the integration interval. This estimate allows multiple vertical turning points.

For example, \(m\le.2,\ u_+\le.0125\) imply \(b\ge.43\sqrt{.96}>.421\). Use \(b=.421,\ V<1.3323,\ .178<v_0<.179\), giving \(v_*>-.995\). On this range \(F(v_0)<1.181\), while \(F(-.995)>-\pi/2+.1+.099\), the latter from \(\cos(.1)> .995\). Consequently \(L<2.616\). The true terminal chord of these two prescribed marks is \(\sqrt{(a-x)^2+(H+A)^2}>2.719\). Even at \(10^{-6}\) tolerance transport of the initial path can multiply its length by at most \(\sqrt{(1+10^{-6})/(1-10^{-6})}\). These two bounds exclude such an initial arc, including all exactly mirror-symmetric height-monotone profiles. A new starting shape retaining these end poses must avoid the stated section bounds or the very existence of this connecting transverse arc. Allowing substantial out-of-plane normals, vertical backtracking, or a new terminal hard pose changes the corresponding physical input.

## The complete physical harmonic clock and the motion of each response bound

Let \(h\) denote the primal trial for the selected input trace, \(\psi+cu\) the stream trial for its rotated trace, \(A_h\) the primal upper energy, and \(R=L(\mathrm{rotated})/A_h\). For a scalar trial \(a\), write \(g_a=\nabla_\Sigma a\), and \(P_T=I-N\otimes N\) for the tangent projector. Under an ambient displacement \(V\), the derivative of its integrated energy with the material trial held fixed is
\[
 \int_\Sigma M_a:DV\,dA,\qquad
 M_a=|g_a|^2 P_T-2g_a\otimes g_a .
\]
Both trial fields here are at stationary points of their assembled linear variational problems. The dual optimum differentiates with a minus sign in front of its quadratic term; the material boundary pairing is fixed. For a fixed extremal trace the derivative of the quotient has the ambient tensor
\[
 T=-\frac{M_{\psi+cu}+R\,M_h}{A_h}.
\]
The density is tangential, symmetric and trace-free. If \(V=fN\), and the shape operator uses \(b_{ij}=N\cdot X_{ij}\), the signed normal density is \(-T:S\). This statement also applies to the fixed extremal trace without any simplicity assumption on the top generalized eigenvalue. The quantity differentiated here is the specific finite lower/upper quotient.

The [physical-field reader](../scripts/r940_recover_conformal_response_stresses_and_the_true_physical_harmonic_clock_from_the_saved_smaller_lobe.py) uses only the retained physical and variational arrays. At all 18,639 and 54,236 actual points it recovers the constant upper-one/lower-zero harmonic trial in native six-jet form, its true Cartesian tangential gradient, and its covariant Hessian on each open radial trial cell. In particular \(\nabla^2_{ij}\sigma=\sigma_{ij}-\nabla_\Sigma\sigma\cdot X_{ij}\). Across a radial finite-element knot the two traces of the radial gradient may differ. A smooth material clock for a subsequent coordinate construction still needs its own regularization and checks.

| Physical piece in the fine solution | Range of \(\lvert\nabla_\Sigma\sigma\rvert\) | Integral of the signed normal response | Integral of its absolute value |
|---|---:|---:|---:|
| Upper fan | .01878–2.15540 | −.73882 | 2.32746 |
| Curtain | .01733–4.54414 | −1.21863 | 1.40408 |
| Lower fan | .02016–6.94992 | −4.55742 | 5.33053 |
| Floor | .10424–1.80484 | −.85503 | 1.33681 |
| Reflected neck and exit | .23226–1.86179 | −.00143 | .19555 |

The strongest integrated load is on the lower fan; on the coarse grid its absolute integral is 5.26959. Individual maxima are substantially more sensitive to the grid, 94.02 on the coarse and 47.27 on the fine grid in this piece. Independent direct integration recovered the two original fine energies as 1.707456579498 and 5.799196856960. With \(b(z)=\sin^4(\pi z/1.30)\) on \(0<z<1.30\) and zero elsewhere, the fine trial ratio derivatives are \(-.93702\) for \(b(x,y,0)\), \(-.67683\) for \(b(x,-y,0)\), and \(+.33132\) for \(b(x^2-y^2)e_z\). The azimuthal field \(b(-y,x,0)\) gives \(+.00040225\); its coarse value was \(+.00484323\). For all nine physical trial directions, the sum of absolute piecewise discrepancies against central finite differences of the same admissible energies did not exceed \(2.04\,10^{-10}\) on the fine grid. These differential measurements do not supply a finite deformation passing the terminal distance or tube constraints.

Run **47647755763**, job **146076520022**, source **ba4fed54b7166c29584f6549cffd14ddd71eaf9e**. Artifact **15987136551**, 10,991,427 bytes, SHA-256 **f566da3e0fce6d8cc98d9f8931388304e468d6a189402c66c075e0b3a28b06c0**, contains ten pointwise complete physical field tables, with native and Cartesian clock data, both response covectors, the ambient tensor and signed normal density, and the actual integration weights. No new surface point or PDE solution was needed.
