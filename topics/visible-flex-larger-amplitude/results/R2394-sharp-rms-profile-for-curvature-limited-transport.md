# R2394. Optimize single-wave transport at a fixed curvature allowance

**Sharp interpolation with the relevant RMS.** For any nonconstant smooth periodic $G_*$ let $M=\|G_*'''\|_\infty$, $C=(\max G_*-\min G_*)/2$ and $S^2=\langle(G_*'')^2\rangle$. Then
$$
 M^2 C\ \ge\ \sqrt{3}\,S^3 .
$$
The constant remains sharp when $G_*$ is odd with zero mean and the period is $2\pi$.

Proof. On any component of $G_*'\ne0$ of length $L$ put $y=|G_*'|$. It vanishes at both ends, $|y''|\le M$, and $0\le y(x)\le Mx(L-x)/2$ by the chord inequality. Consequently
$$
 \int_0^L (G_*'')^2=-\int_0^L y y''
 \le M\min(2C,ML^3/12).
$$
Dividing by $L$ and maximizing the smaller bound gives $(M^2 C/\sqrt3)^{2/3}$, attained at $L^3=24C/M$. Sum by length over the components. On the remaining set $G_*''=0$ almost everywhere by differentiation at accumulation points.

For sharpness concatenate alternating signs of the parabola $Mx(L-x)/2$ as $G_*'$ on consecutive intervals of length $L=\pi$. Its endpoint slopes match and its mean vanishes. Center an interval at the origin and choose the odd primitive. Then $S=ML/\sqrt{12}$ and $C=ML^3/24$. Periodic even mollification gives smooth odd profiles converging in $C^2$, with third derivative bound no larger than $M$ and tending to $M$. Normalize to $S=1$ after mollification. In particular these profiles are genuine smooth inputs $P_0=G_*''$ to R2390.

**Wave design and taper budget.** In R2390 fix a slow point, a symmetric leading curvature allowance $|A|\|P_U\|_\infty\le\rho$, and a physical RMS slope $a=hA$. Here $\rho$ concerns the coefficient of $du^2$ in the actual leading second form. Since $P=G_*''$ has RMS one and $G_*$ is odd, the attained relative cubic residual, including its factor $h^3$, satisfies
$$
 E_3\ \ge\ \frac{4\sqrt3|b|}{G_{22}\omega\rho^2}\,a^2|\partial_v(\omega a)|.
$$
In the local optimization over profile and wavelength with the physical shear law imposed, this is a sharp infimum at a nonzero prescribed $a$ with fixed derivative. Initialize the shear at zero through the point, take the smoothed profiles above and choose $h=|a|M/\rho$. The corresponding sinusoidal product is $2\sqrt2$ instead of $\sqrt3$. This compares leading costs at a point. One wavelength has to work throughout an actual strip, and large higher derivatives near the smoothed corners can enlarge the finite-scale remainder.

In particular on a transverse interval with positive continuous curvature budget $\rho$, integration for $r=\omega a$ gives
$$
 \sup E_3\ \ge\ \frac{4}{\sqrt3}\,
 \frac{|r(v_+)^3-r(v_-)^3|}
 {\displaystyle\int_{v_-}^{v_+}G_{22}\omega^3\rho^2/|b|\,dv}.
$$
Thus increasing winding alone cannot remove this cost for a nonzero taper in the R2390 sheared-profile class at fixed physical slope. For allocation purposes an interval with constant cost in the relaxed pointwise problem interpolates the **cube** of the transported slope in the displayed weighted distance. A full position still has to pay fourth and higher terms. The inequality does not apply unchanged to two interacting waves or to unrestricted variations of the shape along each characteristic.
