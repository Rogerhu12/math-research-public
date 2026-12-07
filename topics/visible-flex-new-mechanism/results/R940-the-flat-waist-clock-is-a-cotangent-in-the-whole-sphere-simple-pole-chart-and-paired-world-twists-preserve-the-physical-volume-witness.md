# The static waist clock in one meromorphic chart and finite changes that preserve the moving-panel witness

## A necessary and sufficient static registration

Let $M$ be an oriented smooth sphere with an embedded open flat cylinder of unit periodic arclength $s\pmod P$ and axial distance $v$. Use the complex coordinate $z=s+iv$ measured from a fixed interior point of that cylinder. Solve the [whole-sphere simple-pole problem](R940-six-world-coordinate-waves-give-a-finite-physical-descent-test-for-the-whole-spherical-area-functional.md) for $W=1/z+C$ near that point, normalized to have residue one. An arbitrary additive complex constant is immaterial.

If the unit-speed $s$-shift on this waist extends to a continuous group of isometries of the complete material metric, it becomes a holomorphic circle action in the $W$ coordinate. Its generator has the form $V(W)=a+bW+cW^2$; this follows by testing a holomorphic vector field in the chart at infinity. On the waist $\partial_s W=V(W)$. In the Laurent expansion $W=z^{-1}+c_0+c_1z+O(z^2)$ the first three powers determine the entire generator,
$$
 V(W)=-(W-c_0)^2+3c_1 .
$$
A real periodic translation of primitive period $P$ now forces
$$
 c_1=-\pi^2/(3P^2),\qquad
 W=c_0+(\pi/P)\cot(\pi z/P)
$$
on the full connected hard waist. Indeed the local solution with a unit simple pole is $c_0+k\cot(kz)$ with $k^2=-3c_1$, or $c_0+1/z$ if $c_1=0$. The latter is nonperiodic. The former can have real period $P$ only with $kP$ a nonzero real integral multiple of $\pi$. Any multiple of magnitude exceeding one gives a smaller period, inconsistent with injectivity of the global meromorphic coordinate on the actual circle. The sign of $k$ does not change the formula.

Conversely take $k=\pi/P$ and suppose the full hard trace has the cotangent form. In the coordinate
$$
 w=\frac{W-c_0+ik}{W-c_0-ik}
$$
one has $w=e^{2\pi iz/P}$ on that waist. The whole metric is conformal to the round sphere in this chart. The fixed complete metric extends the prescribed unit arclength clock precisely when its area measure in $w$ is invariant under the rotations $w\mapsto e^{i\alpha}w$. All its nonaxisymmetric spherical harmonic moments then vanish, and their vanishing suffices for this invariance. The cotangent identity tests the particular hard generator, not merely existence of some intrinsic circle action somewhere on the sphere. It leaves only an additive constant to fit before evaluating the full registered density.

## A single static physical objective without a fitted axis or a separate hard penalty

For the centrally symmetric carrier with the two vertical mirror planes, let $p_N,p_S$ be the actual northern and southern fixed poles of the half-turn about the $y$ axis. A nonidentity orientation-preserving conformal involution of the sphere has exactly two fixed points, as is immediate from its Möbius formula. The given real half-turn fixes both designated poles. In the wanted complete circle action the arclength half-period agrees with this half-turn throughout the hard flat open cylinder. An isometry of a connected surface is determined by one point and its differential, so the two transformations agree globally. Both fixed poles of the whole circle action are therefore exactly $p_N,p_S$.

Start with any degree-one meromorphic chart $W$. Send those two points to zero and infinity by $w=A(W-W_N)/(W-W_S)$. Central inversion interchanges them and induces a fixed-point-free antiholomorphic involution. In the $w$ chart it has the form $a/\bar w$. The order-two condition makes $a$ real, and the absence of fixed points makes it strictly negative. Choose $|A|$ so that $a=-1$. The remaining angle is fixed by assigning the simple-pole material point positive real $w$; it does not change the objective. Each vertical mirror fixes both poles and acts by $w\mapsto e^{i\vartheta}\bar w$. Thus the full physical reflection group acts by genuine round spherical isometries preserving or interchanging the two axis poles at every symmetric physical shape.

Consider only the true physical area moments with $m\ne0$ in this single chart, all degrees assigned strictly positive superexponentially decaying weights that are constant within degree. A genuine compatible circle action gives zero defect in this chart because every Möbius transformation fixing both axis poles has the form $w\mapsto c w$, and a compact circle subgroup has $|c|=1$. Conversely, zero defect makes the entire physical metric rotational in this chart, since it is already conformal and its area measure is rotation-invariant. The generator of the resulting Killing field on the hard flat universal cover has the Euclidean form $A+B(-v,s)$. Periodicity in $s$ forces $B=0$. Write the constant field $a\partial_s+b\partial_v$. If $b\ne0$, sweep a fixed hard waist circle by the full periodic isometry flow. The resulting map from a compact two-torus into the sphere is a local diffeomorphism everywhere, because along every swept orbit the two initially independent derivative vectors stay independent under the differential of an isometry. Compactness would make it a covering of the entire sphere, which is impossible. The remaining constant $a$ cannot be zero, since an isometry which fixes an open set pointwise is globally the identity. Reversing or scaling the flow parameter gives the exact required material $s$ clock globally. This argument recovers the hard motion directly from zero whole area defect. The cotangent formula above is an additional diagnostic at nonzero defect.

The associated potential has zero angular mean on every latitude and is real analytic. If a punctured physical neighborhood of $p_N$ is free, its normalized image contains a complete open annulus of sufficiently small $|w|$. The conformal trace of the physical shape derivative is twice this angular potential, since pure conformal metric changes preserve the normalized map and the two pole values. The whole-sphere Beltrami estimate and the six-wave test apply away from these finitely many normalizing points. At positive defect the angular potential must be negative on some open subset of the free annulus: nonnegativity on every circle there would force zero by the mean, followed by analytic continuation. Away from the finite mirror loci, choose disjoint supports about its full reflection orbit and sum the conjugate real displacement fields. The images of those supports have the same signed pressure by round invariance. Disjoint supports give the same negative isotropic second variation while preserving the physical mirrors and the pole jets. Thus a genuine local minimum with this complete free variational space and strict physical room has zero static objective. Existence of such a minimum with the required regularity and tube, or convergence to zero of a concrete sequence with geometric slack, still has to be proved.

## Releasing endpoint shapes without losing the actual inertia witness

Suppose the bare carrier encloses a centrally symmetric solid centered at the origin. Let a ball with center $c$ and its reflected mate both avoid the retained hard tube. Choose $b=c/|c|$ and a compact smooth function of squared distance $\beta$ supported on the ball radius. Define
$$
 q(x)=\beta(|x-c|^2)+\beta(|x+c|^2),\qquad
 \Psi_\epsilon(x)=R_{b,\epsilon q(x)}x .
$$
This is a smooth genuine ambient diffeomorphism, inverse $\Psi_{-\epsilon}$. Its angle is constant on each orbit of rotations about $b$, since both $|x|$ and $b\cdot x$ are constant. In cylindrical coordinates the transformation changes only the azimuth, by a function of radius and height, so its volume Jacobian is one. It preserves $|x|$ pointwise and commutes with central inversion. The complete bare body's volume, centroid zero, and integral of $|x|^2$ are exactly the same before and after the change. The protected panel and its rigid removed volume at every time are untouched. In the identity
$$
 I(\Omega\setminus E_t)
 = I(\Omega)-I(E_t)-\frac{M m}{M-m}|e_t-c_\Omega|^2
$$
all bare-shape inputs therefore stay fixed even when these paired twists change the actual soft surface at the endpoint. One can use different twists at different times and compose several of them. An unconstrained interior-time deformation can be cut off away from the two endpoint-near phases with the unmarked inertia witness.

These exact ambient transformations permit endpoint area-density directions without fixing the whole initial and terminal shape. Their actual principal curvatures, normal tube and orientation must be checked at the changed shapes. Finitely many such twists are a particular set of realizable search directions, and their availability alone does not imply that the whole-metric residual can be brought to zero.