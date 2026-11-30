# Directed image distance from the two signed sets of rolling-ball centers

Let $\Sigma=\partial\Omega$ be a compact connected $C^2$ embedded closed surface in $\mathbb R^3$, oriented by the outward normal $n$. Here $\Omega$ denotes the bounded solid including its boundary. Suppose its reach is at least $\tau>0$, and put $C_-=\{X-\tau n(X):X\in\Sigma\}$ and $C_+=\{X+\tau n(X):X\in\Sigma\}$. Write $\sigma(P)$ for signed distance to $\Sigma$, positive on the unbounded side. For **every** $P\in\mathbb R^3$,
$$
 d(P,C_-)=|\sigma(P)+\tau|,\qquad d(P,C_+)=|\sigma(P)-\tau|.
$$
Consequently
$$
 \sigma(P)=\frac{d(P,C_-)^2-d(P,C_+)^2}{4\tau},\qquad
 d(P,\Sigma)=\max\{d(P,C_-),d(P,C_+)\}-\tau.
$$

## 1. The two center distances

The two tangent open balls of radius $\tau$ at each $X$ are on the indicated sides and contain no point of $\Sigma$. For an endpoint radius equal to the reach, apply the same statements at radii $t<\tau$ and pass to their union and the limiting center. Thus the signed distances of the centers are exactly $-\tau$ and $+\tau$. Signed distance is 1-Lipschitz. For points on the same side this follows from the usual distance inequality. For points on opposite sides, the segment joins them through a boundary point, so their unsigned distances add up to at most the length of the segment. Applying the signed inequality to all the centers proves both lower bounds in the display.

Choose any nearest point $Q\in\Sigma$. The vector $P-Q$ is normal, and the interior of the segment up to $P$ meets no boundary point, since any such point is closer to $P$. The normal orientation in a chart at $Q$ gives $P-Q=\sigma(P)n(Q)$. At $P=Q$ the same equation holds. The particular centers $Q\pm\tau n(Q)$ attain both lower bounds. This proof includes points on a medial axis with multiple nearest points. Squaring and subtracting gives the first consequence, and $\max(|a-\tau|,|a+\tau|)=|a|+\tau$ gives the second.

## 2. An upper bound from measured centers, even when the side of the source point is unknown

Take any finite sets of target vertices $V\subset\Sigma$ and actual boundary points furnishing centers $S_\pm\subset C_\pm$. Define $u=d(P,V)$, $d_\pm=d(P,S_\pm)$ and $f=\max_{q\in V}|P-q|$. Let $D_B^+$ be any upper bound on the diameter of this target surface. It also bounds the whole solid's diameter, since a diametral pair in the bounded solid has both endpoints on the boundary. If $P$ lies in the solid and $r=d(P,\Sigma)$, the closed ball of radius $r$ at $P$ lies there. Its point opposite each $q$ proves $r+f\le D_B^+$. On either side the first section now gives the computable upper bound
$$
 r\le U(P)=\min\left\{u,\ 
 \max\left[
     \min(D_B^+-f,d_+-\tau,d_-+\tau),
     \min(d_--\tau,d_++\tau)
 \right]\right\}.
$$
The first branch is valid for an interior point and the second for an exterior point. On the boundary either applies. The choice of side is common to all target partners. The near-point term can use additional sampled surface points independent of the centers. Every function on the right is 1-Lipschitz in $P$, including the maximum of distances defining $f$. Finite minima and maxima preserve that constant. If source samples $W$ have a proved Euclidean covering radius $\epsilon$ on a second actual surface $\Sigma_A$, then
$$
 \sup_{P\in\Sigma_A}d(P,\Sigma_B)\le\epsilon+\max_{P\in W} U(P).
$$
For Hausdorff motion use both directions with their respective source covers and target diameters. With $\tau=0.1D_0$ and required displacement $H=0.3D_0$, a witness at distance at least $H$ must be at distance at least $0.2D_0$ from *both* complete sets of centers. From the opposite-side centers its distance must be at least $0.4D_0$. An interior witness additionally requires $D_B^+-f\ge0.3D_0$. Only the target diameter in this interior test changes when the two phases are exchanged. Both $\tau$ and $H$ use the whole reference-phase diameter $D_0$.

## 3. A joint shape step on one actual fixed material

At a chosen finite material source $P$, the two components in section 2 give two possible systems of inequalities. An exterior proposal can ask simultaneously for $u\ge H$, $d_-\ge H+\tau$, and $d_+\ge H-\tau$. An interior proposal can ask for $u\ge H$, $D_B-f\ge H$, $d_+\ge H+\tau$, and $d_-\ge H-\tau$. A proposal retains the same source vertex in all of its rows. Distinct vertices, sides and directions are alternatives. A complete finite replay recomputes the near, far, inward and outward partners and both orders after a shape change.

For one selected point $Q$ and sign, put $I=Q\pm\tau n(Q)$ and $e=(P-I)/|P-I|$ when the denominator is nonzero. For an actual registered shape variation the signed-center distance row has derivative
$$
 e\cdot\big(\dot P-\dot Q\mp\tau\dot n(Q)\mp\dot\tau\,n(Q)\big).
$$
Use $\dot\tau=0.1\dot D_0$ and $\dot H=0.3\dot D_0$. A term $d_\pm\pm\tau$ includes its separate last radius derivative. The interior far row also includes the derivative of the selected diameter of the target phase. A tie yields one active branch and a zero displacement provides no unique norm gradient. Both are retained in the actual readings. The companion source implements the two directions on the common seam-welded full shell, with separate normal orientations for the lower reflection and the two hard disks. It uses each present candidate's true material labels and full two-jets. It can generate trial directions alongside the unmodified Gram, nearest whole-triangle image distance, curvature and ordered normal-ball measurements.

A finite vertex diameter has the claimed continuous upper-bound role only when a valid target covering allowance is supplied. For example, a target net of covering radius $\epsilon_B$ supplies $D_B^+=\operatorname{diam}V_B+2\epsilon_B$. For a numerical candidate whose required reach is also being tested, the rows are simultaneous necessary conditions under that reach hypothesis. The sampled witness bounds by themselves establish neither reach nor a witness on the continuous surface. The identities apply to any two actual phases, irrespective of isometry. 
