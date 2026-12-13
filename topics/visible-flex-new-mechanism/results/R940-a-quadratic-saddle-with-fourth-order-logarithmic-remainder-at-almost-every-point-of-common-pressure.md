# A quadratic saddle with fourth-order logarithmic remainder at almost every point of common pressure

**Proved.** Use the $C^{1,1}$ unit-reach hypothesis and the two signed pressures in the [area comparison](./R940-opposite-focal-pressures-have-no-common-area-part-on-a-C11-limit-surface.md), allowing the metric and value measures there. Let $\tau$ be any finite nonnegative measure dominated by **both** position pressures. The result only needs the local pressure inequality, not mutual domination, a growth assumption, or exclusion of double feet.

At $\tau$-almost every site $p$, choose the tangent graph $p+z+f_p(z)N(p)$ with $z\in T_p S$. There is a symmetric trace-free involution $J_p$ of this tangent plane such that for each $\epsilon>0$
$$
   \left| f_p(z)-\tfrac12 z\cdot J_p z\right|
        \le C(p,\epsilon)|z|^4 L(|z|),\qquad
           L(r)=\big(1+\log(1/r)\big)^{1+\epsilon}                       \tag{1}
$$
for small $|z|$. Its positive and negative eigenlines are exactly the two corresponding pressure directions. On countably many compact sets covering almost all of $\tau$ the constants are uniform for fixed $\epsilon$. There the two-jets satisfy the following comparison between any two sites $p,q$ in the same compact set. Put $s=|p-q|$, $z$ the projection of $q-p$ to $T_p S$, and denote by $R_{pq}$ the small rotation sending $N(p)$ to $N(q)$ with axis orthogonal to both, using identity for equal normals. Then
$$
 \begin{aligned}
       N(q)&=\frac{N(p)-J_p z}{\sqrt{1+|z|^2}} + O(s^3 L(s)),\\
       J_q &=R_{pq}J_p R_{pq}^{-1}+ O(s^2 L(s)).
 \end{aligned}                                                         \tag{2}
$$
The second line compares tangent operators. The estimate concerns actual position values of the whole surface near $p$, including sites that carry no pressure. The differentiated estimates (2) are only between the good sites.

## A pure-derivative bound in two dimensions

On the square $(-1,1)^2$ a $C^{1,1}$ function $h$ has a bilinear polynomial $P=a+bx+cy+dxy$ such that
$$
  \sup_{[-1/2,1/2]^2}|h-P|
                \le C\big(\|h_{11}\|_{L^1}+\|h_{22}\|_{L^1}\big).      \tag{3}
$$
To see the endpoint estimate directly, write $\theta$ for the polar angle in the plane. The bounded functions
$$
         U_1=\cos(2\theta)+\tfrac14\cos(4\theta),\qquad
         U_2=-\cos(2\theta)+\tfrac14\cos(4\theta)
$$
satisfy $\partial_{11} U_1+\partial_{22} U_2=2\pi\delta_0$. Away from zero this follows from
$(\partial_{11}-\partial_{22})\cos(2\theta)=4\cos(4\theta)/|z|^2$ and the Laplacian of $\cos(4\theta)$. The radial flux of $(\partial_1 U_1,\partial_2 U_2)$ on the unit circle is $2\sin^2(2\theta)$, of integral $2\pi$. The first derivatives are locally integrable and the boundary terms with undifferentiated $U_i$ on a shrinking circle vanish. Convolution gives the pure-derivative estimate for compactly supported functions.

For localization let $\Pi_i$ be the two-moment projection to affine functions in variable $i$ on the interval, preserving the integrals against $1$ and the coordinate. It is bounded on $L^1$. One-dimensional Taylor integration gives $\|(1-\Pi_i)h\|_1\le C\|h_{ii}\|_1$. Hence for $P=\Pi_1\Pi_2h$, the $L^1$ norm of $h-P$ is controlled by the right side of (3), as are the two first derivatives by one-dimensional interpolation. For example, subtract the affine Taylor polynomial at the interval center and control the affine coefficients by its $L^1$ norm. Apply the compactly supported bound to $h-P$ multiplied by a cutoff to get (3).

## From area deficit to a position polynomial

Write $W=1+K$. Estimate (7) of the area comparison and $\tau\le\mu_\pm$ imply locally
$$
       \int \left(r^{-4}\int_{S\cap B_r(p)} W\,dA\right)d\tau(p)\le C
$$
for all small $r$. Divide by $L(r)$ and sum over dyadic radii. This sum is finite at almost every $p$. Positivity fills the gaps between dyadic radii, giving
$$
                     \int_{S\cap B_r(p)} W\,dA\le C_p r^4 L(r) .       \tag{4}
$$
One may require this for a countable sequence of exponents decreasing to one. For each fixed exponent, restricting to sets of bounded constants and then compact subsets gives the asserted uniformity.

Here is the local approximation at such a point. Suppress $p$, put $u(y)=f(ry)/r^2$ on a fixed disk of radius eight, and write $A=D^2u$. Let $B=G^{-1/2}A G^{-1/2}/\sqrt{1+r^2|\nabla u|^2}$ with $G=I+r^2\nabla u\otimes\nabla u$. On that disk $A-B=O(r^2)$ and $\|B\|_{\rm op}\le1$. For $a_r=r\sqrt{L(r)}$, (4) gives
$$
          \int(2-|B|^2)\le C_p a_r^2,\qquad
          \int|\Delta u|^2\le C_p a_r^2 .
$$
Here the unmarked matrix norm is Frobenius. As in the harmonic approximation in the area comparison, there is a constant symmetric trace-free involution $J_r$ such that
$$
                    \int_{B_3}|A-J_r|^2\le C_p a_r^2.
$$
Indeed subtract the logarithmic Poisson potential with source $\Delta u$ on the disk. Its Hessian has $L^2$ norm $O_p(a_r)$. For the harmonic remainder $h$, the holomorphic function $h_{11}-i h_{12}$ has squared modulus within $O_p(a_r)$ of one in $L^1$. Its modulus tends uniformly to one on smaller disks by interior estimates. Taking the logarithm of the modulus and using harmonic interior bounds gives uniform $O_p(a_r)$ distance to a unit constant on the radius-three disk.

Rotate to $J_r=\operatorname{diag}(1,-1)$. Then
$$
       (1-B_{11})+(1+B_{22})
                     =\tfrac12(2-|B|^2+|B-J_r|^2)
$$
has integral $O_p(a_r^2)$ and both summands are nonnegative. The pure second derivatives of $u-(y_1^2-y_2^2)/2$ therefore have $L^1$ norms $O_p(a_r^2)$ on the unit square. Apply (3), return to physical coordinates and undo the rotation. We have a polynomial $P_r$ of degree at most two satisfying
$$
       \sup_{|z|\le r/2}|f(z)-P_r(z)|\le C_p r^4 L(r),\qquad
                  \|D^2P_r-J_r\|\le C_p a_r.                           \tag{5}
$$
For the last estimate the only extra quadratic coefficient is the mixed coefficient, controlled by the preceding $L^2$ approximation of the Hessian. More explicitly integrate the mixed derivative against a fixed unit-integral test supported in the half square and transfer both derivatives of the error in (3) to that test.

On the disk of radius $r/4$, $P_r-P_{r/2}$ is $O_p(r^4 L(r))$. By scaling the fixed polynomial norm comparison, its derivatives of orders $k=0,1,2$ at the center are $O_p(r^{4-k}L(r))$. These bounds sum on all smaller dyadic scales with the same order. The limiting polynomial approximates $f$ to (1), has zero constant and linear terms by tangency and has Hessian $J_p$ a trace-free symmetric involution by (5).

## Pressure directions

The mollified Hessian $D^2 d_\eta(p)$ of signed distance tends on the tangent plane to $-J_p$. One direct justification uses (1). On a ball of radius $\eta$ the signed distances to the graph and to its quadratic polynomial differ by $O_p(\eta^4 L(\eta))$, by comparing nearest sites within three times the radius on the two graphs. For opposite signs the two heights at a common base point already bound the sum of distances by the same error. Convolution and two derivatives cost $O(\eta^{-2})$, and the polynomial graph has ordinary tangent distance Hessian $-J_p$.

The nonnegative quantities $1+sD^2 d_\eta[w,w]+C\eta^2$ integrate to $O(\eta^2)$ against $F_s$ on compact subpatches by the area comparison, for $s=\pm1$. Thus, using a dyadic sequence and disintegration over position, at $\tau$-almost every $p$ the conditional directions satisfy $w\cdot J_p w=s$. This identifies the two lines.

## Comparing jets

Use coordinates at $p$ and write $q$ over $z$. On a disk of radius $c s$ around $z$, the tangent quadratic model at $q$ can be expressed as a graph over the plane of $p$, since the tangent angle is $O(s)$ by reach. The change of graph does not affect the order of the position error. Indeed every surface site above the smaller disk is within $O(s^4 L(s))$ of the model by (1) at $q$, and its projected base coordinate differs by at most this amount, with the graph slope bounded. The third derivatives of this model in $p$ coordinates are $O(s)$ on that disk. The coordinate change is a rotation within $O(s)$ of the identity using adapted frames, followed by inversion of a regular graph projection, with bounded fourth derivatives. At zero tilt the model is exactly quadratic. Thus its Taylor polynomial of degree two at $z$ is accurate to $O(s^4)$ there. Comparing it to the quadratic model of $p$ on the disk by (1) and using scaled polynomial bounds gives gradient difference $O(s^3 L(s))$ and Hessian difference $O(s^2 L(s))$ at $z$.

The graph gradient determines the normal and gives the first formula of (2). The Hessian of the model of $q$ in the $p$ coordinates at $z$ is $R_{pq}^{-1}J_q R_{pq}+O(s^2)$, since the two tangent coordinate columns differ from those of the small rotation by $O(s^2)$ and the normal cosine factor differs from one by $O(s^2)$. This proves the second formula. No derivative of the original surface beyond the initial $C^{1,1}$ assumption has been taken along a pressure curve.
