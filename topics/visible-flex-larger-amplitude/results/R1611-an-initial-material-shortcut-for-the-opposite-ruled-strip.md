# R1611. A terminal chord obstruction on the broad R1607 torus when the two straight meridian faces keep parallel rulings

**Status: proved for the fixed initial broad material metric and the stated class of finite movies, including the three-component one-part-per-million tolerance.**

The second construction of [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md) fixes a broad initial torus map, a particular front Frenet curve $\Gamma_h$, and a binormal director $B_h$, for $0\le h\le1$. Suppose a putative continuous bending retains that front and requires its opposite straight strip to have director $-B_h$ in its original signed width coordinate, with fixed width $|s|\le w$, $w=.08$. Write the opposite strip as $Y_h(q,s)=Z_h(q)-s B_h(q)$. Its center $Z_h$ may move freely and the two intervening annuli may have arbitrary spatial shapes. Already this strip condition, together with the actual initial metric on the intervening material, is incompatible with a full isometry. The gap survives a $10^{-6}$ error on each Gram entry in a common orthonormal material frame at all times, even when the comparison metric is allowed to differ from the exact initial induced metric.

## What the second straight face forces

Put $E_h=(T_h,H_h,B_h)$ and $v_h=E_h^tZ_h'$. The torsion $\tau$ is independent of $h$. On the opposite face the metric in the actual $(q,s)$ coordinates satisfies
$$
 g_{ss}=1,\qquad g_{qs}=-(v_h)_B,\qquad
 g_{qq}=|v_h|^2+2s\tau(v_h)_H+s^2\tau^2 .
$$
In exact isometry the first two coefficients of this quadratic give $|v_h|=|v_0|$ and $(v_h)_H=(v_0)_H$ for $\tau\ne0$. The mixed entry fixes $(v_h)_B$. Continuity fixes the sign of $(v_h)_T$ wherever $(v_0)_T\ne0$ and fixes its value zero at the remaining points. The torsion has isolated zeros. Thus on the entire strip $Z_h'=E_hv_0$. Translation of $Z_h$ plays no part in any two-point displacement on this face. If a common arbitrary rigid placement is first applied to the whole front, align it back before using these identities.

In the exact initial profile let $U(q,r)$ denote the R1607 frame coefficients relative to $\Gamma_0$. The back center has $r=1$. Reflection about the middle of the curved meridian gives
$$
 U(q,1)=(-\eta A,-A,0),\qquad
 v_0=e_T+\partial_q U(q,1)+K_0 U(q,1),
$$
where $K_0(x,y,z)=(-\kappa_0y,\kappa_0x-\tau z,\tau y)$. Let $R=R(q)$ and $d,e,m$ be the exact R1607 turning constants. Set $b=d/(2R)$, $p(t)=5t^4/2-3t^5+t^6$, and $\mu(a)=1+e\cos^{2m}a$. Integrating the middle constant-turn segment exactly and using the reflected end ramp gives
$$
 A=2R\left(\cos b+\frac{e\cos^{2m+1}b}{2m+1}\right)
     +2d\int_0^1\mu\!\left(\frac{d p(t)}R\right)
                \sin\!\left(\frac{d p(t)}R\right)dt .
$$
This identity supplies both $A$ and $A'$ in the directed calculation.

## Two points and one competing material path

Take $q_a=108\pi/160,\ q_b=180\pi/160$. At $h=1$ the mandated chord is the norm of $\int_{q_a}^{q_b}E_1(q)v_0(q)\,dq$. On each of 864 closed angular cells the directed producer encloses the real $v_0(q)$ from the displayed integral and its derivative. For the end ramp $0\le dp(t)/R\le b$ suffices. The endpoint frame and the quarter symmetries are the actual R1607 ones. The quaternion midpoint ODE bounds use 46080 steps per quarter with the same simple closure root. The marker is unnecessary for this two-point bound. For an angular cell of width $\Delta q$ the midpoint frame incurs operator error at most $2\Delta q$ because $\sqrt{\kappa_1^2+\tau^2}<4$. The calculation adds this error times the integral upper bound of $|v_0|$. It obtains
$$
 \left|\int_{q_a}^{q_b} E_1(q)v_0(q)\,dq\right|>2.84635398 .
$$

In the exact initial material take the piecewise linear path interpolating the following $(i,j)$ with $q=i\pi/160$ and $r=j/160$.
$$
 (108,160),\ (140,224),\ (142,226),\ (144,227),\
 (146,226),\ (148,224),\ (180,160).
$$
It begins and ends at the same two opposite-strip centers. Along a segment write $s=r-1$ so $0\le s\le67/160$. Antipodality of the *initial* meridian gives $u=U(q,1)-U(q,s)$. With $V=U_r$ its total derivative is
$$
 \frac{du}{dq}=U_q(q,1)-\int_0^s V_q(q,t)\,dt-V(q,s)s' .
$$
The initial length is $\int|e_T+K_0u+du/dq|\,dq$. This calculation uses position derivatives in the initial metric. It needs neither spatial frame quadrature along the path nor any shortest-geodesic claim. The same 864 closed angular cells and 224 radial integration cells per angular cell enclose the integral and the piecewise turning-law derivatives. At a ramp boundary the range contains both one-sided formulas, which have the same derivative there. The affine material $s$ is intersected with its known interval from the endpoint vertices before evaluation. Bounds for the six segment lengths are respectively $1.189879,.085362,.084778,.085243,.086608,1.243083$. Adding the directed unrounded endpoints gives
$$
 L_0<2.77495147 .
$$
The terminal ambient chord of an isometry cannot exceed the length of that same material path. These strict estimates contradict exact isometry.

## The componentwise tolerance over the complete time interval

In a frame orthonormal for any fixed comparison metric $g$, three Gram errors bounded separately by $\epsilon=10^{-6}$ imply an operator error at most $2\epsilon$. Comparing $g_h$ with the actual initial $g_0$ therefore gives
$$
 |(g_h-g_0)(u,v)|\le \lambda |u|_{g_0}|v|_{g_0},\qquad
 \lambda=5\cdot10^{-6},
$$
since $4\epsilon/(1-2\epsilon)<\lambda$. The same estimate bounds terminal length by $\sqrt{1+\lambda}\,L_0$. All subsequent strip arguments concern metric values alone.

For the frozen initial physical word the direct amplitude bounds are
$$
 .342<R<.347,\quad |R'|<.00725,\quad .683<A<.70,\quad |A'|<.015,\quad
 |\eta|<.059,\quad |\eta'|<.237,\quad .51<\kappa_0<2.55,\quad|\tau|<2.016 .
$$
For example $|b|<.018$, $0\le dp/R\le b$, and $\left|(\mu \sin)'(a)\right|\le1+e+2me<1.65$. Differentiate the preceding displayed integral to obtain $|A'|<.015$. The estimates on $\eta,\eta'$ follow by summing its sine and cosine amplitudes in R1607. The R1607 initial simple closure root satisfies $1.5308<c(0)<1.5311$ by the same directed endpoint ODE enclosure used here. Thus the initial coordinate formulas above imply $(v_0)_T>1.17$, $|(v_0)_H|<.13$, $|(v_0)_B|<1.42$ and $|v_0|<3.4$. At either strip edge $|v_0+s\tau e_H|<3.6$.

Write $\Delta v=v_h-v_0$. The middle mixed and longitudinal entries give $|\Delta v_B|<.0000171$ and $\big||v_h|^2-|v_0|^2\big|\le3.4^2\lambda$. Subtract the two edge longitudinal comparisons at $s=\pm w$. Their errors total at most $2(3.6)^2\lambda$. Dividing by $4w|\tau|$ gives $|\Delta v_H|\le.000406/|\tau|$. Where $|\tau|\ge.002$, this is at most $.203$. The identity for the difference of the squared $T$ components then gives
$$
 \big|(v_h)_T^2-(v_0)_T^2\big|<.000108+.463|\Delta v_H| .
$$
The right side stays below $.095$ throughout the entire motion at each such $q$. Hence $(v_h)_T>1.12$ by continuity from the initial state. Dividing the preceding difference by the sum of the positive $T$ components and adding the other component bounds yields
$$
 |\Delta v|<.00008+.000492/|\tau|\quad (|\tau|\ge.002).
$$
Everywhere, $|\Delta v|<6.81$ from the speed estimate.

On $[q_a,q_b]$ set $\theta=2q-p_t$, which lies in $(3.32,6.16)$. If $|\tau|\le.2$ then $|\cos\theta|\le.2/T+|b_6|<.355$. This puts $\theta$ within $.364$ of $3\pi/2$. On that window $-\sin\theta>.934$ and $\sin(3\theta+d_p)>.31$. Since $b_6<-.232$ and $T>1.635$, the exact derivative satisfies $\tau'>3.75$ throughout the window. Thus for $0<t\le.2$ the $q$ length where $|\tau|<t$ is at most $2t/3.75$. The three small-torsion ranges cut at $.002,.02,.2$ and the remainder of the whole $72\pi/160$ interval consequently give
$$
 \int_{q_a}^{q_b}|\Delta v|\,dq
 <
 6.81\frac{.004}{3.75}
 +\left(.00008+\frac{.000492}{.002}\right)\frac{.04}{3.75}
 +\left(.00008+\frac{.000492}{.02}\right)\frac{.4}{3.75}
 +\left(.00008+\frac{.000492}{.2}\right)\frac{72\pi}{160}
 <.0163.
$$
It follows that the actual endpoint chord under these approximate strip data would exceed $2.83005$, whereas the initial path transported with the allowed metric error has length less than $2.77496$. This excludes the stated parallel ruling class at the coarse tolerance. For this obstruction the intermediate geometry of the connecting annuli can be completely general. Changing the rear ruling director changes the forced spatial chord and leads to a different boundary problem.
