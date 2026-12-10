# R1630. A full adjacent-reflection bending of the true polar caps across their silhouette

**Status: proved.** Fix the original R1600 metric and its northern disk $x\ge2$. There is a finite, marked, exactly isometric deformation of that disk from its actual embedding to its quarter-shifted embedding. The midpoint carries the true intrinsic diagonal mirror as a spatial symmetry and has a genuinely noncongruent image. A smooth auxiliary completion gives a strongly spatial-$C^2$ continuous path on the literal closed cap $x\ge2$, including its rim. Its swapped endpoint has full-Euclidean material displacement greater than $.36770560$ in the original spatial units. A second completion by a cone gives another path that is strongly spatial-$C^2$ on each compact interior subdisk. The reflected southern disk satisfies the corresponding statement. The physical equatorial belt, the $0.1D_0$ quantitative tube after attachment, and the final same-input refinements remain open.

The original on $x\ge2$ contains a horizontal silhouette and admits no regular positive projection onto any single fixed plane. Below, a convex body supplies the embeddings of this entire cap. Its complementary cone and seam are auxiliary; their intrinsic metric may vary. The continuous path on the physical disk has one exact metric at every time. A second construction at the end prescribes every sufficiently small smooth perturbation of the actual Euclidean radial boundary function.

Let $M$ be a regular compact disk of positive curvature contained in an oriented embedded surface and let $\gamma$ parametrize its boundary by arclength $s$. The normal $N$ is chosen so that $II=-N\cdot\nabla^2F$ is positive. Let $\sigma$ be an intrinsic isometry of the disk. Fix an auxiliary point $P$ and write $C=\gamma-P$. Suppose the union of the given disk and its straight cone to $P$ is the boundary of a convex body. The cone is auxiliary; it is subsequently allowed to change its intrinsic metric. Define $f_0=|C|^2/2$, $f_1=f_0\circ\sigma$ on the rim, and $f_t=(1-t)f_0+tf_1$. In the inequalities below $k_M$ is the boundary geodesic curvature computed with the inward conormal of the physical disk. Suppose for all rim points and $0\le t\le1$,
$$
 d_t=2f_t-(\partial_s f_t)^2>0,\qquad
 k_M+\frac{1-\partial_s^2 f_t}{\sqrt{d_t}}\ge0,\qquad
 \oint\frac{\sqrt{d_t}}{2f_t}\,ds\le2\pi .                      \tag{1}
$$
Then there is a continuous family of marked convex bodies realizing the same intrinsic metric on the physical disk. At its endpoints the physical disk is the initial disk and its material reparametrization by $\sigma$, up to rigid motions. On every compact subdisk of its interior the normalized positions form a strongly spatial-$C^2$ continuous family, assuming the metric has the finite regularity of the actual R1600 input. If $\sigma$ has order four and $f_0\circ\sigma^2=f_0$, the midpoint realizes the full quarter-shift symmetry. This statement concerns only the physical disk and its genuine interior material cuts.

## Intrinsic geometry of the auxiliary cone

Write $h=\sqrt{2f}$. Develop the cone in a planar sector with polar coordinates $(u,\theta)$, with its boundary $u=h(s)$, and require positive angular speed. The boundary has unit speed precisely when
$$
 \theta'(s)=\frac{\sqrt{1-h_s^2}}h=\frac{\sqrt{2f-f_s^2}}{2f}.
$$
Identify the two sector rays after one boundary period. The cone angle at the tip is the integral in (1). Away from the tip the cone is flat. The tangent to the boundary has polar angle $\theta+\arccos h_s$, so its signed geodesic curvature toward the cone interior is
$$
 k_C=\frac{\sqrt{1-h_s^2}}h-\frac{h_{ss}}{\sqrt{1-h_s^2}}
     =\frac{1-f_{ss}}{\sqrt{2f-f_s^2}}.
$$
The cone is a disk since the angular speed is positive and the boundary distance from its apex is positive. It may be realized as a portion of a round cone with the same total sector angle in order to apply the classical gluing theorem for convex surfaces. This realization need not be the original spatial straight cone. The projected boundary need not be a circle.

The norm of the auxiliary cone metric on the fixed marked disk, using $v=u/h(s)$ as normalized material radius, is
$$
 2f\,dv^2+2v f_s\,dv\,ds+v^2ds^2 .
$$
Strict positivity of $d_t$ gives a uniform positive bound in the radial coframe $(dv,v\,ds)$. All marked distances on the glued sphere vary continuously, including those through the apex. The smooth metric on $M$ is fixed throughout. By Alexandrov's gluing theorem the seam has nonnegative curvature measure because $k_M+k_C\ge0$. The cone tip has curvature $2\pi-\oint\theta' ds\ge0$. All other points have zero or positive Gauss curvature. The glued metric on the sphere admits a convex realization and its marked embedding is unique up to $E(3)$. It cannot be a doubled flat convex disk because the open physical disk has positive curvature measure away from every one-dimensional subset. The original spatial straight cone is one such realization at $t=0$; at $t=1$ use its $\sigma$-reparametrization. At $t=1/2$, $f_t$ is invariant under $\sigma$ whenever $f_0\circ\sigma^2=f_0$. Thus the marked intrinsic symmetry of the whole closed convex realization extends in space. A material orientation-preserving isometry of order four is a proper rotation of order four, since the outward side is preserved and the disk contains affinely independent points.

## Continuity away from the artificial seam

For completeness, choose a sequence $t_n\to t$. The normalized convex bodies have bounded diameter and a convergent subsequence by Blaschke compactness. The marked embeddings are equicontinuous by the uniform convergence of intrinsic distances. The convergence theorem for intrinsic distances on convex surfaces and the uniqueness of the marked convex realization identify the limiting material map up to a rigid motion. A dimensional collapse to a planar doubled disk is excluded by the same positive curvature argument. Thus the marked bodies depend continuously modulo rigid motions in the uniform topology.

On the interior of the physical disk the limiting convex surface and each member carry the same smooth strictly positive metric. Pogorelov's local regularity of convex surfaces with regular metrics makes every such patch regular and strictly convex. Choose a small supporting-plane section strictly inside a larger regular patch of the limit. On a smaller section the nearby surfaces are convex graphs over a common planar disk, with uniformly bounded slopes by convexity and convergence to the regular limiting graph. The preimages of the graph charts in material coordinates are uniformly Lipschitz locally: the fixed material metric is uniformly equivalent to Euclidean coordinates and the graph maps have bounded slopes. The graph $v_n$ obeys
$$
 \det D^2v_n = K(p_n)(1+|Dv_n|^2)^2 ,
$$
where $p_n$ is inverse horizontal projection into the material chart. The right sides are bounded above and below by positive constants. Uniform convergence to the strictly convex limiting graph supplies nested interior sections with uniform normalization. The interior convex Monge--Ampère estimates give uniform $C^{1,\gamma}$, then $C^{2,\gamma'}$ estimates on a smaller section: $K(p_n)$ is uniformly Lipschitz and the gradient factor is now uniformly Hölder. In material coordinates the horizontal projection is an isometry to the graph metric. Its second derivatives obey the coordinate transformation equation for the two Levi-Civita connections. Uniform bounds on its first derivatives and on the graph derivatives therefore give precompactness in spatial $C^2$ of the material embeddings. The unique marked limit identifies every subsequential limit. A finite covering gives the claim on each prescribed compact subdisk. One can normalize every realization by the position and an oriented orthonormal material frame at a fixed regular pole. This gives one strongly continuous choice of actual spatial representatives.

## The physical initial cone and the unlabelled midpoint

Here is a sufficient all-angle test for the initial spatial cone. Translate $P$ to the origin on the symmetry axis. Require $C_z>0$, $(C_{xy}\times\gamma'_{xy})_z>0$, one full azimuthal turn, and $\det(C,\gamma',\gamma'')>0$. The positive winding and monotone azimuth make the section $C/C_z$ in the plane $z=1$ a simple closed curve. Its signed curvature is strictly positive by the determinant test. The cone is consequently convex at its tip as well as locally on its punctured boundary. Require also $C\cdot N>0$ at the rim. The cone lies on the inner side of the cap's tangent plane near each rim point. Its own tangent supporting plane has normal proportional to $\gamma'\times C$, which points strictly away from the inward cap tangent, by the same triple product. Thus the two locally convex pieces have a locally convex dihedral seam. The resulting complete locally convex immersion, strictly convex at an interior physical point, is embedded and bounds a convex body by the local-to-global convexity theorem (equivalently use the intersection of the two local convex graph epigraphs at the transverse seam).

On the R1600 latitude $\gamma=( (r+ea\cos^2q)\cos q, (r-ea\sin^2q)\sin q,z+eb\cos2q)$, the genuine intrinsic speed is quarter-periodic. After centering by its arclength mean, the covariance of the three Cartesian coordinates is diagonal by the two spatial vertical mirrors, and
$$
 \operatorname{Var}(X)-\operatorname{Var}(Y)=4rea\,\langle\cos^4q\rangle_{ds}>0.
$$
A spatial rotation of order four preserving the original curve must fix its arclength centroid. Its covariance must be scalar on the orthogonal two-plane. Distinct horizontal variances exclude the vertical axis. If there is a repeated eigenvalue, its orthogonal simple eigenspace is one horizontal coordinate axis; if there is no repeated eigenvalue, no order-four rotation is possible. A half-turn about either horizontal coordinate axis reverses centered height and preserves each horizontal coordinate axis. This is impossible if $b\ne0$: the two upper extrema of height have horizontal projections on one of these axes and the two lower extrema on the other, with nonzero radii. If $b=0$, the noncollinear rim lies in a unique plane; a quarter turn about a horizontal axis fails to preserve that plane. Thus the original rim has no spatial rotation of order four. A D4 midpoint is image-noncongruent even after restricting to an interior physical latitude. At either half-turn pair of boundary marks the change from the original to the swapped endpoint of the Euclidean pair distance is $4ea$, giving full-$E(3)$ material displacement at least $2ea$ on that latitude.

## Directed bounds for the complete physical interpolation

Use the actual R1600 latitude $x=2$ and the axial cone vertex $P=0$. The northern portion has $II>0$, as shown in the last section. The material half-turn and two vertical mirrors reduce every angular test to $0\le q\le\pi/2$. On this interval the source obtains the original position, first derivatives and second angular derivative from the same directed Taylor transport for $G,G',\int G^{-2}$. Put $E=F_x^2$, $F=F_x\cdot F_q$, $G=F_q^2$ in the boundary metric formulas only. Then $ds=\sqrt G\,dq$ and
$$
 k_M=\frac{\gamma_{qq}\cdot(F_x-F F_q/G)}
            {G\sqrt{E-F^2/G}},\qquad
 f_{ss}=\frac{f_{qq}-(\gamma_q\cdot\gamma_{qq})f_q/G}{G}.
$$
The shift of the physical curve by a quarter turn is the same, up to an ambient rotation, as changing the sign of $e$ at fixed $q$. Both signs of the physical curve are evaluated directly. The entire material cap has the same metric after this relabeling; the metric and the arclength density of the boundary are quarter-periodic. The half-turn and axis mirrors hold for both endpoint words and all their interpolations. A quarter shift exchanges $t$ and $1-t$, so $0\le t\le1/2$ covers all continuous time.

The finest whole-rectangle check uses 1,024 closed angular cells and 48 closed time cells. Its outward-rounded inequalities, weakened to the displayed precision, are
$$
 \begin{aligned}
  C_z&>.46854,& \det(C_{xy},\gamma_{q,xy})&>1.13469,\\
  C\cdot e_r&>.97725,&\det(C,\gamma_q,\gamma_{qq})&>.61479,\\
  C\cdot N&>.29091,& 2f_t-f_{t,s}^2&>1.17455,\\
  k_M+k_{C,t}&>.10784,&
  (2\pi)^{-1}\oint\theta_t'\,ds&<.96415 .
 \end{aligned}
$$
The positive radial component makes the total azimuthal turn one by homotopy to the original material unit radial field. Each spatial cone determinant above uses material $q$, which has positive speed in $s$. The original radius is in $(1.161108263,1.161108265)$. The two-point endpoint bound is $2ea(2)>.36770560$. Continuity of the original coefficients gives $2ea(2+\varepsilon)>.36770$ on a sufficiently small nonempty interval of positive $\varepsilon$. Thus a genuine closed subdisk of the strong path retains this material bound. Reflecting the entire construction in the horizontal plane gives the southern path.

The angular integral is enclosed by a physical upper Riemann sum in $q$, with the supremum over all time cells in each angular panel. There is also the independent majorant
$$
 (2\pi)^{-1}\oint\frac{ds}{\sqrt{2f_0}}<.93424 .
$$
Indeed $u\mapsto u^{-1/2}$ is convex and the quarter shift preserves $ds$, so this last integral bounds the apex angle at every time. All six distinct physical cuts $2,2.25,2.5,2.75,2.875,3$ passed the stated cone conditions with their own parameters. [The original physical certificate and all terminal computations](../notes/2026-12-10-r1630-full-physical-cap-cones-and-radial-traces.md) identify the exact producers and inputs. Run 48617711986, job 149407118901 supplies the bounds at $x=2$.

The quarter-shifted endpoint is equivalent, up to an ambient mirror of the original cap, to the adjacent diagonal material reflection. The convex midpoint extends the quarter shift and each original axial mirror, and therefore extends the desired diagonal reflection as well. Conditions (1) concern sector angle, geodesic curvature and a real material parameter. They do not require that the subsequent convex realizations reproduce $f_t$ as Euclidean distance squared from the image of the cone vertex. Along the deformation the cone-generator length gives an upper bound on that Euclidean distance.

## A positive Weyl metric right through the actual material rim

Write the original upper disk as $F_e=X+eY$ in the original rotational material coordinates, with $dX\odot dY=0$. On the complementary auxiliary disk introduce polar variables $0\le s\le1,q$ and positions
$
 X=(r(s)e_r,z(s)),\qquad
 Y=(a(s)\cos(2q)e_r-\tfrac12a(s)\sin(2q)e_\theta,\ b(s)\cos(2q)).
$
Here the horizontal and vertical components are written separately. At $s=1$ they meet the actual physical profile at $x=2$ under the local change of variables $x=2+d(s-1)+h(s-1)^2/2$, $d>0$. For each of $r,a,b,z$ use $s^k\sum_{j=0}^4 c_j(1-s^2)^j$, with $k=1,3,2,0$ respectively. The center is regular in Cartesian coordinates, since all angular terms have the indicated parity and vanish to their required orders. If the physical value and derivatives are $v,v_x,v_{xx}$, choose
$
 c_0=v,\quad c_1=(kv-dv_x)/2,\quad
 c_2=(d^2v_{xx}+hv_x-k(k-1)v+(4k+2)c_1)/8 .
$
The other eight coefficients and $(\log d,h)$ are the explicit rational decimals in the source. They are the two-control, second-seed physical word at this cut with zero-based seed index one. At each time $t\in[0,1]$ take the metric
$
 g_t=(1-t)(dX+e\,dY)^2+t(dX-e\,dY)^2 .
$
It is the original fixed metric everywhere on the physical disk. Its auxiliary curvature is computed from the product position $(\sqrt{1-t}(X+eY),\sqrt t(X-eY))$ in $\mathbb R^6$. Put $U=W_s$, $V=W_q/s$, $A=W_{ss}$, $B=(W_{sq}-V)/s$, $C=(W_{qq}+sU)/s^2$ for this product position $W$. The apparent quotients extend to the center by the polynomial representation above. Define $D=\langle U,U\rangle\langle V,V\rangle-\langle U,V\rangle^2$. The polynomial $N=D^2K$ is the difference
$
 \langle U\wedge V\wedge A,U\wedge V\wedge C\rangle-
 |U\wedge V\wedge B|^2 .
$
It is defined algebraically before dividing by $D$. Positivity of $N$ forces $D>0$ and $K>0$. The degrees are at most $58,6,3$ in $s,\cos(2q),t$. Indeed the first two slots have radial degree at most ten, the third at most nine. Every term has six factors linear in $\cos(2q),\sin(2q)$ or constant, and the reflection in the first horizontal coordinate plane through the vertical axis forces even powers of $\sin(2q)$. Each product of two triple minors has time powers $(1-t)^{3-j}t^j$.

The directed certificate evaluates the exact polynomial at $61,7,4$ Gauss--Chebyshev nodes, so the finite discrete cosine transform recovers every coefficient with interval enclosures. There is no unresolved angular or radial interpolation tail. In scaled cosine angles with box half-widths $h_i$ the Taylor error after the linear term is bounded by
$
 \tfrac12\sum_{\nu}|c_\nu|(\,|\nu_1|h_1+|\nu_2|h_2+|\nu_3|h_3\,)^2 .
$
On all $512\cdot128\cdot64$ boxes the resulting bound is $N>.00428599$ and the earlier direct enclosure on the same word gives $D<9.86921$. This proves $K>.0000439$ over the complete auxiliary disk and every time. The less deep cuts $x=2.5,2.875$ also have strictly positive auxiliary metrics with their own recorded coefficients. Their certified lower curvature bounds are $.01203,.02392$ respectively.

The seam initially matches the two-jets, so all the induced metric curvature numerators are continuous there. Extend the true physical $X,Y$ through a small auxiliary-side collar using the displayed coordinate change. Replace the auxiliary polynomial pair there by this extension, using a smooth cutoff identically zero below $1-\delta$ and identically one above $1-\delta/2$. The difference of the two pairs and its first and second derivatives are $O(\delta^3),O(\delta^2),O(\delta)$ on the collar. Differentiating the cutoff therefore changes each pair by $O(\delta)$ in $C^2$. By the uniform positive lower bounds on $N,D$ all auxiliary metrics remain positive in rank and curvature for sufficiently small fixed $\delta$. This construction preserves every physical point and its jets and all material symmetries used at $t=1/2$.

For the regularity at the fixed north pole one may use $y=\exp(-B_0x)$ with $B_0=.5704$. The physical profile potential is analytic in $\exp(-2x)$. The regular-singular radial ODE for $G$ has nonresonant exponents $\pm B_0/2$ in the latter variable, so $G=y^{-1}A(y^{2/B_0})+y B_1(y^{2/B_0})$ with analytic $A,B_1$ and $A(0)>0$. The exact exponential for the bending coefficient $h_0$ is $y^2$ times an analytic function of $y^{2/B_0}$. In the regular chart $r(\cos q,\sin q)$, the inverse relation between $y/r$ and $(r^2,r^{2/B_0})$ is analytic by the implicit function theorem. The first possibly nonsmooth contribution to the height, including the $\cos2q$ term, has order $2+2/B_0>5.50$, and in the horizontal nonradial correction it has order $3+2/B_0$. Indeed $z_\infty-z=L\int_x^\infty r^2 dx$ integrates these positive even and fractional powers termwise. Thus the two position fields have at least $C^{5,\beta}$ regularity for sufficiently small $\beta>0$ and the auxiliary sphere metrics are $C^{4,\beta}$ there.

The positive closed-sphere Weyl theorem of Nirenberg gives a convex isometric embedding for each smoothed metric. The usual positive-curvature a priori estimates and closed convex rigidity give strong spatial $C^2$ continuity after fixing the position and an oriented tangent frame at the pole. More explicitly, for any converging time sequence the metrics converge in $C^4$ with curvature uniformly positive. Normalized convex bodies have convergent subsequences, the unique marked limiting realization is regular, and the interior graph compactness argument above applies around every point of this closed auxiliary sphere with uniformly $C^4$ metrics. At each endpoint the actual auxiliary position $X\pm eY$ is already a closed immersion with everywhere positive curvature, hence is an embedded convex sphere. Rigidity identifies it with the normalized endpoint. At the midpoint, the intrinsic quarter shift and the original two vertical mirrors are symmetries of the whole metric. Consequently all extend as spatial symmetries of the convex embedding. Restriction supplies the asserted path, displacement and genuine change of the image at the original, untrimmed physical rim.

## The actual silhouette and the positive support

The directed computation on $2\le x\le4$ covers 32 latitude slabs of width $1/16$, 16 groups of four physical ODE cells per slab, and 48 closed angular cells on $[0,\pi/2]$. The half-turn and the two spatial vertical mirrors cover the remaining angular sectors. All 24,576 metric determinants are strictly positive. The lower bounds are

$$
 K>.14768,\qquad F\cdot N>.23371,\qquad F\cdot e_z>.46576 .
$$

Here $N$ is the unit outward normal proportional to $F_q\times F_x$. The same physical latitude and material angle $x=2,q=\pi/2$ have $N_z\in[-.8561,-.7439]$. Its half-turn mate has the opposite horizontal normal and the same vertical normal. The north pole has normal $e_z$. Consequently there is no ambient direction with positive normal component on this disk: positivity at the pole gives positive vertical component of the direction, whereas adding the two rim inequalities gives the contrary sign. Thus a regular horizontal development with respect to any single fixed axis cannot cover the material disk.

On $x\ge4$, positivity of Gauss curvature and support follow from the original polar disk and star certificates. The signed height $-F\cdot e_z$ of the original upper cap has positive definite covariant Hessian there. Its maximum on that compact disk is hence attained on its rim. This proves $F\cdot e_z>.46576$ there as well. The fixed polar chart of the earlier cap constructions supplies finite Hölder regularity at the pole. In particular all coefficients below have the differentiability needed for the $C^{2,\beta}$ Dirichlet theory. The directed output was obtained by run 48612002192, job 149386561111, from 9344-byte source 21d93f5b15893dd8042817f1805e6993abd72273. Its JSON has SHA-256 d785cc2a5f556d425534d43a5ff445e6df7917556474484dbe5998766b5c315d.

## The Dirichlet derivative in a nonvertical chart

All tensors in this section are intrinsic to the fixed metric $g=g_e$. Put $p^2=2\phi-|\nabla\phi|^2$, $S=g-\nabla^2\phi$, and define
$$
 {\cal P}(\phi)=p^{-3}(\det_g S-Kp^2).
$$
For the original position $p=F\cdot N>0$, and $S=p\,II$ with $II_{ij}=-N\cdot\nabla_{ij}F$, so $S>0$. On a positively supported disk the radial development criterion is the one in R1553: $\rho=\sqrt{2\phi}$ and $(g-d\rho^2)/\rho^2$ develops on the unit sphere, yielding $F_\phi=\rho n_\phi$. We explain the sign and the zero-order term, since they matter at the interior silhouette.

Write $C=\operatorname{cof}_g S$. In dimension two, $C=(\operatorname{tr}S)g^{-1}-S^\sharp$ and the commutation formula for third derivatives gives $\operatorname{div}C=K\nabla\phi$. Also $p\nabla p=S\nabla\phi$ with the index raised by $g$. Thus
$$
 \operatorname{div}(p^{-3}C)
  =(Kp^{-3}-3\det_gS\,p^{-5})\nabla\phi .
$$
Direct differentiation of $\mathcal P$ using $p\,\delta p=v-\nabla\phi\cdot\nabla v$ now gives, also off the solution set,
$$
 D\mathcal P_\phi(v)
  =-\operatorname{div}(p^{-3}C\nabla v)+(Kp^{-3}-3\det_gS\,p^{-5})v.
$$
At an exact solution the last coefficient is $-2Kp^{-3}$. The one-parameter family of actual translations $F+c e_z$ has scalar radius $\phi_0+c z+c^2/2$ for $z=F\cdot e_z$. At small $c$ its positive support is preserved, so $Lz=0$, where $L=D\mathcal P_{\phi_0}$. This positive solution is available on the entire cap by the physical height bound. For the zero Dirichlet problem the ground-state identity is
$$
 L(zu)=-z^{-1}\operatorname{div}(z^2p^{-3}C\nabla u),\qquad
 \int_M (zu)L(zu)\,dA=\int_M z^2p^{-3}C(\nabla u,\nabla u)\,dA .
$$
The coefficients are uniformly elliptic by compactness and the strict physical inequalities. The homogeneous zero-trace kernel vanishes. The ordinary uniformly elliptic Dirichlet theorem, or the coercive divergence problem followed by boundary Schauder estimates, gives the bounded inverse $C^{0,\beta}\longrightarrow C^{2,\beta}_0$. Apply the Banach-space implicit function theorem to $(\mathcal P(\phi),\phi|_{\partial M})$ in $C^{2,\beta}$ about $\phi_0$. Positivity of $p$ and $S$ persists. This proves the stated local branch without a time differentiability assumption on subsequent continuous paths in its trace neighborhood.

For strong spatial regularity take smooth traces and apply boundary and interior elliptic regularity for the fixed coefficients. Given an exact solution, $II=S/p$ has Gauss determinant $K$. The Codazzi equations follow by skew differentiating $S$ and using $p\,d p=S(\nabla\phi,\cdot)$ and $\det_gS=Kp^2$; these are also the frame equations of the radial development in R1553. Integrate the Gauss--Weingarten system for an isometric tangent frame $E:TM\longrightarrow\mathbb R^3$ and outward normal $N$, with an oriented orthonormal frame fixed at the pole. There is no free translation in the radial reconstruction. Set
$$
 F_\phi=E(\nabla\phi)+pN .
$$
Its squared length is $2\phi$. On differentiation the normal component is $dp-II(\nabla\phi,\cdot)=0$, and the tangential component is $E$ by $\nabla^2\phi+p II=g$. Thus $dF_\phi=E$. Continuous coefficients in the frame equations give uniform convergence of $E,N$ on compact charts as $\phi$ varies in $C^{2,\beta}$. Now $\partial_{ij}F_\phi=\Gamma^k_{ij}\partial_kF_\phi-II_{ij}N$ gives strong $C^2$ convergence of the positions. Compact $C^1$ stability of the original embedded disk gives embeddedness for sufficiently small perturbations.

## Detecting an unlabelled change at the rim

Both the original rim position and its arclength parameter are real analytic in the physical angle, and the speed is positive. The isometry of material disks induced by any congruence of images induces an arclength isometry of the boundary circle. In arclength it has the form $s\mapsto\pm s+s_0$. Therefore if an image is congruent to $F(M)$, its boundary function $|F_\phi|^2/2$ is analytic in the original material angle, even after including an arbitrary rigid translation. Choose a nonzero smooth function supported in a proper open arc of the rim and add a sufficiently small nonzero multiple of it to the analytic trace $\phi_0$. The resulting trace is nonanalytic, and its resulting disk is image-noncongruent to $F(M)$. The material displacement supplied by this argument is positive but has no macroscopic lower bound.


## References

The auxiliary construction applies Alexandrov's gluing and closed-convex realization theorems and Pogorelov's marked rigidity. The edge matching theorem and the regularity estimates for the interior of a convex patch are treated in A. V. Pogorelov, *Extrinsic Geometry of Convex Surfaces*, AMS Translations of Mathematical Monographs **35** (1973), in particular the gluing theorem and the interior normal-curvature estimate. The proof above uses these classical results to verify this particular full-stroke physical family.

For the interior convex Monge--Ampère estimates see L. A. Caffarelli, *Interior regularity of solutions to Monge-Ampère equations*, Contemporary Mathematics **107** (1990), 13–17, and *Some regularity properties of solutions of Monge Ampère equation*, Communications on Pure and Applied Mathematics **44** (1991), 965–969. For local-to-global convexity see J. van Heijenoort, *On locally convex manifolds*, Communications on Pure and Applied Mathematics **5** (1952), 223–242.

For the smooth auxiliary sphere see L. Nirenberg, *The Weyl and Minkowski problems in differential geometry in the large*, Communications on Pure and Applied Mathematics **6** (1953), 337–394. [Original paper](https://doi.org/10.1002/cpa.3160060303).
