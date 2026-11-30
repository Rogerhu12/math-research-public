# R1188. Every pointwise meridian length returns on the same thick finite-cap image, but its physical area deficit exceeds 7.3

On the closed R1186 image with both graph-cap amplitudes fixed at $.01t^2$, a single strong-$C^2$ path returns the entire original radial line element at every point, including into both full caps. The physical normal tube is at least $.94$ and the terminal whole-image displacement exceeds $.2D_0$. The construction solves a true length equation on every meridian and keeps all angular labels invertible. Nevertheless the area of this image is smaller than the original area by more than $7.3t^2$. No marking of the image has whole relative Gram error less than $.055t^2$. The missing metric requires a change in the physical surface.

## 1. A length deficit on every full meridian of the finite-cap carrier

Take the original R1176 inclusion $G(X)+J(Y)+h(z)=.98$ and the spatial field $W$ of R1186, equation (2) there. Write $\tau=t^2$. Its first stage compresses height by $\zeta=z-1.92\tau P(z)$ with $k=\zeta'>.623$ and $k=1$ outside $|z|<2.80$. Its second stage $\Psi$ applies the two finite horizontal graph primitives and the opposite vertical graph corrections. On the actual compressed surface
$$
                       \|D\Psi-I\|<.045\tau .                                \tag{1}
$$
Indeed in R1186 the horizontal diagonal deviations, $\lambda_Z,\lambda_{ZZ},|\nabla_{XY} B|,|B_Z|$ all have the same respective bounds multiplied by $\tau$, since $\lambda-1=.01\tau\chi$ and $k>.623$ uniformly.

Use the whole periodic polar label $s$ of the original horizontal ray and the original $z$ from $-H$ to $H$, $H=3.92$. This regular belt extends inside both prescribed caps, with open overlaps $3.91<|z|<H$. Its original position is $(R(s,z)e(s),z)$ for $e=(\cos s,\sin s)$ and $R$ the unique positive root of the original horizontal level. The gradient $g=(G',J')$ has length $q$, and $g\cdot(X,Y)\ge q^2+.08q$. Since $\sqrt{X^2+Y^2}<2.862$, its true radial derivative satisfies $g\cdot e\ge q^2/2.862>0$. In the core $q>1.31$ and $|p'|\le.1335$, so $|R_z|=|p'|/(g\cdot e)<.223$ and the original speed $v_0=|\partial_zF_0|<1.025$. On the whole belt $q^2\ge.93-.0002$ even at $H$, where the horizontal level is $.465$, and $|h'|\le1$. Thus $|R_z|<3.09$ throughout and
$$
    \int_{-H}^H v_0(s,z)\,dz
    <5.60(1.025)+2.24\sqrt{1+3.09^2}<13.05.                                 \tag{2}
$$
These bounds include the straight horizontal sectors. The speed after the first compression is $v_b=\sqrt{R_z^2+k^2}$. The true core speed reduction satisfies
$$
 v_0-v_b=(1-k)(1+k)/(v_0+v_b)\ge(1-k)(1.623)/(2.05).
$$
Since $\int(1-k)=1.92\tau$, (1) and (2) give a strictly positive length slack for every meridian:
$$
 \Delta(s,\tau)=\int_{-H}^H(v_0-|W_z|)\,dz
   >[1.623(1.92)/2.05-.045(13.05)]\tau>.93\tau\quad(\tau>0).                \tag{3}
$$
Also $\Delta=O(\tau)$ with its first two $s$ derivatives, by phase differentiation of the actual smooth finite formula on the compact belt. The spatial speed never vanishes. Reflection $\mathcal S_\tau$ about the plane of height $-1.92\tau/2$ satisfies
$$
              W(s,-z,\tau)=\mathcal S_\tau W(s,z,\tau)                        \tag{4}
$$
on the whole belt, including the signed vertical graph correction of R1186. On both cap overlaps $|W_z|=v_0$ because the graphs have their full original metric.

## 2. One periodic amplitude controls every actual length

Take a fixed even smooth bump $\chi$ supported in $(-2,2)$ and equal to one on $[-1,1]$. For an integer $K$ put $\omega=\chi(z)\sin(Kz)/K$ and
$$
 C(s,z,a,\tau)=W(s+a\omega(z),z,\tau),\qquad
 L(s,a,\tau)=\int_{-H}^H|C_z|\,dz.
$$
The angular argument is periodic. By oddness of $\omega$ and (4), $L(s,-a,\tau)=L(s,a,\tau)$ exactly. In particular $L_a(s,0,\tau)=0$.

Let $p>0$ bound $|W_s|$ from below on the whole compact regular belt and $p_1$ bound $|W_z|$ from above. For all sufficiently large $K$, $\int|\omega'|\ge c_1>0$ from $[-1,1]$. Then $L\ge p|a|c_1-2Hp_1$. Fix $A$ so large that this exceeds $13.05+1$ at both $\pm A$, independently of later $K$. For $|a|\le A$ let $v=W_z+a\omega'W_s$ at the shifted argument. Its norm is uniformly bounded below by the perpendicular component of $W_z$ relative to $W_s$ and above by a constant depending on $A$. Direct differentiation at fixed $s,z$ gives
$$
 v_a=\omega'W_s+\omega W_{zs}+a\omega\omega'W_{ss},\qquad
 v_{aa}=2\omega\omega'W_{ss}+\omega^2W_{zss}+a\omega^2\omega'W_{sss}.
$$
The Euclidean norm Hessian therefore yields
$$
 (|v|)_{aa}=(\omega')^2\,|W_z\times W_s|^2/|v|^3+O_A(K^{-1}).
$$
All omitted terms contain $\omega$, and $v\times W_s=W_z\times W_s$ exactly. The integral of $(\omega')^2$ is uniformly bounded below on $[-1,1]$. Thus $L_{aa}\ge c_A>0$ on $|a|\le A$, uniformly over $s,\tau$ and all sufficiently large $K$.

Use the positive root $a(s,t)$ of
$$
                        L(s,a,\tau)=\int_{-H}^H v_0(s,z)\,dz .                \tag{5}
$$
The range and strict convexity just proved, (2), (3) and $L_a(s,0,\tau)=0$ give exactly one such root for $t>0$ and $c t\le a\le Ct$. It is periodic in $s$, and $L_a\ge c_Aa$ at its true value. These estimates have constants independent of sufficiently large $K$.

The needed three derivatives of $L$ in $(s,a)$ are continuous with bounds independent of large $K$. In the integrand they involve only bounded $\omega,\omega'$ and up to four angular derivatives of $W$, or three angular derivatives of $W_z$. The horizontal soft primitive $L_{\rm soft}''=Q(\cdot/.01)$ is $C^2$ across the ends of easing; integrating twice yields the required $C^4$. The implicit horizontal radial root is regular as checked in Section 1. The actual $z$ cutoffs need only their stated transverse regularity. At positive time the ordinary implicit function theorem applies at every material label. Differentiating (5) once gives $|a_s|\le Ct$: the right side after subtracting the zero-amplitude length has derivative $\Delta_s=O(t^2)$ and $L_{sa}(s,0,\tau)=0$ with bounded $L_{saa}$. For two derivatives,
$$
 L_a a_{ss}=\Delta_{ss}-[L_{ss}(s,a,\tau)-L_{ss}(s,0,\tau)]
                   -2L_{sa}a_s-L_{aa}a_s^2 .
$$
Evenness gives $L_{ssa}(s,0,\tau)=0$. For each finally fixed finite $K$, uniform continuity of this third derivative near zero phase makes the bracket $o(a)$, and all other terms on the right are $O(t^2)$. Hence $a_{ss}=o(1)$. Extending $a(s,0)=0$ gives continuous dependence into spatial $C^2$ through time zero. The first-derivative bound just proved is uniform also for all large $K$. Choose one such $K$ with $\|\omega\|_\infty\sup|a_s|<1/2$. The substitution $(s,z)\mapsto(s+a(s,t)\omega(z),z)$ is then a diffeomorphism of the whole periodic material belt, identical on both end collars. Oscillation here changes marking and can change mixed strain; it does not change the physical image.

## 3. The pointwise radial metric, both ends and thickness

Let
$$
 V(s,z,t)=\int_{-H}^z|dC(s,r,a(s,t),\tau)/dr|\,dr,\qquad
 V_0(s,z)=\int_{-H}^z v_0(s,r)\,dr .
$$
For fixed $s$ the first is strictly increasing, with derivative bounded uniformly below. Their totals at $H$ match, with their entire dependence on $s$, by (5). Therefore there is one solution $\xi(s,z,t)$ of $V(s,\xi,t)=V_0(s,z)$ in $[-H,H]$ with $\xi_z=v_0/|C_z|>0$ at its true argument. Differentiating the implicit equation shows that $\xi$ depends continuously into spatial $C^2$ through $t=0$: $a$ and its first two spatial derivatives have this property, the speed stays positive, the field has fixed finite $K$, and at $t=0$ the two cumulative functions agree. On both complete cap overlaps $\xi=z$. On the lower one this follows from equality of the speeds there starting at $-H$; on the upper one it follows by integrating backwards from the *equal totals* at $H$.

On the belt now take the spatial map
$$
       \widetilde F(s,z,t)=W(s+a(s,t)\omega(\xi(s,z,t)),\,\xi(s,z,t),\,\tau).
$$
On the remaining polar disks take the actual R1186 caps. Both material substitutions are cylinder diffeomorphisms, with the identity on true open collars. Thus both full spatial jets weld there and the full angular period closes. The true tangent at fixed original ray has length $|C_z|\xi_z=v_0$ at each point. The original radial metric is exact throughout this field, and on both full polar graphs all three metric entries are exact. The open lower grip is kept pointwise. At every phase the physical image is **equal as a set** to the R1186 image. Its signed reach is at least $.94$, its terminal whole-image held displacement is at least $1.92$ and its terminal distance modulo rigid motions including reflections is positive. No perturbation argument transfers a curvature bound between distinct images here. The marked angular and mixed entries away from the caps generally change.

## 4. A physical area obstruction for all markings of the image

Let $A_0$ be the full original area. Without the three waist lobes the initial solid is convex and is contained in the box of side lengths $2.08,.16,5.80$ plus the radius-$1.50$ ball (R1172). Its area is at most that of the enclosing convex parallel body: integrate the areas of orthogonal projections over directions, using that the absolute projected normals of a convex boundary count its projected interior twice. The enclosing area is
$$
 2[2.08(.16)+2.08(5.80)+.16(5.80)]
     +2\pi(1.50)(2.08+.16+5.80)+4\pi(1.50)^2<131.
$$
This sums six faces, twelve quarter cylinders and eight spherical octants. Nonnegative $p$ shrinks the horizontal convex sections, so their perimeters do not increase, by the planar projection formula. The old straight-waist perimeter is bounded by $4(1.04+.08)+2\pi(1.50)<13.91$. In the waist the true normal horizontal velocity of a section per unit $z$ is $-p'/q$, giving area element equal to its own arclength times $\sqrt{1+(p'/q)^2}\,dz$. This determinant formula does not require horizontal rays to follow the normal. Thus the waist can increase the original area by no more than $5.60(13.91)(\sqrt{1+.103^2}-1)<.42$ relative to the enclosing argument. In particular $A_0<132$.

At each waist height the actual horizontal section contains the planar box with halfwidths $(1.04,.08)$ plus the disk of radius $1.31$, since each soft primitive is bounded above by half the squared positive part and $1.31^2/2<.98-.12015$. Its perimeter is therefore at least $4(1.04+.08)+2\pi(1.31)>12.70$. The first axis compression changes the area factor above from $\sqrt{1+(p'/q)^2}$ to $\sqrt{k^2+(p'/q)^2}$ without changing that perimeter. The difference, by the difference-of-squares identity, removes more than
$$
 12.70\,\frac{1.623}{2\sqrt{1+.103^2}}\int_{-2.80}^{2.80}(1-k)\,dz
                        >19.65\tau                                          \tag{6}
$$
units of actual area for $\tau>0$. The rest of the body is only translated at this stage. On the compressed reference (1) gives an area expansion factor at most $(1+.045\tau)^2\le1+.093\tau$ in the finite warp. Even if the whole compressed surface expanded by this amount it would regain less than $.093(132)\tau$. Therefore its actual area $A_t$ satisfies
$$
                         A_0-A_t>7.3t^2,\qquad t>0 .                         \tag{7}
$$
Every material diffeomorphism onto this same full image gives area $A_t$. If its full relative first-form operator discrepancy is $e<1$, the two eigenvalues of its metric relative to $g_0$ are both at least $1-e$, giving $A_t\ge(1-e)A_0$. Thus $e>7.3t^2/132>.055t^2$. For $e\ge1$ the threshold is immediate. This bound concerns the particular R1186/R1188 image, even if every label outside the grip and cap disks is released. A spatially different surface with additional physical area and the same cap poses is not excluded. The exact radial return, complete finite cap matches, macroscopic amplitude and true signed tube above do not by themselves pay the two remaining metric components.
