# The constant negative waist cannot carry any two positive isometric caps at the required thickness

**Proved.** In the small-parameter range of the [constant negative waist](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md) and the [four-mirror motion](R940-the-common-jacobi-strips-fit-on-a-moving-thick-sphere-and-the-metric-agrees-to-all-orders-on-every-mirror.md), including the [centered collision](R940-a-scalar-reciprocal-equation-links-the-whole-mirror-to-the-rim-and-a-centered-collision-reverses-the-required-sign.md), no two strictly positive disk fillings with a common metric in time can give the required tube. **Both disks may have arbitrary, different, nonradial metrics.** No pole position or interior motion is prescribed. It suffices to assume $C^2$ continuity in time. The obstruction is stable under vanishing perturbations of the rim data specified below.

This removes the restriction to a neighborhood of one top point in the [negative double winding argument](R940-a-conjugate-pair-with-a-negative-double-winding-rules-out-even-nonradial-positive-fillings-near-the-two-pole-motion.md). There is a new issue even in the limiting test on the unperturbed rim. The normalizing velocity at the top is completely unknown and need not remain bounded. Also one exceptional choice can make an entire boundary arc stationary in the test. We treat this arc and its two incident wave fronts below.

## Reduction to a first-order test on one old rim

Use $e=e_3$, $S=dN>0$. On each end use its own outward vertical coordinate, reflecting the lower end. The true motion retains the narrow positive collars. If a common-metric extension as above exists, the Gauss maps on its positive disks are single-sheeted onto the regions above their boundary normal graphs, as in the preceding argument. In fact the normal azimuth has degree one and is strictly increasing, the graph is below the equator, and Gauss–Bonnet gives area close to $2\pi(1+.29278)<4\pi$. At the initial time each end thus has an interior point $P$ with normal $e$. Put $H=P_3$.

At least one end has $H\le1.52$. Indeed the curvature at the central weak mirror has modulus $>3.30$, hence the required reach ratio forces initial diameter at most $10/3.30$. The two vertical heights sum to at most this diameter. Also the initial diameter exceeds $2.75$ by the two strong marks on the central curve, so the initial reach exceeds $.275$. For any other point $X$ of that disk put
$$
 V=X-P,\qquad z=H-X_3,\qquad h=V\cdot N .
$$
Then $z,h\ge .275(1-N_3)$. To see this follow the meridian of normals from $e$ to $N$. It stays in the Gauss image up to its endpoint and has spherical length $\alpha<\pi$. The normal-radius tensor is at least $.275 I$. The two projections of the integrated displacement use its quadratic form along the arc with weights $\sin t$ and $\sin(\alpha-t)$ respectively. At the weak rim endpoint $X_3>.267$ and $N_3<-.89$, so $H>.78$.

For precision argue by contradiction along a sequence of the small perturbations tending to the reference data. On the selected end take the infinitesimal bending of the mean of two sufficiently close poses by scaled subtraction as in the double winding proof. Its upward normal point tends to the initial one for each motion as the second time tends to zero. We take the time difference sufficiently small at each step. The mean disk remains positive, with $z,h>0$ off its normal point. These latter inequalities follow locally by strict positive curvature and elsewhere by compactness. Pass to a subsequence with $P$ converging, now using the same notation $P$ for the limit. It is bounded by the diameter and the fixed central marks. On the limiting rim
$$
 .78\le H\le1.52,\qquad z,h\ge .275(1-N_3).
$$

The prescribed rim first jets tend to the old upper boundary of the negative band at $\ell=.332$. Use its arclength $s$, tangent $E$, conormal $D$ into the disk and $N=E\times D$. The scaled difference field and its normal rotation component on the mean rim tend uniformly to
$$
 B=\rho E,\qquad \omega\cdot N=-v,\qquad
 1.0518<\rho<1.05183,\qquad .29277<v<.29280.
$$
Here $\rho=J/\sigma$, $v=J'/\sigma$ in the original band, with period $2\pi$ for the moving angle. As in the double winding proof the shift gives these values directly, and the small genuine change of plane curvature is taken sufficiently small after the narrow waves and curvature steps are fixed. Only the indicated uniform convergence of position, frame, velocity and normal rotation is required. There is **no** convergence assumption on the angular curvature.

At each step subtract the horizontal velocity $b$ at the mean disk's upward normal point from its bending. If bounded, pass to a limit $b$. If unbounded along a subsequence, divide by $|b|$ as well and take a limit. In this second case the formulas below hold with $\rho=v=0$ and $|b|=1$. Write $d_0=e\times b$. By the continuous case of the conjugate-pair argument the oriented trace
$$
 f=\frac{V\cdot(\rho E-b)}z,\qquad
 \psi=\frac{\rho D_3+vz+d_0\cdot N}h                                         \tag{1}
$$
must have **nonnegative winding everywhere off its image**. This passes to the limit by uniform convergence. In particular, for every smooth nondecreasing function $w$,
$$
 \oint w(\psi)\,df\ \le\ 0.                                                     \tag{2}
$$
This is Green's formula with multiplicity, integrating minus the winding against $w'$. It also follows by polygonal approximation using the degree formula for a $C^1$ loop. Here the limiting trace is $C^1$. To disprove (2) it suffices that $f'>0$ at every maximum point of $\psi$, by taking $w$ nonnegative, supported above a level sufficiently close to the maximum and positive at the maximum. Primes in the rim calculation mean differentiation by $s$.

## The maximum test with no unknown horizontal position or velocity

On the reference rim use the original coefficients
$$
 E'=-gD-kN,\qquad D'=gE-mN,\qquad N'=kE+mD,\qquad
 g=.93\tanh(.93\cdot .332).
$$
In both cases $v=g\rho$. Define
$$
 \omega=-\rho m E+\rho kD-vN,\quad
 \lambda=\omega_3,\quad
 L=D_3-(m/k)E_3>0.
$$
The strict sign follows from the certified $k>.255,\ kD_3-mE_3>.114$.

Let $T$ be the maximum of $\psi$, and at any point put
$$
 A=d_0+TP,\qquad U=A-TX,\qquad Q=U\cdot E,\qquad M=U\cdot D-\rho N_3 .
$$
Then
$$
 F=h(\psi-T)=\rho D_3+v z+U\cdot N\le0,\qquad F'=kQ+mM .
$$
At a maximum $F=F'=0$, hence
$$
 U\cdot N=-\rho D_3-vz,\qquad Q=-(m/k)M,\qquad
 M=(T+vN_3)z/L .
$$
The last equation follows by taking the vertical component of $U$. Differentiating (1) also gives
$$
 z^2 f'=h\big[(d_0-\psi V)\cdot D-\rho N_3-\rho k z\big].
$$
For instance expand $V$ in the $E,D,N$ frame and use
$d_0\cdot N=E_3 b\cdot D-D_3 b\cdot E$.
Thus at **every maximum**
$$
                       f'=\frac{h}{zL}(T-\lambda).                           \tag{3}
$$

The unbounded-velocity case is now impossible. The normal azimuth runs all the way round, so $T>0$, whereas $\lambda=0$. In the other case we have $T>1$. Indeed compare a point in column 4800 and its half-turn. Adding the two numerators and the two denominators separately cancels the unknown horizontal components of $b,P$, and the numerical comparison below gives
$$
 \rho D_3+vz>(X-He)\cdot N+.14 .
$$

A reflection of either coordinate reduces any chosen maximum to the original quarter from the weak to the strong ray, $X_1\ge0$, $Y=X_2\le0$. A reflection reverses the parameter, reflects $D,N$ and sends $E$ to minus its reflection. Transform $b$ by minus that reflection as well. This preserves $\psi,\lambda$ and changes the sign of $f$ together with the parameter, leaving $f'$ unchanged.

In the original quarter, wherever $N_2<0$ at a maximum, comparing $F$ with the point reflected in $Y=0$ forces $A_2\le0$. The equations for $U$ give at any maximum
$$
 A_2=I+(T-\lambda)J_2,\qquad
 J_2=Y+\frac{z}{L}\left(D_2-\frac mk E_2\right),
$$
$$
 I=\rho E_1+z\omega_2+Y\lambda
   =\rho(E_1+kR-mS_0)-v(zN_2+YN_3),\quad
 R=zD_2+YD_3,\quad S_0=zE_2+YE_3 .
$$
Indeed at $T=\lambda$ the three components of $U$ in the moving frame are $-\rho m z,\rho k z+\rho N_3,-\rho D_3-vz$ and the dependence on $T$ is affine. In particular **$I>0,\ J_2<0$ force $T>\lambda$**. For later use the exact derivative along the rim is
$$
 I'=\rho(k'R-m'S_0),                                                         \tag{4}
$$
by $\omega'=\rho(-m'E+k'D)$ and $(\rho E)'=\omega\times E$.

## Numerical part on the unchanged quarter

Use the [maximum verifier](../scripts/r940_check_the_maximum_of_the_boundary_conjugate_for_arbitrary_top_point_and_velocity.js) with the [original wave mesh and between-node proof](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md). It requires no arguments. In the table $x,y$ denote the auxiliary wave parameters, distinct from $X_1,Y$. Each comparison depending on $H$ is affine in it and is checked at both endpoints. The radii for the frame and angle data are exactly the original ones. In addition each position component uses $.00038$, and $x,y$ differ from the nearest nodes by less than $.00016$. All strict values below include the intervening material.

| Columns | Test |
| --- | --- |
| 4800 | $\rho D_3+vz-(X-He)\cdot N>.14$ |
| 0 through 5079 | $1-\lambda>.079$ |
| 5080 through 5181 | $I>.092$ |
| 5080 through 5349 | $J_2<-.255$, $N_2<-.719$ |
| 5182 through 5349 | $x-y>1.297$, $y<.35$, $S_0>.292$, $R+.33S_0<-.030$ |
| 5350 through 8192 | $x-y>1.352$ |

This proves the maximum test through column 5181. On $x-y\ge1.351$ the wave is exactly the spatially homogeneous one by the domain of dependence. That gives the circular end arc treated below. The remaining issue is the interval just before this arc, where $I$ tends to zero.

## Analytic sign up to the circular arc

In the notation of the wave proof let $d=.93$, $a=\alpha/2$, and $\nu=\eta+\chi$ where $\eta$ is the spin angle in that proof and $\chi$ its intrinsic gradient angle (called $\psi$ there). Thus
$$
 p=d\tan a,\quad q=d\cot a,\qquad
 k=p\cos^2\nu-q\sin^2\nu,\qquad m=(p+q)\sin\nu\cos\nu .
$$
Use $\alpha_*(y)$ for the homogeneous solution with constant initial value $\beta\in(2.591160,2.591165)$ and zero initial speed. Let $y_*$ satisfy $\int_0^{y_*}\sin(\alpha_*(t)/2)\,dt=.332$, and set $a_*=\alpha_*(y_*)/2$, $c_*=\cos a_*$. On $0\le y\le.35$ the homogeneous half-angle is between $1.280$ and $1.296$. Indeed first use $|\alpha_*''|\le d^2$, then $\sin\alpha_*<.57$ in the resulting interval. Thus $y_*<.35$, $.27<c_*<.29$. Also $\alpha_*'(y_*)/2=-gc_*$ by the homogeneous frame equations on the level.

Take a point in the last nonconstant part with $1.297<x-y<1.351$ and $y<.35$ in columns 5182 through 5349. Write $f_0$ for the initial angle function of the wave, and put
$$
 \Delta=\beta-f_0(x-y),\qquad \ell_0=1.351-(x-y)<.055.
$$
Then $0<\Delta<.84$ and $f_0'(x-y)\ge\Delta/\ell_0$. Indeed the increasing pre-blend solution at $1.296$ exceeds $.92$ by the initial acceleration bound $d^2\sin(.546)$ from below, using first the upper bound $d^2$ to stay below $\pi/2$. On this half of the quintic step its derivative is nonincreasing, so $1$ minus the step is at most remaining length times current derivative. The other factor in $\Delta$ is decreasing. In all the following characteristic comparisons the right initial foot is in the constant sector, since $x\ge(5182-.5)2.6/8192$ and $x+y<2.6$.

Here are details keeping errors proportional to $\Delta$ even at the end of the blend. At each time slice the past cone can differ from the homogeneous solution on a width at most $\ell_0$. The d'Alembert integral for $\alpha$ therefore bounds the sup difference on the cone by
$$
 \frac{\Delta/2}{1-d^2(.35)(.055)/2}<.505\Delta .
$$
Along the vertical to the point the solution differs only on the last $\ell_0$ of that vertical. Repeating the bound at each height $t$ with its own $\Delta_t=\beta-f_0(x-t)$, the half-cone formulas give
$$
 .245\Delta_t\le\alpha_*(t)/2-a(x,t)\le .255\Delta_t,\qquad
 .245\Delta_t\le\eta(x,t)\le .255\Delta_t .
$$
Indeed both leading differences are $\Delta_t/4$, and the perturbation of the two integral terms together is at most $d^2(.35)(.055)(.505)\Delta_t/4$. The intrinsic equations give
$$
 \ell_y=\sin a\cos\nu,\qquad \chi_y=-d\tanh(d\ell)\sin a\sin\nu .
$$
Since $\Delta_t$ is nondecreasing and $0\le\ell\le.35$, the second equation gives $|\chi(x,t)|\le .005\Delta_t$. For example its supremum through $t$ is bounded by $.93(.35)(.055)$ times that supremum plus the same coefficient times $.255\Delta_t$. Consequently $\nu\ge0$, $\chi\le0$, and at the point
$$
 .240\Delta\le\nu\le.255\Delta,\qquad
 0\le y-y_*\le.017\Delta,\qquad .245\Delta\le a_*-a\le.257\Delta .
$$
For the middle bound integrate the first equation. Its deficit from the homogeneous speed is at most $.255\Delta+(.255\Delta)^2/2$ on a length at most $.055$ and the homogeneous speed exceeds $.95$. The last bound follows since the homogeneous half-angle speed has modulus below $.09$ there.

By the characteristic equations
$$
 \left|a_x+a_y+gc_*\right|
 \le \tfrac12 d^2\big[(.055/2)(.505)+.017\big]\Delta<.014\Delta ,
 \qquad a_x>4.4\Delta .
$$
For the first inequality integrate the left-going characteristic back to the constant initial data at $x+y$. Only its final $\ell_0/2$ can see the perturbation. The second follows by adding the two characteristic equations, whose initial contribution to $2a_x$ is $f_0'(x-y)/2$ and whose homogeneous integral terms cancel. Their difference costs at most $d^2(.35)(.505)\Delta$.

Along increasing rim arclength,
$$
 x'=\cos\nu/\cos a,\qquad y'=-\sin\nu/\sin a,\qquad
 (a+\nu)'=(a_x+a_y)(x'+y')+g .
$$
The last identity follows from the connection $a_y\,dx+a_x\,dy$ in the wave frame and $\nabla_E E=-gD$. In particular $2<x'<3.71$, $-.25<y'\le0$, $\cos a\ge c_*+.20\Delta$, and $a'>8\Delta$ by $a'=a_x(x'-y')+(a_x+a_y)y'$. We get
$$
 0<(a+\nu)'<.5\Delta,\qquad \nu'<0 .
$$
For the lower estimate use $x'+y'\le1/\cos a$ and $.20g>.014$. For the upper use $1-c_*\cos\nu/\cos a\le .257\Delta/.27+\nu^2/2$ and $|y'|\le.30\Delta$.

Thus $k'>0$. Moreover $a+\nu>1.265$, $a+\nu<1.31$, and
$$
 m'+\cot(a+\nu)k'=\big(m_\nu+\cot(a+\nu)k_\nu\big)(a+\nu)'>0.
$$
Indeed along a line $a+\nu=C$ one has the identity $m=\cot C\,(d\tan C-k)$, and the factor in parentheses is $(p+q)(\cos 2\nu-\cot(a+\nu)\sin 2\nu)>0$. Hence $m'>-.33k'$. By (4) and the last two sign comparisons in the table, $I'<0$ all the way up to the homogeneous arc. The crossing into the constant region is unique in this part since $x'-y'>0$ there. On the homogeneous arc $I=0$ as computed next. This proves $I>0$ before that arc and completes the strict maximum test on the nonconstant part.

## The exceptional whole arc also gives negative winding

On the homogeneous arc $k=k_*=d\tan a_*$ and $m=0$. At the strong mirror $E_3=0$ and $E'_3=0$ (the latter also follows from the spatially homogeneous revolution solution). To justify the second equality directly, the constant input portion of the initial plane curve is a circular arc with vertical normal to its plane. Its wave development on the domain of dependence is equivariant under shifts of $x$ and the corresponding rotations about the vertical through the circle center, by uniqueness of the frame equations. In particular $E_3=0$ throughout that part at fixed $\ell$. Hence
$$
 \omega=\lambda_* e,\qquad \lambda_*=\sqrt{\rho^2 k_*^2+v^2}>0,
 \qquad \rho E=\lambda_* e\times(X-C)
$$
for a constant center $C$ on the plane $Y=0$. Indeed $gD_3+k_*N_3=0$, $D_3>0$ and $E_3=0$. This proves $I=0$ on the arc. The two opposite arcs have distinct horizontal centers. At the strong mirror on the positive side $C_1=X_1-\rho/\lambda_*>0$ since $X_1>1.39$ and $\lambda_*>3$. These loose comparisons follow from the same endpoint data or the original strong mirror.

Suppose a maximum is on this closed arc. If $T<\lambda_*$, the second derivative of $F$ there is
$$
 F''=-k_*(T-\lambda_*)\big(1+gz/D_3\big)>0,
$$
using $F'=k_*Q$ on the arc and the stationary equations. Even a one-sided second derivative from the arc suffices to contradict maximality. If $T>\lambda_*$, (3) is already strict. In the remaining case $T=\lambda_*$ the equations for $U$ force
$$
 A_H=\lambda_* C_H,\qquad b=\lambda_* e\times(P-C),
$$
where the subscript $H$ here denotes horizontal components. Consequently $(f,\psi)=(0,\lambda_*)$ on the **whole** arc. The other constant arc cannot also attain this value of $\psi$ since its center is different.

It remains important to check both ends of the constant arc. Work from one end in the reference quarter, and let $\delta_s$ be arclength back from that endpoint into the variable part. Write $\epsilon_s=k_*-k(s)>0$. We proved $k'>0$ and $m'>-.33k'$ on the incident interval, with $m\ge0$ and $m=0$ at the endpoint. Thus $0\le m(s)\le.33\epsilon_s$, and on the full intervening subarc $|k-k_*|+|m|\le1.33\epsilon_s$.

Continue the constant circular solution back over that subarc from the same endpoint. The frame and position of the actual rim differ from those of this continuation by $O(\delta_s\epsilon_s)$ by integration of their linear equations. In particular $\psi-\lambda_*=O(\delta_s\epsilon_s)$ from (1), since $h$ stays strictly positive there. Use the identity for $f'$ above (3). On the circular continuation its bracket vanishes identically. On the actual rim it is
$$
                  \rho z\,\epsilon_s+O(\delta_s\epsilon_s)>0
$$
for sufficiently small positive $\delta_s$. Thus $f'>0$ just outside the arc at that end, and the reflected calculation proves the same at the other end.

In this exceptional case there is therefore still a neighborhood of the maximum set on which $f'\ge0$, with strict inequality arbitrarily close to a maximum. Indeed on all other maximum points (3) is strict. Choosing $w$ as before again makes the left side of (2) positive. This is the last contradiction.

The exclusion uses the specified first-order limits on the boundary, the initial thickness and the strictly positive disks. It leaves open other waists with materially different boundary traces and fillings with additional changes of curvature sign. It does not contradict the already constructed closed motions with exact strips and an unmatched metric on the intervening sectors.
