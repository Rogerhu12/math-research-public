# R2164. Embedded angular isometry on the entire physical sphere by a weighted flow on its parallels

**Proved.** The fixed R2151 material sphere and time interval admit a continuous spatial-$C^2$ movie of embeddings $Y_t$ with original initial map, exact angular Gram entry on every parallel, and the entire initial tangent metric at the two poles. It satisfies $\delta_{\rm mat}>.6635>.2D_0$ and $\delta_E>.0653$. The physical image is specified by one scalar per latitude and time. Its embedding conclusion allows arbitrarily large meridian derivatives of that scalar. A bound on the other two Gram entries and the required normal tube remain separate.

Use the physical R2151 movie $F_t$, the two fixed vertical mirror planes, and $W=\operatorname{diag}(1,1,.12)$. The original weighted support of this embedded sphere is strictly positive. Consequently its projection along the flow $\exp(uW)$ to the unit sphere is a diffeomorphism. Indeed every ray of this flow crosses the unit sphere once, the support makes the projection a local diffeomorphism, and compactness and simple connectivity of the unit sphere give degree one. Let $A_t$ be the horizontal diagonal map matching the initial first derivatives at both poles in [R2160](R2160-a-closed-global-angular-normalization-on-the-physical-fine-sphere.md). It commutes with $W$, takes the set of all flow orbits bijectively to itself, and preserves transversality. Thus $P=A_tF_t$ is also a single transverse graph over those orbits. [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) · [R2245](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md)

For each nonpolar latitude $x$, choose $s=s_t(x)$ by the one-dimensional equation
$$
 L(s)=\int_0^{2\pi}|\exp(sW)P_q|\,dq
     =L_0(x)=\int_0^{2\pi}\sqrt{g_{*qq}}\,dq .
$$
Since $.12I\le W\le I$, direct differentiation gives $.12\le \partial_s\log L\le1$; moreover $L(s)$ tends to zero and infinity at the two ends. There is a unique solution. The original relative Gram error $\epsilon=.38\,10^{-6}$ and the polar factors of $A_t$ imply
$$
 \sqrt{(1-\epsilon)/(1+\epsilon)}
 \le L(0)/L_0 \le \sqrt{(1+\epsilon)/(1-\epsilon)},\qquad
 |s|\le {1\over .24}\log{1+\epsilon\over1-\epsilon}<3.168\,10^{-6}.
$$
Set $S=\exp(sW)P$. Its projection along $W$ is exactly that of $P$ at every material label. In particular $S$ is a one-sheeted regular embedding whenever $s$ is spatially $C^2$. This does not require a small slope bound on $s$.

On the complete circle define $\psi(x,0)=0$ and $\int_0^{\psi(x,q)}|S_q|=\int_0^q\sqrt{g_{*qq}}$. It is a circle diffeomorphism by the equal total lengths. The desired map is $Y(x,q)=S(x,\psi(x,q))$. The two meridian reflections imply that $0,\pi/2,\pi,3\pi/2$ are fixed by this angular reparametrization. On the meridian joins all transverse derivatives of order at most two of the length integrands agree in the common chart, by the matching of those derivatives of position as functions of longitude. The implicit functions thus match there and across the waist reflection.

To verify the poles, use $r$ as the physical polar material radius and divide both sides of the perimeter equation by $r$. The divided integrands are smooth one-sided in $r$ and in longitude in the first native strip, with strictly positive value at $r=0$. As in R2160 the horizontal first jets of $P$ equal those of $F_0$, the horizontal quadratic terms vanish, and vertical position has no linear term. At $s=0$ the divided perimeter discrepancy is therefore $O(r^2)$. The implicit derivative in $s$ is positive already at $r=0$, so $s=r^2 h(r)$ with smooth one-sided $h$. This scalar is spatially $C^2$ in the polar Cartesian coordinates, since its quadratic term is a constant multiple of $r^2$ and the remainder has zero two-jet there. It leaves both polar first jets unchanged. Also $|S_q|/r=L(q)+O(r^2)$ and $\sqrt{g_{*qq}}/r=L(q)+O(r^2)$ with the same strictly positive $L(q)$. The implicit angular inverse satisfies $\psi=q+r^2 h_1(r,q)$ with bounded derivatives through order two. Its material Cartesian change is the identity plus a term of order $r^3$ with vanishing two-jet, hence it is a spatial-$C^2$ diffeomorphism at each pole as well. All Taylor coefficients and the positive divisors vary continuously and uniformly over the compact time interval. At $t=0$ the affine factors are one, $s=0$ and $\psi=q$.

**Terminal witnesses.** Every singular value of $\exp(sW)A_t$ lies between $.9999966$ and $1.0000034$. R2118 has initial waist radius above $1.3751$ and terminal waist radius below $.7102$ at $q=0$, with central antipodes. R2151 moves any such material point by less than $.000671$ at either endpoint. The new initial map is R2151 itself; the new terminal waist radius is below $1.0000034(.7102+.000671)$. The difference from the initial radius is therefore above $.6635$, the lower bound on the material discrepancy after every Euclidean alignment. The terminal R2118 outer shoulder witness has norm above $1.72$ with its antipode. The new terminal image contains an antipodal pair with half chord above $.9999966(1.72-.000671)$. Half its excess over the initial diameter bound $D_0<3.30795$ gives the claimed image discrepancy. [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md)

**What the remaining geometry check measures.** All principal curvatures and the two-point normal tube depend only on $S$, before the angular reparametrization. For example, in regular coordinates
$$
 S_x=e^{sW}(P_x+s_xWP),\quad
 S_{xx}=e^{sW}(P_{xx}+2s_xWP_x+s_{xx}WP+s_x^2 W^2P),\quad
 S_{xq}=e^{sW}(P_{xq}+s_xWP_q).
$$
The scalar derivatives are $s_x=(L_0'-L_x)/L_s$ and $s_{xx}=(L_0''-L_{xx}-2L_{xs}s_x-L_{ss}s_x^2)/L_s$. The subscripts on $L(x,s)$ on the right are partial derivatives with independent $x,s$; at the pole use the divided perimeter. Thus only two derivatives of a single longitude-averaged scalar enter the physical image check. The angular inverse and its first meridian derivative are needed for the remaining material Gram entries, but no derivative of it enters the shape-operator or reach test.
