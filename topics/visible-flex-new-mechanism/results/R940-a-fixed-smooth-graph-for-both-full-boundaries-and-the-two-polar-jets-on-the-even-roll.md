# Fixed smooth boundaries and exact second jets for the one-disk problem

In the [four-equation return](./R940-an-even-roll-with-far-marks-four-midline-equations-and-only-one-free-disk.md) replace the polygonal flaps by a material graph on each side. Use $S(z)=10z^3-15z^4+6z^5$ on $0\le z\le1$ extended by 0 and 1. With $u$ represented in $[-10.5,10.5]$, take
$$
 -w(u)\le v\le w(u),\qquad
 w(u)=2.245-.187S((|u|-3.19)/.31)-1.818S((|u|-3.47)/.58).
$$
This is a $C^2$ annulus with two fixed boundary graphs, containing all the required marks. It avoids splicing polygonal junctions. In particular the extra part where $|v|>.24$ needs only the original, unswitched directrix formula. The earlier reduction and amplitude conclusions still hold for this domain.

Here are direct checks. For $|u|\le4.05$ the maximum of $|u\cos t-v\sin t|$ over $|t|\le.43$, $|v|\le w(u)$ is
$$
 B(x,y)=
 \begin{cases}
 x\cos(.43)+y\sin(.43)& y\cos(.43)\ge x\sin(.43),\\
 \sqrt{x^2+y^2}&\text{otherwise},
 \end{cases}\quad x=|u|,\quad y=w(u).
$$
It is increasing in both arguments. For integers $0\le j<4050$ evaluate at $x=(j+1)/1000,\ y=w(j/1000)$ to obtain a bound below $4.076$. A rational check is to use the two Taylor bounds through degrees 15 and 16 for sine and cosine with symmetric remainder $1/17!$ for cosine and $1/16!$ for sine, and square the comparison in the second branch. If the branch is uncertain use the second bound. For $|u|\ge4.05$ the width is exactly $.24$. Thus the larger width never runs into a return ruling. For each listed $(r,\alpha)$ check $w(3.88r\cos(\alpha+.43))-|3.88r\sin(\alpha+.43)|>.018$ with the degree-60 bounds of the earlier comparison. The two window centers project to $|u|<3.21$, $|v|<1.42$, so their full $.1$ disks fit as well. The evenness of $w$ ensures the same exact half-turn.

## One cap in material coordinates

Let $X(u)=F(u,w(u))$, $T=F_u,V=F_v$ taken in the flat coordinates, and let $N=-T\times V$. Let $k,q$ on the boundary be the local data giving normal derivative matrix $k(1,q)^T(1,q)$. There is no factor from a variable $q$ on the curved intervals here. Changes of $q$ occur in flat gaps on which $k=0$. Let $d(u)>0$ be any fixed periodic $C^2$ function. In the local seam chart $v=w(u)+r d(u)$, the two transverse derivatives at $r=0$ are exactly
$$
 D(u)=dV,\qquad E(u)=-d^2 k q^2 N .
$$
The tangential and mixed jets are obtained by differentiating $X$ and $D$. Each of $X,D,E$ is $C^2$ in $u$ for these particular controls. At the ends of a moving gap the curvature and its first two derivatives vanish, the flat-side frame is constant, and the nonconstant-side coordinate change is affine in $u,v$ before composing with $w$. The other joins use the $C^2$ step. This justifies the coefficient regularity including at zero curvature.

Set $\alpha=2\pi u/21$ and $\ell=(\cos\alpha,\sin\alpha)$. Take pole position $p$, an injective linear map $B:\mathbb R^2\to\mathbb R^3$ and a symmetric vector-valued bilinear form $C$ on $\mathbb R^2$. They may depend continuously on the phase. Use the unique degree-at-most-five polynomial in $r$ with endpoint values and derivatives
$$
 (X,D,E)\quad\text{at }0,\qquad
 (p,-B\ell,C(\ell,\ell))\quad\text{at }1 .
$$
Its uniqueness follows from the two orders of vanishing being three for the homogeneous difference. Add any $r^3(1-r)^3 Z(u,r)$ with $Z$ periodic and $C^2$ on the whole parameter cylinder. This gives a $C^2$ map across both the seam and the collapsed pole, regular there. Indeed at the pole the quadratic polynomial in $\xi=(1-r)\ell$ is $p+B\xi+C(\xi,\xi)/2$. The residual and its first and second Cartesian derivatives are respectively $O(|\xi|^3),O(|\xi|^2),O(|\xi|)$ by boundedness of the first two derivatives of the coefficients and the polar differentiation formulas. The same estimates give continuity in $C^2$ as the data vary continuously in their specified spaces, using the direct boundary jets across moving interfaces.

The seam and pole matrices place exact common metric data at those two ends when $B^TB$ is independent of phase. Common metric in the interior, regularity away from the ends, the actual diameter and the two classes of normal-ball checks of the cited result all remain constraints on the coefficients. In particular a highly varying width may lead to a poorly conditioned parametrization even at the seam. No interior immersion is inferred solely from the interpolation.
