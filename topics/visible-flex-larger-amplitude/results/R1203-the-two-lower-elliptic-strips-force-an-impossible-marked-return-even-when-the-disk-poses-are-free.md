# R1203. The two lower elliptic strips force an impossible marked return, even when the disk poses are free

2026-11-30 UTC. For the actual R1199 initial metric, its specified **final shapes of both disks** are incompatible with an exact $C^2$ isometry having the required reach. One may alter all the wall positions, choose any three-dimensional spatial trajectories or material coordinates inside it, and assign either disk its own rigid pose. The comparison uses two opposite marked meridians. It does not use planar angular curves on the unknown part of the surface. It concerns exact isometries; it gives no one-part-per-million lower bound for maps controlled only in the $C^0$ norm of their metrics.

Changing the lower disk's shape clock removes this particular obstruction. We give a fully defined closed family on the original material sphere and the same $g$. The whole lower half, including both complete elliptic strips, now realizes that metric exactly, as does the upper disk. The whole marked return and both sets of seam jets are specified. This family has the original diameter, fixed grip diameter above $.616$, whole held distance above $.547$, and positive quotient distance. Only a positive all-phase tube is proved for this modified comparison. Its actual upper transverse strain is exhibited at the end.

## 1. The two real lower Cauchy problems

Keep the fixed material labels, footprint and unbent meridian of R1199 and R1201. Write $q(u),z(u)$ for the original profile at clock 90, $u\in[0,2L]$, midpoint $u=L$, $h=.58$, $.915<L<.917$. The upper lip is at $z=0$, the midpoint at $z=-h$, and the lower lip at $z=-2h$. Thus $(q')^2+(z')^2=1$ with $q(0)=q(2L)=0,\ q(L)=h$ and $z'(L)=-1$. The top and bottom disks have the two distinct fixed two-dimensional metrics of R1199. Take any open angular interval strictly inside a scalar pulse plateau, where $\rho=\rho_*=.0162$. On the two opposite straight sides the same original material ordinate $y$ is available on the entire interval, and $a=a'=0$. On **both** of these full material strips the original metric is
$$
 g=du^2+H(u)^2dy^2,\qquad H=1-90\rho_*z,\qquad K=90\rho_*z''/H .
 \tag{1}
$$
On the lower open half $L<u<2L$ put $w=2L-u$. Then $z=-2h+d(w)$, where $d'=\sin\gamma$ with $\gamma$ the R1199 quarter angle. Therefore $z''=\gamma'(w)\cos\gamma(w)>0$ there. On the first angular-speed ramp $\gamma(w)$ is a positive constant times $w^2$. Thus $K=w k_1(w)$ at the lower lip, with $k_1$ positive smooth from the advancing side. The metric (1) is $C^2$ across both interior quarter-clock joins, where $\gamma'$ is continuous. At the lip $H'(2L)=0$. The disk itself has a whole $x$ collar with $a=0$, whose physical angular coordinate is a parallel to $\Gamma_c$.

More generally write $c_b\ge90$ for the lower disk's final shape clock, $\lambda_b=90/c_b$, and use $T_b,N_b,\Gamma_b,Z_b$ with the R1199 convention $N'_b=-c_b\rho T_b$. The bottom disk has height $-2\lambda_b h$ in its own normal coordinates. Allow one arbitrary Euclidean motion $R_b,d_b$ of the entire marked disk. First work in that disk's frame. On the two lower sides an explicit continuation is
$$
 C_\pm(u,y)=\left(\ \pm[Z_b(.417)+Q_b(u)],\
      \Gamma_b(y)+\lambda_b z(u)N_b(y)\right),\qquad
 Q_b(u)=\int_u^{2L}\sqrt{1-\lambda_b^2 z'(v)^2}\,dv .
 \tag{2}
$$
For $\lambda_b<1$ this is regular with both derivatives up to the midpoint. At $\lambda_b=1$ the appropriate lower square root equals $-q'(u)$, hence $Q_b=q$ on the lower half. Differentiation gives the three scalar products $1,0,H^2$ exactly. At the lower rim $Q_b=0$, the outgoing transverse tangent and its second derivative agree with the disk continuation (the transverse tangent as $u$ increases is $\mp e_x$). The angular tangent is $H T_b$, the mixed derivative is zero, and the angular acceleration is $Hc_b\rho_* N_b$ there. The latter has a nonzero surface-normal component. Thus the initial two-jet is data of the stated lower disk, including its physical normal, throughout an open angular interval. Rigid motions preserve these comparisons.

We explain why even an unknown nonplanar $C^2$ isometry must agree with (2) on the entire lower half over this interval. The curved-parabolic Cauchy comparison of R944, with the simple-zero elliptic estimate of R948, applies here with order one. Its hypotheses are the uniform one-sided expansion $K=w k_1>0$ above, an angular interval with nonzero angular normal curvature, common spatial two-jets, and a smooth one-sided comparison and metric next to the base. Here $H'(2L)=0$, so the osculating flat material metric in the proof is simply $dw^2+H(2L)^2dy^2$. For clarity, that argument takes three constant spatial heights close to the normal, an oblique geodesic coordinate with nonzero height Hessian in its own direction, and a partial Legendre transform in this direction. The height equation after subtraction and flattening the data interval has principal part $V_{tt}+2B V_{tx}+C V_{xx}$ with $C\asymp t>0,\ C_t\ge c_*>0$, $B=O(t)$ and bounded first derivatives. The competitor is only $C^2$: the transformed principal coefficients depend on first jets, and are $C^1$. The $t-Mt^2+\eta x^2$ weight with $M$ sufficiently large absorbs the bounded mixed coefficient in the gradient matrix by its positive $tt$ entry proportional to $M$ and positive $xx$ entry $C_t$. The lower orders are bounded in this simple-zero case. Integration by parts with zero value and first derivatives on the base then gives equality in an open one-sided neighborhood. This is the simple-zero argument of R948's section on curved-boundary comparison, not analytic uniqueness imposed on a competing surface.

Inside the open connected positive strip the R848 open-set continuation applies. In nearby height directions where both covariant Hessians have the same definite sign the difference satisfies the planar divergence equation with principal tensor $\operatorname{cof}_g(\nabla^2(v+\widetilde v))$ and bounded curvature drift $3K\,d(v+\widetilde v)$. On each smaller disk this is uniformly elliptic, and planar weak unique continuation gives equality. The metric on the whole open strip is $C^2$ and $K$ continuous, including the two joins of $\gamma'$. The cofactor commutation and weak continuation in R848 use precisely this regularity. Consequently the interior joins do not stop the extension. Using three height directions, then continuity at $u=L$, forces the world position **and tangent** of (2) at the midpoint of each strip. No continuation onto the negative upper half is required.

## 2. An estimate independent of both disk poses

Fix one $y_*$ on that plateau. Set $Q=Q_b(L)$ and $s_b=\sqrt{1-\lambda_b^2}$. In one world frame put $e=R_b e_x$ and $e_a=R_a e_x$, where $R_a$ is the freely chosen orthogonal part of the upper disk's pose. The two forced midpoint positions in that frame have the form $V\pm[Z_b(.417)+Q]e$, and their tangents for increasing $u$ have scalar product $-s_b$ with their respective outward unit directions $\pm e$. The two marked upper lip positions are $W\pm Z_a(.417)e_a$, where $Z_a$ corresponds to the upper shape clock. Both $V$ and $W$ depend on the true $y_*$ and the poses; they are common to the two signs within each pair. Therefore at least one of the two upper lip-to-midpoint chords has projection on its own outward direction at least
$$
 Q+Z_b(.417)-Z_a(.417)(e_a\cdot e).                              \tag{3}
$$
The translations have canceled in the average of the two *different signed* projections. In the R1199 final prescription both clocks are 180, so (3) is at least $Q$ for all relative poses, including reflections.

The two actual $u$-curves of the putative upper wall are unit-speed geodesics by (1), since both Christoffel symbols with lower indices $uu$ are zero. Their ambient curvature is bounded by $1/r$ if the whole closed surface has reach at least $r$. This uses the normal curvature of an actual geodesic, not the second derivative of an arbitrary material path. Set $\vartheta=\arccos(-s_b)=\pi-\arcsin\lambda_b$. Along either geodesic the angular distance of its unit tangent from the chosen fixed outward axis is at least $\max(0,\vartheta-(L-u)/r)$, by the spherical length bound on its tangent. For $r\vartheta\le L$ integration gives
$$
 L-(\text{chord projection})\ \ge\ r(\vartheta-\sin\vartheta).
 \tag{4}
$$
Any lower bound for reach may be used as $r$. In particular $r=.0616$ is available from the required $.1D_0$ and the original grip diameter $>.616$, and $r\pi<L$.

At $\lambda_b=1/2$ the terminal angle is $5\pi/6$, while the true lower development gives $Q\ge(\sqrt3/2)L$. Accordingly (3) bounds the left side of (4) by $L(1-\sqrt3/2)<.123$. Its right side at the conservative radius is $.0616(5\pi/6-1/2)>.130$. This proves the contradiction for unrestricted physical upper walls. For the actual original $F_{90}$ the two midpoint points on opposite $x$ sides already give the stronger $D_0\ge2(Z_{90}(.417)+.58)>1.99$. Neither extra thickness nor angular integration is needed for the strict discrepancy.

The source of this estimate is the lower cap's angular normal curvature as well as its marked position. Matching only its two-dimensional intrinsic metric does not force clock 180. At clock 90 its real lower developments have $Q=.58,\ s_b=0$. The angular price in (4) is then $r(\pi/2-1)$ rather than $r(5\pi/6-1/2)$. Even at $r=.265$ the original upper length surplus $L-.58$ exceeds this price by more than $.18$. This is the numerical margin in that particular test, not a solution of the whole upper boundary problem.

## 3. A changed lower shape on the original fixed metric

Here is a genuine replacement, fixing the entire lower hemisphere's shape throughout the motion. Use positive-tail world coordinates in each clock. Specifically let $J(y)=\int_y^\infty\rho$, $\theta_c=-cJ(y)$, $T_c=(\cos\theta_c,\sin\theta_c)$, $N_c=(-\sin\theta_c,\cos\theta_c)$. Anchor $\Gamma_c(y_+)= (y_+,0)$ at $y_+=.20$ and integrate $\Gamma'_c=T_c$ to either side. This selects a rigid frame of each R1199 moulding and keeps the positive straight tails on the same marked line. Write $B=-a^2/2,\ A_c=B/c,\ Z_c(x)=\int_0^x\sqrt{1-(B'/c)^2}\,dx$. The unbent closed carrier has its *original* two meridians and footprint, regardless of phase.

Let $\chi(z)=0$ for $z\le-h$ and $\chi(z)=1$ for $z\ge0$. On $[-h,0]$ take its derivative to be the normalized constant plateau with equal cubic smoothstep ramps on the first and last .01 of the normalized interval. Its integral is one and $0\le\chi'\le1/[h(.99)]<1.742$. Define
$$
 c(z,t)=90(1+t\chi(z)),\qquad d(z,t)=.55t(1-\chi(z)),
$$
$$
 G_t(x,y,z)=\big(Z_c(x),\,\Gamma_c(y)+(A_c(x)+z)N_c(y)+d(z,t)e_z^{\,p}\big),
 \qquad e_z^{\,p}=(0,1)\text{ in the last plane}.                \tag{5}
$$
At $t=0$ this is the original $F_{90}$ in a rigid frame. The fixed target is its genuine first metric. On the **whole lower half** $z\le-h$, (5) is exactly that original immersion translated by $.55t e_z$. Its complete three Gram entries, all angular periods, two elliptic strips, corners and disk are consequently exact. It realizes the new clock 90 and the actual lower Cauchy output in (2). The upper disk is the exact original clock-$90(1+t)$ upper disk in its positive-tail frame. Formula (5) on the upper return specifies its actual boundary jets at both ends. In particular $\chi'=\chi''=0$ at both joins, and all original position jets match through order two. This is a strong $C^2$ time family.

We check global injectivity rather than assuming it for a stack of differently bent slices. Fix the physical first coordinate $X$. Since $Z'_c>.9988$, there is one $x=x(z,X)$. At each $z$ the first planar component of the last two coordinates in (5) is strictly increasing in $y$ onto the whole line. Its derivative is $(1-c\rho(A_c+z))\cos\theta_c\ge\cos(.407)>0$. Holding $X$ fixed, then holding this planar component fixed, the derivative of the last component with respect to $z$ is the following numerator divided by $\cos\theta_c$:
$$
 1+d'\cos\theta_c
  + c'\left[N_c\cdot\partial_c\Gamma_c+
       {a^2\over 2c^2}
       -{(\partial_x A_c)(\partial_c Z_c)\over\partial_x Z_c}\right].
 \tag{6}
$$
Indeed $\partial_c N_c$ is tangential, while fixing $X$ contributes $x_z=-c'(\partial_cZ_c)/Z_c'$. The sign of the curve primitive is useful. For $y<y_+$ integrate $-J(v)N_c(v)$ backwards, with $N_c(y)\cdot N_c(v)\ge\cos(.407)>0$. This gives $N_c(y)\cdot\partial_c\Gamma_c(y)\ge0$. For $y\ge y_+$ the derivative is zero. Also $|\partial_cZ_c|\le .255(4.36)^2/[90^3(.9988)]<.0000067$ from the one taper on either half-axis. Hence (6) exceeds $1-.55(1.742)-90(1.742)(.049)(.0000067)/.9988>.041$. This supplies both a genuine local Jacobian and strict ordering of all slices at given horizontal world coordinates. The entire compact carrier is therefore embedded. Its signed tube has some common positive radius by compactness in phase and the $C^2$ normal charts. This argument does not give $.1D_0$ at all phases.

The top grip from R1199 is unchanged except for a uniform height $-1/(2c_{\rm top})$. Register that height to the initial one by rigid translation. In the positive-tail frame $\Gamma_c(y)\cdot e_z^{\,p}\ge0$ throughout by the one-sided convex turning, $N_c\cdot e_z^{\,p}\le1$, and $A_c+z\le0$. Relative to the top grip, every point from (5) has signed height at least
$$
 z+d(z,t)-{1\over2c(z,t)}+{1\over2c_{\rm top}}.
$$
At $t=1$, $z+d(z,1)$ increases in $z$, and the lower bound on the whole final image is $-1.16+.55-1/180+1/360$. The initial bottom point under the grip has relative height $-1.16$. Hence the held Hausdorff distance exceeds $.547$, while $D_0<2.63$ and the grip diameter exceeds $.616$. The terminal upper cap at $a=0$ and $\rho=.0162$ has principal curvature $180(.0162)>2.9$; the original whole surface has all absolute curvatures below 1.9. Compactness up to bounded translations gives positive full $E(3)$ quotient separation.

Finally the upper departure is measurable directly in the same field. On the upper horizontal end at $x=0$ the positive-tail director is constant, and the transverse entry of (5) is
$$
 (q')^2+\left(1+d'+{c'\over2c^2}\right)^2(z')^2 .               \tag{7}
$$
It differs from the prescribed value one in the central plateau of $\chi'$ at the last phase. In any chart all remaining Gram entries are obtained from (5) by its ordinary chain rule, on the fixed carrier coordinates. The unknown correction is confined to the genuine upper return if these two new cap shapes and the now exact lower region are retained. This replacement removes the particular forced negative axial tangent of Section 2; no upper-wall existence or tolerance conclusion follows merely from removing it.
