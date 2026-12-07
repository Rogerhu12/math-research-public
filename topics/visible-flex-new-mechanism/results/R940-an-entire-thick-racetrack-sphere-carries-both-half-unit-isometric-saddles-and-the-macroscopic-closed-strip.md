# A thick closed sphere retains both exact half-unit saddle shoulders of the moving racetrack

The [common-metric racetrack band](R940-the-wide-racetrack-strip-continues-through-two-half-unit-common-saddle-shoulders-with-an-entire-normal-tube.md) can be retained as an actual subannulus of a complete closed sphere throughout its macroscopic motion. The sphere has initial diameter below $9.101$ and all its times have reach at least $.925$. The original material chord change forces $\delta_{\rm mat}>3.045$. The two endpoint diameters differ by more than $.00016$, so $\delta_E>.00008$. Each placement and registration is $C^2$ and depends continuously on time in that topology. Only the middle annulus of total width $1.5$ has the common metric proved previously. The new high caps and the two return regions are genuine spatial completions and still require a shared metric.

## A convex cap with a long open cylindrical wall

In $(x,z)$ use the earlier ellipse $E_t$ with semiaxes $a=3.1$ and $e_t=.030+.025t$. Write $w_t$ for its parallel radius selected to keep the perimeter of $\Gamma_t=\partial(E_t+B_{w_t})$ fixed at $P_0$. In $(x,y,z)$ set
$$
A=x^2/a^2+z^2/e_t^2,\qquad C=(x^2+y^2)/B^2,\qquad B=3.55.
$$
Put $\epsilon=10^{-6}$. Let $H$ be the expectation of $|z-\epsilon Z|$ for a random $Z$ with even density proportional to $(1-Z^2)^4$ on $[-1,1]$. Then $H$ is even and convex, equals $|z|$ for $|z|\ge\epsilon$, and lies between $|z|$ and $|z|+\epsilon$. Use
$$
M(A,C)=\tfrac12(A+C)[1+H((A-C)/(A+C))],\qquad M(0,0)=0 .
$$
Expanding the absolute value expresses this as the expectation of the maximum of two linear forms, so it is convex. The two partial derivatives on the nonnegative quadrant are $(1+H+(1-z)H')/2$ and $(1+H-(1+z)H')/2$ with $z=(A-C)/(A+C)$. They are nonnegative because $|H'|\le1$ and $H(z)\ge|z|$. The function is homogeneous and smooth enough through the two transition curves to have a $C^4$ normal parametrization of its positive regular level. Euler's identity for the spatial homogeneous quadratic $M(A,C)$ as a function of position provides regularity on $M=1$. The core $\mathcal K_t=\{M\le1\}$ is a compact convex body. Its parallel surface $\partial(\mathcal K_t+B_{w_t})$ has principal magnitudes at most $1/w_t$. Each of its supports about the origin is at least $w_t+.029$, since the core contains the ball of radius $.029$. The whole body lies in the ball of radius $w_t+\sqrt{B^2+e_t^2}$.

Through $|y|\le1.70$ the whole cylindrical wall is exactly $\Gamma_t(s)\times\{y\}$, with a genuine open neighborhood. Indeed at $A=1$ we have $C\le(a^2+1.70^2)/B^2<.993$, so $M=A$ and the outward parallel has no $y$ displacement. Convexity also makes this cylindrical wall a supporting boundary along its full circle. The scale $w_t$ satisfies $w_t+e_t\ge1.03$: $E_t$ lies in $E_0+B_{e_t-e_0}$, so the perimeter increment is at most $2\pi(e_t-e_0)$.

## A return of the developed physical shoulder

Retain the whole original straight strip $|y|\le.25$. At either end let $v$ point outward and let $b$ denote its unit axial vector. In the formulas below the cylinder's base curve $X_0$ includes that end's axial translation. Use the actual saddle development $Y(s,j)$ from the preceding note, in the same rigid coordinates. Continue it through $J=.5+.4/\pi$ with the same $d(j)=.055j$. Its common Riemann-invariant comparison stays below $334$ through $J$, since
$$
322\cosh(d_*J)/\sqrt{1-(322d_*\sinh(d_*J))^2}<334,\qquad d_*=.055J.
$$
All derivative and periodic-frame arguments there therefore continue. The new full spatial field up to the original exterior cylinder is
$$
Z(s,v)=Y(s,j(v))+(v-j(v))b .
$$
For $v\le.5$ take $j=v$; next use $j=.5+.4\sin(\pi (v-.5)/.4)/\pi$ through $v=.9$. From there decrease linearly with derivative $-1$ to $j=.05$ at $v=1.35$. For the final $.10$ take $j=.05(1-z)^3(1+z)$, $z=(v-1.35)/.10$, and thereafter use $j=0$. The pieces match through second order. At the last interface $Z=X_0+vb$ with full two-jet; its height is $1.70$ in absolute value. The remaining two caps of the convex parallel body attach on this open cylinder.

There is a fixed closed material sphere. On the retained chart use the original periodic arclength $s$, including the clock $s+tP_0/4$. On the cap use a common angle $\psi$, the original lifted ellipse angle $\theta_t(s)$ and the core ray $(a\cos\theta\cos\psi,\sqrt{B^2\sin^2\psi-a^2\cos^2\theta\cos^2\psi},e_t\sin\theta\cos\psi)$. Beyond the short upper wall this gives $A=\cos^2\psi$, $C=\sin^2\psi$ on the ray, so the two ends of the narrow rounding are the same material parallels in every phase. Begin at $p_0=\arctan\sqrt{.995}$ and set $p_1=\arctan\sqrt{.998}$. With $u=(\psi-p_0)/(p_1-p_0)$, interpolate the ray's middle component from $(1.70+.003u)\cos\psi$ to the indicated square root using the increasing fifth-degree smooth step on $[0,1]$. In this interval the scaled target height is at least $\sqrt{.995B^2-a^2}>1.70+.003$, so the rays remain strictly ordered. At the inner endpoint the wall agrees with a fixed affine change of the axial chart through order two. Scale the ray to $M=1$ and add the outward normal parallel. Before reaching the pole, smoothly interpolate the lifted increasing ellipse angle in $s$ with $2\pi s/P_0+t\pi/2$. Convex combinations of their angular lifts remain strictly increasing. Use the latter angle near the pole to obtain smooth polar disk coordinates. The perturbations leave the resulting material charts regular: the developed wall is immersed by the estimates below and the ray chart of the strictly radially supported core, followed by its regular outward parallel, immerses the caps. This gives an oriented compact connected immersed sphere with the specified marked subannulus.

## Global tube and size

Use the inward frame $E=Y_s/P,\ V=Y_j,\ N$ and second form $(k,m;m,n)$ from the development. Set $M_0=334(.055)^2$. Then $|m|\le.055j,\ |n|\le M_0j^2,\ 0<k\le1/.98408$. Relative to the constant initial axial direction, $\|V-b\|\le e_1=M_0j^3/3$, and the positional displacement from the straight cylinder is at most $M_0j^4/12$. For the fixed initial unit meridian tangent $E_0$, the components of $E_0$ along $(N,V)$ satisfy a skew rotation driven by a source of magnitude at most $|m|$. Their joint norm is thus bounded by $\beta=.055j^2/2$. Also $|b\cdot E|\le\int |m|\,|b\cdot N|\,dj\le\beta e_1$.

Write $p=j'$, $l=|1-p|$, $A_1=p+(1-p)b\cdot V$, $C_1=(1-p)b\cdot N$, $H_1=\sqrt{A_1^2+C_1^2}$ and $D_1=(1-p)b\cdot E$. The actual inward normal is $(A_1N-C_1V)/H_1$, with $H_1\ge h=1-le_1^2/2>.99$. Its $b$ component is $p(b\cdot N)/H_1$, so its magnitude is at most $t_1=|p|e_1/h$. With respect to $E_0$ the component is at most $\beta$. The unchanged planar profile has support at least $1.03$ and initial tangential position component at most $a$. Continuity fixes the positive sign of its initial-normal component. A lower bound for outward support of the entire return is consequently
$$
1.03\sqrt{1-\beta^2-t_1^2}-a\beta-(.25+v)t_1-M_0j^4/12 .
$$

For the curvature let $\tilde b$ be the actual second form and use the coordinate vectors $(Z_s/P,Z_v)$. Its entries are $(kA_1+\alpha C_1)/H_1,\;p m A_1/H_1,\;(p^2n A_1-j''\, b\cdot N)/H_1$. Orthonormalize by subtracting $D_1 E$ from $Z_v$ and dividing by $H_1$. With $D=l e_1\beta$, the three resulting absolute entries have upper bounds
$$
k_*=\frac1{.98408}+d_*^2 J\,l e_1/h,\quad
m_*=(|p|.055j+Dk_*)/h,\quad
n_*=\big[(p^2M_0j^2+|j''|e_1)/h+2D|p|.055j+D^2k_*\big]/h^2.
$$
The largest eigenvalue of the symmetric matrix of these three bounds controls the shape operator norm. The attached interval kernel includes both endpoints of every one of the four clock pieces and encloses these expressions on $16{,}384$ closed intervals. Its rational thresholds are support $>.934$, shape norm $<1.020$, and distance to the origin $<4.47$ on the entire replaced wall. For the last test the straight-cylinder distance is at most $\sqrt{4.1^2+(.25+v)^2}$ before adding the drift.

The same support and curvature thresholds hold on the convex caps, using $w_t>.98408$. On the complete sphere the outward support exceeds $.925$ and the principal magnitudes are less than $1/.925$. For each signed offset of size less than $.925$, radial projection is an orientation preserving local diffeomorphism to the unit sphere by those two inequalities. It is a covering from a compact connected sphere and hence a diffeomorphism. At a fixed radial direction the offset radius increases with signed offset at derivative $1/(N\cdot\widehat x)>0$. The whole normal bundle of that size is one-to-one, proving embedding and reach at least $.925$ at all times.

The cap contains the two radial points $\pm\sqrt{1-\epsilon}(0,B,e_t)$ in its convex core and their exterior supporting directions stay far beyond the whole changed wall. More explicitly, in the direction of $(0,B,e_t)$ the core support is at least $\sqrt{1-\epsilon}\sqrt{B^2+e_t^2}$; a support point with $|y|\le1.70$ could give at most $(1.70B+e_t^2)/\sqrt{B^2+e_t^2}$ and cannot maximize. The opposite support is retained too. Hence
$$
2(w_t+\sqrt{1-\epsilon}\sqrt{B^2+e_t^2})\le D_t\le2(w_t+\sqrt{B^2+e_t^2}).
$$
The replaced wall has radius $<4.47$ and cannot increase the upper bound. In particular $D_0<9.101$.

For the diameter difference, differentiate the ellipse perimeter in $e$ on the quadrant $0\le\theta\le.25$. Its integrand is at least $.03(.93)/(a\theta+.055)$ on that interval. Therefore
$$
w_0-w_1\ \ge\ \frac{4(.025)(.03)(.93)}{2\pi a}\log\!\left(\frac{a/4+.055}{.055}\right).
$$
Combining the initial lower diameter and the terminal upper diameter gives $(D_0-D_1)/2>.00008$. The two hard marks retain their independent quotient displacement $>3.045$. The bound for the unmarked Hausdorff quotient here comes from diameters of the whole spheres. It does not use an artificially identifiable decoration or assume that an Euclidean registration fixes the hard strip.

## No shortcut between the two full weak material lines in the initial sphere

Take arbitrary and independently chosen axial labels in the closed interval $[-.75,.75]$ at the two weak meridian angles $s=P_0/4,3P_0/4$. Initially reflection symmetry keeps both $x=0$, their $z$ values have opposite sign with $|z|>1.024$, and their actual $y$ values have magnitudes at most $.756$. This follows from the actual straight extrusion with error $<.00514$ through the retained width. The entire initial shell encloses $\mathcal K_0+B_{.986}$: its boundary moved less than $.014$ from the original unit parallel, the smaller body is connected, and the origin remains on the inside by the global star projection. Let $c$ be the midpoint of the two horizontal projections. The $xy$ disk of radius $R=2.79$ centered at $c$ in $z=0$ lies in $\mathcal K_0$ since $|x|\le2.79<a$, $|(x,y)|\le2.79+.756<B$ with slack exceeding the smoothing width. Its parallel of radius $\rho=.986$ is therefore inside the new shell.

Project any path on the true initial surface to this convex parallel by nearest-point projection. The projected path lies on its boundary and is no longer. The two endpoints project onto the top and bottom flat faces at horizontal offsets $\pm h$ from $c$, with $|h|\le.756$. Treat a transition between the faces from the last top visit before the first bottom visit. If $\Delta\theta\in[0,\pi]$ is the shorter angular distance between its two rim stations, the top and bottom path costs together are at least $2R-|h|\Delta\theta$ by projection onto those two radial directions. This holds even if the initial or final pieces make extra visits to the rounded region. On the connecting roll the metric dominates $\rho^2d\phi^2+R^2d\theta^2$ with total polar variation at least $\pi$. Minimization in $\Delta\theta$ gives the all-path lower bound
$$
2R+\pi\rho\sqrt{1-(|h|/R)^2}>8.55.
$$
For every future phase, straight-extrusion comparison bounds the same two points' world chord by $\sqrt{8.2^2+1.5^2}+.01028<8.35$. Thus these entire two weak material lines pass the initial-distance gate with room, including the extreme stations on the nonflat shoulders. Other material pairs and the common metric of the free caps still have to be checked.


## The unmarked witness persists under an unknown exact completion

Suppose that future caps and returns keep this entire prescribed strip and its two nonflat shoulders on a closed surface with one exact common intrinsic metric. The interior of the flat strip is a maximal connected component of the locally Euclidean locus. A connected open flat extension cannot cross either full adjacent shoulder, since every outside neighborhood of each seam contains points with strictly negative Gaussian curvature. Any isometry sufficiently close to the identity maps an interior point back into this component, hence preserves the whole component. Its metric completion as a flat cylinder has two boundary circles, and its exact middle circle $C$ is the locus with maximum distance to that boundary. It follows that the stabilizer of $C$ is open in the compact isometry group of the complete metric, so its orbit is finite.

The plane curve $F_t(C)=\Gamma_t$ has minimum in-plane width $2(w_t+e_t)$. This is strictly increasing since differentiation of its parent ellipse perimeter gives $p'(e)\le\int_0^{2\pi}|\cos\theta|\,d\theta=4<2\pi$. Any rigid congruence from a future whole image to its initial whole image would carry this curve to one of finitely many fixed geometric curves in the original surface, by the common metric. At most finitely many $t$ can give such congruence. Consequently the positive unmarked change does not depend on preserving the newly computed outer diameter difference when a common-metric completion is sought. The strict two-mark inequality near the terminal time supplies a common choice of phase whenever the completed initial diameter stays within its stated budget. The compact-isometry argument uses an exact common metric; it cannot be inferred solely from sampled approximate Grams.

## Whole-cap metric fields and registered hard paths

The nine complete physical meshes have $79{,}298$ vertices and $158{,}592$ oriented faces each. On the first closed sphere, $19{,}022$ physical route stations and $862{,}387$ positive-length certified local edges supplied upper bounds on the initial material distances of $1{,}248$ hard labels. Among the $778{,}128$ unordered distinct pairs, no sampled nine-phase chord exceeded its registered initial route price. The maximum difference was $-1.20486\cdot10^{-5}$ and the maximum for pairs priced over longer distances was $-.000142776$. The Schur check on small chords had maximum excess $-4.7871\cdot10^{-5}$. These are finite-label necessary tests, supplementing the continuous two-weak-line proof above.

The complete natural return differs in relative Gram by $.00322951$. Across the high caps the actual registered Gram peak is $4.891\cdot10^7$ near phase $.375$, with $1.92713\cdot10^7$ at the last phase. All six world derivatives and both normals are retained. The moving narrow rounding makes the choice of material coordinates consequential. These values apply to the computed common registration of the physical caps. [Complete nine-phase run](https://github.com/Rogerhu12/math-research-public/actions/runs/47814090670) · [Archive 16056682933, SHA-256 e6f9ea58884f37008a2f34ec7e3bb97b22e5d0cda87537d59fd34dee8e766d8c](https://github.com/Rogerhu12/math-research-public/actions/runs/47814090670/artifacts/16056682933)
