# An intrinsic test on two disks for the complete sphere and its prescribed circle action

Let $F$ be an actual closed embedded sphere with induced metric $h$. Assume the induced metric has at least $C^{1,\alpha}$ regularity and the embedding is $C^2$. On an open cylinder around the equator it has the registered coordinates $(s,y)$, period $P$ in $s$, and metric $ds^2+dy^2$. These hypotheses hold in particular for a smooth candidate for the bare carrier. Geometry of the inserted moving panel is checked separately. Write $\sigma=2\pi/P$. Cut at $y=0$ into the two closed topological disks $D_+$ and $D_-$. On each disk use the boundary orientation in which $s$ increases. The two disks can be oriented independently for this computation.

Solve the single complex Dirichlet problem separately on each actual disk,
$$
\Delta_h U=0,\qquad U(s,0)=e^{i\sigma s}.
$$
All interior choices of material coordinates give the same solution on the physical disk. The convex hull principle gives $|U|\le1$, by applying the real maximum principle to its projections onto all lines. Put $A=\operatorname{area}_h D$ and define
$$
 E=\frac12\int_D |dU|_h^2\,dA_h,\qquad
 M_{pq}=\frac1A\int_D U^p\overline U^{\,q}\,dA_h,\qquad p,q\ge0.
$$

**Criterion.** A registered isometric circle action on the whole sphere which acts on the open cylinder by $(s,y)\mapsto(s+t,y)$ exists if and only if on **both complete disks**
$$
 E=\pi,\qquad M_{pq}=0\quad(p\ne q).
$$
Each energy satisfies $E\ge\pi$. One bounded nonnegative functional of the physical shape can be used by adding the two energy excesses and the two series $\sum_{p\ne q}4^{-(p+q)}|M_{pq}|^2$. Truncating a series after total degree $N$ omits at most $4^{-N}((N+2)/3+1/9)$. Exact vanishing, or a convergence proof for one fixed limiting shape, matters. A finite list of small moments gives a diagnostic.

### Why the criterion is sufficient

Write $U=u+iv$. Stokes and the prescribed boundary give $\int_D du\wedge dv=\pi$. In an oriented orthonormal frame the difference between the Dirichlet energy density and $du\wedge dv$ is one half of a squared Cauchy–Riemann residual. Thus $E=\pi$ implies that $U$ is holomorphic in the complex structure of $h$. Its boundary degree is one. For every point inside the unit disk, the number of preimages counted with positive holomorphic multiplicities is one, by the argument principle. This gives a conformal diffeomorphism of the interiors, without zeros of its derivative. Its boundary derivative has tangential length $\sigma$ and conformality supplies the nonsingular normal derivative.

The normalized pushforward measure $\mu=U_*(dA_h/A)$ has a continuous positive density in the disk coordinates. The moments $M_{pq}$ are its integrals of $z^p\bar z^q$. Rotation multiplies these integrands by $e^{i(p-q)\theta}$. The stated moments vanish precisely when every rotation preserves $\mu$, since polynomials in $z$ and $\bar z$ are dense in the continuous functions on the closed disk. Conformality now makes the whole metric $b(z)|dz|^2$, and $b$ is its area density. It therefore depends only on $|z|$. Each map $U^{-1}(e^{i\sigma t}U)$ is an isometry of the disk.

On either true flat half-cylinder the coordinate $\zeta=e^{-\sigma|y|+i\sigma s}$ is holomorphic in the chosen disk orientation. There $U(\zeta)-\zeta$ is holomorphic and equals zero on the entire boundary circle. Every Laurent coefficient vanishes by integrating on concentric circles and taking the radius to one. Thus the two disk actions agree with the prescribed translation on open collars and glue to one periodic action on the actual sphere. This also gives a whole conformal coordinate without a global nonlinear registration: use $U_+$ on one hemisphere and $1/\overline{U_-}$ on the other, and use the reciprocal chart at its pole. The standard round conformal factor in each unit disk coordinate is $4/(1+|z|^2)^2$. The area density $b$ therefore gives the actual radial target factor $b(z)(1+|z|^2)^2/4$. The material equator and hard clock are preserved exactly.

### Why the criterion is necessary

A registered circle action preserves each hemisphere, its metric and area. Uniqueness for the harmonic equation with the fixed boundary gives $U(I_t x)=e^{i\sigma t}U(x)$. This already proves the moment identities. To check its energy, take one time whose ratio to $P$ is irrational. Its disk homeomorphism has a fixed point by Brouwer, in the interior because its boundary map is a nontrivial rotation. Density of its powers makes this point fixed by the entire action.

In a local isothermal parameter the action is holomorphic. There is a local holomorphic coordinate at the fixed point on which the group acts linearly by rotations. Indeed its character on the tangent is multiplication by $e^{ik\sigma t}$; averaging an initial coordinate vanishing at the point against $e^{-ik\sigma t}$ gives a coordinate with the same nonzero differential and exactly this transformation rule. The character is nontrivial: a finite-order holomorphic germ fixing the point with identity differential is the identity, by looking at its first nonzero higher Taylor term under composition. If the character were trivial, this would hold for all rational rotation times and then for all times by continuity, contrary to the prescribed boundary clock. The harmonic map $U$ has holomorphic Hopf differential $(u_z^2+v_z^2)\,dz^2$ in isothermal coordinates. Equivariance makes this quadratic differential invariant under all the local rotations. No Taylor coefficient of $z^jdz^2$ with $j\ge0$ is invariant. It vanishes near the fixed point and hence on the whole disk. The harmonic functions locally have holomorphic $U_z$ and $\overline U_z$ (the latter denotes $(\bar U)_z$); their product is the Hopf coefficient. The resulting conformal or anti-conformal orientation is fixed globally by continuation and the positive boundary degree. This gives $E=\pi$.

### Quantitative necessary tests for every permitted re-registration of a fixed shape

Suppose some metric $g$ on the same material disk admits the prescribed circle action, has the registered boundary, and satisfies $K^{-1}g\preceq h\preceq K g$, $K\ge1$. This includes a proposed isometry into standard material coordinates after pulling back the target metric with any permitted interior relabeling. In dimension two the Dirichlet energy forms $a_h,a_g$ have the same bound $K^{-1}a_g\le a_h\le K a_g$. The two eigenvalues of the coefficient of $a_h$ measured against $a_g$ are the square roots of the ratios of the two relative metric eigenvalues. The area measures have ratios in $[K^{-1},K]$ as well. In this paragraph $a$ sums the component energies and has no factor $1/2$.

The harmonic solution $U_g$ for $g$ has energy $\pi$ by necessity. The minimum principle therefore gives
$$
 \log K\ \ge\ \log(E_h/\pi).
$$
A second bound makes any one actual area moment usable at a finite tolerance. Put $w=U_h-U_g$, which is zero on the entire boundary. Harmonicity gives
$$
 a_h(w,w)=(a_g-a_h)(U_g,w).
$$
The operator norm of $a_g-a_h$ in the $a_h$ energy norm is at most $K-1$. It follows that $\|dw\|_{L^2(h)}\le(K-1)\sqrt{2\pi K}$. If $\lambda_1>0$ is the first Dirichlet eigenvalue of this physical disk, Poincaré gives $\|w\|_{L^2(h)}\le\|dw\|_{L^2(h)}/\sqrt{\lambda_1}$. The polynomial $z^p\bar z^q$ is bounded by one and has Lipschitz constant at most $p+q$ on the unit disk. Its integral for $(U_g,dA_g)$ is zero when $p\ne q$. Changing the function and then the measure proves
$$
 |M_{pq}|\ \le\ (K-1)\left(1+(p+q)\sqrt{\frac{2\pi K}{A\lambda_1}}\right)\qquad(p\ne q).
$$
For a relative spectral tolerance $\epsilon$ one may safely take $K=(1-\epsilon)^{-1}$. A certified violation excludes the given physical shape at that tolerance for every interior coordinate choice. Discrete disk energies, moments, eigenvalue estimates or omitted high modes require their own error bounds before that conclusion can be used.

The interior measure is essential. A nonradial conformal factor supported away from the seam preserves the harmonic coordinate and every massless boundary Dirichlet-to-Neumann datum of the flat disk while changing its area moments. The two separate observations together recover the entire intrinsic symmetry. These equations characterize candidates and their global distortion. They do not produce a new carrier or establish that the positive and negative hard cores can be completed. The registered cylinder, diameter, continuous normal tube, genuine rigid panel, and freezing a target for subsequent refinement retain their previous requirements. [Fixed-metric curvature formulation and regularity upgrade](R940-one-global-mean-curvature-equation-characterizes-the-frozen-metric-sphere-carrier.md) · [Panel transfer and the two quantitative endpoint tests](R940-the-moving-panel-retains-its-normal-tube-at-smaller-radii-and-its-removed-volume-detects-unmarked-change.md)

### Comparing genuinely different physical disks at two or more times

The same construction can dispense with rotational symmetry. Take an actual disk $(D_0,h_0)$ and a second one $(D_t,h_t)$ with a prescribed orientation-preserving boundary diffeomorphism $b_t$. Fix a conformal coordinate $U_0:D_0\to\mathbb D$ once, fixing its three boundary normalization points. On $D_t$ solve the harmonic Dirichlet problem with boundary value $U_0\circ b_t^{-1}$. There is an isometry $I_t:(D_0,h_0)\to(D_t,h_t)$ extending this boundary correspondence if and only if
$$
 E_t=\pi,\qquad
 \int_{D_t}U_t^p\overline U_t^{\,q}\,dA_{h_t}
 =\int_{D_0}U_0^p\overline U_0^{\,q}\,dA_{h_0}
 \quad\text{for every }p,q\ge0 .
$$
Here the masses themselves, including the $p=q=0$ area, must match. An isometry gives $U_t\circ I_t=U_0$ by harmonic uniqueness. Conversely equality in the energy bound gives a genuine conformal coordinate on $D_t$; polynomial density identifies the two unnormalized area measures. A conformal metric in one fixed complex coordinate is determined by its area measure. Thus the actual extension is the single map $I_t=U_t^{-1}\circ U_0$. The estimate in the previous section also applies to the difference of these unnormalized moments, with its right side multiplied by $A_t$. Pull back $h_0$ with a proposed boundary-registered comparison map and repeat the same proof. This tests all possible interior registrations of these two particular shapes.

There is a version using only linear boundary problems, including at time zero. Choose *any* smooth circle-valued boundary diffeomorphism at time zero and transport it with $b_t$. Solve for $U_j=(u_j^1,u_j^2)$ at each time $j=0,t$. These harmonic extensions are diffeomorphisms in the disk interior by uniformizing the domain, applying the Radó–Kneser–Choquet theorem for convex target $\mathbb D$, and using the nonvanishing interior Jacobian of a univalent harmonic map. Smooth boundary data give nonsingularity at the boundary: the radial projection of $U$ at an image point has a strict outward derivative by the Hopf boundary lemma, and the prescribed circular boundary map has nonzero tangential derivative. In this gauge the maps need not be conformal. Define one mass measure and three signed or positive energy measures on the **same** unit disk,
$$
 \mu_j=(U_j)_*dA_{h_j},\qquad
 \nu_j^{ab}=(U_j)_*
       \big(\langle du_j^a,du_j^b\rangle_{h_j}\,dA_{h_j}\big),
 \qquad 1\le a\le b\le2 .
$$
In the $\xi=U_j$ coordinates, the density of $\mu_j$ is $\sqrt{\det h_j^\xi}$ and $d\nu_j^{ab}/d\mu_j=(h_j^\xi)^{ab}$. Thus equality of the four whole measures at the two times is equivalent to a boundary-registered isometry, again given by $U_t^{-1}\circ U_0$. All their polynomial moments suffice. The mixed energy measure can have either sign. Normalizing each of $\mu_0,\mu_t$ to mass one would lose the absolute area. [Alessandrini and Nesi, *Invertible harmonic mappings, beyond Kneser*](https://arxiv.org/abs/0712.3840)

For a closed physical sphere containing two already prescribed hard patches, one can cut along a registered circle *inside* the first hard patch and retain the whole second patch inside the comparison disk. The first prescribed map must be an actual isometry on an open collar straddling the cut. The computed $I_t$ agrees with it on the overlapping collar: in inward normal geodesic coordinates the boundary value fixes the tangent and the inward unit normal, then fixes the normal geodesics. For this gluing argument assume smooth metrics, or $C^{1,1}$ metrics with the stated $C^2$ collar maps and uniqueness of the geodesic initial value problem. Across a flat cylinder the explicit identity already proved gives the conclusion directly. For the *second* prescribed patch, whose registration is not imposed by this one boundary, additionally enforce $U_t\circ B_t=U_0$ throughout its given material open set, where $B_t$ is its known intrinsic identification. This is material data; equality of its image dimensions or a collection of landmarks alone does not impose it.

A continuum energy bracket can be obtained without a pointwise inverse solve. For arbitrary smooth scalar stream functions $\psi_a$ on the actual disk, $-J\nabla\psi_a$ is divergence-free and has outward flux $\partial_s\psi_a$ in the oriented boundary arclength. Completing a square and integrating by parts gives
$
 L=\sum_{a=1}^2\left(\int_{\partial D} f_a\,d\psi_a-\frac12\int_D|d\psi_a|^2\,dA_h\right)
 \ \le\ E_t\ \le\ E_{\rm tr},
$
where $f_a$ are the prescribed boundary components and $E_{\rm tr}$ is the energy of any entire trial map with their exact traces. The Galerkin minimum by itself generally provides the upper bound. By harmonic orthogonality the gradient of the trial error has squared norm at most $2(E_{\rm tr}-L)$. If $\lambda_1$ has a certified positive lower bound, this also bounds its $L^2$ norm. A disk-valued trial therefore approximates its unnormalized $(p,q)$ moment with absolute error at most $(p+q)\sqrt{2A(E_{\rm tr}-L)/\lambda_1}$ in addition to quadrature error. Nearest-point projection of a trial into the closed unit disk preserves its boundary and does not increase its energy. Both integrations and the boundary trace must refer to the actual smooth metric. This distinction prevents a numerical overestimate of the continuum minimum from being used as a lower-bound exclusion.

The test concerns already consistent whole physical surfaces. If one starts from separate world pieces, their positions, normals and second jets still have to agree in a single pose across each physical seam. For an interval of times take the hard boundary registrations and the actual disk metrics smooth enough in space and continuous with uniform ellipticity and boundary regularity in a common atlas. For instance continuous dependence in $C^{1,\alpha}$ for metrics and in $C^{2,\alpha}$ for boundary values gives continuous $C^{2,\beta}$ Dirichlet solutions for $\beta<\alpha$ by elliptic estimates. With nondegenerate derivatives up to the boundary, the inverse maps then depend continuously in $C^2$. These hypotheses, the all-time identities and the prior geometry would supply a family for **one** initial metric. A finite set of independently chosen shapes cannot substitute for them.

The older two-boundary response test compares the Dirichlet form on a physical annulus and yields a sharp necessary inequality for distinct angular frequencies under arbitrary interior relabeling. Its massless form is conformally invariant. Here the data include the full physical interior on each side: first the energy needed to realize a *given* boundary registration in a conformal gauge, then its whole pushed-forward area, or all four measures in a nonconformal harmonic gauge. The data that make a change of numerical route informative are a complete physical disk at each compared time, uniformly controlled intrinsic metric and area quadrature, matching orientated boundary labels, explicit interior hard registrations if present, and independent control of the continuum harmonic error. Once one nonzero excess or moment difference is certified, its bound can direct changes to the physical surface. Exact existence needs the full time and refinement statements above. [The earlier full-annulus harmonic flux inequality](R940-the-two-hard-boundary-circles-of-a-complete-soft-annulus-impose-a-one-ppm-harmonic-flux-test-under-arbitrary-interior-registration.md)

### The additional boundary observation that sees the interior area

There is an exact boundary formulation of the area moments. For a real parameter $a$ near zero let $\Lambda_a$ be the full Dirichlet-to-Neumann operator for $(-\Delta_h+a)u=0$. Use the complex sesquilinear pairing and the physical boundary measure. Differentiating its quadratic energy pairing at zero gives
$$
 \left.\partial_a\langle\Lambda_a f,g\rangle\right|_{a=0}
 =\int_D u_f^0\overline{u_g^0}\,dA_h .
$$
Indeed the two terms containing derivatives of the Dirichlet solutions vanish by harmonic orthogonality because those derivatives have zero boundary values. Differentiability at zero follows directly by inverting the positive Dirichlet Laplacian on zero-boundary functions. The resulting expression needs just the usual harmonic solutions and their mass pairing over the actual interior.

Write $f_p=e^{ip\sigma s}$. Once $E=\pi$, one has $u^0_{f_p}=U^p$ for $p\ge0$ by conformality and harmonic uniqueness, so the displayed derivative equals $A M_{pq}$ at $(f_p,f_q)$. Thus the energy of the fundamental boundary data and the off-diagonal entries of this mass derivative characterize the entire registered circle action when tested on the two disks. For two arbitrary known boundary-equivalent disks in their common conformal registration, equality of the full mass derivative gives equality of their unnormalized interior measures. In a common conformal annulus one can in the same way prescribe traces of the complex coordinate powers on **both** boundary circles. Polynomials in $z,\bar z$ still determine its area measure. Establishing that common conformal registration of the annulus is a separate condition.

Even before conformality of the physical candidate is known, the raw mass matrix gives a necessary finite-tolerance test. In a registered comparison metric $g$ its $p$th mode has energy $\pi p$ and modulus at most one. As in the energy estimate above, the gradient error of its harmonic representative between the two metrics is at most $(K-1)\sqrt{2\pi p K}$ in the physical energy norm. Change each factor in the product and then its area measure. For $p,q\ge0$, $p\ne q$, this gives
$$
 \frac1A\left|\int_D u^0_{f_p}\overline{u^0_{f_q}}\,dA_h\right|
 \le (K-1)\left[1+(\sqrt p+\sqrt q)
                   \sqrt{\frac{2\pi K}{A\lambda_1}}\right].
$$
A nonradial factor equal to one near the boundary continues to leave $\Lambda_0$ unchanged. It changes this mass derivative through the physical area form. No inverse theorem for a nonzero spectral parameter is used.

### A curvature-measure check after exact conformal registration

When $E=\pi$, write $h=b(z)|dz|^2$ and denote by $k(z)\,dx\,dy$ the pushforward of the signed Gaussian curvature measure $K_h dA_h$. The conformal curvature identity is $-\Delta\log b=2k$ in distributions. The registered flat collar makes $\log b$ constant along the boundary circle. Subtracting the angular mean gives the zero-boundary Poisson equation
$$
 -\Delta w=2(k-\langle k\rangle_\theta),\qquad
 w=\log b-\langle\log b\rangle_\theta .
$$
Consequently radiality of the **curvature measure** in this fixed conformal disk coordinate is an alternative sufficient and necessary interior condition. When the density difference is bounded, comparison with $(1-|z|^2)/4$ gives
$$
 \|w\|_\infty\le \tfrac12\|k-\langle k\rangle_\theta\|_\infty .
$$
The radial metric $e^{\langle\log b\rangle_\theta}|dz|^2$ has actual logarithmic distortion $|w|$ at each point. One may instead bound the Poisson solution directly. This is an upper test in an already verified conformal chart. A small relative metric error, with no derivative control, does not imply small Gaussian curvature error.


### The sharp quadratic energy bound and positive-frequency block

The earlier inequality $E_h\le \pi K$ can be sharpened before doing any numerical work. Set $\delta=\log K$. Let $g$ be an admissible registered comparison metric as above, so that its solution $U_g$ is conformal. In a $g$-orthonormal frame, the coefficient matrix of the $h$ Dirichlet form relative to $g$ has determinant one and eigenvalues $e^\eta,e^{-\eta}$ for $|\eta|\le\delta$. The energy density of a conformal trial map is multiplied by $\cosh\eta$, the half trace of that matrix. Hence the minimum principle and the signed-area lower bound give
$$
 1\le E_h/\pi \le \cosh\delta,\qquad
 \delta\ge\operatorname{arcosh}(E_h/\pi).
$$
For $\epsilon=10^{-6}$ and $K=(1-\epsilon)^{-1}$ the maximum admissible relative excess is $\cosh(\log K)-1=(K-1)^2/(2K)<5.00001\cdot10^{-13}$. This is a continuum bound; an upper finite-element energy exceeding it does not by itself violate it.

The same estimate applies simultaneously to every holomorphic polynomial boundary signal. For finitely many $m\ge1$ put $f=\sum a_m e^{im\sigma s}$; in the comparison disk the trial map $\sum a_m U_g^m$ is holomorphic, with energy equal to its signed image area $\pi\sum m|a_m|^2$. The latter is fixed by the boundary trace even when $f$ wraps more than once or its image boundary self-intersects. For the normalized Hermitian matrix
$$
 B_{mn}=\frac{\langle\Lambda_0 e^{im\sigma s},e^{in\sigma s}\rangle}
                  {2\pi\sqrt{mn}},\qquad m,n\ge1 ,
$$
one obtains
$$
 I\preceq B\preceq \cosh(\delta)\,I .
$$
In particular $|B_{mn}|\le(\cosh\delta-1)/2$ for $m\ne n$, by subtracting the scalar midpoint before taking the operator norm. Complex modes of the same sign are essential here. General real boundary signals also combine holomorphic and anti-holomorphic parts and need not have quadratic cross-frequency errors. For arbitrary boundary-registered disk comparisons use the traces $U_0^m$ in place of $e^{im\sigma s}$.

The gradient error also improves. The Dirichlet energy of the difference of the two mode-$p$ solutions equals the energy of the comparison trial minus the physical minimum, since their traces agree. The signed-area lower bound is $\pi p$, hence
$$
 \|d(u_{h,p}-u_{g,p})\|_{L^2(h)}\le\sqrt{2\pi p(\cosh\delta-1)}.
$$
For the mass-derivative bound above, its right side can accordingly be sharpened to $(K-1)+(\sqrt p+\sqrt q)\sqrt{2\pi(\cosh\delta-1)/(A\lambda_1)}$. The measure change itself can genuinely be of first order, even for conformal perturbations.

In any certified conformal disk coordinate, let $\sum c_n e^{in\theta}$ be the actual boundary trace of the fundamental clock expressed in that coordinate. The disk Poisson series and the boundary degree respectively give $E=\pi\sum |n||c_n|^2$ and $1=\sum n|c_n|^2$. Therefore
$$
 E-\pi=2\pi\sum_{n<0}|n||c_n|^2 .
$$
A lower bound for one anti-holomorphic boundary Fourier coefficient is a lower bound for this true energy excess without subtracting two nearly equal numerical areas.

### When the otherwise free interior registration locks onto the polar hard disk

Suppose that a bare symmetric physical sphere has a half-turn $J$ in Euclidean space, acting on the fixed waist as $s\mapsto s+P/2$. If the *actual* induced metric admits the registered circle action then $I_{P/2}=J$ everywhere, since in conformal coordinates these orientation-preserving isometries are holomorphic and agree on an open set. Assume that each actual hemisphere has a single fixed point of $J$, denoted by $p$. The entire circle action commutes with $J$ and preserves that hemisphere, so $p$ is a fixed point of all its rotations. If the specified polar core is an entire round intrinsic disk centered at $p$, of model geodesic radius $a$ less than the distance to its antipode, then it is also the global open metric ball of radius $a$ about $p$. Indeed a curve leaving it must first reach its entire boundary and pay length at least $a$ within the model. The circle acts inside this disk by rotations of the polar tangent plane. The tangent-plane character is faithful, since any nontrivial kernel of a circle character contains a nonidentity finite-order time, and a finite-order holomorphic germ fixing its point and differential is the identity. Its weight is therefore $+1$ or $-1$, with the sign fixed by orientation conventions.

In an oriented stereographic coordinate $\xi$ centered on this core, the full Riemann coordinate is exactly $U=c\,\xi$ for a constant complex $c\ne0$, or $c\,\bar\xi$ if the two coordinate conventions are opposite. Indeed its holomorphic local Taylor series must intertwine the two faithful rotations, and $U(p)=0$. Thus the modulus and phase can be read from the harmonic disk itself. This verifies the polar angular calibration when the stated symmetries and global identity of the core as that centered disk really hold. It is not imposed on every possible unsymmetric shape.

There is a conditional quantitative core observation when the *comparison* metric is known a priori to have this same polar metric, orientation and centered action, as in a prescribed hard-core family. Restrict the fundamental gradient error bound to that core $C$ to get
$$
 \inf_{c\in\mathbb C}\int_C |d(U_h-c\xi)|_h^2\,dA_h
 \ \le\ 2\pi(\cosh\delta-1).
$$
If the cap conventions are opposite, use $\bar\xi$. This test needs the actual massless fundamental harmonic solution on the whole hemisphere. It does not require the first Dirichlet eigenvalue or an approximation to the radius of the unknown polar image. For an arbitrary metric merely close to the physical metric, physical half-turn symmetry alone is not transferred to that comparison metric; the general disk tests earlier do not use this extra assumption.
