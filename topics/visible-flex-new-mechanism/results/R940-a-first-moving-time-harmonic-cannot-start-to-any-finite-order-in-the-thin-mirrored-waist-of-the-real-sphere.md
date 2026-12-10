# A real obstruction to starting a single harmonic, including the tilted negative waist

Use the moving coordinate $u=\theta+\psi/2$ with $\psi=\pi t$. In a lid suppose the positions have the form
$$
 F=P(u,y)+\Re(C(u,y)e^{i\psi})
$$
with $P$ real and $C$ complex three-vectors. Suppose there is an exact fixed material metric over the entire circle on a time interval of positive length. We consider a radius $y_0$ where $C$ is zero through first order. Suppose the stationary position metric through that circle is radial and orthogonal, $J^2 du^2+D^2 dy^2$, with $J,D>0$. We need only these values and constant signed geodesic curvature of the circle. Write $P_u=JT,\ P_y=DV$ there. In an orthonormal frame with normal $N$ use
$$
 T_u=-A V-J kN,\qquad V_u=A T-Jm N,
$$
where $A$ is constant and $k,m$ are the parallel and mixed coefficients of $dN$.

**If $1,k,m$ are linearly independent as real functions of the angle, $C$ cannot start at this circle to any finite order.** Precisely, exclude any expansion from one side, $\lambda=y-y_0$,
$$
 C=e^{-2iu}\lambda^n L(u)+o(\lambda^n),\qquad
 C_y=n e^{-2iu}\lambda^{n-1}L(u)+o(\lambda^{n-1}),
$$
for $n>1$ and nonzero $L$, with the first expansion also valid after one angular derivative. This covers a polynomial or spline start with arbitrary nonzero leading coefficient.

## The exact coefficient test

At fixed moving angle, each Gram entry has time frequencies at most two. Since a fixed tensor evaluated at material angle $u-\psi/2$ has these values, the coefficient of $e^{ij\psi}$ is a constant in $u$ times $e^{-2iju}$ for each $j$. Indeed each angle gives a trigonometric polynomial for the fixed tensor on the corresponding open material interval. The polynomials agree on overlaps and hence globally by continuation around the circle. In the following calculations dots on complex vectors are bilinear.

Use first harmonics of the mixed and radial entries, multiplied by $e^{2iu}/\lambda^{n-1}$. In the limit these imply constancy of $T\cdot L$ and $V\cdot L$. The second harmonic of the radial entry, multiplied by $e^{4iu}/\lambda^{2n-2}$, implies constancy of $L\cdot L$. Thus
$$
 L=a T+b V+c N
$$
with three **constant** complex scalars. For the last one, a continuous function on the connected circle with constant complex square is constant. The first angular Gram entry (the $uu$ component) at the first harmonic shows that $T\cdot(L_u-2iL)=A b+J k c-2ia$ is constant. Since $k$ varies this gives $c=0$. At the second harmonic the same entry makes
$$
 (A b-2ia)^2+(-A a-2ib)^2+J^2(k a+m b)^2
$$
constant. Thus $ka+mb$ is constant. Linear independence, also over the complex numbers by separating real and imaginary parts, gives $a=b=0$, a contradiction.

## The first .013 of either side of the actual ring

Use the [tilted profile and frame](./R940-a-literal-positive-width-surface-of-revolution-on-the-new-signed-ring-has-its-full-swept-metric-and-an-image-witness.md), with $.0228\le|\beta|\le.0231$. Suppose from the ring to the start of motion we have a stationary mirrored realization of a radial metric in moving coordinates, with absolute principal curvatures at most $1/.29$. Use true meridian distance $s$ from the seam on either side, and suppose the radial metric is $C^2$. Then on **each** parallel at $0\le s\le.013$ the three functions are independent. In particular no choice of the starting polynomial order in this range suffices for exact matching within the single-harmonic class.

To prove the claim, let $j(s)$ be the ratio of the current angular speed to its initial value. We have $j(0)=1,\ |j'(0)|=|\beta|,\ |j''|\le j/.29^2$ by Gauss. Twice integrating on the interval gives
$$
 .998<j<1.002,\qquad |j'/j|<.18 .
$$
For example, the maximum of $j$ is bounded by $(1+.013(.0231))/(1-.013^2/(2(.29)^2))$. The frames $T,V$ are intrinsically parallel on the meridians. Each of $T,V,N$ changes in Euclidean norm by at most $.013/.29<.045$, while each position changes by at most $.013$.

At the starting waist the arc of horizontal normal angles from 0 to $.8$ has length less than $.277$ because $\rho=.345$ and $|p|\le.0231$. Its tangent difference has length at least $\sin(.8)/\sqrt{1+.0231^2}>.716$ by the first horizontal component. Therefore on the current arc some ambient curvature exceeds $(.716-.09)/(.277(1.002))>2.25$. If $k$ is constant, its absolute value exceeds $2.24$ everywhere since the geodesic curvature has absolute value less than $.18$. But the original weak circular arc of angle $.25$ ending on the short axis has $N_y\ge\cos(.25)\sqrt{1-(.0231(3.295))^2}>.965$ (here the subscript denotes the second Cartesian component). On its current image $N_y>.920$, and the signed tangent derivative in that coordinate has constant sign and magnitude greater than $2.24(.920)-.18$ per unit arclength. Its length exceeds $.25(3.290)(.998)$. The resulting tangent change exceeds $1.54$, whereas the actual difference is at most $.25+.09$. This disproves constancy of $k$.

If $m$ vanishes identically, $V-(j'/j)P$ is constant along the circle. Both vertical mirrors make its horizontal projection zero. At the initial long mark, writing $r_b=.345$, $G=1+\beta^2$, the initial north meridian has first component
$$
 (V_{\rm long})_x=\beta r_b/G-\beta\sqrt{1-\beta^2 r_b^2/G}/\sqrt G .
$$
This follows from $p(0)=0,\ p'(0)=-\beta$ in the tilted frame. Its sign is opposite to $\beta$ and magnitude greater than $.0148$. At the short mark $(V_{\rm short})_y=\beta\rho_*$, of the other sign and magnitude greater than $.0750$. On the southern side both signs reverse. At the current short mark the magnitude thus exceeds $.0300$, and its coordinate is positive and less than $.572+.013=.585$. Hence $|j'/j|>.0300/.585$ with the sign of the original short component. At the long mark the first coordinate exceeds $1.44-.013=1.427$. This would require a component of that same sign with magnitude greater than $.073$ there, impossible given the original opposite sign and the $.045$ change bound. So $m$ is not identically zero. Finally $k$ is even and $m$ odd across a mirror, giving independence of $1,k,m$.

The depth condition refers to actual integrated radial speed, not a coordinate grid spacing. The calculation rules out exact finite-order starts in this layer, including a nonzero spline starting jet there. It gives no uniform lower bound for a finite spectral tolerance. Higher time harmonics can supply a first-order-in-position contribution at frequency two, invalidating the argument from the second harmonic. A flat-to-all-orders start and an altered initial geometry are also outside the result.
