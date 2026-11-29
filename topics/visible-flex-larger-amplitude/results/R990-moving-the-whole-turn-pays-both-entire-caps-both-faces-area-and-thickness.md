# R990. Moving the whole planar turn pays both complete caps, both faces, area and thickness at the original macroscopic scale

Keep exactly the R966 initial field \(R_1\), its initial metric and its sufficiently small, fixed positive \(\varepsilon\). We change the path of the lower bend. Its total tangent turn remains the original \(B=\arcsin(.8)\) while the bend moves to the right. This removes the two oppositely sheared cap bodies of R988. The new closed family pays the exact three Gram rows on both entire nonproduct caps, the required tolerance on both entire faces and neighborhoods of them, and a relative area-density tolerance on **the whole closed material sphere**. The actual uniform reach is \(>.040\), its actual initial diameter is \(<1.285\), a fixed open lower grip spans \(>.42\), the terminal held whole-image distance is \(>.258\), and the terminal Euclidean quotient distance is strictly positive. It starts at the original \(R_1\) and is continuous in the strong spatial \(C^2\) topology.

There remains large mixed metric error on the open product shoulders. For the prescribed new true lower face, we prove a separate exact obstruction: it bends in a complete periodic cylinder which was intrinsically flat in the original material. Its genuine ruling would be forced around that periodic cylinder. This rules out completing these prescribed data by a full exact \(C^2\) isometry, even with arbitrary spatial shoulders. It does not give an exclusion at \(10^{-6}\). The area-density and closed-image conclusions below retain their own scope.

## A smooth material turn of fixed size

Let \(\Omega,S,p_0,P_0,q,Q,h_1\) be R966's rounded solid, surface and original functions. For clarity \(\Omega\) is the core \(\sum_j[(l_j/.002)_+]^6+(y_0/.005)^2\le1\) of R966, plus the ellipsoid of semiaxes \((.010,.018,.062)\) and the ball of radius .10, followed by the vertical translation \(Y=.123\). The polygonal inequalities are \(.10\le x\le.90,\ -.18\le z\le.30,\ z\le.02+3.5(x-.10),\ z\le.02+1.4(.90-x)\). The shell has \(0\le y\le .246,\ -.344\le z\le.464\), with the full \((y,z)\) section \(\mathcal C\) present on \([.182,.697]\). Each transverse fiber is one original interval \([l,r]\) containing this whole axial interval, including the fibers at \(\partial\mathcal C\).

Take \(t\in[0,1],\ \tau=S_5(t)\), with \(S_5=10t^3-15t^4+6t^5\), and set
\[
 l_t=.26+.373\tau,\qquad w_t=.14-.078\tau,\qquad
 p_t(x)=-.8 E((x-l_t)/w_t),\qquad \beta_t=-\arcsin p_t .
                                                                          \tag{1}
\]
Here \(E\) is the original clock with its two symmetrical .005 endpoint tapers, constant extensions, and derivative bounded by \(1/.99\). At \(t=0\) these are the original \(p_0,\beta_0\), and \(\beta_t=B\) after \(r_t=l_t+w_t\le.695\). Denote the original normalized primitives by \(P_t'=p_t,\ f_t'=\sqrt{1-p_t^2}\). Keep \(q=\varepsilon E((z-.278)/.015),\ Q'=q,\ h_1'=\sqrt{1-q^2}\) fixed throughout. Introduce the true bulk comparison
\[
 \begin{split}
 C_t&=(f_t(x),P_t(x)+Q(z),h_1(z)),\\
 N_t&={(-p_t h_1', f_t'h_1',-q f_t')\over\sqrt{1-p_t^2q^2}},
 \qquad \overline R_t=C_t+yN_t .
 \end{split}                                                             \tag{2}
\]
The bottom metric of (2) is \(dx^2+2p_tq\,dx\,dz+dz^2\); its small positive-\(\varepsilon\) mixed difference from the original is retained. It is exact on the full part with \(q=0\). Here \(t\) indexes a changed physical clock, not R966's old uniform slope multiplier.

Define the actual axial material change by the unique monotone equation
\[
                  X+y\beta_t(X)=x+y\beta_0(x),\qquad
                  F_t(x,y,z)=\overline R_t(X,y,z).                       \tag{3}
\]
Each derivative in \(X\) is \(1+y\beta_t'\ge1\); the tails are affine and the equation is globally invertible for \(y\ge0\). It gives \(X=x\) at \(y=0\) and identically at \(t=0\). Also \(X=x\) for every \(x\le .26\) and every \(x\ge .695\), since the original and current slopes are then identical and constant. More sharply there is equality on the actual straight tails common to both clocks. Thus every transverse fiber \([l,r]\) is mapped bijectively onto itself, giving one true material diffeomorphism of the whole closed solid. On its two full outer sectors \(F_t\) is the original field plus the constant spatial translation of the corresponding tail. This holds also where \(q(z)\) varies: both \(p_t\) and \(p_0\) coincide, so their true normal vectors in (2) coincide; \(P_t-P_0\) and \(f_t-f_0\) are constants there. All nonproduct caps, both rounded tips, all oblique normal directions on them, and the far product parts are covered. Their three true Gram coefficients are all exact for the fixed positive input.

Equations (1)–(3) define a strong spatial \(C^2\)-continuous family on the whole body. The denominators are uniformly positive for the original smooth clock. They converge in spatial \(C^2\), uniformly in \(t\), to the corresponding zero-\(\varepsilon\) maps. We will choose one sufficiently small positive input for all compact estimates.

## An upper diameter bound adequate for this turn

The lower-face and upper-face labels do not form a uniform ambient bounding box after bending. We use a single enclosing ball for the actual initial auxiliary field \(G_0(x,y,z)=(\gamma_0(x)+y n_0(x),z)\), where \(\gamma_t=(f_t,P_t)\) and \(n_t=(-p_t,\sqrt{1-p_t^2})\). Center the ball at
\[
                            O=(.445,-.115,.050).
\]
We prove radius less than .642 in three material ranges. If \(x\le.26\) the map is the identity. A representation of the point as core plus ellipsoid plus radius-.10 ball has \(.098\le x_c\le .372,\ |y_c-.123|\le .005,\ -.182\le z_c\le.302\) for the translated core: its \(x\) displacement under the two summands is at most .110. Thus the absolute coordinates of \(v=\text{core}-O\) are bounded by \((.347,.243,.252)\). For any vector of those absolute coordinates bounded by \((u_1,u_2,u_3)\) and any original ellipsoid point \(b\),
\[
 |v+b|^2\le u_1^2+u_2^2+u_3^2
 +2\sqrt{(.010u_1)^2+(.018u_2)^2+(.062u_3)^2}+.062^2.                  \tag{4}
\]
Adding the .10 radius afterwards gives an upper bound below .634 for this left range.

For \(x\ge.40\) pull \(O\) back by the actual right straight rigid motion. The material \(x,y\) coordinates of this center are
\[
 .4+.6(.445-f_0(.4))+.0472,\qquad
       .8(.445-f_0(.4))-.0354 .
\]
Here \(P_0(.4)=-.056\). Since \(\int_0^1E=1/2\), concavity in \(E\) bounds \(\sqrt{1-.64E^2}\) below by \(1-.4E\), and \(\sqrt{1-s}\le1-s/2\) with \(\int E^2\ge1/4\) bounds its average above by .92. Consequently \(.372\le f_0(.4)\le.3888\). The pullback center has \(x\) between .4809 and .4911 and \(y\) between .0095 and .0231. The core coordinates contributing to this range satisfy \(x_c\in[.29,.902],\ |y_c-.123|\le.005\). Hence the three bounds in (4) may be taken to be \((.422,.119,.252)\). The squared sum is less than .2558, the twice-support term is less than .0328 and \(.062^2<.00385\); adding .10 after taking the square root gives a radius below .641.

For \(.26\le x\le.40\), direct rectangular bounds on the actual transformed coordinates suffice: \(X_{\rm world}\in[.26,.40+.246(.8)],\ Y_{\rm world}\in[-.056,.246],\ Z_{\rm world}\in[-.344,.464]\). Their distance from \(O\) is less than \(\sqrt{.186^2+.361^2+.414^2}<.582\). This proves the single enclosing-ball estimate. Uniform convergence gives actual \(D_0<1.285\) at positive \(\varepsilon\). The same original input is being used in every phase.

## The normalized tube even at the compressed terminal bend

At zero \(\varepsilon\) the physical image is exactly \(G_t(S)\) with \(G_t(x,y,z)=(\gamma_t(x)+y n_t(x),z)\), since (3) is onto the whole original solid. The whole original signed normal tube for \(|d|<.10\) is jointly injective and regular by the final ball summand. We check that the complete re-bent tube up to \(|d|\le.041\) is
\[
            m\ \longmapsto\ G_t(m+d\nu(m)),\qquad m\in S,                 \tag{5}
\]
with the actual transformed normal, not an arbitrary transported transverse director. At \(\nu_x=0\) the tangent plane contains \(\partial_x\), mapped to the positive multiple \((1+y\beta_t')\gamma_t'\), and the two transverse coordinate derivatives are orthonormal. The line of offsets at that \(m\) has fixed \(x\), giving (5).

For \(\nu_x>0\) use the original entire rounded geometry to control the cap points extremely close to \(x=.695\). At their supporting core point the normal is the same \(\nu\), and some positive-\(x\)-gradient affine constraint must be active. The two possibilities are the right axial boundary and the right oblique inequality \(z-.02-1.4(.90-x)>0\). Otherwise the core gradient's \(x\) component is nonpositive. Each possibility places the core \(x\) coordinate at least \(.90-(.302-.02)/1.4>.6985\), because the core has \(z\le.302\). The ellipsoid support contribution in \(x\) has the sign of \(\nu_x\), and the ball adds exactly \(.10\nu_x\). Hence \(x+d\nu_x>.6985\) throughout \(|d|\le.041\). Both \(m\) and that entire offset interval are in the same rigid right tail at every phase. For \(\nu_x<0\) the analogous core constraint forces \(x_c\le .10+(.302-.02)/3.5<.181\); the other left axial possibility is still further left. Here \(x+d\nu_x<.181\), again in one rigid piece. This argument does not discard a neighborhood of either oblique seam. It proves (5) on all labels.

The largest spinal curvature is bounded by
\[
          \sup|\beta_t'|\le{.80\over .062(.99)(.60)}<21.8 .             \tag{6}
\]
The entire curve \(\gamma_t-.043 n_t\) is regular with positive horizontal derivative, since \(1-.043(21.8)>0\). Its tangent angle is nonincreasing and the extended graph is concave. The supporting-half-plane inequality gives unique projection onto its hypograph along every outward normal ray. Therefore the full map \(G_t\) is injective and regular for all \(y\ge-.041\), with the axial coordinate in the projected plane and the transverse \(Z\) coordinate kept. Composing this with the original true normal tube gives one regular injective map (5) over the complete compact shell and all \(|d|\le.041\). Uniformity in \(t\) and \(C^2\)-continuity to the positive-\(\varepsilon\) actual map imply reach \(>.040\) there, using finitely many local charts at the diagonal and the positive minimum separation of nonlocal pairs on compact parameter domains. The signed normal offset maps converge in \(C^1\); the material diffeomorphisms in (3) merely change the foot labels. The result exceeds \(.03D_0<.03855\), including on both oppositely facing parts of the narrow final bend.

## Both faces, both whole caps and a pointwise area bound on every label

At zero \(\varepsilon\) write \(H_0=1+y\beta'_0(x), D=\beta_0(x)-\beta_t(X)\). Differentiating (3) gives the actual ambient first form
\[
                    (H_0\,dx+D\,dy)^2+dy^2+dz^2.                         \tag{7}
\]
The original has \(D=0\). In a true product chart \((x,v)\) with \((y(v),z(v))\) of unit arclength around the original full section, its axial entry is \(H_0^2\) and its determinant is also \(H_0^2\), **pointwise** on the whole product region, not just after integrating in \(x\). The signed mixed error is \(H_0D y'\) and the transverse error is \(D^2(y')^2\). On both flat faces \(dy=0\), so (7) there gives the original full metric. All other points off the product are in the rigidly placed caps. It follows that at this auxiliary input the surface area density agrees at every label of the entire closed shell, and the full volume density in the solid has also stayed \(H_0\). Thus the whole area and enclosed volume agree throughout in that auxiliary case.

For the actual fixed positive \(\varepsilon\), uniform \(C^1\) convergence of original and moving fields, uniform positivity of the metric in a finite regular atlas, and compactness of the phase and material domains imply a full relative area-density error less than \(10^{-6}\) on **every** material label. The full relative operator error on both entire closed polygons, including the slanted ends, may simultaneously be made \(<10^{-6}/4\). It is exact on their low \(q=0\) parts by (7). Uniform continuity then gives fixed open material neighborhoods of both entire faces with error \(<10^{-6}\) for all phases, including adjoining true portions of the rounded shoulders. The two full sectors \(x\le.26\) and \(x\ge .695\), particularly all nonproduct cap labels at any \(q\), are rigid placements of their actual original fields and have exact full Gram. When a remaining product label is in a constant-\(q\) zone with \(q=\varepsilon\), (7) is an approximation in the indicated small-input sense, not an exact identity there. Actual \(F_t\) and \(R_1\) are always compared on the same one fixed positive input.

The remaining mixed error is not uniformly small. For example consider terminal \(x=.50,\ y=.123,\ z=-.344\) at the low extremum, where \(|y'|=1,\ q=0\). Since \(B=\arcsin(.8)<.928\), \(X=.50+.123B<.615<.633\), so \(\beta_t(X)=0,\ D=B\). Here the original axial speed is one. Its normalized off-diagonal metric error has magnitude \(B>.927\). This example is a true product shoulder mark, whereas the full caps were paid exactly.

## Terminal held displacement and Euclidean quotient displacement

The left open lower-face rectangle \(.225<x<.235,-.17<z<.26\) is in a genuine fixed straight part for every phase, and spans \(>.42\). For the held condition take the original lower mark \((.885,0,0)\) at height \(-.444\), as in R966. At the terminal auxiliary input every mark with spinal label \(X\le .695\) has height at least \(-.0248\): \(P_{\rm term}(.695)=-.8(.062)/2=-.0248\), \(P_{\rm term}\) is nonincreasing and the transverse \(y n_{\rm term}\) has nonnegative vertical component. Hence this entire part is more than .419 above the old witness. On \(X\ge.695\) the new whole body is on the upper side of the straight line with upward normal \(n_f=(.8,.6)\). The original witness is on the parallel **initial** right spinal line. Their signed normal separation is \(n_f\cdot(\gamma_{\rm term}(x)-\gamma_0(x))\) for any \(x\ge.695\). Along a normalized copy of either bend \(n_f\cdot\gamma_t'=.8\sqrt{1-.64E^2}-.48E\). Its mean, denoted \(A\), is at most \(.8\sqrt{1-.64/4}-.24\) by Jensen and \(\int E=1/2\). It equals .8 on the initial straight segment and zero on the final straight segment. Thus the true separation is
\[
         .8(.633-.26)+(.062-.14)A
     \ \ge\ .2984-.078\{.8\sqrt{.84}-.24\}>.2598 .                     \tag{8}
\]
This tests the entire terminal closed material set by the two indicated \(X\) ranges. Uniform Hausdorff continuity gives actual held distance \(>.258>.2D_0\).

Both ends have the same pair of tangent directions as before, so R988's two-plane-angle noncongruence test does not distinguish this example. Instead in the **initial** auxiliary field the maximum absolute principal curvature of the whole shell is at most 10. On its product the two directions are principal: the axial curvature is at most \(|\beta_0'|/(1+y\beta_0')\le9.63\), and the transverse curvature is that of the true plane section of the original convex .10-parallel body, at most 10. The end sectors are rigid placements of the original cap surfaces and the .10 original ball inequality gives the same bound. In the terminal auxiliary field the actual lower polygon at the midpoint of its compressed linear-clock interval has \(p_t=-.4,\ |p_t'|\ge .8/.062\) and normal curvature \(|p_t'|/\sqrt{1-p_t^2}>13\) along a unit-speed floor geodesic. The midpoint \((.664,0,0)\) is an actual interior floor label. It follows that no orthogonal transformation and translation can map the two auxiliary surfaces to each other. Compactness modulo bounded translations makes their Hausdorff distance in the Euclidean quotient strictly positive, and continuity of the two images preserves this strict inequality at one sufficiently small positive \(\varepsilon\). This proof uses a geometric invariant of the actual spatial surfaces, rather than an inapplicable volume loss.

## Why this newly bent lower trace cannot give a full exact completion

In the original positive-\(\varepsilon\) right product \(.40<x<.697\), set \(p_b=-.8,\ U_b=(.6,-.8,0)\). There \(F_0(x,v)\) is \(xU_b\) plus a closed section vector depending on the original periodic transverse label \(v\). Its \(U_b\) component is
\[
              x+p_b Q(z(v))+\text{constant}
\]
because the original normal and the constant axial tangent are orthogonal. Its projection on \(U_b^\perp\) is a closed regular plane curve: its projected transverse speed at \(\varepsilon=0\) is exactly one and remains positive by uniform \(C^1\) convergence at small positive \(\varepsilon\). Let \(\zeta\) be the arclength on this projected curve of actual length \(P_{\rm sec}>0\), with one full period obtained by following the section once. In intrinsic coordinates
\[
               \xi=x+p_b Q(z(v)),\qquad \zeta\pmod {P_{\rm sec}},
     \qquad  g_0=d\xi^2+d\zeta^2.                                      \tag{9}
\]
There is **no period shift in \(\xi\)** since \(Q\) is an actual single-valued function of the original periodic \(z(v)\). The transverse circumference here belongs to the original marked surface; it is not glued in as a new boundary condition. For a compact open interval, for example \(I=(.659,.669)\), the entire \(I\times(\mathbb R/P_{\rm sec}\mathbb Z)\) is contained in this true material cylinder at sufficiently small \(\varepsilon\). This uses the margin inside \((.40,.697)\) and the uniform smallness of \(p_bQ\).

Assume that a \(C^2\) field on the whole sphere has exactly \(g_0\) and agrees with the actual R990 terminal lower face on its open low-\(q\) floor. Lift its restriction to the open strip \(I\times\mathbb R\) using (9). On that lower open floor \(z\) near zero has \(Q=q=0\), \(\xi=x\), and \(\zeta\) agrees with \(z\) up to sign and translation. The actual terminal lower field there is \((\gamma_{\rm term}(x),z)\). In particular at the midpoint of \(I\) it has \(\partial_{\xi\xi}F\ne0,\ \partial_{\xi\zeta}F=\partial_{\zeta\zeta}F=0\). By developability of a \(C^2\) isometric immersion of an open Euclidean plane domain, the entire component through this point of a material straight line bears constant full gradient. One primary statement covering this is De Lellis–Pakzad, *The geometry of \(C^{1,\alpha}\) flat isometric immersions*, Definition 1.1 and Theorem 1.3, [original article](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/geometry-of-c1-flat-isometric-immersions/56F028D9BB357E083E00A208675DA5AC). Here the gradient is not locally constant and its only possible null direction is \(\partial_\zeta\), by the displayed actual second derivatives on the floor. Therefore the material line is \(\xi=\xi_*\), traversing the **whole** covering strip for all \(\zeta\). Its spatial image is a straight line of unit speed, so it changes position by a nonzero vector of length \(P_{\rm sec}\) after one period. The lift of a field on the actual closed shell must return to its original position. This contradiction rules out exact global completion with this prescribed lower trace alone, even if all the other free shoulders and their cap positions were allowed to change.

No uniform \(10^{-6}\) metric error controls developability by the preceding argument. Nor does it alter the positive closed-family facts already verified for (3). For another exact attempt based on a travelling bend, either the original swept zone must have genuinely different intrinsic geometry, or the physically imposed incident curve there must avoid generating a pure periodic ruling. The full-\(g\) tolerance outside the paid subsets is still unresolved.
