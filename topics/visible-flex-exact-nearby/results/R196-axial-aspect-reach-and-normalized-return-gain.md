# Axial aspect selection, verified reach, and normalized return gain on the extra-winding profiles

The R192 arithmetic reference has a free relative axial scale. Here are three choices, all with waist radius one. The gain column multiplies the first variation of the R193 chart-normalized artificial-return inverse Jacobian at fixed physical waist amplitude.
$$
\begin{array}{c|c|c|c|c|c}
d&\lambda&D\text{ upper}&{\rm reach}\text{ lower}&{\rm reach}/D\text{ lower}&\text{first-variation gain}\\ \hline
6&1/2&6.80&10/41&.0358&4\\
8&2/5&3.36&5/23&.0646&25/4\\
8&1/3&3.20&5/33&.0473&9
\end{array}
$$
Each choice preserves all five optical control cells. The references are closed rotational spheres, and the Jacobian statement concerns their actual small-data R176 hemispheres. The target still requires a closed nonrotational solution with a fixed patch and a finite displacement estimate.

## Actual metric and principal curvatures

Write $h_0''=kh_0,\ y_0''=(k+q)y_0$, both with data $(1,0)$, where $q=1-\alpha^2\operatorname{sech}^2x$, $k=\operatorname{sech}^2x/4$, $\alpha=1+5/(2d)$. Replace both initial values by $a=\lambda^{-1/2}$. Their true solutions are $h=a h_0,\ y=a y_0$. As in R192 the new meridional radius and height coordinates are
$$
 R=h/y=h_0/y_0,\qquad Z=\lambda z_0,\qquad z_0'=1/y_0^2,\quad z_0(0)=0.
$$
Thus the construction prescribes a new reference metric before solving the deformation equations. Positivity, the embedded two-pole extension and $C^2$ regularity follow directly from R192 by the invertible axial affine map on this reference. Let $U_0=h_0 y_0'-h_0' y_0$. Its derivative equals $h_0 y_0 q$. With $W=1+(U_0/\lambda)^2$ the new azimuthal and meridional principal curvatures are
$$
 N={y_0\over h_0\sqrt W},\qquad L={h_0 y_0^3 q\over\lambda^2 W^{3/2}}.
$$
Indeed the height component of the arclength tangent is $W^{-1/2}$, and the R192 meridian formula is $L=h^4 qN^3$ in the rescaled variables.

Set $(B,M,H_1)$ to $(3.4,4.1,.60)$, $(1.68,4.6,.45)$, $(1.60,6.6,.37)$ for the three rows. The certificate below verifies $R^2+Z^2<B^2$, $|N|,|L|<M$, $U_0(1)<0$, $Z(1)>H_1$, and $M H_1>2$, $M>2$ in each case. We next prove the global reach estimate.

## Curvature radius and double-normal chords

Let a compact, embedded, two-sided $C^2$ surface have absolute principal curvatures at most $M$. For different surface points $P,Q$ with $\langle Q-P,n_P\rangle\ne0$ put
$$
 \mathcal R(P,Q)={|Q-P|^2\over2|\langle Q-P,n_P\rangle|}.
$$
The lower limit at the diagonal is at least $1/M$, by Taylor expansion in finitely many local tangent graph charts and uniform continuity of their second derivatives. If the infimum is strictly less than $1/M$, it is attained off the diagonal, since denominator-zero nondiagonal pairs have infinite limiting quotient. Take the signed normal at $P$ to make the denominator positive, put $\rho=\mathcal R(P,Q)$ and $v_0=Q-P$. Differentiate $|v_0|^2-2\rho\langle v_0,n_P\rangle=0$ at the minimizing pair. In the $P$ variable this gives $\langle v_0,(I+\rho Dn_P)v\rangle=0$ for all tangent $v$. The tangent endomorphism is invertible since $\rho M<1$. Consequently $v_0$ is normal at $P$ and equals $2\rho n_P$. The $Q$ differential gives $\langle v_0-\rho n_P,w\rangle=0$ for each tangent $w$ there, so $v_0$ is also normal at $Q$. Thus if all doubly normal chords have length at least $2/M$ then $\mathcal R(P,Q)\ge1/M$ for every pair. For a point with two distinct nearest surface points, expanding the squared distances and using the normality of a nearest-point displacement gives its distance at least this quotient. Compactness gives reach at least $1/M$.

We verify the chord condition. The upper meridian is the graph $R=R(Z)$, with $R_Z=-U_0/\lambda$. The function $q$ has one zero and changes from negative to positive on $x>0$. Since $U_0'=h_0y_0 q$, $U_0(0)=0$, $U_0(1)<0$, and $U_0$ is positive in the far tail (R192), it has exactly one positive zero $x_b>1$. Thus $R$ increases from one up to $x_b$ and then decreases to zero. The lower half is its mirror.

A doubly normal chord between nonpolar points must have equal or opposite longitudes by the azimuthal tangent. At equal longitude the meridian tangent vectors of a doubly normal pair are parallel, so their finite slopes $R_Z$ coincide. On the same upper half two points with the same nonzero slope lie on the same monotonicity interval of $R$, since the slope's sign chooses the interval. The chord pairs nontrivially with either tangent $(R_Z,1)$ because $\Delta R\,R_Z$ and $\Delta Z$ have the same weak sign and $\Delta Z\ne0$. The same proof applies on the lower half. Slopes zero cannot yield an orthogonal chord between points at unequal heights since the tangents are vertical. For opposite halves, if both points lie strictly inside the bulges $|x|<x_b$, their slopes have opposite strict signs away from the waist, excluding equality. An endpoint at or outside a bulge forces the height difference of a cross-half pair to be at least $Z(x_b)>H_1$. Waist cases with a zero slope are covered by the vertical-tangent argument.

At opposite longitudes, if either radius is at least one, the horizontal separation is at least one. Otherwise both endpoints are in the polar branches $|x|>x_b$. In opposite halves their height separation exceeds $2H_1$. In one half their normal vectors have strictly opposite nonzero radial components in a common fixed meridian plane and the same strict sign of the vertical component. Choose the outward radial component at each point, which is the positive number $W^{-1/2}$ in its local radial direction. Its height component is proportional to $-R_Z$. The two vectors cannot be parallel, as would be required for a doubly normal chord. Finally any chord normal at a pole is axial and hence can only join it to the other pole. Its length exceeds $2H_1$. Every doubly normal chord has length at least $\min(1,H_1)>2/M$. The table follows by $D<2B$ and the reach bound. A sufficiently small compact $C^2$ embedding neighborhood preserves the strict margin over $.03D$ by the uniform near-diagonal Taylor bound and compactness away from the diagonal.

## Reproducible enclosure

The standalone source [arithmetic_multiwind_axial_aspect.js](../scripts/arithmetic_multiwind_axial_aspect.js) has SHA-256 aa4386832bc97cfd6c6afe5825018f12f197d3284e5106c1aba985a299bd84ae. Its successful one-line JSON output with final LF has SHA-256 00bc826f74b37148ff36ce3d31bedcff123953692c1030f879906e0f9478adc8. It uses the seven R192 variables $(\tanh x,h_0,h'_0,y_0,y'_0,1/y_0,z_0)$, 512 dyadic steps of size $1/128$, eighth-order point Taylor polynomials with a ninth-order interval remainder, and outward-rounded rational dyadics of precision 80 bits. Each polynomial Picard box verifies its componentwise first-exit bounds before the step. Throughout each step it checks
$$
 (h_0/y_0)^2+(\lambda z_0)^2<B^2,\quad
 y_0^2 < M^2 h_0^2 W,\quad
 q^2 h_0^2 y_0^6 < M^2\lambda^4 W^3 .
$$
The exterior estimates at $x\ge4$ use $y_0'/y_0\ge.9$, $0\le h_0'/h_0\le.2$, $h_0>1.8$ by the Riccati barriers of R192. Hence $U_0\ge.7h_0 y_0$, $R$ is decreasing, $N\le\lambda/(.7h_0^2)$ and $|L|\le\lambda/(.7^3h_0^2)$. The remaining $z_0$ growth is at most $1/(1.8y_0(4)^2)$. The exterior ball check uses the compact endpoint radius $R(4)$ and the entire upper bound for $z_0(\infty)$ from this tail. Reflection gives all signed latitudes.

## Gain at fixed physical incoming amplitude

The coefficient functions $q,k$ have the original independent variable, hence the exact value $2S(x_*)=5T/4$, the discrete resonance set, and the inverse optical cells of R192 still hold. Write $H=h/W$, $A=(1/W)'/(1/W)$. The physically normalized cosine seed is $b_1(0,\theta)=\cos(d\theta)$, so the incoming linear datum in the R176 conventions is $a\sqrt{-q(0)}\cos(d\theta)$ and the complex separated kernel is $Y=a Y_d$ with $Y_d(0)=1$. Along the actual cap with this datum multiplied by $\varepsilon$ the R193 expression is
$$
 \mathcal A=\int_0^x (A/H)Y e^{idS}\,du,\qquad
 (A/H)Y=-2(hy'-h'y)yqY
       = a^4[-2U_0 y_0 qY_d].
$$
Here $H$ is strictly positive on the entire compact belt, and the boundary term in R193 is still $Y(0)/H(0)=1$. The waist coordinate change eliminates this boundary term from the measured first variation, leaving $D=\mathcal A-E\overline{\mathcal A}-(1-E)(\operatorname{Re}\mathcal A_*-\operatorname{Im}\mathcal A_*)$ exactly as there. Therefore $D_\lambda=\lambda^{-2}D_1$. The four logarithmic inverse angular Jacobians have the corresponding uniform expansion in small physical $\varepsilon$. The strict R193 gap persists, with its stated bounds multiplied by the gain column, on the two selected cells for each sufficiently small positive $\varepsilon$. The strict first-variation margin absorbs the quadratic remainder. This calculation does not determine a common quantitative amplitude radius, the long-branch interference, or the full waist-matching operator.
