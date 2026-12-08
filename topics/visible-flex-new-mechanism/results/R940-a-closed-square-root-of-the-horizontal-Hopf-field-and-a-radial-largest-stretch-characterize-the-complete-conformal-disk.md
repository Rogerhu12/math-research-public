# Recovering the whole height and radial metric from one horizontal complex map

Work on a closed material disk with its regular Cartesian coordinate $z=u+iv$. The candidate horizontal world map $P=X+iZ$ belongs to $C^2$ up to the boundary. Its planar image may fold or have a rank-one cylinder. The proposed spatial lift is $F=(X,Y,Z)$, and the intended material metric is $\Lambda(z)|dz|^2$. The following criterion addresses the entire disk, including the material pole.

Write $P_z=(P_u-iP_v)/2$, $P_{\bar z}=(P_u+iP_v)/2$ and define
$$
q=-P_z\overline{P_{\bar z}},\qquad
\Lambda_P=(|P_z|+|P_{\bar z}|)^2 .
$$
There is a $C^2$ immersion lifting the prescribed $P$ with one positive radial metric and the prescribed cylinder data exactly under the following conditions.

1. $\Lambda_P$ is strictly positive and radial. Require the regularity of the intended fixed metric on the Cartesian disk, including at $z=0$. In particular one can prescribe $\Lambda_P(z)=\lambda(|z|^2)$ with $\lambda>0$ smooth for a smooth fixed metric. A $C^1$ radial factor alone has zero Cartesian gradient at a regular center.
2. There is a **single $C^1$ complex function** $H$ on the whole closed disk such that $H^2=q$ and $\operatorname{Im}(\partial_{\bar z}H)=0$. Equivalently, the real one-form $2\operatorname{Re}(H\,dz)$ is closed. The square-root test includes the zero set of $q$, where a continuous root on its complement need not extend with the requisite differentiability.
3. On the prescribed open collar, $P$ agrees with the true horizontal map, and $H$ agrees with the signed height derivative fixed by that collar. After one additive height constant is chosen, integrals of $2\operatorname{Re}(H\,dz)$ give every prescribed boundary height. If several rigid collars are prescribed their additive heights must be compatible. The single-valued primitive and its $C^2$ regularity must persist at the real pole. On a multiply connected domain the periods would also have to vanish.

For the proof, conformality of a $C^2$ lift gives $F_z\cdot F_z=0$, and $X_z^2+Z_z^2=P_z\overline{P_{\bar z}}$. Thus $H=Y_z$ has the stated square and is a closed real differential. The conformal magnitude is
$$
2F_z\cdot F_{\bar z}=|P_z|^2+|P_{\bar z}|^2+2|H|^2=\Lambda_P.
$$
Conversely, a closed $C^1$ one-form on the disk has a $C^2$ primitive, obtained by integration from the reference point. Taking this primitive as $Y$ gives $F_z\cdot F_z=0$ and hence $F^*e=\Lambda_P|dz|^2$. Positivity gives rank two, even where the horizontal projection has rank one. A rank-zero horizontal differential is impossible under this positivity condition. The formula $\Lambda_P=|P_z|^2+|P_{\bar z}|^2+2|H|^2$ also proves its $C^1$ regularity whenever the root condition holds.

For a unit material disk on the upper side of the carrier, put $a=L_\Gamma/(2\pi)$ and write $z=r e^{i\theta}$ in the cylinder collar. Up to the declared orientation and height origin, the required data are
$$
P(r,\theta)=\Gamma(a\theta),\qquad
Y=-a\log r,\qquad H=-a/(2z),\qquad \Lambda_P=a^2/r^2 .
$$
Here $\Gamma$ is horizontally unit-speed and has period $L_\Gamma$. The opposite cylinder side uses the opposite height derivative. The boundary value by itself does not determine the required $C^2$ gluing. The literal open cylinder supplies all derivatives. One such upper cap and its reflected lower cap, or two individually compatible caps, give a complete rotational material metric on the sphere. This is an intrinsic statement. The physical two-jet matching, embeddedness, full normal tube and moving-panel budgets are still obligations for the chosen world map.

For a published physical map whose material chart is a separate diffeomorphism $Q$, the input to this criterion is the horizontal part of $F\circ Q^{-1}$. Its first and second derivatives must be obtained from that actual chart. A quantitative implementation may instead take $P$ directly in $z$ coordinates. [Earlier fixed cylindrical-register elimination](R938-the-horizontal-radius-of-an-isometric-wide-bridge-is-fixed-by-its-two-cylindrical-material-coordinates.md) solves a different scalar radius on a specified annular graph. [Earlier projection through two buffered bridges](R938-one-projection-from-the-hard-Enneper-disk-across-both-buffered-bridges-and-the-cone.md) controls regularity of a different three-dimensional projection.

## Two finite-precision obstructions for a fixed horizontal map

Suppose some height and some positive radial target $\lambda$ give $(1-\epsilon)\lambda I\preceq G\preceq(1+\epsilon)\lambda I$, $0\le\epsilon<1$. The largest horizontal squared stretch is $\Lambda_P$. Since the change from horizontal Gram to $G$ is $dY\otimes dY$, the largest horizontal stretch is at most the largest eigenvalue of $G$, and the smallest eigenvalue of $G$ is at most $\Lambda_P$ by testing a direction in $\ker dY$. Thus on every material circle
$$
 \frac{\max\Lambda_P}{\min\Lambda_P}\le\frac{1+\epsilon}{1-\epsilon}.
$$
This test is independent of the choice of height and of the radial density along that circle.

A second obstruction uses an arbitrary closed contour $\gamma$ in the Cartesian chart, on which $q$ is nonzero and has odd winding about zero. Every squared complex height derivative $H^2$ has even winding if it is nonzero on the contour. If $|H^2-q|<|q|$ all along it, straight-line homotopy would identify the windings, an impossibility. Moreover
$$
4|H^2-q|=|G_{uu}-G_{vv}-2iG_{uv}|\le 2\epsilon\lambda .
$$
Consequently, letting $m_\gamma=\min_\gamma |q|/\Lambda_P$,
$$
 \epsilon\ \ge\ \frac{2m_\gamma}{1+2m_\gamma}.
$$
Exactly compatible horizontal maps have even winding at every isolated zero enclosed by such a contour. In particular an odd isolated conformal point of a generic projected map must be resolved by changing $P$ or the candidate isothermal chart. Even winding alone gives neither a differentiable branch across all zeros nor a closed primitive. All these finite bounds apply to the specified horizontal map and chart. They do not obstruct a solver that also changes them.

## The other extrema required by the saddle pole

For the cylinder registration above, $H=-a/(2z)$ winds $-1$ around any positively oriented collar circle and $q=H^2$ winds $-2$. If the protected inner cap is the genuine Enneper disk with $Y=Y_0+A(u^2-v^2)$, $A\ne0$, then on its boundary $H=Az$ has winding $+1$ and $q$ has winding $+2$. The annular transition therefore carries degree $-4$ for its horizontal Hopf field, meaning the outer winding minus the inner winding. The boundary-degree statement still applies when the zero set contains curves or flat regions.

For a complete exact lift whose remaining critical points of height are isolated and nondegenerate, writing $H=(Y_u-iY_v)/2$ gives $\det D(\operatorname{Re}H,\operatorname{Im}H)=-\det D^2Y/4$ at each such point. Squaring doubles that local degree. Consequently the number of height extrema in the transition **exceeds the number of height saddles there by two**. They need not all be maxima without a further hypothesis ruling out interior minima. This gives a global design constraint for joining a saddle pole to the true vertical collar. A general soft annulus may accommodate these additional critical points.

## A material-loop test that uses only first jets of the chart

For a genuine oriented material diffeomorphism $Q$, the horizontal derivative in an isothermal chart is $(DP)(DQ)^{-1}$ at the physical material station. On any material loop one may therefore evaluate $q\circ Q$, $\Lambda_P\circ Q$ and $dQ$ without interpolating an inverse disk map. A radial comparison requires the actual level sets of $|Q|$. The loop test below permits any material loop.

Let $q$ be nonzero with even winding along $Q(\gamma)$, choose either continuous branch $\chi^2=q$ there, and let
$$
 m=\min_\gamma |q|/\Lambda_P,\qquad
 p_\gamma=\frac{|\oint_\gamma 2\operatorname{Re}[(\chi\circ Q)\,dQ]|}
                 {2\oint_\gamma|\chi\circ Q|\,|dQ|}.
$$
The absolute value removes the sign choice and $0\le p_\gamma\le1$. Every lift in the stated relative tensor tolerance satisfies
$$
 \epsilon\ \ge\ \frac{2m(2p_\gamma-p_\gamma^2)}
                         {1+2m(2p_\gamma-p_\gamma^2)} .
$$
Indeed with $\delta=\epsilon/[2m(1-\epsilon)]<1$, the field $H=Y_z$ obeys $|(H/\chi)^2-1|\le\delta$ on this loop. A single sign of $H/\chi$ lies on the principal square-root branch, for which $\operatorname{Re}\sqrt{w}\ge\sqrt{1-\delta}$ on $|w-1|\le\delta$. Factoring the difference of squares yields $|H/\chi-\sigma|\le\delta/(1+\sqrt{1-\delta})=1-\sqrt{1-\delta}$ for one constant sign $\sigma$. Since $2\operatorname{Re}(H dz)=dY$ integrates to zero, $p_\gamma\le1-\sqrt{1-\delta}$. Rearrangement gives the claimed lower bound. If $\delta\ge1$, the odd-winding threshold already implied by that inequality is at least the stated bound. This argument uses the tolerance at all points of a true physical loop. An unbounded gap between sampled stations is insufficient for a numerical certificate.
