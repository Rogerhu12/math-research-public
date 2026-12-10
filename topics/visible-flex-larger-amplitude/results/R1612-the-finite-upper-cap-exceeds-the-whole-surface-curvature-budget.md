# R1612. The prescribed finite polar cap exceeds the curvature budget of the whole surface

On the fixed double-root metric of R1594, prescribe the **upper terminal disk of R1599** through material radius $R=3/4$. Every $C^2$ isometric immersion extending this disk through the full material collar $r\le233/200$ has an absolute normal curvature greater than $1.09946$ there. Its value already exceeds $.88268$ at $r=9/8$. The assertions allow any angular phase and rigid placement of the disk. They impose no spatial symmetry on the extension.

The initial surface in R1599 has a genuine equatorial diameter greater than $11.386$. Thus the reach required of each time slice exceeds $1.1386$. The normal curvature bound for a closed surface of reach $\tau$ is $|II(V,V)|\le1/\tau$ for every unit tangent $V$, by the two tangent balls or by the focal-radius bound. At the second witness the possible reach is less than $.910$. This rules out the prescribed R1599 terminal cap with any lower disk and any embedding of the intervening sphere. Other finite polar data on the same metric and error bounds for approximate isometries remain open.

## The data and the comparison problem

Measure meridian arc length $s$ from the upper pole towards the collar and let $E=\partial_s$, $T=r^{-1}\partial_q$. Write $p=dr/ds=\sqrt{1-\nu^2}$ and $K=\nu\nu_r/r$. Throughout this collar $\gamma=3/5$ and $\lambda_1=10067/5000$. Set $\nu_0=\gamma r/\sqrt{1+\gamma^2r^2}$, $\nu_1=(\gamma/\lambda_1)/\sqrt{1+(\gamma/\lambda_1)^2}$ and $\nu=(1-H)\nu_0+H\nu_1$. With $u=2(r-R)$, the R1588 ramp is
$$
 H=\frac{.09}{.91}\left(\frac52 x^4-3x^5+x^6\right),\quad x=u/.09
 \quad(0\le u\le.09),\qquad H=(u-.045)/.91\quad(.09\le u\le.91).
$$
These formulas cover the entire proof domain and do not involve the remaining double-root parameters. The directed calculation gives $K>0$ through $.795$ and $K<0$ at $.9$. On the intervening affine ramp $\nu>0$ and $\nu_{rr}=(1-H)\nu_{0,rr}-2H_r\nu_{0,r}<0$. The single change of sign is simple.

Denote the three second-form entries in $(E,T)$ by $\ell,m,n$, in that order. On the cap choose the normal for which $n>0$. The reciprocal terminal parameter $1/1.17$ is taken to $\lambda=117/100$ by interchanging axes and rotating material angle; the metric is radial. At $r=R$ set $A^2=1+(1-\lambda^2)(\gamma R)^2\cos^2q$, $B^2=1+(1-\lambda^{-2})(\gamma R)^2\sin^2q$ and $p_b=(1+(\gamma R)^2)^{-1/2}$. Direct evaluation of the R1599 cap gives
$$
 n=\gamma p_b[\lambda(B/A)\sin^2q+\lambda^{-1}(A/B)\cos^2q],\qquad
 m=\gamma p_b^2[\lambda^{-1}(A/B)-\lambda(B/A)]\sin q\cos q .
$$
Both roots are positive. Write $dt=dr/(rp)$, using $t$ only for spatial propagation within this time slice. The Gauss and two Codazzi equations become
$$
 n\ell=m^2+K,\qquad n_t=m_q+p(\ell-n),\qquad m_t=\ell_q-2pm. \tag{1}
$$
For $C^2$ immersions the second form is continuous and the two differentiated equations hold in distributions: commute derivatives of the $C^1$ tangent frame against test functions.

## A comparison solution through the change of type

Use the finite fields $\bar n,\bar m$ in the [computation note](../notes/2026-12-10-r1612-polar-type-change-and-space-waists.md) and put $\bar\ell=(\bar m^2+K)/\bar n$. The two defects $R_n,R_m$ are the $r$ derivatives of the model minus their right sides from (1) divided by $rp$. Their cleared numerators are
$$
 rp\bar nR_n=rp\bar n\bar n_r-\bar n\bar m_q-p(\bar m^2+K-\bar n^2),
$$
$$
 rp\bar n^2R_m=rp\bar n^2\bar m_r-2\bar m\bar n\bar m_q+
 (\bar m^2+K)\bar n_q+2p\bar m\bar n^2 .
$$

For $r\le.9$ write $\|f\|_\rho=\sum_j |f_j|e^{\rho|j|}$ and $E_*=\|n-\bar n\|_\rho+\|m-\bar m\|_\rho/h$, $h=4/5$. Bootstrap $E_*\le b=10^{-3}$. Put $M=\|\bar m\|_\rho+hb$ and bound the reciprocal of $n$ in the same algebra by $v=(\inf\bar n_0-\sum_{j\ne0}\sup|\bar n_j|e^{\rho|j|}-b)^{-1}>0$. The suprema and infimum here are over the spatial cell. The first partial derivatives of $(m^2+K)/n$ have norm bounds $L_n=(M^2+|K|)v^2$, $L_m=2Mv$. Shrink the strip with $-\rho_r\ge\max(L_n/h,h+L_m)/(rp)$. This absorbs the derivatives of the *difference*, since differentiating the weight contributes $\rho_r\||\partial_q|f\|_\rho$. The term containing the derivative of the model is bounded by differentiating the two partial derivatives along the line between the fields. A remaining growth bound is
$$
 B_*=\frac{[2(M^2+|K|)v^3+2hMv^2]\|\bar n_q\|_\rho+
 [2Mv^2+2hv]\|\bar m_q\|_\rho}{hrp}
 +\frac{\max(1+L_n,hL_m)+2}{r}.
$$
Consequently a cell of width $d$ sends the incoming error $e$ to at most $e^{d B_*}(e+d\delta)$, where $\delta=\|R_n\|_\rho+\|R_m\|_\rho/h$. Add the full norm of each jump between local polynomials before propagating. The piecewise linear widths are chosen backwards from $.002$ at $.9$ and the bootstrap closes strictly on every cell.

This proves existence of a strong comparison field from the exact cap. Indeed project (1) onto the first $J'$ Fourier modes, beginning with the projection of the exact data and taking $J'$ larger than the model degrees. Projection contracts both norms. The same error differential inequality applies with the projected defects, independent of $J'$. The strict inverse and error bounds continue the finite ODEs to $.9$. At any smaller positive strip the uniform bounds control all angular derivatives, and (1) bounds the radial derivatives there. Compactness and a further arbitrarily small loss of strip give the unprojected solution and its exact initial data. Integrating the Gauss–Weingarten equations from the prescribed rim gives the corresponding immersion. Flatness of the frame and position connection follows from (1) and the Gauss relation; its angular monodromy agrees with the identity at the rim. The cap and collar meet with the same position, frame and second form.

## Every $C^2$ competitor agrees on the elliptic side

Align the given cap of the competitor with the comparison cap. For the height $z$ in any fixed ambient unit direction,
$$
 \det_g\nabla^2 z=K(1-|\nabla z|_g^2).
$$
For two such heights on the same material coordinates write $w=z_1-z_2$, $b_0=(z_1+z_2)/2$, $A_0=\operatorname{cof}_g\nabla^2 b_0$. In dimension two polarization is exact, and covariant commutation gives $\operatorname{div}_g A_0=-K\nabla b_0$ in distributions. Hence
$$
 \operatorname{div}_g(A_0\nabla w)+3K\langle\nabla b_0,\nabla w\rangle_g=0. \tag{2}
$$
At a limit point of a region of agreement with $K>0$, choose three independent ambient directions sufficiently close to the common normal. For each, both height Hessians are definite with the same sign on a small neighborhood. After choosing the overall sign, (2) is uniformly elliptic on a smaller coordinate disk, with bounded coefficients and bounded drift. Planar unique continuation from an open set applies to this divergence-form equation; the $C^2$ heights are weak solutions. The three heights determine the immersion. Continuing from the cap through this connected positive-curvature region proves coincidence up to the type-change circle, including its continuous second form. See G. Alessandrini, [Strong unique continuation for general elliptic equations in 2D](https://arxiv.org/abs/1004.4527).

## Continuous second forms on and beyond the parabolic circle

We give the weak uniqueness argument because angular analyticity of the computed comparison field gives no such hypothesis on a competing extension. In a neighborhood with $n>0$ put $\alpha=\langle n\rangle_q$, $u=m/n$, $v=1/n$ and $\xi=u^2+Kv^2-1$. Use the degree-one angular coordinate $a_q=n/\alpha$, $a_t=m/\alpha+I$. The first conservation law in (1), integrated in $q$, makes this coordinate $C^1$ even for continuous $n,m$. Its additive shift can be chosen to give $\langle I\rangle_a=0$, and
$$
 I_a=p(\xi-\langle\xi\rangle_a),\qquad \alpha'=p\alpha\langle\xi\rangle_a.
$$
The inverse angle $Q$ has $Q_a=\alpha v$, $Q_t=-u-\alpha I v$. Commuting these derivatives gives the first equation below. Pushing forward the second balance law in (1), whose density becomes $m\,dq=\alpha u\,da$ and whose flux becomes $\alpha Iu-Kv$, gives the second:
$$
 (\partial_t+I\partial_a)v+\alpha^{-1}u_a=-p\xi v,\qquad
 (\partial_t+I\partial_a)u-K\alpha^{-1}v_a=-p(2+\xi)u . \tag{3}
$$
These identities follow by a $C^1$ change of variables in the weak conservation laws. The coefficient $I$ is continuously differentiable in angle. This avoids multiplying distributions by derivatives of the unknown second form.

On $K<0$ write $\eta=\sqrt{-K}$, $R_\pm=u\pm\eta v$. Their speeds in $a$ are $I\pm\eta/\alpha$ and their sources are
$$
 -p(R_+R_- R_\pm+R_\mp)\ \pm\eta'v . \tag{4}
$$
A continuous distributional solution of (3) obeys these integral equations on each of the characteristics: the two linear transports have spatially $C^1$ speed and continuous right sides on compact subintervals of $K<0$. This follows also by changing to the characteristic coordinates in the weak equation. In the original material angle the speeds are $-R_\mp$ by the formulas for $Q_t,Q_a$. We can therefore compare to a differentiable field in the same $q$ along the competitor's curves; the speed difference multiplies only the angular derivative of the differentiable field.

Let $t_*$ be the simple zero of $K$ and compare with the exact field of the preceding sections. The continuous differences $\Delta u,\Delta v$ vanish uniformly at $t_*$. Close to $t_*$, $\eta'>0$ and $\eta\asymp\sqrt{t-t_*}$. Along the competitor's characteristics all regular source and speed differences are bounded by a constant times $\sup(|\Delta u|+|\Delta v|)$ there. The remaining difference is bounded by $\eta'\sup|\Delta v|$. Integration to the circle, with $\eta'$ integrable, gives $\Delta R_\pm=o(t-t_*+\eta)=o(\eta)$. Set $Z_\pm=\Delta R_\pm/\eta$. They have zero limiting data. In their equations both singular terms are the same,
$$
 -\frac{\eta'}{2\eta}(Z_++Z_-).
$$
At a component attaining the largest absolute value this term has nonpositive signed contribution. Equivalently the two-component source matrix has nonpositive logarithmic norm in the maximum norm. The remaining terms have bound $C(1+1/\eta)\|Z\|_\infty$. Apply the characteristic maximum principle first from $t_*+\epsilon$ and then let $\epsilon\downarrow0$. The coefficient is integrable and the initial norm tends to zero. Thus both components vanish. Continuation where $\eta>0$ gives equality through $.9$. The argument uses $n>0$ initially by agreement and thereafter by continuation with the lower bound of the validated field.

## Directed estimates on the remaining interval

For $r\ge.9$ compute $\bar R_\pm=(\bar m\pm\eta)/\bar n$. Let $M_1=\max|\bar R_\pm|+.02$, $D_1=\max|\partial_q\bar R_\pm|$. Up to error $.02$, (4) gives the following $r$-growth and source-defect bounds:
$$
 B_1=\frac{p(1+3M_1^2)+D_1}{rp}+\left|\frac{K_r}{2K}\right|,\qquad
 \delta_1=\max_\pm\left|\frac{R_m-\bar R_\pm R_n}{\bar n}\right|.
$$
The characteristic times use $dt=dr/(rp)$. Propagate the same exponential error bound, adding the entire jump of both model invariants; convert the incoming $n,m$ error to invariant error at $.9$ by division with the enclosed positive denominator. Each directed upper error stays strictly below $.02$. A first point with $n=0$ is impossible since $R_+-R_-=2\eta/n$ stays bounded on a compact subinterval of $K<0$. The argument applies to every hypothesized $C^2$ extension.

The enclosed fields are finite dyadic polynomials obtained by quantizing a stored space-time polynomial. Their use does not constrain the Fourier content of an isometric extension. Exact Chebyshev restriction gives polynomials on each subcell. Cleared residuals are evaluated by integer convolution through all triple-product frequencies. For each angular coefficient the sum of absolute local monomial coefficients bounds its modulus on the full real time cell. The radial coefficients $p,K,rp$ and $pK$ are enclosed by Taylor arithmetic at 240-bit interval precision. The analytic continuation in the normalized cell variable to $|x|\le3$ is certified by a positive denominator bound and $|\nu|<1$; a bound $M$ on the complex circle gives a remainder $\le M/[(3-1)3^d]$ after degree $d$. The calculation bounds the differentiated curvature separately. At the cap, separate weighted binomial series of orders $\pm1/2$ through 30 and geometric tail estimates enclose the **entire** Fourier discrepancy. In the hyperbolic cells interval trigonometry subdivides a whole angular period of the finite model. The error along the competitor is uniform on the entire material circle.

| Model and subcells per slab | Geometry degree, angular boxes | Total cells, analytic cells | Initial norm below | Error at $.9$ below | Final invariant error below | $-\ell(9/8,0)$ above | $-\ell(233/200,0)$ above |
|---|---|---|---:|---:|---:|---:|---:|
| U24, 2 | 30, 48 | 72, 26 | $8.867\,10^{-14}$ | $1.183\,10^{-7}$ | $3.663\,10^{-6}$ | .88006 | 1.09934 |
| U40, 2 | 30, 48 | 72, 26 | $2.781\,10^{-14}$ | $8.153\,10^{-9}$ | $2.345\,10^{-7}$ | .88006 | 1.09934 |
| U40, 4 | 36, 96 | 144, 52 | $2.459\,10^{-14}$ | $2.223\,10^{-9}$ | $5.692\,10^{-8}$ | .88268 | 1.09946 |

For the last row the initial angular width is below $.317983$; the sums of cell growth exponents are below $1.481009$ and $3.241684$. At a witness the finite model has $\bar m=0$ on its first axis. Enlarge each invariant by the full directed error and use $n=2\eta/(R_+-R_-)$, $\ell=nR_+R_-$. This computes a true normal curvature without assuming an axis symmetry of the competitor. The radius and angle identify material points and rotate with any prescribed cap phase. The comparison with the initial diameter now proves the assertion.
