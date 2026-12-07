# The entire lower inner disk connects to the Enneper inner disk inside the hard diameter budget

Take the scale-one Enneper disk $0\le p\le23/20$ and the two deeper lower disks of radius $a=.12$. Both lower centers have height $-2.70$. The coaxial center has $x=0$, with inward normal $e=e_z$. The tilted center has $x=.12$, with inward normal $e=(-20,0,99)/101$. In each case $R=1/2$. Write $A(p,u)=F(p,u)-RN(p,u)$, $B(p,u)=F(p,u)+RN(p,u)$, $A_*=A(0)=(0,0,-.5)$, and $Q=c+Re$. The inward centers of the lower disk are $Q+w$, with $w\perp e$ and $|w|\le a$.

## A full cone with an explicit clearance proof

For every $0\le t\le1$ the point $k=(1-t)A_*+t(Q+w)$ is at least $2R=1$ from every upper and lower outward center. The cone is three-dimensional. Its entire radius-$R$ neighborhood is inside the convex hull of the original inward balls. The previously proved hard diameter $<4.840$ at radius $.49$ increases by at most $.040$ when each inward center moves by $.01$ and the ball gains $.01$. Thus the cone and its thickening cost no additional diameter beyond $4.880$. The [hard geometry and the distinct earlier fixed-receiver obstruction](R940-three-deeper-planar-receivers-pass-the-full-hard-ball-and-two-end-steering-tests-of-the-scale-one-Enneper-disk.md) specify which hard movement these estimates use.

Put $v=Q+w-A_*$. In both cases $-v_z>1.68$ and $|v_h|<.142$. For $p\le.7$ every upper outward center obeys
$$B_z+.5\ge (1+p^2)^{-1}-p^2>.181,\qquad |B_h|\le p+p^3/3+p/(1+p^2)<1.29.$$
Consequently $(A_*-B)\cdot v>1.68(.181)-.142(1.29)>0$. Distance along the entire ray increases from $|A_*-B|\ge1$, which follows from the two-sided ball bound on the original upper disk.

For $p\ge.7$ first suppress the horizontal part of $k$, calling the resulting point $k_0$. The squared distance $|B-k_0|^2$ is a quadratic in $\cos 2u$ with leading coefficient $-p^4/3$. Its minimum occurs on one of the two axes. On the high axis the vertical distance is at least $1+p^4/(1+p^2)>1.16$. The low-axis horizontal distance is
$$h(p)=p-p^3/3+p/(1+p^2).$$
It is concave throughout $[.7,1.15]$, since $h''=-2p-2p(3-p^2)/(1+p^2)^3<0$. Endpoint evaluation gives $h>1.055$ on the whole interval and $h>1.134$ on $[.84,1.15]$. The displacement $|k-k_0|$ is at most $.142t$. For $t\le.37$ the first horizontal bound suffices. For $t\ge.37$ and $p\le.84$ the low-axis height exceeds $-.620$ while $k_{0,z}\le-.5-1.68(.37)$, so the vertical gap exceeds $.50$. For $p\ge.84$, use the second horizontal bound up to $t=.90$; beyond this value the low-axis height exceeds $-1.393$ while $k_{0,z}< -2.012$. In every interval the axial distance is greater than $1+.142t$. This proves $|B-k|>1$. The lower outward centers are in the plane $e\cdot(x-Q)=-1$. The cone remains in $e\cdot(x-Q)\ge0$ because both its apex and base do.

The cone provides a connected, positive-volume choice of centers with exact hard-ball clearances. A complete smooth shoulder with the required first form still needs its full free boundary and a quantitative reach estimate there.

## A positive-width part of the upper disk

For each pose every segment from any $A(p,u)$ with $p\le.45$ to any $Q+w$ in the entire lower inner disk also avoids every hard open exterior ball of doubled radius $1$. The upper set now has area. The four free parameters are the two polar coordinates of the upper inner center and the two polar coordinates of a possible upper outer center. The lower endpoint and the segment time are enclosed analytically.

For $a=A(p,u)$, upper outward center $b$, $V=Q-a$ and $P=a-b$, it suffices to show
$$
(|V|^2-.12^2)t^2+2(P\cdot V-.12)t+|P|^2-1\ge0,\qquad 0\le t\le1.
$$
Indeed this gives $|P+tV|\ge1+.12t$, which pays every $tw$. The constant term is nonnegative by the original upper hard-disk rolling-ball theorem at $R=.5$. On each of four rational circle charts the unit coordinates are quarter-turns of $((1-h^2)/(1+h^2),2h/(1+h^2))$. A first-derivative bound for the inward or outward center is $1+p^2+1/(1+p^2)$ in polar parameter-plane arclength. Midpoint center balls therefore give lower estimates $A_-,B_-,C_-$ for the three polynomial coefficients. A box passes when $A_->0$ and either $B_->0$ or $4A_-C_->\min(0,B_-)^2$. The implementation deducts $3\cdot10^{-11}$ at each coefficient comparison, with both parameter-center error radii inflated by the same amount. All raw midpoint vector components have absolute value below 4, and all three-dimensional dot products use at most three terms. The original core radius is covered up to the next binary64 number above $1.15$. No lower division by a coefficient or trigonometric library evaluation is needed for the box decisions. The lower plane inequality is preserved along these segments too, since $e\cdot(A(p,u)-Q)>1.2$ on $p\le.45$.

| Pose | Accepted four-parameter boxes | Unresolved | Centers at spacing $.17$ | Centers at spacing $.115$ |
|---|---:|---:|---:|---:|
| Coaxial | 21,657,440 | 0 | 10,588 | 12,949 |
| Tilted | 21,203,763 | 0 | 10,608 | 12,984 |

Each saved input includes 8,321 upper and 801 lower true hard centers, samples of the continuous joins and additional three-dimensional points from inside the hard-center convex hull. Every added grid point stores four real hard vertices and its barycentric weights. Its upper exterior clearance pays the entire donor using a uniform covering radius $.010947304$; the lower disk clearance is evaluated by its exact projection formula. These data specify finite candidate initial skins. Smoothness, topology, the quantitative tube of the free zero set, and preservation of a common metric through the motion require separate checks.

The [constructor](../scripts/r940_enclose_the_whole_join_of_a_positive_width_upper_inner_disk_with_the_entire_lower_inner_disk_for_both_deeper_poses.py) is `3e9071f4ca118d87b3d85a795e512d8587560dc9`, blob `d656eae5f417d9d17c4b4d11cf00ff385b4886c0`. The [manifest](../computations/r940-build-the-continuous-inner-center-cone-and-the-obstacle-cleared-envelopes-of-two-deeper-enneper-disks.json) is `e497baa282a6eb659be8485c1cd8f06e6e53995e`. Run `47756638432` produced coaxial job `146421406640`, artifact `16031708591`, 633,460 bytes, SHA-256 `f3b465fd203f481034eb7cc2169d48e85b95a1ba191787ce1d165145a4b2e63f`, and tilted job `146421407033`, artifact `16031678696`, 686,177 bytes, SHA-256 `c41233e764d90085d912c624088c75175bafbc344eb4cd96c626d525f9975c13`. Each includes the box counts by parameter subdomain and the two complete center arrays.
