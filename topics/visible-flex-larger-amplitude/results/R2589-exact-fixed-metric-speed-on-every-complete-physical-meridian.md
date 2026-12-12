# R2589. Exact fixed-metric speed on every complete physical meridian of the original movie

**Proved.** On the original full R2151 material sphere with its fixed clock and initial metric $g_0$, there is a single explicitly specified, strongly spatial-$C^2$ continuous map family $Y_t$ with the exact $g_0$ speed on every material meridian. Both poles are the original poles, $Y_0=F_0$, and $\sup|Y_t-F_t|<1.5\,10^{-6}$. The two quotient displacement tests retain strict margins. The construction simultaneously closes the north and south material caps, the equatorial reflection and every original chart seam. This one-entry theorem leaves the transverse tangent, the other two Gram components, and the reach of the new images to be checked. R2160 and R2581 treat the complementary angular direction.

**The physical control.** Set $Z=A_tF_t$, aligning the two horizontal polar first derivatives by the positive R2160 diagonal matrix, leaving heights fixed. On one upper meridian at longitude $q$, travel from waist to north pole. Write $dl$ for arclength on $Z$, $dl_0=k\,dl$ for the target arclength, $T=dZ/dl$ for the oriented unit tangent, and $H$ for the original north pole height. In particular $\int T_z\,dl=H$. Use the smoothstep $f(u)=10u^3-15u^4+6u^5$ on $[0,1]$, extended by 0 and 1 on either side. Put $w=f((|Z_\perp|-.025)/.025)$, where $\perp$ means the horizontal projection. It is a $C^2$ function of position, constant in neighborhoods of the vertical axis and of the waist. With one real number $\lambda=\lambda_t(q)$ use the unit tangent
$$
 T_\lambda=\frac{T+\lambda w e_z}{|T+\lambda w e_z|},\qquad
 \int (T_\lambda)_z\,dl_0=H .
$$
Starting at the *common* north pole, integrate this tangent backwards with $dl_0$. Reflect the resulting upper surface across the waist plane. Its meridional derivative has exactly the target length. The scalar equation places all resulting waist points at height zero.

Here are uniform bounds proving that the equation is soluble in a small nonsingular interval. On every circle, R2259 and the polar alignment give
$$
 |k-1|<a=7.41\,10^{-9}.
$$
Indeed eigenvalues of the aligned Gram relative to $g_0$ lie between $(1-\epsilon)/(1+\epsilon)$ and $(1+\epsilon)/(1-\epsilon)$, $\epsilon=7.400849\,10^{-9}$. The regular material tangent upper bounds on shoulder and disk are 1.554 and 3.084 before alignment by R2159. The R2654 fixed outer material radii are the exact binary64 inputs $X=3.2$, $R=1.1839549258101194$. Thus the waist-to-pole length $L$ of any aligned meridian is less than $8.65$ even after the horizontal alignment. At the waist the original unit normal is horizontal, so the R2151/R2155 weighted support bound at reach $.3308$ gives $|F_\perp|>.11476+.3308$. After alignment $|Z_\perp|>.44555$.

Let $A=\int w|T_\perp|^2dl$. As the projected meridian travels from radius above $.44555$ to zero, its weighted horizontal length obeys
$$
 \int \sqrt w\,|T_\perp|\,dl\ \ge \int_0^{|Z_\perp(\mathrm{waist})|}\sqrt{f((u-.025)/.025)}\,du >c=.3955 .
$$
This follows by the chain rule for a radial primitive and total variation. Monotonic projected radius is unnecessary. Hence $A\ge c^2/L$. The vertical equation's error at zero has magnitude at most $aL$. For $|\lambda|\le10^{-4}$ the derivative of its left side is
$$
 \int \frac{w(1-T_z^2)}{|T+\lambda we_z|^3}\,dl_0
 \ \ge (1-a)A/(1+10^{-4})^3 .
$$
The intermediate value theorem gives a unique solution in this interval, with $|\lambda|\le a L(1+10^{-4})^3/((1-a)A)<3.7\,10^{-6}$. The implicit function theorem gives its two continuous longitude derivatives and their continuity in time on the compact movie. Both vertical mirrors preserve $\lambda$.

For a position bound, differentiating the unit-vector normalization in $\lambda$ gives $|\partial_\lambda T_\lambda|=w|T_\perp|/|T+\lambda we_z|^2$. Also $\int w|T_\perp|\,dl\le\sqrt{LA}$. Therefore on **every partial meridian** the difference from $Z$ has norm at most
$$
 aL+\frac{(1+a)|\lambda|}{(1-10^{-4})^2}\sqrt{LA}
 \le aL+\frac{(1+a)(1+10^{-4})^3}{(1-a)(1-10^{-4})^2}\frac{aL^2}{c}.
$$
The original horizontal alignment adds at most $1.989((1-\epsilon)^{-1/2}-1)$. Inserting $L<8.65$ proves the stated $1.5\,10^{-6}$ bound. The initial solution has $\lambda=0$ and $k=1$. Since the initial map is fixed, both final displacement tests lose at most this uniform position error. R2194 and R2249 give the required strict margins.

**The joints and the poles.** In a material shoulder coordinate $x$ increasing towards the pole, the derivative is $Y_x=|(F_0)_x|T_\lambda$. In a regular disk radius $r$ increasing away from the pole it is $Y_r=-|(F_0)_r|T_\lambda$. Both are expressions for the same physical arclength derivative. The first two seam jets therefore obey the same transverse chain rule as $F_t$, as do the angular and mixed derivatives after differentiating in $q$. All native knots are $C^2$. The angular derivatives of the first radial jets needed under the integrals exist and agree on both sides because each radial jet is a finite angular Fourier expansion.

At the equator $T$ is vertical by reflection. Across the signed shoulder coordinate $T$ transforms by minus the vertical reflection. This transformation fixes $e_z$. The speeds and $w$ are even in $x$, and the vertical closing equation gives $Y_z(0,q)=0$. Integrating the reflected derivative now gives precisely the reflected positions with full second jets. At the north pole $w$ vanishes on a uniform neighborhood by R2159. Polar alignment identifies the two horizontal Cartesian first jets. Mirror parity gives the horizontal Taylor terms of $Z$ through order two as its odd linear jet and the vertical terms as the constant plus a quadratic jet. The same holds for $F_0$. Consequently $k-1=O(r^2)$ with its native differentiated angular expansions and the radial derivative $O(r)$. The difference $Y-Z$ is the radial primitive of $(k-1)Z_r$ there, hence $O(r^3)$, with first Cartesian derivatives $O(r^2)$ and second Cartesian derivatives $O(r)$. Its full two-jet at the pole is zero. Reflection gives the south-pole statement. The piecewise-smooth native coefficients are continuous in time with their needed spatial derivatives, so all bounds and limiting second jets give strong continuity in spatial $C^2$.

[R2160 angular primitive and polar alignment](R2160-a-closed-global-angular-normalization-on-the-physical-fine-sphere.md) · [R2159 true material tangent bounds](R2159-chartwise-coercivity-and-an-embedding-budget-for-refinements-of-the-fixed-fine-sphere.md) · [whole-time source Gram](https://github.com/Rogerhu12/math-research-public/actions/runs/48908561029).
