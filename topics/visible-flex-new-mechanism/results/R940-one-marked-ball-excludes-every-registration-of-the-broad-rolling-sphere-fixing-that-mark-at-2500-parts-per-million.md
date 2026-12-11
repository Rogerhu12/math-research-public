# A single marked ball detects the positive cap at 2500 parts per million

On the [complete equal-area rolling sphere with the broad through-going saddle](R940-a-broader-common-saddle-on-a-closed-rolling-sphere-exports-a-nonzero-normal-displacement-into-the-actual-positive-cap-in-every-phase.md), any identification of the two endpoints carrying the material point \(p=(-2,25/8)\) to its prescribed counterpart requires common-metric error **greater than \(0.0025\)**. Both signed displacements, the local saddle metric, and the closed tube of that sphere keep their earlier bounds. The obstruction only uses the initial ball and an exposed terminal disk. Changes supported beyond both measured neighborhoods, including corrections on negative axial normals, cannot repair the discrepancy while their boundaries stay outside the measured balls.

### Two area bounds

Write \(R=1.30\), \(A=.99978\), \(B=1.00022\), and \(k=\sqrt{(1+\epsilon)/(1-\epsilon)}\). A common metric with relative error \(\epsilon\) makes the endpoint identification \(k\)-bilipschitz. In particular the image of the terminal intrinsic \(R\)-ball about the marked point lies in the initial \(kR\)-ball, with at least \(1/k^2\) times its terminal area.

At the terminal phase the developed center is \(R_{.86}p\). Its transverse coordinate is between \(-3.674\) and \(-3.673\). The entire Euclidean disk of radius 1.31 there is on one straight exposed face. The kernel sphere and lateral-plane inequalities hold on the entire circumscribing rectangle by convexity and the four corner checks. The eight initial curvature cells are zero. The two planar dent shadows miss the disk, and the broad northern saddle is disjoint in transverse coordinate, with its usual unique tubular projection. The annular height has derivative below \(1.3391\,10^{-9}\). The support corrections vanish on the almost horizontal normals of this face. Length factors between \(A\) and \(B\) therefore suffice. The developed disk of radius \(R/B\) maps inside the intrinsic ball. Its transported area is at least \(\pi R^2(A/B)^2/k^2\).

For the initial endpoint compare to the stationary convex parallel \(M=\partial(K+.90\,\mathbb B)\) before graph and support changes. For \(\epsilon=.0025\), \(kR<1.309\). Until an initial path of that length leaves its ball its axial coordinate exceeds \(3.125-1.309\). This is above both actual dent shadows. The southern support is absent throughout the ball: until first approaching its support the position is still on the original positive axial side, whose convex normal has nonnegative axial component by reflection; the transverse shear, annular displacement and the northern change alter the normal by less than .001. The old symmetric area correction preserves the normal. Equivalently its support boundary for the southern change is already farther away than the path can reach. The static shear, the tiny front, the symmetric normal-area correction and the northern continuation have length factors whose product lies within \([A,B]\). Use respectively \(81\,2^{-24}\), \(1.3391\,10^{-9}\), \(9.0475\,10^{-11}\|\nabla^2g_N+g_N I\|/.90\), and .000161539 as their individual relative deviations. The earlier support-Hessian estimate for \(g_N\) and these products are enclosed by the script. The mark is in the prescribed polygon and is unchanged by every correction. Hence the initial ball area is at most \(B^2 |B_M(p,kR/A)|\).

The convex parallel has principal curvatures in \([0,1/.90]\), and injectivity radius at least \(.90\pi\) by the conjugate-radius bound and the shortest closed-geodesic alternative with Fenchel. For \(\rho<.90\pi\), integrate the polar Jacobi equation \(J''=-K_MJ\), \(J(0)=0,J'(0)=1\), first in arclength and then in angle. This gives
\[
 |B_M(p,\rho)|=\pi\rho^2-\tfrac12\int_{B_M(p,\rho)}
                 (\rho-d_M(p,x))^2K_M(x)\,dA(x).
\]
We use \(\rho=kR/A\ge R\). Convexity allows us to retain just one explicit patch of this integral.

### The actual Gauss area on that patch

Let \(s\in[-2.145,-1.12]\) be developed arclength on the part of curvature .9995, and \(j\in[.30,.97]\) the true smooth-maximum coordinate. Put \(\nu=.00006\), \(q=10j^3-15j^4+6j^5\), \(b=-2\nu j^4(2.5-3j+j^2)\), \(a=b+2\nu j-\nu\). Use the actual inner horizontal directrix \(V(s)\), its exterior planar normal \(n\), core gauge center \(C\), sphere center \(O\), and sphere radius \(S=3.52\). The horizontal projection and positive axial coordinate of an inner-boundary point \(I\) are
\[
 I_h=C+(1+a)(V-C),\qquad I_y=\sqrt{S^2+2Sb-|I_h-O_h|^2}.
\]
They solve the defining smooth maximum. Both plane cuts are slack. The angular radial gauge of \(V-C\) is single-valued. For fixed \(s\), \(a_j=2\nu(1-q)>0\), so the patch has no repeated interior points. Lift horizontal vectors into the \(xz\) plane and define
\[
 G=q\,{n\over (V-C)\cdot n}+(1-q){I-O\over S},\qquad
 X=I+.90\,G/|G|.
\]
The positive Gauss-area density is \(\big|G\cdot(G_s\times G_j)\big|/|G|^3\). The script differentiates these expressions with \(V_s=(1-.90\cdot.9995)T\), \(n_s=.9995T\). In each cell with upper chord \(c=|X-p_{\rm world}|<1.80\), the two-foot arc bound gives \(d_M(p,X)\le1.80\arcsin(c/1.80)\). The weighted integral therefore uses the full physical sheet and needs no geodesic shooting.

Over 30,720 directed cells the patch Gauss mass exceeds .63321126950. The 27,907 positive contributions give a ball-area deficit greater than .07545584282. The necessary comparison at \(\epsilon=.0025\) would have to send terminal area **at least 5.27816449814** into initial area **at most 5.26511319069**. The strict gap exceeds .01305130746. If a replacement at both ends has differential length factors in \([1-\delta,1+\delta]\) relative to the old worlds and aims at one ppm, composition gives \((1+\delta)/(1-\delta)\sqrt{1.000001/.999999}>\sqrt{1.0025/.9975}\). Hence at least one endpoint must change that differential by more than .00124950 under any comparison keeping this mark.

[Directed source](../scripts/r940_enclose_the_positive_curvature_mass_in_one_marked_ball_of_the_full_rolling_sphere.py), [exact mark and rectangle](../computations/20261211-one-mark-positive-cap-versus-planar-terminal-ball.json), [enclosures](https://github.com/Rogerhu12/math-research-public/actions/runs/48718984773/artifacts/16488891879), ZIP SHA-256 ee20aa3343209d74d0c59eb97ee95d14465e7a5c75d2ed046dea6a6f28899bc9.

### The full complementary disk

An independent computation used the fixed material level \(\eta=.00058\), six sine/cosine pairs on its full boundary and genuine kernel footpoints to evaluate both endpoints and the intermediate phase .43. The relative endpoint Dirichlet matrix had extreme eigenvalues \([.486918,2.056962]\), \([.493381,2.029946]\), and \([.495902,2.020043]\) at boundary resolutions 96, 176, 292. These are finite element values on their respective triangle worlds. The sharp inner kernel produces isolated spatial-ray optimization errors reaching .714 on the finest mesh at the middle phase; the nearly constant spectral values do not certify the continuum. Both continuum area compensators were centered at zero in these finite energy evaluations; their permitted amplitudes and the continuous area statement are given in the previous paper.

The five genuine southern normal-support directions used polynomials in the normal multiplied by \(\psi=(-n_y-.25)_+^4\). The energy envelope derivative includes the numerical area response. All three endpoint grids selected \(-n_x\psi\); in the finest mesh its projected energy slope was \(-.00068123508\) against a two-sided physical difference of \(-.00068122574\). A single frozen smooth time ramp of terminal amplitude \(5\,10^{-6}\), with its mesh area held constant, took the upper eigenvalue from 2.02004296832 to 2.02004296492. The ball obstruction applies even if the southern change is otherwise unrestricted and the measured northern neighborhoods are kept.

[Complementary disk and physical derivative](../scripts/r940_price_the_complete_curved_complement_of_the_rolling_saddle_by_twelve_dirichlet_traces_and_true_southern_support_variations.py), [input](../computations/20261211-full-complement-traces-and-southern-shape-step-on-the-through-going-roll.json), [three meshes and frozen direction](https://github.com/Rogerhu12/math-research-public/actions/runs/48717803873/artifacts/16489280372), ZIP SHA-256 ba28338a217e8e552c725cdf823ace1a76751e330ffbde33e574c15c94d68e63.
