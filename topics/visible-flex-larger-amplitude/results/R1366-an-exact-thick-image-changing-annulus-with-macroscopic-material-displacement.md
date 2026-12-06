# R1366. An exact image-changing annulus with material displacement above one fifth of its initial diameter and reach above one tenth

**Proved for an annulus with boundary.** There is a strong $C^2$ movie of embeddings of the compact annulus $M=[-.006,.006]\times S^1$ with one exact material metric. For this same movie,
$$
 D<2.082055,\qquad \delta_{\rm mat}>.418742,\qquad
 \delta_{\rm mat}/D>.20112,\qquad \delta_E>0,\qquad
 \operatorname{reach}(F_t(M))\ge .21>.1D\quad(0\le t\le1).
$$
Here $D=\operatorname{diam}F_0(M)$, and both boundary circles belong to the compact set whose reach is bounded. A closed solution still needs two caps on the same moving metric. Its diameter, reach and material and image motions must be checked on the completed body.

## The common metric and moving waist

Let $b_*$ be the exact binary64 number with decimal spelling $0.8590125446526646$. The other design decimals below are exact rationals. Put $k_j=2j$ for $1\le j\le4$. Interpolate $(a_2,a_3,a_4)$ linearly in $t$ from $(-.03280,.01365,.01193)$ to $(.14832,.05419,-.00893)$, and set $a_1=-.54-3a_3/35$. Let $(c_2,c_3,c_4)=(.20728,-.07113,.00014)$, $c_1=-.41-c_3/3$ and $v_j=t^2c_j$. Define
$$
 \rho=b+\sum_j a_j\cos(k_j\phi),\qquad v=\sum_jv_j\sin(k_j\phi),\qquad
 \gamma'_t=(v,-\rho\cos\phi,-\rho\sin\phi).
$$
Take the mean-zero periodic primitive. No component of the derivative has a constant Fourier coefficient. The scalar $b=b(t)$ solves
$$
 \frac{2}{\pi}\int_0^{\pi/2}\sqrt{\rho^2+v^2}\,d\phi=b_*,\qquad \rho>0.
$$
The interval calculation below brackets a root for every $t$ and gives $\rho>.309$ throughout those brackets. The derivative of the integral with respect to $b$ is positive on the positive branch. The root is unique there and depends smoothly on $t$. The speed is even about both cardinal ends of the quadrant and has period $\pi$. The four quadrants have the same arclength and the perimeter is exactly $2\pi b_*$.

Use arclength $u$ starting at $\phi=0$. Write $T,n_F,B,\kappa,\tau$ for the Frenet frame, curvature and torsion, with $B=T\times n_F$. The axial component of $\gamma'\times\gamma''$ is $\rho^2>0$. Set $h=\tau/\kappa$, $w=.006$. For $q=b_*(\theta+\pi t/2)$ solve $q=u+sh(u)$ modulo the perimeter and put
$$
 F_t(s,\theta)=\gamma_t(u)+s[B(u)+h(u)T(u)],\qquad |s|\le w.
$$
Everywhere $J=1+s h_u>.92$. The Frenet equations give $(B+hT)_u=h_uT$. The partial derivatives in $(q,s)$ are exactly $T,B$. The metric on the entire movie is $ds^2+b_*^2d\theta^2$. Smooth dependence of all the data and of the periodic scalar inverse on these compact domains gives strong $C^2$ continuity. With $\nu=T\times B$, the absolute principal curvatures are $0$ and $\kappa(1+h^2)/J<3.55$.

## Embedding and image change

Write $X=F_t$, $X_h=(X_y,X_z)$, $[a,b]=a_yb_z-a_zb_y$ and $\alpha=\arg X_h$. The full-domain bounds are $[X,T]>.60$ and $X_h\cdot\nu_h>.34$. The projected centerline winds once about the origin. Indeed its horizontal tangent has angle $\phi+\pi$ and positive speed $\rho$; on the first open quadrant the horizontal coordinates have the signs obtained by integrating their derivatives from the zeros at the cardinal axes. The two vertical-plane reflections give the other quadrants. Since $[X,T]>0$, the winding is unchanged as $s$ moves away from zero. Every fixed-$s$ curve is an increasing single-valued graph over azimuth. The determinant of $(q,s)\mapsto(\alpha,X_x)$ equals $X_h\cdot\nu_h/|X_h|^2>0$. At each fixed azimuth the axial height increases strictly with $s$. This proves injectivity including the boundary.

At $t=0$ the image is a generalized cylinder and all its zero-curvature directions are parallel. At $t=1$ the lines joining opposite cardinal marks lie at two distinct axial heights and point in perpendicular horizontal directions. These skew lines show that the waist is nonplanar. The unique zero-curvature direction is the ruling $B+hT$. If all the rulings were parallel, differentiating $B+hT$ would force $h_u=0$ because no $T$ is parallel to $B+hT$. Then $B+hT$ is a constant vector. Integrating $T\cdot(B+hT)=h$ along the closed curve gives $h=0$, forcing the binormal to be constant. This contradicts nonplanarity. The endpoint images are noncongruent even under reflections. Over rigid motions, the infimum of the Hausdorff distance between the two nonempty compact images is attained: the orthogonal group is compact and translations in a minimizing sequence are bounded. Hence $\delta_E>0$.

## Material displacement without polar marks

Let $l_t,m_t$ be the two positive horizontal cardinal radii. Direct integration gives
$$
 l_t=b+\tfrac12\sum_j a_j\big[(k_j+1)^{-1}-(k_j-1)^{-1}\big],\qquad
 l_t-m_t=\sum_j a_j\frac{1-(-1)^j}{1-k_j^2}=.36 .
$$
Half the difference of the two cardinal pair heights is $H_t=-\sum_{j\ {\rm odd}}v_j/k_j=.205t^2$. The terminal material shift advances each mark to the next. Centering the two waist quadruples separately can only decrease the mean squared alignment error. For the centered source the axial component vanishes. Pairing opposite members splits that squared mean into the pair-center contribution $H_1^2$ and half the sum of the squared errors for the two horizontal half-differences. The reverse triangle inequality gives lower bounds $|l_0-m_1|$ and $|m_0-l_1|$ for those errors under any orthogonal alignment. At least one original error thus has square at least
$$
 H_1^2+\tfrac12[(l_0-m_1)^2+(m_0-l_1)^2]
       =.205^2+.36^2+(l_0-l_1)^2 .
$$
The directed endpoint calculation yields $l_0>1.04100984$ and $l_1<.98001205$. Initially the horizontal component is $\gamma_{0,h}$ and the axial component is $s$. An upper bound on $D$ is twice the maximum of $\sqrt{|\gamma_{0,h}|^2+w^2}$. Directed division of the error lower bound by this diameter upper bound gives $\delta_{\rm mat}/D>.20112012$.

## Reach including boundary normal directions

Fix a phase, $C=3.55$ and $r=.21$. Suppose $p$ at distance $0<d<r$ had distinct closest points $X,Y$. Join their labels by a shortest straight segment on the material strip, taking a shortest angular lift. The segment stays in the strip even when it starts on the boundary. Its spatial image, parametrized by arclength, has curvature at most $C$: the intrinsic acceleration vanishes and the normal acceleration is bounded by the principal curvatures. Let $L$ be its length, $T_0$ its initial tangent, and $v_0=(p-X)/d$. One-sided first variation gives $v_0\cdot T_0\le0$ even at the boundary. Equidistance gives $|Y-X|^2=2d\,v_0\cdot(Y-X)$.

If $0<L\le\pi/C$, comparison of each tangent with the midpoint tangent yields $|Y-X|\ge2\sin(CL/2)/C$. A unit tangent turns by at most $Cs$ in arclength $s$. Therefore $v_0\cdot T(s)\le\sin(Cs)$ until $Cs=\pi/2$, and always $v_0\cdot T(s)\le1$. Write $z=CL$. For $z\le\pi/2$ integration yields $v_0\cdot(Y-X)\le(1-\cos z)/C$; for $\pi/2\le z\le\pi$ the bound is $(1+z-\pi/2)/C$. On the second interval
$$
 rC(1+z-\pi/2)\le1-\cos z.
$$
The right side is concave there and the endpoint inequalities follow from $rC<1$ and $rC(1+\pi/2)<2$. In both cases $2r\,v_0\cdot(Y-X)\le|Y-X|^2$, contradicting equidistance with $d<r$.

If $L>\pi/C$, the shortest difference between the circle-arclength labels $q$ exceeds $\sqrt{(\pi/C)^2-4w^2}$. Passing to the two centerline ruling feet loses at most $2w\max|h|<4w$ of circle distance. The shorter centerline arclength between the feet exceeds $.86$. Take the physical angular arc between them of angle $\delta\le\pi$; its centerline arclength is at least that lower bound. The projection of its horizontal chord onto the middle horizontal tangent direction is the integral of $\rho(\phi)\cos(\phi-\phi_{\rm mid})$ on the arc. If $\cos(\delta/2)\ge2/3$, this exceeds $(2/3)(.85)(.86)$ because $\rho/|\gamma'|>.85$. Otherwise it exceeds $2(.309)\sqrt{5}/3$, by integrating the cosine using $\rho>.309$. Moving the two feet to $X,Y$ costs at most $2w\sqrt{1+\max h^2}<2w\sqrt5$. Both cases give $|Y-X|>.42=2r$, again impossible. Existence of a nearest point follows from compactness. This proves the stated reach of the actual compact annulus at every phase.

## Directed calculation and mesh reproduction

From the repository root run the following commands with IEEE binary64 nearest rounding and gradual underflow.

    cd topics/visible-flex-larger-amplitude
    c++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math computations/certify_mixed_belt.cpp -o cert
    ./cert 1024 2048
    OPENBLAS_NUM_THREADS=1 python computations/mixed_belt_mesh.py OUT --phases 0 .5 1

Each rational operation and square root widens its endpoints with nextafter. The quadrant coordinate $x=\tan(\phi/2)\in[0,1]$ gives rational sine, cosine and $d\phi/dx=2/(1+x^2)$. Addition and doubling enclose harmonics through nine. Closed intervals cover both $t$ and $x$. Sums of whole-cell ranges enclose the perimeter integrals and certify both bracket signs for $b(t)$ over each full time cell. The binary64 constants bracketing $\pi$ can also be checked from the alternating series for $16\arctan(1/5)-4\arctan(1/239)$. The two vertical-plane reflections extend the calculations to the remaining quadrants. Each reverses ambient orientation and simultaneously reverses the curve parameter, so the binormal transforms by reflection. The signed geometry bounds extend with the same symmetric range of $s$.

For the derivative calculation let $d=\gamma'$, $A=\gamma''$, $j=\gamma'''$, $c=\gamma''''$, $Q=d\times A$, $V=d\cdot d$, $W=Q\cdot Q$ and $f=Q\cdot j$. In the oriented axial and rotating horizontal frame the four derivatives are $(v,-\rho,0)$, $(v',-\rho',-\rho)$, $(v'',\rho-\rho'',-2\rho')$ and $(v''',3\rho'-\rho''',\rho-3\rho'')$. As in R1352,
$$
 \kappa=\sqrt W/V^{3/2},\qquad h=f/(W\kappa),\qquad
 h_u=\frac{V}{W^{3/2}}\left[Q\cdot c+
 3f\left(\frac{d\cdot A}{V}-\frac{Q\cdot(d\times j)}W\right)\right].
$$
The whole-strip angular numerator is bounded below by $[\gamma,T]-w|[B,T]|$. Since $(B+hT)\cdot\nu=0$, the horizontal normal product is bounded below by $\gamma_h\cdot\nu_h-w|(B_x+hT_x)\nu_x|$. The code checks these along with curvature, shear and speed. The endpoint diameter and cardinal radii use 16,384 independent angular boxes.

The completed run used 2,115,139 terminal boxes after 17,987 angular splits. Its outward enclosures give $|h|<1.829544$, $\rho/|\gamma'|>.8876832$, $|h_u|<11.685524$, $J>.9298868$ and $|\kappa_i|<3.549996$. The certificate source SHA-256 is `ddf2af911f4b0cb4a45a3449b6568b32dd403cf01639e13d9b5faef87499ef1c`. The stdout and stderr hashes are `08d40806e24eee4bffb5eaec69462ee0f610f42eec5b352f1ce1b7d6f975d2b4` and `a3105ef5265a6f4ad587d3551d0424593d67655b7fe566e0b23cebf79ebed5ae`.

The mesh source SHA-256 is `fcc90aaf49e5040392384270c6d47a53e3c83bbee4569c407a1e991710ce1d11`. At default resolution each mesh has 2,304 correspondingly numbered material vertices and 4,096 triangles. The local phase $0,1/2,1$ OBJ files occupied 168407, 198865 and 197424 bytes. These files discretize the analytic embedding; all geometric and metric assertions above concern the continuous map.

## Completed public all-time replay

On 2026-12-07 (Asia/Taipei), [run 47702614202](https://github.com/Rogerhu12/math-research-public/actions/runs/47702614202), job `146249873670`, completed successfully at source commit `79e62e7165ecdfbf14027131a0017c6ff63d38b0`. The workflow first verified the certificate source SHA given above, then ran the complete `1024 2048` time/angle calculation. The actual output reports maximum strip curvature `3.549995684036`, minimum Jacobian `0.929886861181`, angular wedge `0.604624120144`, projected normal product `0.349460437495`, and minimum horizontal speed `0.309639663720`. The endpoint check reports witness `0.418743038377`, diameter upper bound `2.082054403317` and ratio lower bound `0.201120123331`. It again used 2,115,139 leaves and 17,987 splits.

The same run generated all three corresponding material meshes and passed the per-file 5 MB check. [Artifact 16009204310](https://github.com/Rogerhu12/math-research-public/actions/runs/47702614202/artifacts/16009204310) has ZIP size 148,872 bytes and SHA-256 `819c08b272b0ad21b853b390fa21b91d285721ef7a44f11351dd8036fd884852`. The complete outputs remain runtime artifacts, in accordance with root rule 15. This replay certifies the specified annulus; it does not close either boundary.
