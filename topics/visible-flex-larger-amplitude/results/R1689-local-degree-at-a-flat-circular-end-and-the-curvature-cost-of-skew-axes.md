# R1689. Local degree at a flat circular end and the curvature cost of skew axes

**Proved.** A ring between two flat circular attachments can transmit a rotation to a different axis. If the entire ring has strictly negative curvature, neither flat end can launch sectors of both signs of height. The obstruction holds in $C^2$ and without a rotational metric in the interior. When curvature can change sign we give a lower bound on the required positive curvature, including the extra cost of overlapping spherical caps from different axes. This tests a proposed transmission between rigid pieces. It does not construct the ring.

## What is transmitted

Write $R_A(t)$ for rotation about an oriented line $A$ through angle $t$, as a Euclidean isometry. Suppose a ring $F(v,u)$ has metric $dv^2+r(v)^2du^2$ with $u$ modulo $2\pi$ and each boundary is a circle at unit angular speed with the planar two-jet in polar coordinates. Denote the two oriented axes by $A_0,A_1$, chosen by increasing $u$. The placement
$$
 R_{A_0}(-t) F(v,u+t)
$$
then has its initial two-jet along the first circle. At the second the two-jet is moved rigidly by $R_{A_0}(-t)R_{A_1}(t)$. This follows by differentiating the planar polar representations at the boundaries. Thus an attached piece at the second end could undergo a genuine rigid displacement while the first piece stays fixed. A separating ring is needed for this particular prescription with independent rigid pieces. Tube, embeddedness and size of motion would still need verification.

## The end index

At one end choose its inward coordinate $s$ and angular coordinate $u$, with position and first derivative
$$
 F(0,u)=C+d e(u),\qquad F_s(0,u)=-\epsilon e(u),\qquad \epsilon\in\{1,-1\}.
$$
Here $e$ parametrizes the horizontal unit circle in a frame for this end. Thus $\epsilon=1$ means that entering the ring moves radially inward. Use the normal $N$ with $N(0,u)=h=e\times e'$. Assume $K$ has one **strict** sign in an open collar $0<s<s_0$. Collapse the circle by using $(s\cos u,s\sin u)$ as disk coordinates. Put $f=(F-C)\cdot h$ in those coordinates.

The centre is an isolated critical point of $f$ in a sufficiently small disk. Let $i$ be the index of its plane gradient, the winding of the gradient vector around a small positively oriented loop. The winding $W$ of the horizontal part of $N$ along a sufficiently small latitude is
$$
 W=1+\epsilon(1-i),\qquad
 \operatorname{sign} W=-\epsilon\operatorname{sign}K.
 \tag{1}
$$
Moreover $i=1-m$ for an integer $m\ge0$. The case $m=0$ is exactly the case of just one strict height sign in a punctured neighbourhood. If $2q$ fixed rays have alternating strict height signs for all sufficiently small $s>0$, then $m\ge q$.

* At an inward end the initial curvature sign must be negative. The local number of sheets over the polar directions is $1+m$.
* At an outward end a positive curvature collar has $m=0$. A negative curvature collar requires $m\ge2$, with at least four sign transitions near the end in the sense of the level-set proof below.

To prove these claims, take the collar so small that $N\cdot h>0$ and put $G=N-(N\cdot h)h$. It is a local diffeomorphism off the collapsed circle because $K\ne0$. Its Jacobian sign in $(s,u)$ is $-\epsilon\operatorname{sign}K$ by the initial orientation. Its zeros there are isolated. Take a small latitude avoiding these zeros, and the disk it bounds. For every sufficiently small nonzero target vector, the number of preimages in the disk is finite and equal to the absolute boundary winding of $G$. Indeed the continuous map takes the collapsed point to zero. All preimages are interior regular points with the same local sign, so summing their signed windings gives the boundary winding. There cannot be infinitely many zeros away from the centre. Any chosen finite collection of such zeros would already give that many inverse branches for all sufficiently small target vectors. Shrink once more so the centre is the only zero. The winding is nonzero, since arbitrarily small nonzero values occur by local invertibility and continuity. This proves the sign assertion.

The function $f$ is $C^1$ at the centre. In fact $f_s=o(1)$ and $f_u=o(s)$ by $F_s(0,u)=-\epsilon e(u)$ and $C^2$ regularity. Away from the centre its gradient vanishes exactly at the zeros of $G$. Orthogonality of $N$ to both derivatives gives an invertible linear relation between the components of $G/(N\cdot h)$ in the frame $e,e'$ and $(f_s,f_u/d)$. The matrix taking the latter pair to the former tends uniformly to $\mathrm{diag}(\epsilon,-1)$. Its winding action is therefore the same as that of this constant matrix. The pair $(f_s,f_u/s)$ has winding $i-1$ because of the rotating polar frame. Replacing $s$ by $d$ preserves that winding. Restoring the rotating frame once gives (1).

## Counting the transitions without a Taylor expansion

Choose a small disk whose boundary is transverse to the regular zero set away from the centre. Such radii exist because the critical values of radius restricted to the smooth level arcs have measure zero. For sufficiently small $\eta>0$, on the outer circle the band $|f|\le\eta$ consists of finitely many monotone passages from $-\eta$ to $\eta$ or back, possibly none. Let $U$ be the component of the closed band in the disk containing the centre.

This is a compact plane domain with a piecewise smooth boundary. It has no hole, since a hole would be bounded by an interior level loop, forcing another critical point by taking an extremum inside. On a boundary segment at $f=\eta$ the gradient points out, and at $f=-\eta$ it points in. With $U$ to the left of its oriented boundary, the argument of the gradient relative to the unit tangent therefore stays constant on each level segment. Each passage on the outer circle decreases this relative argument by $\pi$, including the corner turns. Indeed on an increasing passage the gradient has strictly positive tangent component, going from the left normal to the right normal through that half-plane. On a decreasing passage it goes from the right normal to the left through the other half-plane. At each transverse corner use the shorter tangent turn, or smooth the corner inside a small neighbourhood.

If the number of passages is $2m$, the tangent makes one positive turn and the gradient makes $1-m$ turns. If there is no passage the single boundary component is a level loop, and $f$ has one strict sign near the centre by the absence of other critical points. Conversely a strict sign near the centre allows the outer circle to avoid the band altogether for small $\eta$. Positive and negative values both arbitrarily close to the centre thus force $m\ge1$.

For alternating rays take the disk within the sign range and choose $\eta$ so all the specified outer endpoints are outside the band. Each sector cut by consecutive rays has an odd number of outer zero crossings. Cut out a smaller transverse disk lying entirely in the central component. In the resulting compact sector the regular zero set is a disjoint union of circles and arcs with endpoints on the two circular edges. There are no endpoints on the fixed rays. Pairing the endpoints shows that an arc must connect the outer to the inner circle. At least one outer passage per sector therefore belongs to $U$, proving $m\ge q$.

## Skew ends on the same annulus

Use a continuous normal on the whole annulus and now let $H_j$ be its constant values at the two ends. Suppose both ends are radially inward, with disjoint strictly negative collars. On collar $j$ keep the normal in the hemisphere about $H_j$. Choose $\beta_j>0$ so the inner edge of the collar stays at spherical distance at least $\beta_j$ from $H_j$. Write $D_j$ for the corresponding open spherical cap. Let $m_j$ be the two transition counts above. We have
$$
 \int_{\rm ring} K_+\,dA\ \ge\
 \sum_{j=0}^1 2\pi m_j(1-\cos\beta_j)+
 \operatorname{area}(D_0\cap D_1).
 \tag{2}
$$
At a radially parametrized ring with $p=r'$ the left side equals $2\pi\int(-p')_+\,dv$.

Indeed for arbitrary signs of the two radial starts, Gauss-Bonnet gives $\int K\,dA=-2\pi(\epsilon_0+\epsilon_1)$, since each positively oriented boundary contributes geodesic curvature integral $2\pi\epsilon_j$. The identity holds at $C^2$ by smoothing the immersion in $C^2$ and passing to the limit, including the boundary terms. For two inward ends the Gauss map from the sphere formed by collapsing both boundary circles has degree $-1$. This follows also by counting signed preimages of regular directions other than the poles and integrating over the sphere. The critical directions have area zero by the area formula, and the integral of the signed multiplicity is $\int K\,dA$.

Every regular direction in $D_j$ other than the poles has at least $1+m_j$ negative preimages in that collar. The local count persists across the punctured cap by degree, since no direction there is reached on the collar's inner edge. If $a,b$ are the total numbers of negative and positive preimages, $b=a-1$, so
$$
 b\ge m_0{\bf1}_{D_0}+m_1{\bf1}_{D_1}+{\bf1}_{D_0\cap D_1}.
$$
Integration proves (2). The cap term uses the actual pole directions, without assuming coaxial boundaries.

In particular a strictly negative ring must have both ends inward by Gauss-Bonnet, $m_0=m_1=0$, and disjoint caps. If $\alpha$ is the angle between the directed axes used for transmission, the global normal gives the axis direction at one end and its negative at the other, up to simultaneous reversal. Hence
$$
 \alpha\le\pi-\beta_0-\beta_1 .
$$
This leaves open a ring with one sign at both ends and small polar coverage, a parallel offset between the axes, and rings which spend enough positive curvature. The analysis of the polar degree alone does not prove that any of these transmissions exists.
