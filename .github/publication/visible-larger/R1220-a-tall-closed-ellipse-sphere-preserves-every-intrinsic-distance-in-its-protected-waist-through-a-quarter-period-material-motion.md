# R1220. A tall closed ellipse sphere preserves every intrinsic distance in its protected waist through a quarter-period material motion

The initial and final material chords of two opposite waist labels are 4 and 2. Their intrinsic distance, and in fact the intrinsic distance of **every** pair in the protected two-dimensional waist, is constant throughout the full motion. The distance is that of the straight product cylinder even though it is taken over paths in the entire closed sphere. Its proof includes curves entering either or both actual end faces. This gives a new starting surface after the quantitative failure of the low R1216 geometry in R1219. On this same analytic comparison movie,
$$
  D_0<4.911,\qquad \inf_t\operatorname{reach} F_t(M)>.496,\qquad
  \delta_{\rm mat}\ge1>.2D_0,\qquad\delta_E>0 .
$$
The seed's full metric still changes. The protected-waist distance result allows the much stronger test of equality of all those label-pair distances. It does not extend to the unrestricted shoulders or to waist–cap pairs.

## One fixed new geometric input

The complete six-jet evaluator is `scripts/resume_20261130/r1220_tall_ellipse_static_seed.py`, 9513 bytes, SHA256 `be302a070c7363498552eebc9676060fcb1b558b4a01a2d6be4f9ebfef584f01`, Git `ed226f478dc1b59fec4077a64844c86cae913b6c`. This parameter set is separate from the never-launched $H=.20$ preparation. The main cylinder height, exact cylindrical waist, meridional turn radius, easing width and outer-neck height are
$$
 H=1.255,\qquad F=.005,\qquad R=.498,\qquad e=.0001,\qquad n_0=.00002 .
$$
The waist ellipse is $C(\beta)=(2\cos\beta,\sin\beta)$. Its length is $L$ and $R_0=L/(2\pi)$. The material longitude $q\in\mathbb R/2\pi\mathbb Z$ equals the positively oriented arclength from the positive major-axis tip divided by $R_0$. For outward normal angle $u$, write $n=(\cos u,\sin u)$, $T=(-\sin u,\cos u)$. The support and curvature radius are
$$
 h=\sqrt{4\cos^2u+\sin^2u},\qquad
 \rho=h+h''=4/h^3\ge.5,\qquad C=h n+h'T .
$$
The estimate $L/2<4.847$ can be verified without tabulating any ellipse inverse. With $b=1/3$, integration of the two absolutely convergent binomial series for $|1+b e^{2i\beta}|$ gives $L=3\pi\sum_{j\ge0}{1/2\choose j}^2 b^{2j}$. The $j=0,1,2$ terms are $1,1/36,1/5184$. From $j=2$ the successive absolute term ratio is at most $1/9$. These bounds also give $R_0>1.54$.

On $0\le w\le H$ the horizontal support of the upper level is $h-a(w)$ and $z=w$. The signed inward offset is
$$
 a=-n_0\,64v^3(1-v)^3,\qquad v=(w-F)/(H-F)
$$
when $F<w<H$, and zero otherwise. In particular $a\le0$ all along this part. Set $l=\pi R/2+e$. On the turn let $u_r=w-H\in[0,l]$ be its meridional arclength (we keep $u$ for normal angle). The tangent angle $\theta$ starts at 0 and ends at $\pi/2$. Its derivative is $S(u_r/e)/R$ on $[0,e]$, $1/R$ in the middle, and $S((l-u_r)/e)/R$ on the last edge, with $S(v)=10v^3-15v^4+6v^5$ extended by its constant endpoint values. Put
$$
 a(u_r)=\int_0^{u_r}\sin\theta(v)\,dv,\qquad
 z(u_r)=H+\int_0^{u_r}\cos\theta(v)\,dv .
$$
As $\int_0^l(1-R\theta')=e$, for all $u_r$
$$
 R(1-\cos\theta)\le a\le R(1-\cos\theta)+e,\qquad u_r\ge R\theta.
 \tag{1}
$$
The corresponding cosine primitive differs from $R\sin\theta$ by a number in $[0,e]$. Write $a_*=a(l)$, $Z=z(l)$. Then $R\le a_*\le R+e$ and $H+R\le Z\le H+R+e$.

### The plane interval and its real two-jets

The actual planar return beyond the turn has parameter $v=w-H-l\in[0,.35]$. Set
$$
 j(v)=s_0\tanh(v/s_0),\quad s_0=.0005,\quad
 C_b=1-S(v/.05),\quad
 k=(h-a_*-j(v))C_b+(.5-v)(1-C_b).
 \tag{2}
$$
Its position is $(k n+k_uT,Z)$. At the incoming boundary $j(0)=0,j'(0)=1,j''(0)=0$. The saturated displacement costs less than $.0005$ inside, so $k+k_{uu}$ is a convex combination of $\rho-a_*-j>.00139$ and $.5-v\ge.15$. The levels are nested: $k_v=-C_b j'-(1-C_b)+C_b'[h-a_*-j-(.5-v)]<0$, since $h-a_*>.5018$, $j\le v$, and $C_b'\le0$. For $v\ge.05$ there is a genuine radius-$.45$ to radius-$.15$ planar polar annulus. The disk charts fill the remaining radius $.15$. This new incoming clock is necessary for positivity with the actual small radius of the first inner parallel.

Write $U(q)$ for the normal angle of the original ellipse at arclength $R_0q$ and use its degree-one lift. The physical normal angle along the annulus is $u=q+(1-\chi)(U(q)-q)$, with $\chi=S((w-H)/(l+.05))$. The two terms have the same representative; $u_q>0$. On the nonplanar part use $k=h-a$ and the height above. On the plane part use (2). Reflect in $z=0$ for the lower half. At every time apply $q\mapsto q+\tau$, $\tau=\pi t/2$, to the upper and lower annular maps. Both Cartesian disk charts undergo vertical-axis rotation through $\tau$. The lower disk is flat. The upper disk has precisely the compact graph of R1216, with the four distinct real Hölder markers and the $xy$ term. The true annular image, including its flat levels, is independent of phase.

For the chart derivative formulas write $Y(u,w)=(k n+k_u T,z(w))$. Then $Y_u=((k+k_{uu})T,0)$, $Y_w=(k_w n+k_{uw}T,z')$ and all second derivatives differentiate these same expressions. Composition yields $Y_{qq}=Y_{uu}u_q^2+Y_u u_{qq}$, $Y_{qw}=Y_{uw}u_q+Y_{uu}u_q u_w+Y_u u_{qw}$, $Y_{ww}^{\rm mat}=Y_{ww}+2Y_{uw}u_w+Y_{uu}u_w^2+Y_u u_{ww}$. Formula (2) supplies the true $j',j''$. Between the turn and the plane both supports have derivatives $k_w=-1$, $k_{uw}=k_{ww}=k_{uww}=0$, and the height has $z'=z''=0$. At the end of the blend $C_b$ and its first two derivatives vanish. At the start of the turn the cylindrical neck is zero to second order; the two reflected halves share the exact vertical waist. Thus the Cartesian atlas has strong $C^2$ dependence for the whole motion. The two eased finite quadratures and safeguarded angular inversion in the evaluator are representations of the stated analytic functions. They are not directed interval arithmetic. New bounds proved here concern those functions and are independent of angular mesh density.
## The normal tube and the initial diameter of this new sphere

First set the neck equal to zero and use an unmarked plane for the top disk. The resulting surface is $\partial(K_c+R\overline B^3)$. Here the section of $K_c$ at height $z_c$ has support $h-a_c$, with
$$
 a_c=a+R\cos\theta,\quad z_c=z-R\sin\theta,\quad
 (a_c',z_c')=(1-R\theta')(\sin\theta,\cos\theta).
$$
Use the value $a_c=R$ on the cylinder and the reflected profile below zero. Constant pieces of $(a_c,z_c)$ give a single point. Else the slope of $a_c$ as a function of $z_c$ is $\tan\theta$ and increases up to the planar face, so the resulting even function is convex. All levels are actual convex disks since $\rho-a_c\ge .5-(R+e)>0$. Intersecting the half-spaces $n\cdot p+a_c(|z_c|)\le h(u)$ with $|z_c|\le Z-R$ defines the convex body $K_c$. Adding the outer normal of length $R$ gives each actual turning support and its curved sectors, the cylinder generators and both full horizontal faces. The polar normals of the rounded surface thus exhaust all support directions and their faces. Equation (2) is only its material covering of the full planar region.

Every section of $K_c$ is contained in the erosion of the original ellipse by the disk of radius $R$. Consequently any point of such a section has $|p|\le2-R=1.502$: for $p\ne0$ the point $p+Rp/|p|$ is still in the original ellipse. Also $|z_c|\le H+e=1.2551$. These two estimates apply to the same three-dimensional point. The original two perturbations move physical points by at most $.00002$ and $.00000722$. Hence
$$
 D_0\le 2R+2\sqrt{1.502^2+1.2551^2}
                      +2(.00002+.00000722)<4.911. \tag{3}
$$

For each ordered chord on $\partial(K_c+R\overline B^3)$ the inward supporting radius-$R$ ball and the exterior supporting half-space give the absolute normal numerator bound $|\nu\cdot(y-x)|\le |y-x|^2/(2R)$. We first put back the longer neck alone. The vector extension $V(x,y)$ of the exterior elliptic unit normal from R1216 §4 has $\|V\|_\infty\le1.875$, $\|DV\|\le8.75$ and $\|D^2V\|\le42$. In this input the bump length is $d=H-F=1.25$. The extensions of the scalar polynomial $b=64v^3(1-v)^3$ by zero have $\|b\|\le1$, $\|b'\|\le3.5/d$, $\|b''\|\le24/d^2$. On reflecting in the waist they are supported away from zero. Thus the ambient perturbation $U=n_0(b V,0)$ satisfies
$$
 \|DU\|\le n_0[8.75+(3.5/d)1.875]\le.00028,\qquad
 \|D^2U\|\le n_0[42+2(3.5/d)8.75+(24/d^2)1.875]<.0024.
$$
The ambient map $I+U$ is globally injective and lower Lipschitz with constant $1-.00028$. At a transformed point its transformed normal, pulled back by the transpose differential, is an original normal of norm at most $1+.00028$. Taylor's formula for each chord now gives an unmarked normal radius of at least
$$
 \frac{R(1-.00028)^2}{1+.00028+R(.0024)} > .4969=:r_* .
$$
The normal numerator bound implies this two-sided reach estimate: a point at distance less than the stated radius with two nearest points would, on expanding their equal squared distances and using the normality at one of them, contradict that bound. Compact embeddedness has already given existence of nearest points.

All phases have the same unmarked static surface. For the moving marked upper graph $h_m$, its original bounds in physical Cartesian coordinates are $h_0=.00000722>\sup|h_m|$, $\eta=.00048>\sup|\nabla h_m|$ and $K_h=.046>\sup\|D^2h_m\|$. Its support radius $.12$ leaves the true disk gap $d_0=.45-.12=.33$. For completeness, a point outside the true plane disk at distance less than $d_0$ from a support point would project vertically inside the disk. Applying the old ordered normal-chord inequality at the projected plane point gives a vertical displacement either zero or at least $2r_*>.33$. Thus either the point is on the disk or that distance is impossible. Pairs inside the full disk after graphing obey the normal inequality with constant $K_h/2$ by Taylor's formula on the segment in its convex domain. Pairs unaffected by the graph keep $r_*$. On mixed pairs of old length $a\ge d_0$ the length after modification is at least $a-h_0$, and either order of the absolute normal numerator is at most $a^2/(2r_*)+\eta a+h_0$. This also prevents any contact with the rest of the surface. Therefore
$$
 \inf_t\operatorname{reach} F_t(M)\ge
 \min\!\left(r_*,1/K_h,\frac{(1-h_0/d_0)^2}
 {1/r_*+2\eta/d_0+2h_0/d_0^2}\right)>.496>.1D_0. \tag{4}
$$
These bounds use the whole surface, including both orders of every mixed chord and the pole disks. The radius pertains to this analytic comparison field. A spatially corrected word must pay its own static unmarked reach and diameter before the marked-disk transfer can be reused.

The two material labels $q=0,\pi$ at $w=0$ keep the original chord change $4\longrightarrow2$. Thus $\delta_{\rm mat}\ge1$ after minimization over every element of $E(3)$. The upper disk has the same four distinguished exponents and the same four noncoplanar centers as in R1216; their heights above $Z$ are $0,0,0,1.6\cdot10^{-6}$. All other local graphs are $C^{2,1}$. Any congruence of the endpoint images must equal the quarter-turn on this tetrahedron, hence everywhere. Its image of the waist ellipse disagrees with the actual unchanged midplane section. Compactness of orthogonal parts and boundedness of translations in any sequence of vanishing image differences give $\delta_E>0$. No lower bound on a volume change is invoked.

## A global calculation of every waist distance

Use signed height $w_i\in[-F,F]$ on the protected waist and write $s\in[0,L/2]$ for the **shorter actual arclength** on the waist ellipse between the two endpoint longitudes. Then in every phase, for any such pair,
$$
 d_{F_t(M)}(F_t(p_1),F_t(p_2))=\sqrt{s^2+(w_1-w_2)^2}. \tag{5}
$$
Indeed the helical segment in the developed central cylinder realizes the right side, including at a wrap or a half-perimeter tie. Material motion translates both arclength labels equally, so $s$ is unchanged. We prove the lower bound allowing all whole-sphere paths.

At depth $x$ along a turn, the horizontal curve is the true inner parallel with support $h-a(x)$, and the physical metric in *unwound normal angle and meridional arclength* is $dx^2+(\rho-a(x))^2du^2$. On the neck the radial speed is at least one and $\rho-a\ge\rho$. The material angular change in the evaluator does not affect this calculation of lengths in the physical image. The two opposed halves share the same normal angle across the waist. Central symmetry gives $\rho(u+\pi)=\rho(u)$. For any two longitudes the shorter arc of the ellipse uses a normal-angle interval of length at most $\pi$, and it stays the shorter arc after a constant admissible inward shift $a$: both half-turns still have the same length. Thus the short length on that parallel is at least $(s-\pi a)_+$. Backtracking, passing the angular seam, and extra winding cannot reduce the length of a projection below the shorter arc.

A path staying in the cylinder or neck, without reaching a turn, has length at least the product distance by direct integration of its two speed components. Suppose next that it reaches one or both turns but never a horizontal face. Choose its greatest attained inward offset $a(x)$. The projection onto the fixed inner parallel at that depth has tangential speed no greater than the path's horizontal tangential speed on every level. The total transverse variation is at least $2(H-F+x)$ since the path must reach that height in signed meridional arclength and come back. The triangle inequality for the integrated two nonnegative speed components gives the lower bound
$$
 \sqrt{4(H-F+x)^2+(s-\pi a(x))_+^2}. \tag{6}
$$
This is also valid if the path switches between halves before reaching its deepest turn. A path that touches a face is handled below.

In (6) it suffices to check $4(H-F+x)^2\ge 2\pi s\,a(x)+.01^2$, since $s^2-(s-\pi a)_+^2\le2\pi s a$. By convexity on $[0,\pi/2]$, $1-\cos\theta\le 2\theta/\pi$. With $v=R\theta\le .783$ and $x\ge v$, (1) reduces the assertion to
$$
 (1.25+v)^2-4.847v\ \ge\ \pi(4.847)e/2+.01^2/4.
$$
The left side decreases on this interval, and at $.783$ exceeds $.33$. The right side is below $.001$. This proves (5) against all the paths of this type.
### Arbitrary entries and exits through either full end face

For a path reaching a horizontal face take its first and last visits to the boundary of the nonplanar portion adjacent to a planar face (the inner parallel at $a_*$). If it merely touches that contour, take its first and last contacts. These points have horizontal projections $p_1,p_2$ on the **same** convex planar inner parallel, even when the two contacts belong to different ends of the sphere. Denote by $v$ the shorter arclength on that curve between $p_1,p_2$. The convex curve dilation theorem gives
$$
 |p_1-p_2|\ge c v,\qquad c=.305.
 \tag{7}
$$
In detail, its perimeter is $L-2\pi a_*$ and its minimum halving chord is $2(1-a_*)$. Central symmetry pairs each point with its opposite at half a perimeter; the minimum radial distance is $1-a_*$, by the support lower bound with equality on the minor axis. The curve is simple and strictly convex because $\rho-a_*>0$. Maximum intrinsic-short-arc to Euclidean-chord ratio on a closed convex plane curve is attained by a halving pair. Thus the coefficient in (7) may be taken as $2(1-a_*)/(L/2-\pi a_*)\ge 2(1-.4981)/(4.847-\pi(.498))>.305$. See Ebbers-Baumann, Grüne and Klein, *Geometric dilation of closed planar curves: New lower bounds*, Lemma 11 (authors' full manuscript pp. 13–15), and its treatment of central symmetry in §5, https://www.sciencedirect.com/science/article/pii/S0925772106000782 .

The portion of the actual whole-surface path between the two contacts has length at least the Euclidean distance of their horizontal projections. This remains true even when it leaves the first face and visits a different face, runs on a raised graph, or winds repeatedly. Project the first and last legs onto the inner parallel by preserving normal angle; let their total projected tangential length be $b$. The triangle inequality on that circle gives $b+v\ge(s-\pi a_*)_+$. Their total transverse length is at least $D=2(H-F+l)$. Hence the total length is at least
$$
 \sqrt{D^2+b^2}+cv\ge D\sqrt{1-c^2}+c(b+v)
 \ge 2(1.25+l)\sqrt{1-.305^2}+.305(s-\pi a_*).
 \tag{8}
$$
For $0\le s\le4.847$ the excess of the last expression over $s$ is minimized at the largest $s$. Using $l>.782$, $a_*\le.4981$ and $\sqrt{1-.305^2}>.952$, that excess exceeds $.02$. Since $|w_1-w_2|\le.01$, (8) is strictly larger than the product distance. This proves (5) for all rectifiable paths, for all labels at once. In particular the physical distances at both endpoints between the opposite major-axis and minor-axis material pair are exactly $L/2$, though their extrinsic chords differ by 2. R1219's contradiction between those distances has been removed on the actual complete new body.

## Path length and the remaining static metric problem

The angularly invariant reference in the evaluator is $E=1$, $B=0$, $G=(R_0-a)^2$ through the cylinder and turn. In the planar part let $\bar k=C_b(R_0-a_*-j)+(1-C_b)(.5-v)$ and put $E=\bar k_v^2,\ G=\bar k^2$. The protected flat disk begins at $r_c=.45$. Because $\bar k_v<0$, the reference meridional distance from $w=0$ to the pole in the flat disk comparison is exactly
$$
 P=H+l+R_0-a_*>3.07. \tag{9}
$$
The true lower disk is flat. Under this reference the necessary cap-center path length is therefore strictly above the R1216 threshold. Even the new seed still needs its entire free shoulder to change. This can also be detected without the full local Gram tensor. From the lower protected waist edge, compare the same major/minor pair of phases but measure distance to the true lower disk center. At the major tip this distance is at least its spatial chord $\sqrt{4+(Z-F)^2}>2.655$. At the minor tip there is a true normal-section path of length at most
$$
 H-F+\int_F^H\frac{a'(w)^2}{2}\,dw+l+(1-a_*)<2.537.
$$
Here the neck uses $\sqrt{1+a'^2}\le1+a'^2/2$, and on the planar lower face the radial segment from the minor-axis first contact to the center has length $1-a_*$. The displayed bound holds for the true spatial field even where the protected annular coordinate changes. The minor-axis level can be followed at fixed normal angle throughout. These two bounds imply a strictly positive full-metric error floor for the **uncorrected** seed. The same source is provided precisely to allow independent spatial deformations on the free material where the different paths run.

### An invariant-metric sufficient condition for retaining the complete waist-distance property

This test deals with a proposed jointly designed target itself. It can be evaluated from its own three functions before one freeze, or applied as a theorem once they are frozen. It is a sufficient condition on that target. Neither $P$ alone nor equality of finitely many measured waist pairs implies the hypotheses.

Write the positive annular target as $E(w)dw^2+2B(w)dw\,dq+G(w)dq^2$, where $f=\sqrt G$ and
$$
 \sigma(w)=\int_0^w\sqrt{E-B^2/G}\,dw,\qquad
 \widetilde q=q+\int_0^w B/G\,dw.
$$
The two halves each use outward $w\ge0$, with the integrals separately on each half. The transformed angular clocks coincide in the common exact waist, where $B=0,\ f=R_0,\ \sigma=w$. The metric becomes $d\sigma^2+f(\sigma)^2d\widetilde q^2$. The upper Cartesian graph metric dominates its flat reference disk, and the lower disk has that metric exactly. At $r=r_c$ the terminal angular gauge is a constant rotation on each protected disk and can be continued over it. Allow different functions on the two halves if the following requirements hold on both. Set $w_*=H+l$, $\sigma_*=\sigma(w_*)$, $m=1.02$.
   
1. Up to $w_*$, $f\ge m$. Between $F$ and $w_*$ require
$$4(\sigma-F)^2\ge\pi^2(R_0^2-f^2)_+.$$
2. Require $\sigma_*-F\ge1.98$. After $w_*$ and through the annular endpoint $w_c$ at radius $r_c$, require $f(w)+\sigma(w)-\sigma_*\ge m$. At the pole of the flat disk comparison require $P-\sigma_*\ge m$, with $P=\sigma(w_c)+r_c$.

For a path staying inside both $w_*$ contours, its minimum angular factor is some $f_{\min}$. If $f_{\min}<R_0$, it occurs at a point outside the protected waist, where (1) of this list applies. Going there and back costs a radial variation of at least $|\Delta w|+2(\sigma-F)$. The angular variation in the common gauge is at least the shorter circular separation $\delta=s/R_0\le\pi$. Integrating the two nonnegative components gives a length squared at least $\Delta w^2+R_0^2\delta^2$, by the displayed inequality. If $f_{\min}\ge R_0$ the same result is immediate. This argument accommodates different depths of minimum $f$ and greatest excursion.

On the full material body there is also a short map to one Euclidean comparison disk. In gauge angle $\widetilde q$ take its radial coordinate $m$ throughout the inner band and $\max(m-(\sigma-\sigma_*),0)$ outside it on each side. Its absolute radial derivative is at most 1 and its value is at most $f$. Extend the construction over each plane disk with $\sigma=\sigma(w_c)+r_c-r$; hypothesis 2 ensures that the projected radius is at most $r$ and goes to zero at the pole. This defines a continuous 1-Lipschitz map for the length metric, including the raised upper graph. The two constant angular rotations used on the two disks need not agree with each other.

If a path meets either $w_*$ contour, take the first and last contacts. Their images in the comparison disk are on radius $m$. If $\phi\in[0,\pi]$ is their angular separation, the middle path costs at least $2m\sin(\phi/2)\ge2m\phi/\pi$, including for contacts at opposite ends. On the two outside legs from and to the waist the projected angular variation is at least $(\delta-\phi)_+$, the angular factor is at least $m$, and the total radial variation is at least $2(1.98)$. Thus the complete path costs at least
$$
 2(1.98)\sqrt{1-4/\pi^2}+2m\delta/\pi.
$$
Its excess over $R_0\delta$ is least at $\delta=\pi$ and exceeds $.24$. Hence it exceeds $\sqrt{R_0^2\delta^2+\Delta w^2}$, proving the equality of the full intrinsic product-waist distances for every target satisfying the conditions. For a position field inducing this target, the same statement then holds for that field's material distances.

The displayed reference satisfies every condition directly. On the neck $f\ge R_0$. On the turn $f=R_0-a$, and the proof following (6) verifies the stronger inequality with $s=\pi R_0$. Throughout the inner band $f\ge R_0-a_*>1.041$. For $w\ge w_*$, $\bar k$ decreases and $f+\sigma-\sigma_*=\bar k(w_*)=R_0-a_*$ up to the disk, and $P-\sigma_*$ has that same value. Also $\sigma_*-F=1.25+l>2.032$. Formula (9) is one scalar; the whole interval inequalities are separate. A sampled diagnostic of them is finite evidence, not a continuous bound.

The new evaluator supplies the static Cartesian six-jets and fixed protected pieces for genuinely free three-dimensional corrections outside the protected waist and disks. After joint design the actual three target functions must be frozen once; subsequent precision refinements must use those same functions. The estimates (3)–(5) certify the given comparison, not all arbitrary spatial corrections. The remaining construction calls for one corrected static world realizing the angularly invariant full Gram on both entire annuli to the required accuracy at that fixed target, with its own whole normal products and diameter. The shape and material witnesses persist for embedded fields that preserve the specified waist and the four isolated distinguishable upper markers without introducing identical new singularities.
