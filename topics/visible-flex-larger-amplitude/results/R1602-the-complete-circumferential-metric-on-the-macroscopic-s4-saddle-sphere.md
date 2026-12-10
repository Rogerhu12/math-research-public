# R1602. The full circumferential metric on the two free annuli of the macroscopic S4 saddle sphere

**Status: proved within the stated scope.**

Take the closed strongly spatial-$C^2$ family from [R1595](R1595-quantitative-normal-tubes-on-both-free-annuli-of-the-s4-saddle-movie.md), keeping its aligned origin, fixed material surface, oblique S4 belt and pair of translating saddles. There is a new closed family on the *same initial surface, with its same entire initial metric* $g=Y_0^*e$, in which the full angular Gram entry on each connecting annulus is exactly its initial value at every point and every time. Both full prescribed saddle interiors and the hard belt, with open extensions of their original edges, keep all three Gram entries. The initial whole diameter is $D_0<1.835$, the initial whole reach is $>.0487$, and the full material endpoint displacement exceeds $.2148D_0$. All but countably many times have image incongruent to the initial image. The whole movie has a positive uniform reach. The two remaining pointwise metric entries and the bound $.1D_0$ on its whole reach are open.

The circumference normalization and its angular inverse are used in [visible-flex-new-mechanism R921](../../visible-flex-new-mechanism/results/R921-circumferential-arclength-and-global-mixed-metric-correction.md). Its $C^2$ partial arclength theorem is [sister R938](../../visible-flex-new-mechanism/results/R938-C2-circumference-normalization-and-dense-raw-angular-fields.md). [R1201](R1201-a-spatial-return-with-the-prescribed-angular-metric-closed-ring-circulation-and-both-wall-areas.md) uses a prescribed angular metric, a mixed circulation and two area conditions on a different closed sphere. Here the origin, the true finite hard and saddle motions, the initial diameter, the material displacement, the all-time embedding and the curved matching neighborhoods all belong to R1595's single input. The spatial rescaling takes place about its common star center.

## The material annuli and their boundary neighborhoods

Write $h_0=3/16$, $h_1=7/8$ and $t=(h-h_0)/(h_1-h_0)$. The hard belt is the obliquely truncated R1524 quarter-screw surface. Each R1591 saddle has short material half-width $.14$, long half-width $.4\sin(11/8)$ and release parameter $1+3t$. Its marked placement has yaw $\pi/3$ and height $.75-.17t$ in the aligned frame, with the second copy placed by the quarter symmetry.

R1595 begins with closed subextensions retaining an open neighborhood of each original prescribed patch. The hard extension uses R1537's actual common-metric sleeve, and the saddle extension uses its actual translation surface. After the relative smoothing the original pieces therefore have fixed-width true material neighborhoods in the completed surface on which the metrics already agree for every $h$. Use compact narrower subcollars of those neighborhoods. Each complementary connector is a material cylinder between one saddle rim and one hard rim. Give it a fixed smooth product coordinate $(s,q)\in[0,1]\times\mathbb R/(2\pi\mathbb Z)$, using circles inside the common-metric neighborhoods at both ends. Such a product chart exists by extending collars on a smooth annulus. One may choose either orientation and one common marked angular origin on each product. The construction uses the same chart at every time. Denote the original material position there by $Y_h(s,q)$, and denote the position at $h_0$ by $Y_0$.

The restriction of an immersion to every coordinate circle is regular. Strong spatial-$C^2$ continuity and compactness give $|Y_{h,q}|\ge\nu>0$ over the whole parameter cylinder and time interval. Define
$$
 p_h=|Y_{h,q}|,\qquad A_h(s,q)=\int_0^q p_h(s,v)\,dv,
 \qquad P_h(s)=A_h(s,2\pi),\qquad
 \alpha_h=2\pi A_h/P_h .
$$
The formula is on the angular lift. Each $\alpha_h(s,\cdot)$ is strictly increasing, fixes zero and increases by $2\pi$ per period. Put
$$
 k_h(s)=\frac{P_0(s)}{P_h(s)},\qquad
 \psi_h(s,q)=\alpha_h(s,\cdot)^{-1}(\alpha_0(s,q)),\qquad
 X_h(s,q)= k_h(s)Y_h(s,\psi_h(s,q)).
$$
Keep $Y_h$ on the entire prescribed complement. On the common-metric end neighborhoods $p_h=p_0$, hence $k_h=1$ and $\psi_h=q$ identically there. All world positions, derivatives through order two and marked material labels match exactly on both sides of each seam. At $h_0$ these identities hold throughout both cylinders.

## Spatial regularity, embedding and the metric

For the low-regularity point set $T=Y_q/p$. Sister R938 gives, on every lifted subarc,
$$
 A_{ss}=[T\cdot Y_{ss}]_0^q+
 \int_0^q\left(\frac{|(I-TT^\mathsf T)Y_{sq}|^2}{p}
              -T_q\cdot Y_{ss}\right)\,dv .
$$
For smooth positions this follows by differentiating the speed and integrating the $T\cdot Y_{ssq}$ term by parts. Smooth periodic approximation in $C^2$, the positive speed bound and the displayed identity give the result for the positions used here. All first and second derivatives of $A_h$ depend continuously on the spatial two-jet of $Y_h$ in the uniform topology. The one-dimensional inverse rule and the uniform lower bound for $\partial_q\alpha_h$ give strong spatial-$C^2$ time continuity of $\psi_h$, $k_h$ and $X_h$.

Differentiating the angular identity gives
$$
 \partial_q\psi_h
  =\frac{p_0(s,q)P_h(s)}
  {P_0(s)p_h(s,\psi_h(s,q))},\qquad
 |X_{h,q}(s,q)|^2=p_0(s,q)^2 .
$$
Thus the material line field tangent to all the given coordinate circles has exactly its fixed initial metric on both complete annuli. On the prescribed open pieces the original full fixed metric is unchanged.

R1595 gives a positive star graph about one origin at every time. Extend $(s,q)\mapsto(s,\psi_h(s,q))$ by the identity to the whole material surface. It is a global $C^2$ diffeomorphism. The map $X_h/|X_h|$ is its composition with $Y_h/|Y_h|$ because $k_h$ is positive and the spatial dilation is about that same origin. It is therefore a diffeomorphism onto the direction sphere. In particular the completed whole $X_h$ is embedded, has positive outward support and remains connected and closed.

Its uniform positive reach follows, for example, from R1537's star-support and curvature criterion. Positive support has a positive minimum on the compact space-time domain. The norm of the shape operator has a finite maximum there by immersion and strong spatial-$C^2$ continuity. Any positive radius smaller than both this minimum support and the reciprocal of that maximum gives an injective normal tube throughout the movie. The quantitative all-time tube of R1595 pertains to the unscaled surfaces. The stronger initial $>.0487$ estimate still applies here since $X_0=Y_0$ exactly.

## Diameter, motion and the unresolved entries

Initial equality gives $D_0<1.835$ for the actual whole body. The preserved four outer hard marks give full-$E(3)$ endpoint material displacement $>.3943089192703077$ by R1575, hence $>.2148D_0$. Each unchanged saddle retains its isolated intrinsic Gaussian-curvature minimum. Its absolute mean curvature assumes each value at most twice under the actual release. A fixed initial surface has at most countably many isolated local minima of the same Gaussian-curvature value. The R1583 argument therefore gives at most countably many times congruent to this initial image. These conclusions use the same new closed movie as the exact angular metric.

In the common initial arclength angle $\theta=\alpha_0(s,q)$ put $a=P_0/(2\pi)$, $T=X_\theta/a$, $b=X_s\cdot T$ and $c=|X_s-bT|>0$. The metric entries in these coordinates are
$$
 g_{\theta\theta}=a^2,\qquad g_{s\theta}=ab,\qquad
 g_{ss}=b^2+c^2.
$$
Consequently the remaining exact problem is pointwise equality of $b_h,b_0$ and $c_h,c_0$ on the two full annuli, with the actual boundary data. To see the constraint on a circle evolution write $X_s=bT+v$, $v\perp T$. Differentiating $|X_\theta|=a$ gives
$$
 T_\theta\cdot v=b_\theta-a',\qquad |v|=c .
$$
At a point with $|T_\theta|>0$ and $(b_\theta-a')^2<c^2|T_\theta|^2$, these equations permit the two normal-plane choices
$$
 v=\frac{b_\theta-a'}{|T_\theta|^2}T_\theta
 \ \mathbin{\pm}\
 \sqrt{c^2-\frac{(b_\theta-a')^2}{|T_\theta|^2}}\,
 \frac{T\times T_\theta}{|T_\theta|}.
$$
The sign must follow the actual material branch. A complete solution still requires all circle positions, their periodicities, both rim poses and regular continuation at characteristic points. The companion calculations measure the two full pointwise errors on finite physical trials. A ring average alone does not impose either identity.
