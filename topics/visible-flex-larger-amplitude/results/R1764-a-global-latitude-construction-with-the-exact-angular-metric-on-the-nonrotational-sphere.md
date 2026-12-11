# A global latitude construction with the exact angular metric on the nonrotational sphere

**Status: proved within the stated scope.** For the four R1732 physical metrics there is a single strongly spatially $C^2$ path of closed material position maps with the true endpoint poses and the exact angular Gram component throughout space and time. Every open latitude projects onto a strictly convex plane curve throughout the explicit path. Two material Gram equations remain. We give their exact reconstruction in terms of the height, the signed normal speed of its horizontal projection, and the turning density. The formulas also apply to the two meridian changes selected in R1760. Full immersion, embeddedness and the quantitative reach of the complete intervening surfaces have not been established for the fitted inputs.

## 1. Geometry of the physical latitude

Write $r=r(x)$, $h=h(x)$ and $z=z(x)$ for the R1732 mother fields, $a=rh$ and $b=(u+P/2)h/L$. The angular derivatives of the two endpoint positions in the horizontal radial, horizontal tangent and vertical moving frame are

$$
 F_{\pm,q}=\big(\mp\tfrac32 e a\sin(2q),\ r,\ \mp 2e b\sin(2q)\big).
$$

Consequently the true, nonrotational angular metric throughout the northern material cylinder is

$$
 G=r^2+e^2\big(\tfrac94 a^2+4b^2\big)\sin^2(2q).
$$

Denote the other two fixed coefficients by $E_\mathrm{m}=g_{xx}$ and $f=g_{xq}$. All three come from the same physical endpoint map. Reflection in the material equator gives the southern half.

For any $\pi$-periodic height $Z$ and any angle with $\theta(q+\pi)=\theta(q)+\pi$, put

$$
 w=Z_q,\qquad \sigma=\sqrt{G-w^2},\qquad d=(\cos\theta,\sin\theta),\qquad H_q=\sigma d.
$$

Work on the branch $G>w^2$ on every open latitude. The horizontal vector on the right is antiperiodic. Its unique periodic primitive with zero horizontal mean, denoted by $H$, is also antiperiodic. Therefore $F=(H,Z)$ is physically closed in angle and $|F_q|^2=G$ identically. Its horizontal center is the fixed half-turn axis. No separate translation period is required.

## 2. One full-amplitude closed material path

For $-1\le s\le1$ choose

$$
 Z_s=z+s e b\cos(2q),\qquad
 \theta_s=q+\frac{\pi}{2}
             +s\arctan\big(\tfrac32 e h\sin(2q)\big).
$$

Then $\sigma^2\ge r^2$ at every latitude and every time. At $s=\pm1$ the derivative $H_q$ is the actual endpoint derivative, and both physical endpoint curves have zero horizontal mean. Thus the restored positions are exactly $F_\pm$, including their spatial scale and all material labels. In particular their macroscopic four-point material displacement is the one already proved for the original metrics.

There is also a uniform lower bound on the turning of the horizontal projection. With $t_1=\tanh x$, the original $P_0$ is $B t_1^3$ times a Bernstein polynomial of degree four in $t_1^2$ with coefficients at least $.502$ and $B=.5704$. The extra $(1-t_1^2)(\alpha t_1+\beta t_1^3+\gamma t_1^5)$ has $\alpha>0$ and possible negative contribution from the latter two terms bounded by $.0049t_1^3$ for all four selected words. The optional R1760 perturbation has lower bound $-.044t_1^3$. Hence $P>0$ on $0<t_1<1$. Since $h'=-2Ph$ and $h(0)=1$, one has $0<h\le1$. It follows that

$$
 \partial_q\theta_s
 =1+\frac{3s e h\cos(2q)}{1+(\tfrac32e h\sin(2q))^2}
 \ \ge\ 1-3e=.004 .
$$

The projected velocity has positive speed, the angle increases strictly through $2\pi$, and each outward normal has a unique support point, by the projection argument in R1756. Every projected latitude is thus a strictly convex embedded plane curve. This alone does not compare points on different latitudes.

For completeness consider the two poles. At either end, in the material polar radius $\rho=\exp(-B|x|)$, $r=c\rho+O(\rho^3)$ with $c>0$, $h=O(\rho^2)$, $b=O(\rho^2)$ and $b/r=O(\rho)$. These expansions and their differentiated orders follow from the R1732 polar solutions, or from the positive growing fundamental solution for $1/r$, $P-B=O(\rho^{2/B})$, and $2/B>3$. The added R1760 polynomial has still faster tail decay. For its two specific perturbations the required positive growing coefficient is inherited from their verified numerical selection only if separately certified. Alternatively the results here for such a perturbation at its pole apply conditionally on that growing branch. For the four R1736 words the full physical polar branch is already certified. On the explicit path,
$\theta_s=q+\pi/2+O(\rho^2)$ and $\sigma=r(1+O(\rho^2))$, uniformly with angular derivatives. Thus $H=c\rho(\cos q,\sin q)+O(\rho^3)$, with up to two Cartesian derivatives of the remainder of order $O(\rho^{3-j})$ for derivative order $j$. The leading vertical quadratic is the actual convex combination of the two smooth endpoint height jets. This proves the spatial $C^2$ extension and continuity in the strong $C^2$ topology for the four certified metrics. Away from the poles the formulas are smooth. Reflection across the equator preserves even horizontal and odd vertical parity. This gives the claimed path of closed material maps, with the two outstanding Gram components still to solve.

## 3. The two remaining equations, including a horizontal fold

Write $e_\perp=(-\sin\theta,\cos\theta)$ and impose $H_x=A d+D e_\perp$. On an open cylinder, the following smooth system is equivalent to the two remaining Gram equations. The fields and their half-turn parities are as above, $\nu(q+\pi)=\nu(q)$ and $\int_0^\pi\nu\,dq=\pi$. A compatible tangent angle is allowed an initial constant.

$$
 \begin{aligned}
 A&=(f-Z_x w)/\sigma,\\
 D^2&=E_\mathrm{m}-Z_x^2-A^2,\\
 \sigma D\nu &=f_q-G_x/2-Z_x w_q-A\sigma_q,\\
 \nu_x&=\partial_q\big((A\nu+D_q)/\sigma\big).
 \end{aligned}
$$

Indeed angular differentiation of $H_x$ and meridional differentiation of $H_q$ give $A_q-D\nu=\sigma_x$ and $A\nu+D_q=\sigma\theta_x$. In the former identity replace $\sigma\sigma_x$ by $G_x/2-w w_x$ and $\sigma A$ by $f-Z_xw$. The $Z_{xq}$ terms cancel. The second equation is the physical length of $F_x$. Conversely on an interval of latitudes the last displayed equation provides $\theta_q=\nu$ and $\theta_x=(A\nu+D_q)/\sigma$ by integration. The given half-period supplies the angle parity. The first three equations then imply equality of the mixed horizontal derivatives. The difference between the derivative in $x$ of the chosen horizontal primitive and $A d+D e_\perp$ is constant in $q$ and antiperiodic, hence zero. Both remaining Gram entries now follow directly.

The scalar $D$ is signed. The horizontal projected area of the two material coordinate vectors is $-\sigma D$ in this convention. The system has no division by $D$ and applies along a horizontal projection fold if its fields extend there with the stated differentiability. It makes no assertion that Cauchy data on both sides of such a fold are independently compatible. Where $\nu>0$, one may instead compute $D$ from the third equation and express the second equation as a scalar quadratic in $Z_x$. The exact reference path in section 2 has strictly positive $\nu$ everywhere on the open cylinder.

## 4. A joint space-time fit

Four original numerical inputs take the R1760 full-position fields as starting data and solve for angle and height on the same physical metric as each starting word. The new fits optimize all eleven training times jointly. Two words allow independent reflected-time deviations as well as cosine and sine material freedoms. The angular primitive keeps $G$ exact wherever the positive square-root branch exists. The physical audit differentiates the recovered positions in angle on an independent 180-point mesh. Its third relative Gram error is below $7\cdot10^{-14}$ over all 64 audited phases. Both endpoints reproduce position and the five listed first and second spatial jets to less than $2.1\cdot10^{-15}$ on the calibration mesh.

For the fine reflected-time input, the independent half-time triple is approximately $0.00298149,0.00309783,6.01\cdot10^{-14}$. The sampled curvature is $2.34177$ and the sampled weighted support is $0.96179$. Other times still have cross or meridional error near one percent. The original four budgets, including all intermediate times, are recorded in the accompanying note. The continuous positivity of the fitted height branch and the remaining two metric components would require separate certificates. Section 2 establishes the square-root branch for the explicit uncorrected path.
