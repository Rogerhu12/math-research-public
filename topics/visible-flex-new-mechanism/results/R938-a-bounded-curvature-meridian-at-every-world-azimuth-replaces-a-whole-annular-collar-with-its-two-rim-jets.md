# Curvature-controlled meridians at every world azimuth give one complete annular collar

Fix two stations in a recovered cylindrical chart and use the same world azimuth $\phi$ on both ends. Write their planar meridian positions $P_i=(r_i,z_i)$, their oriented meridian unit tangents $T_i$, and their signed **planar** curvatures $k_i$, oriented toward increasing station. The plane uses horizontal radius and vertical height in that order. Assume these six boundary traces are periodic $C^2$ functions of $\phi$, the chords never vanish, and the meridians have positive chord projections at both ends. Smooth finite rim fields satisfy the required angular differentiability. A general $C^2$ surface only guarantees continuity of its boundary curvature.

The following construction keeps both entire rim two-jets in the original cylindrical chart. It replaces a meridian at *every* world azimuth, and reads both principal curvatures of their single joined surface. The bounded-turning mirror tests concern only two fixed azimuths. [Previous fixed-meridian tests](R938-the-returned-wide-rim-admits-two-curvature-bounded-mirror-meridians-of-the-same-explicit-length.md)

## Constructing the meridian family

Set $c=|P_1-P_0|$, $t=(P_1-P_0)/c$, and let $n$ be its positive planar quarter-turn. Use $x\in[0,1]$ for the chord projection divided by $c$. Put $q_i=T_i\cdot n$ and $F(q)=q/\sqrt{1-q^2}$. Suppose two proposed fields $q_-,q_+$ have continuous $x$ derivatives through order one and angular derivatives through order two, with the mixed first derivatives continuous. Require uniform $|q_\pm|\le 1-\delta$, $\delta>0$, $q_-\le q_+$ with strict inequality on an open subinterval of each meridian, and
$$
q_\pm(i,\phi)=q_i,\qquad (q_\pm)_x(i,\phi)=c k_i,\qquad
\int_0^1 F(q_-)\,dx<0<\int_0^1 F(q_+)\,dx .
$$
All conditions are on the complete azimuth circle. Then there is exactly one $w(\phi)\in(0,1)$ for which $q=(1-w)q_-+w q_+$ satisfies $\int_0^1F(q)\,dx=0$. Its derivative with respect to the mixing parameter is $\int F'(q)(q_+-q_-)\,dx>0$. Compactness and the implicit function theorem give a periodic $C^2$ weight. Reflection-equivariant data give a reflection-equivariant weight by uniqueness. The planar curves and the world position are
$$
P(x,\phi)=P_0+cxt+cn\int_0^x F(q(v,\phi))\,dv,
\qquad X=r e_r(\phi)+z e_z,\qquad (r,z)=P.
$$
The endpoints are the prescribed positions. The oriented planar tangent is $\tau=\sqrt{1-q^2}\,t+qn$. Direct differentiation by true arclength gives signed planar curvature $k=q_x/c$. Thus $|(q_\pm)_x|\le cB$ everywhere guarantees $|k|\le B$ on the entire collar. An explicit implementation may take a Hermite interpolant for the endpoint $q,q_x$ and add positive and negative multiples of $x^2(1-x)^2$ or other clamped nonnegative splines. The integral and derivative bounds must be checked for the actual physical data. The construction allows parameterized nonpolynomial families as well.

## Returning to the existing chart and its ball

Let $E(r,z)=zr^{-\lambda}$ and let $E_0(a,\phi)$ be the height already registered on the old surface between the two stations. Require $r>0$, $\partial_x E(P)>0$ on the new collar and $\partial_a E_0>0$ on the old chart. The common endpoint heights then give a unique increasing inverse $x=x(a,\phi)$ with $E(P(x,\phi))=E_0(a,\phi)$. This is $C^2$ including the boundaries and has degree one. The old material azimuth and meridian register can be composed after this inverse.

At either rim, use height as the parameter. Its arclength derivative is $E_l=\nabla E\cdot\tau>0$, and
$$
P_E=\tau/E_l,\qquad
P_{EE}=k\nu/E_l^2-\tau\,[D^2E(\tau,\tau)+k\nabla E\cdot\nu]/E_l^3 ,
$$
where $\nu$ is the positive planar quarter-turn of $\tau$. These expressions depend only on the matched position, tangent and signed curvature. Both sides therefore have the same $P,P_a,P_{aa}$ in the old register. Equality of the position and first radial trace as functions of the boundary azimuth supplies the remaining angular and mixed derivatives. The resulting joined material surface is $C^2$. The assertion compares to the actual two edge functions used in the construction.

There is also a cheap sufficient centered-ball and positive-radius bound. If $|F(q)|\le M$, the transverse displacement in the integral is bounded by $cM\min(x,1-x)$, using both its initial and final zero. Hence the whole meridian lies in the planar convex hull of $P_0,P_1,(P_0+P_1)/2\pm cMn/2$. A common centered ball containing these four points for every angle contains the whole collar. Positive horizontal coordinates there suffice for $r>0$. Their failure to fit a trial ball can be resolved by subdividing the actual curve and bounding its integrated displacement on each cell.

## Reading the rest of the shape operator

Let $l=|P_x|$, $w_0=P_\phi\cdot\tau$, $v=P_\phi\cdot\nu$, and $A=\sqrt{r^2+v^2}$. Denote the components of the two planar unit vectors in the horizontal direction by $\tau_r,\nu_r$, and put $\theta_\phi=\nu\cdot P_{x\phi}/l$. In the world orthonormal tangent frame $\tau,(X_\phi-w_0\tau)/A$ choose normal $(r\nu-v e_\phi)/A$. The area density is $lA$. The three entries of the actual second fundamental form are
$$
b_{11}=rk/A,\qquad
b_{12}=[r\theta_\phi-v\tau_r-w_0rk]/A^2 ,
$$
$$
b_{22}=[r(\nu\cdot P_{\phi\phi}-r\nu_r)-2v r_\phi
-2w_0(r\theta_\phi-v\tau_r)+w_0^2rk]/A^3 .
$$
Indeed $X_{x\phi}$ has azimuthal component $r_x$, while $X_{\phi\phi}$ has meridian component $P_{\phi\phi}-(r,0)$ and azimuthal component $2r_\phi$. Dotting with the stated normal and removing the tangential overlap $w_0$ gives the formulas. In particular control of $k$ guarantees $|b_{11}|\le B$. The two remaining requirements for every directional curvature to lie in $[-B,B]$ are exactly $BI\pm(b_{ij})\succeq0$. These can be tested by the diagonal and determinant conditions including degenerate equality. The fixed metric and ordered two-point normal balls have their own actual-field tests. No completion of the wide bridge follows without those tests.
