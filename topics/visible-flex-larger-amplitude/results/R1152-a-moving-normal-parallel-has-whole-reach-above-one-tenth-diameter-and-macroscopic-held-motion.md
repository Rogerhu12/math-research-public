# R1152. A moving normal parallel with whole reach above one tenth of the original diameter, a fixed open grip, and a terminal displacement above one fifth

We use the revised 2026-11-30 topic README. For one closed marked $C^2$ sphere and all $0\le t\le1$ we construct a continuous $C^2$ family with
$$
 D_0<8.65,\qquad \operatorname{reach}(F_t)\ge .94,\qquad
 \operatorname{diam}F_0(H)>2,\qquad \delta_{\rm hold}>1.90,\qquad
 \delta_{\rm E}>0 .
$$
Thus the reach fraction exceeds $.1086$ at *every* phase and the held fraction exceeds $.2196$. The zero-state metric is fixed on the entire sphere. The explicit comparison has a true terminal radial Gram discrepancy above $.54$ at one specified wall mark. Its other entries and its curvatures refer to derivatives of the same moving parallel. None of its metric discrepancies is transferred from the earlier thin cap. We give its source and full correction space. A fixed-metric solution and its accuracy under refinement remain open.

The small earlier exterior radius $.24$ is unusable by the principal-radius calculation in R1150. Simply putting a larger collar on its raw wall does not control opposite normals. Here the whole new solid is constructed by moving and reshaping a smoothly capped three-wave *core*, proving the core has no exterior normal overlaps from distance zero up through $1.90$, and taking its material exterior normal offset at distance $.95$. The two sides of the desired normal product both lie strictly inside the proved original interval. The true $C^2$ evaluator is **scripts/resume_20261130/r1152_moving_parallel_thick_sphere.py**, 6250 bytes, Git be39acdf7337b7f4e00e8482c733906be64c81c7. It reuses the elementary Cartesian second-derivative arithmetic, ellipse support and quintic polynomial from the R1148 source at Git b0ec76f7122cfa030d22d1f1cc09ca4436a99fcc. The fixed body, wave, rotating axis, normals, moving parallel and grip are specified below.

## 1. One closed core and one regular fixed atlas

Use the horizontal outward direction $n=(\cos a,\sin a)$, tangent $T=(-\sin a,\cos a)$, and ellipse-sum support
$$
 h(a)=\sqrt{\cos^2 a+.001^2\sin^2 a}
      +\sqrt{.0005^2\cos^2 a+.020^2\sin^2 a},\qquad c=h n+h'T .
$$
Each summand with semiaxes $l_1,l_2$ satisfies $h_i+h_i''=l_1^2l_2^2/h_i^3>0$. Write $b=.20,\ Z=3.06,\ Z_b=3.13,\ L_b=.010,\ R=.95$ and define the reference core side by
$$
 G_0(a,z)=(c+(b+e)n,z),\qquad
 e=.016\sin^6(\nu(z+Z))\quad (|z|\le Z),\quad
 \nu=\pi/2.04,\qquad e=0\quad (|z|>Z).
 \tag{1}
$$
Use $|z|\le Z_b$ on the actual closed body. The infinite extensions in §3 are only used to prove separation. Put $p=e'$ and $H=h+h''+b+e$. The horizontal original coordinates are denoted $X,Y$. Then $|Y|\le .237$ and the horizontal support at angle $a$ is $h+b+e\ge .220$. Indeed $h\ge|\cos a|+.020|\sin a|\ge .020$. We have
$$
 |p|<.040,\qquad p'_+<.118,\qquad |p'|<.229 .
 \tag{2}
$$
The maximum of $|p|$ is $p_*=(.016)(6\nu)(5/6)^{5/2}/\sqrt6>.038$. The factor in $p'$ is $6(.016)\nu^2 x^2(5-6x)$, $x=\sin^2(\nu(z+Z))$. The maximum of $x^2(5-6x)$ is $125/243$ at $5/9$ and its minimum is $-1$. In particular the sign of the curvature is genuine along each of the three repeated bumps, several of them directly in the turning zone of the new axis.

At either end the core has a convex lip. Set $j=P(v/L_b)$, $P(s)=10s^3-15s^4+6s^5$, $d_v=\int_0^v j(w)dw$ (here $j(w)=P(w/L_b)$), and $q_v=v-d_v$. The material lip with $0\le v\le L_b$ is
$$
        (c+(b-d_v)n,\ \pm(Z_b+q_v)).
$$
The two disks have boundary $c+(b-L_b/2)n$ and are at heights $\pm(Z_b+L_b/2)$. Use ordinary Cartesian coordinates inside the disks, including their centers. The lip unit normal has horizontal component $(1-j)n/s_v$ and axial component $\pm j/s_v$, where $s_v=\sqrt{(1-j)^2+j^2}$. Both components have zero first and second $v$ derivatives at each end. The meridian velocities end at $(0,\pm1)$ and $(-1,0)$ in outward-horizontal and axial components. The adjusted normal angle radius stays positive since $b-d_v\ge.195$. The lip and flattened face thus meet with matching two-jets after the natural change of variables; equivalently follow normal-angle rays in the disk with inward radial distance $v-L_b$. The straight side meets the first lip with the same physical $C^2$ jets, reflection changing the sign of the lower axial coordinate. The straight side with these two rounded ends and with $e$ suppressed encloses a convex set: its horizontal sections have support $h+b-d_v$, a concave function of world height on the upper part because $-j/(1-j)$ decreases. The lower half is its reflection. This convex comparator will be used only at the actual rigid ends.

## 2. The rotating axis and the material exterior parallel

The turn starts at $z_s=-3.06$, ends at $z_f=1.44$, has total length $T_0=4.50$, each ramp length $\rho=.50$, effective length $W=T_0-\rho=4$, and neutral offset $C=1.20$. Define $w=0$ below $z_s$, $w=1$ above $z_f$. On $[z_s,z_s+\rho]$ take $w'=P((z-z_s)/\rho)/W$ with initial value zero. Between ramps set $w'=1/W$; reflect $w$ on the upper ramp by $w(z)=1-w(z_s+z_f-z)$. The integrals on the ramps and middle sum to one. Hence $w$ is at least $C^3$ on the full line, $|w'|\le.25$ and $|w''|\le1.875/(\rho W)=.9375$. In fact $w'''$ is continuous at all joins because $P'$ and $P''$ vanish at both endpoints; this extra derivative is helpful when moving the normal of the core. Let $I_j(z)=\int_{z_s}^z w(s)^jds$; the actual polynomial primitives used by the code are zero below $z_s$ and affine above $z_f$, and $I_1(z_f)=2.25$.

Put $\sigma=.55t^2$, $d=1-\sqrt{1-\sigma^2}$, $l=\sqrt{1-d^2/4}$. In world $y,z$ coordinates let
$$
 \begin{split}
 \Gamma_y&=\sigma I_1-C\sigma^2 l^{-3}(w^2/2+dw^4/4),\\
 \Gamma_z&=z-dI_2-C\sigma l^{-3}(w-d^2w^5/5),\\
 q&=\sqrt{1-d^2w^2(1-w^2)},\qquad
 U=(\sigma w,1-dw^2)/q=(\sin\phi,\cos\phi),\qquad
 E=(\cos\phi,-\sin\phi).
 \end{split} \tag{3}
$$
The direct identities
$$
 \Gamma'=mU,\quad k=\phi'=\sigma(1+dw^2)w'/q^2,\quad
 m=q[1-C\sigma(1+dw^2)w'/l^3],\qquad m+Ck\le q\le1
 \tag{4}
$$
follow by differentiating (3), using $\sigma^2=2d-d^2$ and $q^3\ge l^3$. Here $d<.165$, $l>.99659$, so
$$
  .802<m\le1,\qquad 0\le k<.162,\qquad |m'|<.752,\quad |k'|<.622 .
 \tag{5}
$$
For example $k\le.55(1.165)/[4(.99659)^2]$ and
$m\ge .99659[1-1.20(.55)(1.165)/(4(.99659)^3)]$. For $|q'|$ use $.165^2(.25)/.99659<.0069$. The derivative before the prefactor $\sigma$ in the turn numerator is at most $.33(.25)^2+1.165(.9375)<1.114$. Thus $|m'|<.0069+1.20(.55)(1.114)/.99659^3<.752$ and $|k'|<.55(1.114)/.99659^2+2(.162)(.0069)/.99659<.622$.

Move the entire core by $f_t(X,Y,z)=Xe_x+\Gamma(z)+YE(z)$. On the side $G_t=f_t(G_0)$, write $A=m-kY>.763,\ B=\sqrt{A^2+p^2}$ and $n_h=n_x e_x+n_y E,\ T_h=T_xe_x+T_yE$. Then
$$
 G_a=HT_h,\qquad G_z=p n_h+A U,\qquad N=(A n_h-pU)/B .
 \tag{6}
$$
Both ends are in rigid motions because the clocks are constant on open neighborhoods of the whole lips and disks. On the entire sphere define
$$
                              F_t=G_t+R N_t .
 \tag{7}
$$
The normal here is the actual *current core normal*, including the axial term of (6). The position is not in general $f_t(G_0+RN_0)$. Form (7) and its material derivatives are used in all charts. The side $e$ is $C^5$ at both external joins; $m$ and $k$ are at least $C^2$. Equations (3) and (6), with the positive lower bound on $B$, give spatial $C^2$ dependence of $F_t$ and strong $C^2$ continuity in $t$. The rigid lip charts and faces in §1 have the same normal jets on their boundaries and the same actual pose as the adjoining side. There is a single closed marked sphere with one continuous outward normal. These regularity statements hold at $t=0$ as well.

## 3. All exterior normal products of the moving core

We prove joint injectivity for every point of the closed core and every $0\le s\le1.90$. First extend (1),(3),(6) to both straight infinities. In the orthonormal frame $T_h,G_z/B$ the entries of the core second form with normal $N$ are
$$
 b_{11}=-A/(HB),\qquad b_{12}=kpT_y/B^2,\qquad
 b_{22}=\frac{Ap'+(A^2+2p^2)k n_y-p(m'-k'Y)}{B^3}.
 \tag{8}
$$
To see the last expression differentiate $G_z$ to obtain $p'n_h+A k E+(m'-k'Y-2kp n_y)U$. In the first entry $H=h+h''+b+e$ is the *true* angular radius, including the ellipse curvature. The first entry in (8) is negative. The mixed entry has magnitude below $.162(.040)/.763^2<.0112$. For the last we need its upper bound, since the intended offsets are exterior. From (2),(5) and $B\ge A$,
$$
 b_{22}\le \frac{.118}{.763^2}
 +1.01\frac{.162}{.763}
 +\frac{.040(.752+.622\cdot .237)}{.763^3}<.499 .
 \tag{9}
$$
We used $(1+2v^2)/(1+v^2)^{3/2}<1.01$ for $|v|\le .040/.763$. Hence $\lambda_{\max}(b_{ij})<.511$. The shape operator convention in (8) gives tangent map $I-sS$ at exterior signed distance $s$. It is invertible for the *entire* interval $[0,1.90]$. The potentially large negative angular eigenvalue expands the exterior parallel.

For $P_s=G_t(a,z)+sN_t(a,z)$ select the axial parameter $\bar z$ by
$$
                         (P_s-\Gamma(z'))\cdot U(z')=0 .
 \tag{10}
$$
At the original $z$ the magnitude is $s|p|/B$. For $|z'-z|\le.30$ the absolute $E(z')$ component of $P_s-\Gamma(z')$ is at most $.237+1.90+.162(.30)^2/2<2.145$. Indeed the $y,z$ part before subtracting the local axis displacement has norm at most $|Y|+s$, and the projection of the latter displacement onto its terminal perpendicular is bounded by $\sup m\,\sup k\, |z'-z|^2/2$. The derivative of the left side of (10) is $-m+k(P_s-\Gamma(z'))\cdot E(z')<-.454$. Because $1.90(.040)/.763<.30(.454)$, a unique root exists in this interval, with $|\bar z-z|\le1.90|p|/(.763\cdot.454)<5.49|p|$. If $p=0$ take $\bar z=z$. This selects roots in one genuine world chart. In fact $\Gamma(z')+X'e_x+Y'E(z')$ is injective on $|Y'|<2.15$. For fixed $Y'$, physical vertical height has derivative $(m-kY')\cos\phi>0$ and ranges over the whole line. With vertical height fixed the derivative of physical horizontal $y$ in $Y'$ is $1/\cos\phi>0$.

Let $V=P_s-\Gamma(\bar z)$. Projecting the intervening axis displacement against $N$ costs at most $|\bar z-z||p|/B+.162|\bar z-z|^2/2$. It follows that
$$
 V\cdot N\ge \frac{.220}{\sqrt{1+(.040/.763)^2}}+s
       -[5.49/.763+.081(5.49)^2](.040)^2>.20 .
 \tag{11}
$$
The polar radial vector of the *whole offset* is thus nonzero, with strictly positive outward normal component. At fixed $s$ the map from this regular offset to $(\bar z,\arg V)$ is a local diffeomorphism: in the globally injective axial chart the missing coordinate varies in the world radial direction, which is transverse by (11). The map is proper since $|\bar z-z|<.22$. Its image is open and closed in the connected infinite cylinder and it is a covering. On either straight infinity it is the ordinary polar parameter of the convex curve $c+(b+s)n$ enclosing zero; its outward normal angle radius is positive and that curve has exactly one point on each directed ray. The covering has one sheet. Thus every level is a single positive radial graph. Following one fixed $\bar z$ and one fixed polar direction as $s$ varies, its radius derivative is $1/(N\cdot\widehat V)>0$: differentiating the offset at a fixed label gives $N$ and changing the label adds a tangent vector. This establishes joint injectivity between arbitrary side points and arbitrary, possibly distinct levels.

Now cut at $z=\pm3.10$ inside the true rigid collars. There $k=p=0$ and $\bar z=z$. Throughout the chart $|Y'|<2.15$, at fixed $X',Y'$ the projection on the *chosen cut-frame axis* has derivative $(m-kY')\cos(\phi-\phi_{\rm cut})>0$. Thus the inner side product stays between the two actual cut half-spaces. On the end beyond each cut the closed-core normal product coincides with the exterior product of that end of the rigidly moved convex comparator of §1. Such exterior rays are jointly one-to-one by uniqueness of Euclidean projection on a convex body, and at $s=0$ by regular embeddedness. The cap rays have the outward sign of the cut-frame axial component, hence remain beyond their own cut half-space. Straight neighborhoods of the two descriptions agree. The two distant caps cannot intersect each other: the lower product is below the lower cut in world vertical height. At the upper cut the world axis height is at least $-3.06+.802\sqrt{1-.55^2}(6.12)>1.03$. In its rigid cut frame the exterior cap product has transverse $y$ magnitude at most $.221+1.90$ and nonnegative axial advancement. Its vertical height is therefore above $1.03-.55(2.121)>-.14$, strictly above the lower cut. This proves the claimed global, two-parameter normal injectivity.

For $F_t$ in (7), its outward unit normal at a given core label is the same $N_t$. The regular orientation follows along $0\le s\le R$ from the eigenvalue bound and the rigid end normals. On the compact closed sphere the signed normal product through $|v|\le .94$ is exactly $G_t+(.95+v)N_t$ with $.01\le.95+v\le1.89$. It is regular and jointly injective by the preceding global result. Any nearest point from a distance less than $.94$ must be reached along such a normal; existence follows by compactness, uniqueness by joint injectivity. Therefore $\operatorname{reach}(F_t)\ge .94$ for every phase. The proof controls arbitrary cross-cap, side-to-cap, same-side and opposite-side pairs as well as all local directions.

## 4. Diameter, grip, support and the quotient including reflections

All initial core points have $|z|\le3.14$ and horizontal norm $\le1+.020+.20+.016=1.236$. The whole original parallel is therefore in the centered ball of radius $\sqrt{3.14^2+1.236^2}+.95$, so $D_0<8.65$. The opposite disk centers give $D_0\ge2(3.13+.005+.95)=8.17$. On the lower face select
$$
                     H=\{(x,y):-1<x<1,\ -.03<y<.03\}.
$$
The ellipse Minkowski sum contains $[-1,1]\times[-.020,.020]$ and the end disk has additional padding $.195$. Thus this open rectangle is strictly inside the regular face. Its diameter exceeds two, so is $>.2D_0$, and (7) fixes it pointwise.

For any actual phase and any unit direction $v$,
$$
       \max F_t\cdot v=\max G_t\cdot v+R .
 \tag{12}
$$
The upper bound is immediate. At a maximum of a linear function on the embedded closed core, its outward normal is $v$ (the interior lies in the closed supporting half-space). At that label equality holds. The initial core has $y\le.237$. At terminal phase the upper $n=e_y$ core rim point has $y=\Gamma_y(z_f)+(3.13-z_f)(.55)+.221\sqrt{1-.55^2}$. Therefore the difference of whole-image upper $y$ supports is at least
$$
 .55(2.25+1.69)
 -1.20(.55)^2(.99659)^{-3}(.5+.165/4)
 +.221\sqrt{1-.55^2}-.237>1.90 .
$$
This support difference lower-bounds the distance of a terminal maximizer from *every* initial point. Both parallels in (12) add the same $.95$. For an explicitly marked terminal maximizer on the upper lip, take $n=e_y$ and the unique $v$ satisfying $P(v/L_b)=.55/(\sqrt{1-.55^2}+.55)$. The core lip normal then equals the world $+y$ direction and, by convexity of the rigid end, the lip point supports that cap at least as far as the chosen core rim. The same bound thus holds for a definite terminal lip mark of the outer sphere.

At $t>0$ the enclosed volume of the moving core is strictly smaller than at zero. Indeed the map $f_t$ is injective on the filled core by the axial chart above. On a horizontal initial section its spatial Jacobian is $m-kY$; the section is centered in $Y$. The volume change is $\int (m-1)|\Omega(z)|dz<0$, since $m\le1$ everywhere and $m<1$ where the turn is active. The closed core and terminal core cannot be congruent. A Euclidean congruence of the *outer* spheres, direct or reflected, would map the bounded components and their outward normals correspondingly. The inverse formula $G_t=F_t-RN_{F_t}$ would give a congruence of the marked-as-sets cores, which is impossible by volume. Finally the congruence orbit of a fixed compact nonempty surface is closed in the Hausdorff distance: near approximations bound translations and $O(3)$ is compact. Consequently $\delta_{\rm E}>0$ for the actual exterior spheres.

## 5. All cap chords, signed curvature availability, and the uncompensated Gram row

Every material point on either entire true cap at all phases is $f_t$ applied to its original exterior position, because (3) is rigid in its neighborhood. The original cap $|y|$ is at most $.221+.95=1.171<C$, including all lip points and disk interiors. The segment between any two cap marks stays in that slab. The three ambient singular values of $f_t$ on the slab are $1,1,m-kY$ with $0<m-kY\le1$ by (4),(5). Integration on the actual straight segment proves each cap-to-cap spatial chord is at most its original Euclidean length. Thus no pair of prescribed comparison cap marks exceeds the available length of any original material path. The subsequent correction space releases all cap marks outside the grip.

On the original wall, the normal is $(n,-p)/\sqrt{1+p^2}$. With $a$ increasing and $z$ increasing the signed intrinsic density on the core is $-p'/(1+p^2)^{3/2}\, da\,dz$. This follows either from (8) at $t=0$ and the area element $H\sqrt{1+p^2}$ or by differentiating the normal on the sphere. The outward $.95$ parallel has exactly the same signed Gauss area on each corresponding subset: it has the identical normal there, and its orientation has persisted through regular exterior parallels. On each consecutive bump $p$ goes $0,p_*,-p_*,0$ monotonically on the three respective pieces. The positive area on all three full material bumps is
$$
                 12\pi p_*/\sqrt{1+p_*^2}>1.42 .
$$
As a check on the change of input, the two fixed comparison cap axes turn through angle $\arcsin .55$, so the full spherical lune between their equators with a given choice of opposite derivative signs has area $2\arcsin(.55)<1.17$. The signed positive area just computed exceeds the entire scalar requirement for such a lune. A scalar area surplus does not solve the Cauchy or Gram equations.

The one fixed target is $g=F_0^*(dx^2+dy^2+dz^2)$ in the actual atlas. On any core chart with first form $I$, second form $b$ and shape operator $S=I^{-1}b$, the two tangents of (7) have exact first form
$$
                    g_t=I_t-2R b_t+R^2 b_t I_t^{-1}b_t .
 \tag{13}
$$
This identity follows from $dF=dG(I-RS)$ and applies to the actual nonzero mixed entry of (8). On the zero-angle-turn portions carrying an axial slope it still uses the same true normal marking. The direct source also differentiates (7), so all three entries and actual second derivatives can be recomputed without differencing a table of normals. At the fixed wall station $a=\pi/2,\ z=-1.02$ one has $p=p'=e=0$ analytically. It is in the constant-$w'$ portion. Thus $N=n_h,\ N_z=-kU$ there, and
$$
       (g_0)_{zz}=1,\qquad (g_1)_{zz}=[m-k(.221+.95)]^2
        \le[1-(.55/4)(1.20+1.171)]^2<.455 .
 \tag{14}
$$
We used $k\ge .55/4$ and $m+Ck\le1$; the bracket is positive. Hence this macroscopic thick seed has a real relative radial discrepancy greater than $.54$. Formula (13) includes the other entries; there is no assertion of exactness of an angular or mixed entry on a generic turning station with $p\ne0$.

The scientific evaluator accepts the wall $(a,z)$, each lip $(a,v)$, Cartesian coordinates on each face, and an optional polar chart on the face away from its central singularity. The output keys are $p,a,u,aa,au,uu$ for the Cartesian position and its five material derivatives. It obtains $w,w',I_1,I_2$ from exact piecewise polynomial formulas, $e,p$ from the same sixth-power wave, and $N$ from (6). The two-jet is the derivative of the position in (7), not a separately interpolated normal target. The full optimization uses three Cartesian coefficient components, both trigonometric phases in all spatial directions and temporal modes fixing $t=0$. Its smooth common ambient mask is zero on the open grip and one away from its immediate neighborhood. It uses no hard terminal rim, cap, or wall pose. Each corrected word must pay its own $g$, signed normal pairs, curvatures, grip, held and Euclidean-quotient comparisons. Finite measurements and refinement remain distinct from the analytic all-phase reach result for the explicit zero word. No numerical return or convergence is claimed here.
