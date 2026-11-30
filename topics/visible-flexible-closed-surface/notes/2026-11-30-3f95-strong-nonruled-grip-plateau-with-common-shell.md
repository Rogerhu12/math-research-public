# A nonruled realization of the marked transverse plateau with two matching shell ports

Keep the complete R407 metric, the original planar marked grip, and a single free rigid pose for the exterior shell. The two longitudinal tapers of the strip are allowed genuine transverse curvature. The field constructed here occupies the **entire original first positive packet plateau**, $.0046172\le y\le .0050828$, on both signed $x$ wings. At one end of each wing it joins the original fixed grip slab and at the other it joins the same moving shell. The two edges in the $y$ direction remain open. The measurements below concern this actual band and its two mounted ports. Extension into all of the adjacent packet wings and continuous estimates remain to be established.

Use $y_*=.005$ and write the product-space native immersion as $R(x)+sD(x)$, $s=y-y_*$. Take $L=|D|$, $d_0=D/L$, $A=R'\cdot d_0$, $B=\sqrt{|R'|^2-A^2}$, $m=R'\cdot d_0'/B$ and $n_0^2=|d_0'|^2-m^2$. The native Gauss curvature on the centerline is $-n_0^2/B^2$. On the positive wing integrate a moving orthonormal frame $v,d,N=v\times d$ and position
$$
 r'=Bv+Ad,\qquad v'=-md+hN,\qquad d'=mv+bN,\qquad N'=-hv-bd.
$$
The free $b$ is the normal rotation of the transverse tangent per unit $x$. At each $x$ choose the transverse normal curvature $n$ and set $h=(b^2-n_0^2-Abn)/(Bn)$ when $n>0$. At the flat ends all these rates vanish. The centerline realizes both the full original Gram matrix and the original Gaussian curvature. The three true material coefficients on the band are
$$
 E(s)=B^2+A^2+2s(LBm+AL')+s^2\bigl((L')^2+L^2(m^2+n_0^2)\bigr),
 \qquad F(s)=AL+sLL',\qquad G(s)=L^2 .
$$

The field uses $b=.0406a'(\cos t+\sum_{j=1}^6 z_j\cos(j\pi(1-a)))$. The transverse curvature is $\tanh(-2a')$ times a logistic interpolation between $.025$ and $8.905$, with six harmonics of the same amplitude variable and a constant. Their endpoint shooting equations impose $v_{\rm end}\cdot e_y=v_{\rm end}\cdot e_z=0$ and $r_{\rm end}\cdot e_x=.420$. This lets the negative wing use the original $x$ reflection and meet the same rigid shell. Seventeen fitted $\cos t$ nodes are linearly interpolated and given three fixed, positively damped projection steps. The exact common exterior pose is $Q=R_x(\operatorname{atan2}(d_{{\rm end},z},d_{{\rm end},y}))$ with translation chosen so the endpoint center is $(.420,r_{{\rm end},y},r_{{\rm end},z})$ in the registered $y_*$ frame.

To extend each $r(x)$ across the full positive-width plateau, use at fixed $x$ a unit-speed spatial helix of arclength $\sigma=Ls$, signed curvature $n$, and torsion $\tau=(A n-b)/B$, starting with tangent $d$, normal $N$, binormal $v$. For $k^2=n^2+\tau^2$, put $s_3(z)=(z-\sin z)/z^3$ and $s_2(z)=(1-\cos z)/z^2$, with their removable values. The spatial position is
$$
 r+n\tau\sigma^3s_3(k\sigma)\,v+
 (\sigma-n^2\sigma^3s_3(k\sigma))\,d+
 n\sigma^2s_2(k\sigma)\,N .
$$
The uncorrected $G$ is identically $L^2$ by unit speed. On $s=0$, $P_x=Bv+Ad$, $P_y=Ld$ and $P_{yy}=nL^2N$. The equation for $h$ equates the coefficient of $s^2$ in $|P_x|^2$ to the native one. The chosen torsion sets $\partial_s^2(P_x\cdot P_y)=nL^3(b-An+B\tau)=0$. Purely circular sections have a nonzero cross discrepancy at this order. A quintic two-jet correction over $.111\le x\le .420$ matches both shell positions and longitudinal tangents exactly, including the transverse affine dependence at the port. The correction is identically absent on the open grip. The negative wing reflects this same field in $x$ including the derivative signs.

The producer evaluates the 48 complete native jets with the existing amplitude-four, transverse order-five numerics. It integrates on 200 longitudinal cells for shooting. A separate material observation used 768 longitudinal midpoints by 25 transverse coordinates including both endpoints, and 65 phases equally spaced in $t$. The maximum **relative full Gram norm** was $4.6102081\,10^{-8}$, the maximum observed absolute principal curvature $7.935787$, and the largest outer tangent correction $1.073\,10^{-9}$. Curvature observation uses differences of the analytic-in-$s$ physical $P_x$ columns along $x$. The two shell angles were $-.04059999898$ and $+.04059999945$. Their registered shell translations in $z$ were $-.00001404653$ and $+.00002761720$. The R407 far-bottom material point then has signed separation $.05644082$ from the other endpoint shell's bottom support plane. An eventual closed completion must still keep its entire added surface above that plane.

The script's default invocation reproduces the fitting and independent observation. Its position-jet mode returns actual six-vector tables for specified transverse coordinates; the spatial mesh evaluates the physical ODE by midpoint rotations. The finite results are numerical, including the endpoint shooting residuals and the support evaluation. [Position, shooting and observer](../scripts/3f95_strong_unequal_packet_nonruled_grip_plateau.cjs) [Original native 48-phase evaluator](../scripts/3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs) [Ruled-wing comparison](2026-11-30-3f95-strong-free-ruled-wing-and-whole-held-obstruction.md)
