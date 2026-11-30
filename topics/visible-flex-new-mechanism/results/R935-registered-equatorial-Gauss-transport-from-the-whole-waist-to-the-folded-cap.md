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


## 6. Independent finite motions on the two sides of the maximum slope

In the frozen central metric let $s_*=3/5$, $d_*=D_s(s_*)$ and $b_*=\sqrt{1-d_*^2}$. The collar construction in §4 can be joined to the circular frame on an open neighborhood of $s_*$ by cutting off its generating function before that latitude. The join retains the prescribed spin. Its normal at the middle circle is $N_*=-b_*n(p)+d_*k$. For a unit axis $a$ with $a_z>0$, fix a profile of §5 supported on a compact interval $[l,u]$ where
$$
 |a_{xy}|< l<u<a_z d_*-|a_{xy}|b_* .
$$
The interval avoids every waist normal, the final pole $-k$, and every normal of this middle circle. Compactness of the circle and continuity give an open material neighborhood of the entire circle on which the motion and all its derivatives are the identity. The formula of §5 may therefore be applied on $s<s_*$ alone, or on the complementary part of the annulus alone. Either choice is a single smooth transformation of the material frame, preserves its spin and oriented normal area, and fixes its prescribed boundary traces. This permits different changes of the residual at distinct material preimages of the same normal. It leaves the Cartesian position to be found by integrating the new radial tangent.

These supports exist for every $0<d_*<1$. For example, choose the axis tilt $\gamma$ with $0\le\gamma\le .07d_*$, and place $[l,u]$ inside $[.12d_*,.79d_*]$. Then $|a_{xy}|\le .07d_*$, while $a_zd_*-|a_{xy}|b_*\ge(\cos(.07)-.07)d_*>.9d_*$. For a finite list of such branch-dependent twists the intersection of the identity neighborhoods still contains the middle circle. Every prefix of the composition fixes this neighborhood. Further common twists from §5 may then act on the whole annulus, including this circle. A subsequent branch-dependent twist would need a fresh separation bound for the new joining circle. The ordered construction uses the independent factors first. Its differential on each chosen side is exactly the last formula of §5, extended by zero across the existing identity neighborhood.

After integrating the resulting meridional tangent and applying the actual end fold and cap placement, the three endpoint moments of *A retimed waist and three spatial endpoint moments* can be used on the resulting Cartesian field. In material coordinates $y,p$, let $Y$ denote that same folded candidate, $U=Y_y/|Y_y|$, and let a smooth window $w$ equal zero on open neighborhoods of both ends and one on a chosen interior interval. Prescribe the speed $a=(1-w)|Y_y|+wm$. Solve separately at each $p$ for a vector $\lambda$ such that
$$
 \int a\,\frac{U+w\lambda}{|U+w\lambda|}\,dy=\int Y_y\,dy .
$$
The earlier three-moment theorem supplies the existence and nondegeneracy conditions. Wherever its hypotheses hold and the data and roots are sufficiently smooth, integrate the difference between the two sides' tangent fields from the first end. This gives zero correction near both ends, because its total integral vanishes. The correction has the prescribed speed where $w=1$, keeps the actual end placement, and varies the angular and mixed derivatives through that same Cartesian primitive. Its other two Gram entries require measurement.

For the finite version at each odd angular grid, the positive interior weights are $h a_j$ on a uniform radial mesh of spacing $h$; the right side is $h\sum_jY_{y,j}$ over the same interior nodes. The vector correction $z_j$ and its measured radial derivative vanish at both ends. The integral of the cubic Hermite tangent interpolant is $h\sum_j z_j$: the derivative terms telescope to $h^2(z'_0-z'_n)/12=0$. Consequently the measured endpoint debit, including roundoff and the root tolerance, is available directly on the same finite field. A clamped endpoint lift removes this debit before the candidate enters the complete position, metric, contact, curvature and motion tests. The analytic collar width, existence of smooth roots at every angle, the finite sampled equations, and the eventual qualification of a closed world each retain their own hypotheses.


## 7. One Cartesian primitive for both spherical tangent columns

On an entire wing with the fixed metric $m(y)^2dy^2+D(y)^2dp^2$, define the conformal coordinate $x=\int_0^y m/D\,dy$, of total length $L$. For any one of the registered frames $P,T$ above, before the final physical fold, the desired two Cartesian derivatives are $A=DP$ and $C=DT$. On the periodic strip the common Cartesian position $X$ can be chosen by minimizing
$$
 J(X)=\int_0^L\int_0^{2\pi}(|X_x-A|^2+|X_p-C|^2)\,dp\,dx .
$$
Prescribe both end positions in their actual material registrations. Subtract an extension of these boundary data and use Poincaré on functions with zero end traces. The resulting strictly convex coercive quadratic has a unique minimizer in that affine $H^1$ space. Its weak equation is $\Delta X=A_x+C_p$. Thus, with Fourier dependence $e^{ikp}$, each of its three components solves
$$
 -X_k''+k^2X_k=-A_k'-ikC_k
$$
with the two given endpoint values. In particular the zero angular mode of $C$ cannot be absorbed into a periodic derivative. The mean radial residual is also constrained by the actual displacement between the two boundary circles. Integrating only the radial column charges all angular incompatibility to $X_p$; this joint problem minimizes the displayed sum over both columns. The unrestricted Dirichlet solution need not have the prescribed first and second radial end traces.

For a field with all six prescribed end traces, start from the actual unbent shot of §2, including its measured vector displacement correction, and add only periodic Cartesian splines whose radial value and first two derivatives vanish at both ends. An allowed additional cap lift is $\ell\chi(y)k_0$, where $k_0$ is the fixed vertical axis and the join $\chi$ has the prescribed constant end values and zero first and second end derivatives. At either end the resulting map, its two tangents, and all three second derivatives therefore have exactly the intended traces with this extra cap placement. In the unbent coordinates the top circle is free to move through the prescribed closed interval of lifts. The actual fold and cap pose are applied to the entire corrected Cartesian six afterward.

At fixed mode $k$, for any positive radial weights $w_i$, the two radial design matrices in original $y$ are $\sqrt{w_iD/m}\,B'_j$ and $ik\sqrt{w_im/D}\,B_j$. They fit the deficits $mP-X_y$ and $DT-X_p$, respectively, in the same Euclidean coordinates. Conjugate modes give a real position. Only the zero Fourier mode in the vertical component contains the added cap lift. Let $r$ be its weighted residual after least squares in the clamped columns and let $u$ be the lift column after the same orthogonal projection onto the complement of their span. If $u\ne0$, the optimal additional real lift equals $\mathrm{Re}\langle u,r\rangle/\|u\|^2$ clipped to the available interval. Recover the clamped coefficients at that lift. This gives the finite least-squares minimizer when the columns have full retained numerical rank. The implementation records each numerical rank, singular-value ratio, the cap response, and the actual energy before and after the fit. It reuses the identical sampled spherical shot that produced the meridional prototype.

Pointwise set $E=[(X_y-mP)/m,\,(X_p-DT)/D]$. Since $[P,T]$ has orthonormal columns,
$$
 \big\|([P,T]+E)^\mathsf{T}([P,T]+E)-I\big\|_{\mathrm{op}}
 \le 2\|E\|_{\mathrm{op}}+\|E\|_{\mathrm{op}}^2 .
$$
The discrete energy alone gives no uniform bound. The subsequent world reads use the deformed, folded, posed shell and its fixed intrinsic tensor. They retain both physical contact orders, both normal signs, the marked cap, the full-image motion and the independent angular labels. The result of the projection is a spatial candidate before those tests.


## 8. Material displacement after rigid registration and strict image noncongruence

The 2026-12-01 revision uses $D=\operatorname{diam} F_0(M)$ and
$$
 \delta_{\rm mat}=\max_t\min_{Q\in O(3),\,a\in\mathbb R^3}\ 
        \max_{p\in M}|F_t(p)-QF_0(p)-a| .
$$
The second motion condition is $\delta_{\rm E}>0$, with the Hausdorff distance between unlabelled images minimized over both rigid-motion components. No fixed subset or unaligned image distance is required. In the following candidate family the cap poses remain constant in time, and are freely selected when constructing a candidate.

At any chosen phase take corresponding material vertices $x_i=F_0(p_i)$, $z_i=F_t(p_i)$. For a parity $\epsilon\in\{-1,1\}$, choose any probability weights $w_i^\epsilon$, allowing different weights in the two components. The minimum of $\sum_i w_i^\epsilon |z_i-Qx_i-a|^2$ at this parity is a lower bound on the squared minimax residual at this parity. Center both arrays by these weights. If their cross-covariance $\sum_iw_i(z_i-\bar z)(x_i-\bar x)^\mathsf T$ has singular-value decomposition $U\operatorname{diag}(d_1,d_2,d_3)V^\mathsf T$ in decreasing order, subtract twice $d_1+d_2+\epsilon\det(UV^\mathsf T)d_3$ from the sum of their centered second moments to obtain that minimum. Indeed the optimal translation is $\bar z-Q\bar x$, and the remaining trace is maximized by choosing the two leading signs positive and the final sign equal to the prescribed parity times $\det(UV^\mathsf T)$. Take the smaller of the two resulting root-mean-square bounds, then the largest over the observed phases. One actual rigid alignment also gives an upper bound for the same finite labels at a single phase. Finite alignment, an enclosure of the true positions, a continuous estimate of $D$, and coverage of the time interval are distinct issues. The corresponding first variation at a regular optimal rigid fit uses both legs, $\delta z_i-Q\delta x_i$, with the weights kept fixed. Degenerate rotations give selected model directions subject to actual candidate replay.

There is a qualitative noncongruence test for the present family. Assume an embedded $C^2$ shell with the four R912 stationary markings on its two shallow caps, locally Lipschitz second fundamental form away from the marking boundaries, four affinely independent marking-circle centers, and a nonround positive-radius generalized cylindrical open waist. For the present two parallel caps the three noncollinear upper centers and the lower center at a different height satisfy this condition; merely asking two arbitrarily tilted cap planes to be distinct would not suffice. The local-Lipschitz hypothesis concerns other points of these particular constructed charts, including their material joins. The second fundamental form across marking boundary $j$ has exact transverse Hölder exponent $j/8$: differentiating the positive-part height term twice gives a nonzero leading coefficient times the interior distance to that boundary to the power $j/8$. Each exponent singles out one Euclidean circle. A congruence between two phases must fix the centers of all four circles. Three noncollinear centers lie in the upper cap plane and the fourth lies in the lower cap plane. A rigid map fixing these four points is the identity, including when both signs of its determinant were initially allowed.

For this application there is a concrete regularity check. On each of finitely many closed knot intervals the represented Cartesian displacement has bounded third one-sided derivatives: its radial coordinate functions are polynomials and its angular factors are finite trigonometric sums. The quintic tables share their first two radial jets, and the angular and mixed derivatives use the same knot data. A continuous second derivative with these bounded piecewise first derivatives is locally Lipschitz, by subdividing the connecting coordinate segment at the knots. Earlier smooth pose and finite-Fourier changes have the same property under composition; an inverse chart additionally needs a nonvanishing Jacobian on its closure. For the positive full-waist arclength map this is the strictly positive curvature radius. At other chart and hard-piece joins one uses the regular R912/R935 physical coordinates on both sides and their matched two-jets, not derivatives in a collapsed parameter. The original shallow macroscopic bump has exponent four and does not introduce an exponent below one into the second form. On a regular immersion the normal and the metric inverse inherit the required local bounds, hence so does the second form. The two numerical constructions in §§6–7 produce one of these finite Cartesian tables before physical replay. A new candidate with a nonsmooth coordinate inverse, an additional untreated fractional join, or loss of rank needs a separate regularity check before the marking argument applies.

If every phase image were congruent to the initial image, all phase images would thus be the very same set. Let $\gamma$ be the horizontal waist circle in its actual placement and use $z$ on its open cylindrical interval. Taking the union over the material angular label and the phases in any open subinterval gives points
$$
   (R_{-\beta}\gamma(p),z).
$$
Here $p$ ranges freely over the circle: the material relabelling by $+\beta$ leaves the fixed-phase image of this whole curve unchanged. The three-parameter map has absolute Cartesian Jacobian $|\gamma(p)\cdot\gamma'(p)|$. This is nonzero somewhere because a regular closed nonround waist cannot have constant distance from the rotation axis. Its image therefore contains a three-dimensional open set, whereas a single $C^2$ embedded surface has empty three-dimensional interior. This contradiction shows that two phase images are incongruent. For two compact images, an infimum of zero over Euclidean motions would give an actual congruence by compactness of $O(3)$ and boundedness of the translations in a minimizing sequence. Hence $\delta_{\rm E}>0$ under the stated geometric hypotheses. A nonzero waist support harmonic of order at least two certifies nonroundness independently of its absolute center. This argument gives no positive numerical lower bound on $\delta_{\rm E}/D$.

The actual relief also permits the independent volume-moment observation of R932. Close the unmarked body by replacing the two shallow bumps and their microscopic marks with their planar disks. The entire resulting image rotates about the same vertical axis, since those two disks are invariant as planar sets. Write $b$ for its horizontal first volume moment, $c$ for the total horizontal first moment of the stationary graph additions, and $V$ for the complete volume. The change of the centered scalar second volume moment at angle $\beta$ is $-2c\cdot(R_{-\beta}-I)b/V$. The finite reader evaluates the cap integrals by their compact graph formula and the unmarked volume moment on the complete oriented polyhedral surface. It reports the corresponding quadrature status separately from the qualitative noncongruence argument and the same-material displacement.
