# Independently turning the axes of each material latitude with a globally regular closing rotation

The two [spatial latitude continuations](R935-the-complete-latitude-pose-on-two-frozen-material-spheres.md) have different fixed metrics. We preserve each returned field, its proper latitude pose, and its own material end rotation. The new variables change the bearings of its individual three-dimensional rotations. The construction below applies to arbitrary finite controls and every load throughout the continuation.

## A unit tangent with zero vertical mean at every load

Write $m=2$ or $3$. In the cylindrical frame $(e_r,e_\phi,e_z)$ each of the $N$ former stages applies a rotation of angle $A_j(z,t)$ around $\cos(k_jp)e_\phi+\sin(k_jp)e_{u_j}$, where $k_j$ is a positive multiple of $m$, and $u_j$ denotes the radial or vertical axis. Denote the resulting unit tangent by $T^0$, starting from $e_\phi$. Reflection of the old angles gives $\langle T^0_z\rangle=0$, where brackets denote the full bearing average. Let $a_0=\langle T^0_\phi\rangle$ and $x=a_0^2$. Give each stage a separate real polynomial $d_j(z,t)$, with zero added controls on the unchanged middle.

Put $w_j^2=4\sin^2(A_j/2)$ and $B=N\sum w_j^2d_j^2$. Let $\chi(x)$ be zero for $x\le1/64$, one for $x\ge1/16$, and the clipped seventh-degree smoothstep in between. Thus $\chi$ is $C^3$. Apply the original rotations with individual bearing offsets
$$
\delta_j=\frac{\chi(x)x d_j}{x+B+2^{-16}},
\qquad
k_jp\longmapsto k_jp+\delta_j .
$$
The new product is $\widetilde T$. Equal-angle rotations with axis angles differing by $\delta_j$ have operator difference at most $w_j|\delta_j|$. Indeed their unit quaternions have the same scalar part and their vector parts differ in norm by at most $|\sin(A_j/2)|\,|\delta_j|$. For unit quaternions the action on a unit vector has difference at most twice the quaternion difference. Telescoping the products and applying Cauchy–Schwarz gives
$$
\|\widetilde T-T^0\|_\infty
 \le\sum_j w_j|\delta_j|
 \le \frac{\chi x\sqrt B}{x+B+2^{-16}}\le \frac{|a_0|}{2}.
$$
Here $w_j$ is the nonnegative square root. Write $a=\langle\widetilde T_\phi\rangle$, $b=\langle\widetilde T_z\rangle$. Then $a_0a\ge x/2$. Define
$$
u=a_0a+(1-64x)_+^4/64,\qquad v=a_0b,\qquad H=(u^2+v^2)^{1/2}.
$$
For $x\le1/128$ the added term is at least $1/1024$. For $x\ge1/128$ we have $u\ge1/256$. Thus **$H\ge1/1024$ uniformly** on both full spheres and throughout all real loads. There is no choice of phase lift. Apply the proper rotation in the $(e_\phi,e_z)$-plane
$$
T_\phi=(u\widetilde T_\phi+v\widetilde T_z)/H,\qquad
T_z=(-v\widetilde T_\phi+u\widetilde T_z)/H,\qquad
T_r=\widetilde T_r .
$$
If $x>1/64$ the added term is zero and the new vertical mean is $(-va+ub)/H=0$. If $x\le1/64$ all offsets vanish and the closing rotation is the identity. Also $d_j=0$ for every $j$ returns the old field everywhere, including rings with negative or zero $a_0$.

Every cylindrical component has only bearing frequencies divisible by $m$. On passing to fixed Euclidean horizontal axes these are shifted by one and hence have zero horizontal means. The exact closed primitive of $\rho(z)T$ with the previous vertical center has $|\partial_pY|^2=\rho^2$. The finite Fourier degree is unchanged because the corrections depend only on $(z,t)$. The full radial and mixed Gram entries remain active. A common proper latitude pose preserves the angular entry and enters the entire position before evaluation of the other rows.

## Polar two-jets, material and image

Use the old polar weights $s^{k_j}$ for a vertical axis and $s^{k_j-1}$ for a radial axis, $s^2=1-z^2$. Uniformly with their first two polar radial and angular derivatives, every term of radial order at least three in position extends with zero two-jet at the pole. This follows by writing the planar polar derivative as a combination of $\partial_s$ and $s^{-1}\partial_p$. The coefficient of each fixed bearing harmonic has a Taylor expansion to this order with a differentiated remainder, since the cutoff equals one near the poles and the closing denominator is positive. There $a_0=1+O(s^2)$ and $B=O(s^2)$. Every original pole spin is zero. Its actual bearing offset at the pole is $d_j(\pm1,t)/(1+2^{-16})$. The mean vertical tangent has no linear term: its only possible linear term is proportional to $\sin(2p+\delta_j)$. The closing rotation therefore changes the integrated position by $O(s^3)$, which leaves its polar two-jet unchanged.

For $m=3$ all added normal rotations first contribute after the quadratic polar position. For $m=2$ a leading radial-axis stage has $A_j=s c_j+O(s^2)$. Its vertical primitive through degree two is
$$
-\frac{\ell c_j}{2}\big[(n_x^2-n_y^2)\cos\delta_j-2n_x n_y\sin\delta_j\big].
$$
Here $R(\pm1)=1$ for the original radial factor $\rho=\ell sR$. Thus the two pure entries added in the actual oriented tangent frame are $-\ell c_j\cos\delta_j,+\ell c_j\cos\delta_j$ and the mixed entry is $\operatorname{sign}(z)\ell c_j\sin\delta_j$. These additions precede the full radial pose and translation. The two polar disks use the same actual field as the interior.

Both middles are kept exactly. At the circular middle every original stage angle vanishes. At the sixfold middle only the radial sixth-harmonic angle is nonzero. Its bearing variation preserves sixfold material covariance at first order, so its contribution to the derivative of the centered horizontal cubic moment vanishes by the discrete rotation; a factor-three horizontal harmonic changes sign under $p\mapsto p+\pi/3$. A stage that starts with zero angle has no velocity from its bearing derivative alone. The derivative of the closing rotation is zero for the isolated single active radial stage by its zero vertical mean for every bearing. The inherited stages with fundamental first-order angle derivative have their original bearings at the middle. Thus the existing twofold tensor and sixfold-middle cubic moment tests apply to the actual first coefficients, including any changed original controls. A sign test of a corrected trajectory uses its own first velocity.

The finite calculation restores the twofold parent with zero new H70 changes and the sixfold parent with fourteen. It checks the old embedded middles, begins with the original bodies and also fits finite seeds with independent bearing changes. Each load follows the old physical time convention on both legs. A rigid registration, diameter and two-sided contact or curvature estimate is never transferred to a changed body. All-angle exact angular speed and the explicit closing denominator supply no estimate on either remaining Gram component, the full reach or the required material displacement.
