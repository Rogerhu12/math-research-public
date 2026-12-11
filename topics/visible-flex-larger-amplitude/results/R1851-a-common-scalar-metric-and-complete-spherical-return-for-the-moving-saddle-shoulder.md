# A common scalar metric and complete spherical return for the moving saddle shoulder

**Status.** Proved as an equivalence within the smooth reflected, positively supported class described below. A single positive constant and a single scalar function specify the common metric. Each time requires one scalar solution on a fixed rectangle. Its two boundary jets, the two actual material mirrors and one finite pose check suffice for the complete spatial return to the two moving hard pieces. The existence of a family of solutions passing the metric and curvature tests remains open.

## Fixed rectangle and common boundary clocks

Use the low, aligned saddle disks of radius $R=6/5$, the four-turn belt, and their fixed material labels from [R1831](R1831-the-low-saddle-sphere-admits-global-positive-support-up-to-unit-radius.md). Keep the two individually labelled material mirrors of [R1839](R1839-harmonic-area-coordinates-and-full-metric-tests-on-the-actual-mirror-shoulder.md). They are the two perpendicular vertical coordinate planes. The second shoulder is the rigid quarter-turn and horizontal reflection of the first. Choose the quarter between $q=0$ and $\pi/2$, with radial material coordinate directed from belt toward disk. The outer belt has material speed $L'_0=4(6.54)/(2\pi)$, the inner disk $L'_1=R$. Their intrinsic quarter lengths are $\ell_i=(\pi/2)L'_i$. The circumferential parameter $q$ increases from the negative $y$ axis toward the positive $x$ axis on the disk.

On the closed unit square use $U=0$ at the belt, $U=1$ at the disk, and $V=0,1$ at the first and second mirrors. Seek time-independent $C>0$ and $\omega$ with
$$
g=e^{2\omega}(dU^2+C^2dV^2),\quad
C\int_0^1e^{\omega(i,V)}dV=\ell_i,\quad
q_i(V)=\frac{C}{L'_i}\int_0^Ve^{\omega(i,v)}dv .
\tag{1}
$$
Here $C$ is the quarter capacity, with full annular capacity $4C$. Require the even reflection of $\omega$ across each $V$ edge to be smooth up to both $U$ edges. The signed geodesic curvature in the $+U$ direction gives
$$
\omega_U(0,V)=0,\qquad
\omega_U(1,V)=-k_D e^{\omega(1,V)},\qquad
k_D=\frac1{R\sqrt{1-R^2/36}} .
\tag{2}
$$
These relations are the two true material curvatures from R1843. They prescribe the intrinsic metric and its transverse first derivative along both ports in arclength and signed intrinsic-normal coordinates. All mixed compatibility at the four corners is included by the even reflection requirements. In particular $\omega_V=\omega_{UV}=0$ there and each extended clock is odd about its respective mirror label, with a possibly different positive first derivative at the two ends.

For the exact equivalence take functions smooth on this closed square with these one-sided rim extensions, and continuous in time in the spatial norms through order four. This suffices for the requested strong spatial $C^2$ regularity of a recovered family. The result makes no regularity inference about arbitrary strong $C^2$ solutions outside this class.

## One scalar per time

Write $P_i(q,t)$ for the real position of the registered hard rim. Let $E_i$ be the hard unit meridian in the direction continuing from belt to disk, $T_i=P_{i,q}/L'_i$, and $N_i$ the exterior unit normal, with $P_i\cdot N_i>0$. At both rims their orthonormal tangent frames are $(E_i,T_i)$, with the same orientation convention throughout. Let $h_i(v,w)=D_vF_w\cdot N_i$ denote the hard second form with this sign. In all boundary expressions these are actual material data at $q_i(V),t$.

Seek a positive $\phi$ whose even extensions across both $V$ edges are smooth, including all corners. Put
$$
 \rho=\sqrt{2\phi},\qquad p^2=2\phi-|d\phi|^2_g>0,\qquad
 K_g=-e^{-2\omega}(\omega_{UU}+C^{-2}\omega_{VV}).
$$
The interior equation and boundary jets are
$$
 \det_g(g-\nabla_g^2\phi)=K_g p^2,                          \tag{3}
$$
$$
 \phi=|P_i|^2/2,\qquad \phi_U=e^\omega P_i\cdot E_i,\qquad
 (\nabla_g^2\phi)_{ab}=g_{ab}+(P_i\cdot N_i)h_i(D_a,D_b)
 \quad(U=i),                                                   \tag{4}
$$
where $D_U=e^\omega E_i,\ D_V=C e^\omega T_i$. In particular the transverse second derivative is prescribed even on the flat plate of the belt. There is no division by the circumferential second form. The tangential and mixed entries in (4) can be checked directly from the two first traces, (1), (2) and the physical derivatives of $P_i,E_i$. Explicitly,
$$
 \phi_{UU}=e^{2\omega}[1+(P_i\cdot N_i)h_i(E_i,E_i)]
              +\omega_U\phi_U-C^{-2}\omega_V\phi_V .
$$
The ball and curvature tests discussed below apply to the recovered, spatially developed map made from these same $\phi,\omega$.

Here is a self-contained verification of the radial equation used in R1553. Set $b=(g-d\rho^2)/\rho^2$, a positive metric because $p>0$. Consider the cone with metric $dR^2+R^2b$ and the graph $R=\rho$. Its induced metric is $g$, and its positive radial normal component is $p/\rho$. The cone Hessian of $R^2/2$ is the ambient metric. On the graph its intrinsic Hessian is $g+p h$ for the second form $h=D^2F\cdot N$. A radial two-plane has zero cone curvature, a tangential two-plane has curvature $(K_b-1)/\rho^2$, and the mixed entries of the curvature operator vanish, by the warped metric connection. Thus the ambient sectional curvature of the graph tangent plane is $(K_b-1)p^2/\rho^4$. The Gauss equation gives the exact identity
$$
 K_g=\frac{\det_g(g-\nabla^2_g\phi)}{p^2}
                      +(K_b-1)\frac{p^2}{\rho^4}.             \tag{5}
$$
Equation (3) is equivalent to $K_b=1$. The simply connected square then admits a unit-sphere development $n$, unique up to $O(3)$, obtained by integrating the orthonormal spherical frame with the metric $b$. This statement concerns a local isometry and does not assume injectivity. In actual Euclidean space $F=\rho n$ has precisely metric $g$, positive support $F\cdot N=p$, and exterior-normal differential
$$
 dN=g^{-1}(g-\nabla^2_g\phi)/p
 \quad\text{in the tangent frame of }F.                       \tag{6}
$$

## Development along both real boundary curves

At a hard rim write $n_i=P_i/|P_i|$. The desired boundary frame for the spherical development is explicitly
$$
 n=n_i,\qquad n_a=\rho^{-1}(D_a-(n_i\cdot D_a)n_i)
 \qquad(a=U,V).                                               \tag{7}
$$
It has Gram form $b$ by (1), (4). Its two tangent vectors are independent because $P_i\cdot N_i>0$. This argument works also where the hard rim lies on a flat plate. Along the complete rim the tangential derivative of (7) is the spherical moving-frame equation for $b$. One way to verify this without comparing charts on opposite sides is to use intrinsic coordinates on a short hard collar. Use signed geodesic normal distance $s$ increasing toward the disk and boundary arclength $\tau$ increasing with $q$. Along the edge prescribe the canonical coordinate frame $D_U=e^\omega\partial_s,\ D_V=C e^\omega\partial_\tau$. The boundary $V$-curve and the derivative in $V$ of this $U$-frame are thereby fixed. Choose the transverse coordinate second jet so its intrinsic acceleration is $\Gamma^U_{UU}\partial_U+\Gamma^V_{UU}\partial_V$ of the proposed metric. This can be done in the hard tangent plane by choosing the two components of that second jet. The intrinsic acceleration in $VV$ already agrees by (1), (2). Metric compatibility, torsion freedom and the given boundary frame give the mixed intrinsic acceleration as well. These boundary two-jets can be realized by a collar chart using a quadratic polynomial in signed transverse distance near the edge. They are time independent intrinsically, since both hard metrics are time independent. The actual position and the first and second derivatives of half squared radius in this chart now have the values in (4). The induced $g$ and its first jet agree, and so do $b=(g-d\rho^2)/\rho^2$ and its first jet. The spherical Gauss equations $n_{ab}=\Gamma^c_{ab}(b)n_c-b_{ab}n$ consequently agree along the boundary for $aV$. Uniqueness of this linear ordinary differential equation proves agreement along the whole labelled edge after any one frame in (7) is matched. This gives separate spatial orthogonal matches at the two rims, before checking their relative pose.

First choose the orthogonal map at the belt to impose (7) at its $V=0$ endpoint. The preceding argument matches its entire outer edge, including the $V=1$ endpoint. The two material mirror lines are fixed curves of isometric reflections for $b$, hence develop to great-circle arcs. At each outer corner the two vectors $n_i,n_U$ span precisely the corresponding physical vertical mirror plane. They are in that plane by hard reflection symmetry, and independence follows from the nondegenerate spherical differential. Therefore the two distinct, labelled, perpendicular great-circle planes of the development are exactly the two physical planes. Reflect the square in these planes and in the corresponding domain sides to develop all four sectors. The composition of the two reflections is a half-turn and its square is the identity. The four sectors hence give a single-valued smooth development of the annulus with no leftover angular holonomy. The even corner conditions and (7) give the one-sided smooth boundary at each hinge of this construction.

Apply the rim ODE now to the entire reflected inner boundary. The developed frame equals the frame (7) after one rigid orthogonal map $G_t$. Both full labelled curves are equivariant under each of the two original, individually labelled reflections $J_x,J_y$. The true inner rim directions span $\mathbb R^3$. Indeed its pairs at $q=0,\pi$ and $\pi/2,3\pi/2$ have respective horizontal parts along the two coordinate axes with opposite, nonzero signs. Their vertical coordinates are positive because $H\ge1.22$ and the maximal height loss on the true disk is below $.16$. Normalization by the positive radii preserves their span. Thus $G_t J_x=J_xG_t$ and $G_t J_y=J_yG_t$. The individual eigenspaces specify the three coordinate axes, so $G_t$ belongs to the eight diagonal sign changes. A permutation of the two planes would exchange the already labelled outer corners, which have been fixed separately. The map $t\mapsto G_t$ is continuous, for example by recovering its matrix from three independent labelled true rim vectors and their developed images. A connected time interval leaves a single constant sign choice. At one time check $G_t=I$ using three such vectors, or match an independently supplied reference development on that frame. This discrete test is a condition of the criterion. A local solution satisfying only (3), (4) with positive $p$ need not have passed the test.

With that test satisfied, (7) yields the true inner and outer positions and first jets. The normal chosen by positive radial support coincides with both original exterior normals. By (4), (6) the normal parts of all three second derivatives are exactly the hard ones. The intrinsic Christoffel symbols in the matching boundary coordinates above give their tangential parts. This proves agreement of the full spatial two-jets, also at the four corners, and identifies the same physical hard material at each time. There is no extra translation in this argument, since the origin is fixed and the positions are recovered as $\rho n$.

## Closed sphere, width and remaining common-metric problem

Attach the reflected second shoulder by its physical rigid transformation, both true polar disks and the full belt. The collars just constructed give a well-defined strong spatial $C^2$ movie of the material sphere and a fixed global metric. Positivity of $p$, including on the hard pieces, makes the unit radial direction map a local diffeomorphism everywhere. From the compact sphere this is a covering of the entire unit sphere, which is simply connected. It follows that the physical images are embedded positive radial graphs. This is where global embedding is obtained.

Conversely any smooth positively supported solution within these material symmetries has a common (1) by the harmonic quarter coordinates of R1839. Its true half squared radius satisfies (3), both boundary jets, and the discrete return test. For a desired tube radius $r$, check on this same solution $p\ge r$ and that the two eigenvalues of (6) have modulus at most $1/r$, with the corresponding hard estimates. Each parallel surface at signed distance $s\in(-r,r)$ is then immersed with positive radial support and develops as a global radial graph. At each fixed world ray its radius has signed-offset derivative $1/(N\cdot n_s)>0$, where $n_s$ is the ray direction. Thus different parallel surfaces do not meet and the tube gives reach at least $r$. The initial bound $\rho\le4.981$ on the entire recovered image would give $D_0\le9.962$. Together with $r=.997$, the rigid belt material witness $>2.04$, and the saddle-center finite-exception image test from R1799 and its following low-port analysis, these would pay the geometric thresholds on this same object. The discrete pose and exact common-metric scalar equations by themselves do not certify these bounds or give such a solution.