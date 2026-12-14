# R3892. A pullback test retaining the normal derivative square

Keep the hypotheses of R3840 on $Y$ with $L\le10^4$ on a neighborhood of the support, and the same bounds on $X=Y(0)$, the fixed reference. Let $G=g_X$, $V(0)=h(0)=0$ and write $h,V$ in physical units. Instead of transporting the tangent shift inside the graph, use R3522's map
$$
 T=I+V,\qquad (Y+hN)\circ T^{-1}.
$$
It is a global material diffeomorphism before composition since $|DV|\le2\cdot10^{-8}$, by contraction for its inverse on the extended chart. On a reflected cylinder use the equivariant lift. Take support compact in that chart, away from its ends, extending by zero. The inverse is continuous in time into $C^2$.

Set
$$
 Q=g_Y-G-\mathcal L_VG-2h\,\mathrm{II}_Y+dh\,dh^t
$$
with the cross-product normal. If $m=10^9\sup\|Q\|_G\le1$, the true price in ppb differs from $m$ by less than $.000164$. This test keeps the positive derivative square, including when it is substantial. It needs neither a derivative of the small error $g_Y-G$ nor a spatial third derivative of a moving correction.

Indeed $|G|\le9, |DG|\le48,\ \operatorname{Lip}(DG)\le60128$. With $a=\|DV\|_\infty$, $b=\|V\|_\infty$, the absolute matrix error in replacing $T^*G$ by $G+\mathcal L_VG$ is at most
$$
 9a^2+48b(2a+a^2)+30064 b^2(1+a)^2 .
$$
For the normal graph the sole remaining term is $h^2dN\,dN^t$. Adding $100\|h\|_\infty^2$ to this bound gives less than $6.79\cdot10^{-15}$. Moreover
$$
 \|T^*G-G\|_G\le [9(2a+a^2)+48b(1+a)^2]/.21^2<8.4\cdot10^{-6}.
$$
The ratio test against $T^*G$ now gives the claim in both directions.

For curvature use R3840 on $Y+hN$ with zero tangent field. Its difference smoothing before composition changes the price arbitrarily little, and preserves the strict estimate and all zero-field clocks. Composition preserves reach and the image set. The initial sphere and metric are unchanged. This reduction requires separate global, amplitude and strict curvature checks.
