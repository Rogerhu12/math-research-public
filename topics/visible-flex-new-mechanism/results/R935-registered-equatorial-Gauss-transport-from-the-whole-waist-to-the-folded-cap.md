# Transporting the noncircular waist along the whole prescribed shoulder

The fixed input is the two-wing material with descriptor `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`. Use meridian arclength $s=\int_0^y m(t)\,dt$, the original registered, positively oriented radian $p$, and $g=ds^2+D(s)^2dp^2$. Write $d=D_s$. At the shared waist $D=W=0.825$, $d=d_s=0$. The central radius is $W+(D_1-W)S_5(s/(6/5))$. The signed return tangent $(d,b)$ is supplied by the actual shared turn, with $d^2+b^2=1$. It reaches $(-1,0)$ at the horizontal end. The terminal region and its two hard folds retain their original material and marked poses.

R758 constructs orthonormal frames with prescribed spherical area and one scalar normal compatibility equation. Here the equator of that construction is prescribed by the full noncircular physical waist. We give a regular generating function on both sides of the slope maximum, a transverse spatial tilt, the resulting registered shoulder positions and a correction that joins the actual folded cap. The two wings may have different controls. All final geometric tests use their common physical diameter at time zero.

## 1. A registered frame on the changing Gauss latitude

Put $n(\theta)=(\cos\theta,\sin\theta,0)$, $t(\theta)=n_\theta$, and $k=(0,0,1)$. If $C_-(p)$ is the true waist, its tangent is $W t(\Phi)$ at $p=p_0(\Phi)$. In that lift $p_0-\Phi$ is periodic. Its derivative is the actual positive radius of curvature divided by $W$, including all released harmonics and the angular anchor. Translation of the waist changes $C_-$ and leaves this angular formula intact.

Choose a smooth, periodic real potential $h(d,\Phi)$ separately on each monotone slope interval. In a neighborhood of each branching latitude the two descriptions must agree with all derivatives used. Set
$$
 p=\Phi+h_d,\qquad v=d+h_\Phi .
$$
Assume $1+h_{d\Phi}>0$ and $|v|<1$ wherever a modified chart is active. At the initial rim one may take $h=\ell(d)(p_0(\Phi)-\Phi)$ with $\ell(0)=0$, $\ell'(0)=1$. Independent, compactly supported angular modes can be added away from this rim. Then $v=0$ and $\Phi$ is the true waist normal angle. Since $d_s(0)=0$, all initial $s$ derivatives of these controls vanish. No differentiation with respect to an inverse of $d(s)$ is needed.

Let $a$ be a fixed horizontal unit axis and $Q_\gamma$ its positive spatial rotation. With $b_v=\sqrt{1-v^2}$ define
$$
 \Phi=\psi+b_v\gamma'(v)\,a\cdot n(\psi),\qquad
 N=Q_\gamma(-b_v n+v k),\quad P_0=Q_\gamma(vn+b_v k),\quad T_0=Q_\gamma t .
$$
The second lift is unique if $1+b_v\gamma'(v)a\cdot t>0$. Take $\gamma=\gamma'=0$ at the initial rim. A nonzero constant angle is allowed across the slope maximum if both branches use that same constant in a neighborhood. In the late shoulder set $h=\gamma=0$ on an open neighborhood before the pole. There the original signed formulas $P_0=d n+b k,\ T_0=t,\ N=-b n+d k$ extend through $b=0$ without any inverse or quotient. All controls and their derivatives at transition cuts are common to the adjoining physical pieces.

With $n,t$ evaluated at $\psi$, put
$$
 \delta=d(p-\Phi)-h+v(\Phi-\psi),\quad
 P=P_0\cos\delta+T_0\sin\delta,\quad T=-P_0\sin\delta+T_0\cos\delta .
$$
The differences of angles are taken in the degree-one lifts above, so $\delta,P,T,N$ are periodic. To check the spin, write $\mathrm d$ for exterior differentiation. Direct differentiation gives
$$
 T_0\cdot\mathrm dP_0=v\,\mathrm d\psi-b_v(a\cdot n)\,\mathrm d\gamma,\qquad
 \mathrm d[d(p-\Phi)-h]=d\,\mathrm dp-v\,\mathrm d\Phi.
$$
The term $\mathrm d[v(\Phi-\psi)]$ contributes $v(\mathrm d\Phi-\mathrm d\psi)+b_v(a\cdot n)\mathrm d\gamma$. Thus $T\cdot\mathrm dP=d\,\mathrm dp$. The spherical Jacobian has the compatible sign $N\cdot(N_s\times N_p)=-d_s=KD$. Indeed its area in $(v,\psi)$ is $-(1+b_v\gamma' a\cdot t)\,\mathrm dv\wedge\mathrm d\psi$, which reduces successively to $-\mathrm dv\wedge\mathrm d\Phi=-\mathrm dd\wedge\mathrm dp$. At the waist $P=k$, $T=t(\Phi)$.

## 2. The real spatial primitive and its remaining discrepancy

Define one Cartesian map, periodic in $p$, by
$$
 X(s,p)=C_-(p)+\int_0^s P(\sigma,p)\,d\sigma,\qquad
 c=D\,T\cdot N_s-P\cdot N_p,\qquad A(s,p)=\int_0^s cN\,d\sigma .
$$
The $P$ and $T$ projections of $P_p-(DT)_s$ vanish by the spin identity. Its normal projection is $c$. The prescribed waist tangent therefore gives $X_s=P$ and $X_p=DT+A$. In these coordinates its three metric entries are exactly
$$
 1,\qquad P\cdot A,\qquad D^2+2D\,T\cdot A+|A|^2.
$$
Both mixed derivatives of $X$ come from this one integral. For example, with zero tilt and the restricted angle $\Phi=\Phi(p)$, the corresponding polar speed is $v=d/\Phi_p$ where regular. Here $c=-v_p/b_v$ in the displayed orientation. In general the vector integral can cancel even where the scalar $c$ does not vanish. The actual finite trial measures the full metric of its positional interpolant, the normal compatibility defect and the residual at the other physical circle separately.

When all controls have switched off, $P=d n(p)+b k$ and $T=t(p)$. Integrating from the beginning of this terminal interval gives $X=D(s)n(p)+z(s)k+J(p)$ with $z_s=b$ and $J$ independent of $s$. Fix the terminal height $z_*$ within the true pose range and write $\Delta(p)=D(s_B)n(p)+z_*k-X(s_B,p)$. A scalar radial window $\chi$, zero near the waist and one on a terminal interval, produces $Y=X+\chi\Delta$. Before folding its tangents are $Y_s=P+\chi_s\Delta$ and $Y_p=DT+A+\chi\Delta_p$. Hence imposing the end circle can change all three entries in the transition, and its cost must be read from $Y$ itself. On the late open interval $Y$ is exactly the desired centered circular return. Apply the actual physical fold there, reaching its prescribed magnitude before the horizontal hard circle. The signed radial clock and the common two endpoint jets attach the marked cap with its true horizontal radial tangent. The two cap lifts and their registered yaw act on the full spatial derivatives. The frozen two-dimensional material is unchanged.

## 3. What is measured on a concrete shell

A finite realization may integrate the difference between $mP$ and $D_y n+mbk$ by a common Hermite primitive on the original radial knots, using the exact same interpolant and its derivatives in its position and velocities. This subtraction preserves the known circular radial profile in the terminal interval. It still leaves errors from radial integration of the modified frame, angular representation and finite arithmetic. The original hard six jets are compared before zeroing the displacement table's end rows. Positivity of both angle lifts and $1-v^2$ must be checked wherever their inverses are used. A global sufficient estimate is $|h_{d\Phi}|<1$, $|d|+\sup_\Phi|h_\Phi|<1$, and $|\sqrt{1-v^2}\,\gamma'|<1$ on those supports. Checking only sampled rays yields a finite trial.

The trial is a two-wing physical surface after the angularly varying end correction, hard fold and cap motion. Its work, comparison and independent checks include all three relative Gram entries, both directions and signs of the rolling balls, principal curvatures, diameter, the held disks, and the opposite-image distances over sampled phases including the two end phases. A change of the equatorial frame or of the incremental cap lift is a new physical proposal. The canonical-frame identities above neither grant those gates to a completed shell nor provide an error bound for a sampled interpolant.

[The full-depth Gauss-disk construction and its normal compatibility equation](R758-full-depth-symplectic-gauss-disks-and-one-normal-compatibility-equation.md)

## 4. An exact collar of the noncircular waist in its normal angle

Use the horizontal normal angle $\Phi$ as the temporary independent angle and regard the original material lift $p=p(s,\Phi)$ as an unknown. Set $b=\sqrt{1-v^2}$, $P_0=vn+bk$, $T_0=t$, $N=-bn+vk$ and rotate $(P_0,T_0)$ by $\delta$ as in §1. On this chart the two spin equations and the area equation read
$$
 \delta_s=d\,p_s,\qquad \delta_\Phi=d\,p_\Phi-v,\qquad v_s=d_s p_\Phi.
$$
All subscripts in this display are at fixed $\Phi$ or fixed $s$. At fixed material label, $\Phi_s=-p_s/p_\Phi$, whereas $\Phi_p=1/p_\Phi$. For either differentiation, $N_i=(v_i/b)P_0-b\Phi_iT_0$. Substituting into the original normal equation $D T\cdot N_s|_p-P\cdot N_p=0$ and multiplying by $bp_\Phi$ gives
$$
 \begin{aligned}
 L&=b^2\cos\delta+v_\Phi\sin\delta,\\
 p_s&=\frac{\cos\delta\,v_\Phi-b^2\sin\delta+Dd_s\sin\delta\,(p_\Phi)^2}{D L},\\
 v_s&=d_s p_\Phi,\qquad \delta_s=d p_s .
 \end{aligned}
$$
This formula assumes $p_\Phi>0$, $b>0$ and $L\ne0$. A direct differentiation shows $\partial_s(\delta_\Phi-dp_\Phi+v)=0$. Thus an initial zero angular defect gives the full spin and normal equations. Inverting the lift and integrating §2 at fixed true $p$ then gives $X_s=P$, $X_p=DT$ and exactly the original metric.

For the actual waist take $p(0,\Phi)=p_0(\Phi)$, $v(0,\Phi)=\delta(0,\Phi)=0$. In $s$ the prescribed radius on this side is a polynomial. The initial angular lift minus $\Phi$ is a finite trigonometric polynomial with positive $p_0'$. The right-hand side is analytic in the three unknowns and their first angular derivatives in a neighborhood of each initial point since $D(0)=W>0$ and $L(0)=1$. Apply the first-order Cauchy–Kovalevskaya theorem to $(p-\Phi,v,\delta)$; explicit dependence on the independent variables is allowed, or can be included as analytic ancillary variables. Uniqueness on overlapping neighborhoods, periodicity of the data and compactness of the initial circle give one solution on a common strictly positive width. On a sufficiently narrow strip $p_\Phi$, $b$ and $L$ stay positive. At $s=0$, $d_s=0$ and the three initial radial rates vanish. Thus $X_s=k$, $X_{ss}=X_{sp}=0$ there, while the two angular derivatives are exactly those of the actual waist. This is the entire two-jet of its straight cylindrical continuation in arclength. Restoring the common clock gives $X_y=mk$, $X_{yy}=m_y k$. The strip joins that hard cylinder in $C^2$. This local existence gives no specified width extending to the maximum of $d$, the terminal pole, or the other cap. [First-order analytic evolution theorem, §1](https://armj.math.stonybrook.edu/html-articles/Files-2015-2024/16-50/)

There is an explicit improvement for a finite generating function beginning at this waist. Write $w=p_0'$, $a=30(D_1-W)/(6/5)^3$, so $d=a s^2+O(s^3)$. The Cauchy solution gives $v=d\,w+O(s^5)$, $p=p_0+(a/(3W))w_\Phi s^3+O(s^4)$, $\delta=O(s^5)$. For example $p_s=O(s^2)$ first follows by Taylor expansion of the system with zero initial rates; integrating $v_s=d_s p_\Phi$ then gives the stated remainder and reinsertion gives the cubic coefficient of $p$. Choose near the incoming positive branch
$$
 h=d(p_0-\Phi)+d^{5/2}\frac{2w_\Phi}{15W\sqrt a}.
$$
The term differentiates to the required order-$s^3$ correction of the *registered lift*. Equivalently the raw $c=-v_p/b$ of the first term alone has leading coefficient $-a\,w_\Phi/w$ times $s^2$. With the added term $\Phi_s|_p=-(a/W)(w_\Phi/w)s^2+O(s^3)$, so $D T\cdot N_s|_p$ cancels that coefficient in $c$. The residual becomes $O(s^3)$ and its meridional vector integral is $O(s^4)$ uniformly in angle. The positive one-sided branch $d^{5/2}=s^5(a+O(s))^{5/2}$ is analytic in this arclength chart. A smooth radial cutoff can turn the correction off before changing slope branches.

## 5. Finite spherical twists and the variation of the physical closure equation

At any regular right-handed frame $(P,T,N)$ with the prescribed spin, choose a fixed unit axis $a$ and a twice continuously differentiable real function $f$ on $[-1,1]$. Put $q=a\cdot N$, $\eta=f'(q)$, $\sigma=f(q)-qf'(q)$, and define
$$
 \begin{aligned}
 U&=P\cos\sigma+T\sin\sigma,\quad V=-P\sin\sigma+T\cos\sigma,\\
 P'&=Q_a(\eta)U,\quad T'=Q_a(\eta)V,\quad N'=Q_a(\eta)N.
 \end{aligned}
$$
The rotation $Q_a$ is right-handed. The first rotation within the tangent plane adds $\mathrm d\sigma$ to its spin. The second adds $(U\times V)\cdot a\,\mathrm d\eta=q\,\mathrm d\eta$. Their sum vanishes identically. This proves the exact finite identity $T'\cdot\mathrm dP'=T\cdot\mathrm dP$ for every amplitude. Also $q$ is unchanged by $N\mapsto Q_a(\eta)N$ and rotating back by $-\eta$ is a smooth inverse when $f$ is smooth. In polar coordinates about $a$ this is an azimuth change by a function of latitude with unit area Jacobian, extending across the two poles. Each twist therefore preserves the oriented Gauss area. Compositions need no intermediate hemispherical chart. Distinct factors generally do not commute.

For a spatial candidate, compute the actual residual after the finite change directly,
$$
 c'=D\,V\cdot[N_s+\eta_s(a\times N)]-U\cdot[N_p+\eta_p(a\times N)].
$$
Here $N_s$ is again at fixed material $p$. Integrate $P'$ rather than rotating the old Cartesian positions. At both hard spherical traces the twist is the identity on a neighborhood if $f=f'=0$ on corresponding neighborhoods of $a\cdot N$. Different controls on two slope branches may be joined only on an open band where both transformations agree to the required order. Widths can be chosen directly from the actual equator: its range is $[-|a_{xy}|,|a_{xy}|]$, while the final pole has $q=-a_z$. A perturbation used solely in the positive-curvature return must respect any intervening fold, cap and contact conditions. Endpoint corrections in §2 still vary with the integrated field.

For the differential of a step at zero amplitude, a general smooth spherical scalar $F$ generates an infinitesimal rotation about $B=FN+\nabla_{\mathbb S^2}F$. In particular $F=f(a\cdot N)$ gives $B=f'(q)a+(f(q)-qf'(q))N$, obtained by differentiating the displayed finite map. For either material derivative, the embedded derivative is $B_i=(\operatorname{Hess}_{\mathbb S^2}F+FI)N_i$ and $N\cdot B_i=0$. Differentiating $cN=P_p-(DT)_s$ and removing the common rigid-frame variation $B\times(cN)$ yields
$$
 \dot c=-T\cdot B_p-D P\cdot B_s,\qquad
 \dot X(s,p)=\int_0^s B\times P\,d\sigma
$$
when the waist is fixed. These derivatives give joint directions for the original angular closure, actual endpoint displacement, and the Cartesian field. For several material preimages of the same normal, a common scalar has a common spherical Hessian there. A computation using independent pointwise Hessians would allow extra directions. The finite formula, the positive-width analytic collar, the measured finite meridian integral and a completed isometric closed shell are four separate statements.
