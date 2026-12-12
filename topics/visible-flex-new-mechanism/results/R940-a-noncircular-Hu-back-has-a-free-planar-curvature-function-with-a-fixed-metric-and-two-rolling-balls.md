# A noncircular Hu back admits an entire function of longitude within a fixed metric budget

On the actual two-slope Hu input let $k=997/310$, $B=2π/5$ and let $v$ be the original meridian parameter. Retain the full face of width .064, its two shoulders of width .0589 and the back bounded by the two cuts at .97B. For the back write $h=x_0(v)-x_B$, $J_B=1-kx_B$ using the original mid-back point. On this entire strip the original meridian is unit speed and $J=J_B-kh$. The 4000-cell directed integration of the initial section and the explicit degree-16 turning law give $|h|<2.031980·10^{-8}$.

Give the moving planar centerline speed $J_B$ with respect to the longitude $s∈[-.4,.4]$. Let $C'=J_B T$, $T=(\cos θ,\sin θ)$, and $n=(-\sin θ,\cos θ)$. The back is the world map
$$
X(s,v)=C(s)+h(v)n(s)+z_0(v)e_z .
$$
Consequently $X_s=(J_B-θ_s h)T$, $X_v=h'n+z'_0e_z$. The mixed entry stays zero and the meridional squared speed stays one. Only the longitudinal entry changes. Its ratio to the fixed initial entry is $((J_B-θ_s h)/J)^2$. Thus an entire field $θ(s,t)$ is available even though the registration and meridian are fixed.

## The actual moving centerline

Set $u=\min(τ/.8,1)$. The angle and placement in the same world coordinates as the near face are
$$
θ=s\{(1-u)k+u[1.520+2.207(s/.4)^2+.045(s/.4)^4]\},
\qquad C(0)=(0,x_B-.304u-.26\sin(πu)).
$$
At zero this gives the original circular chart. At one the curvature is a nonconstant polynomial along the back centerline. Direct interval evaluation gives an absolute relative spectral error below **.166714 ppm** throughout the back and all times, with $J_B/\sup|θ_s|>.3374805950$. The remaining checks use $R=.270259$.

Extend the centerline by its endpoint tangent rays. Since $|θ|<1.508801<π/2$, this gives a complete graph over the world $x$ axis. Its parallel at signed distance $d$, for $|d|<J_B/\sup|θ_s|$, has strictly increasing $x$ since $x'_d=(J_B-d θ_s)\cos θ>0$. At a fixed world $x$ the derivative of the ordinate with respect to $d$ is $1/\cos θ>0$. Hence every point on this parallel has signed distance exactly $d$ from the centerline. A shorter nearest segment would be normal to the complete graph and would end on a different parallel at the same point. The graph's signed distance is globally 1-Lipschitz, including pairs on opposite sides.

At a surface point $p$, its unit normal has the form $N_p=a n_p+b e_z$, where $(a,b)$ is a signed unit normal to the planar meridian $(h,z_0)$. The horizontal parts of the two test-ball centers $X_p±R N_p$ have signed distances $h_p±Ra$, both inside the proven centerline tube. The horizontal part of any $X_q$ has signed distance $h_q$. Therefore the squared distance from either test-ball center to $X_q$ is at least
$$
(h_q-h_p∓Ra)^2+(z_q-z_p∓Rb)^2.
$$
This last expression is at least $R^2$. Indeed the whole back meridian has one-signed vertical derivative and curvature less than .001. Its two endpoint tangent rays extend it to a complete graph in the vertical coordinate, and the same offset-graph argument applies to that curve. This proves both ordered rolling-ball tests for every pair of back points, including different longitudes. The focal tests follow by taking a second-order limit.

The checker encloses the two signs of longitude on 150 opening-time intervals with 120 longitude intervals on each side. It then checks the full terminal shoulder excursion. Both footprint coordinates include the full near and far skin widths. The resulting horizontal separation of the back from every near point exceeds **.5420911288**, greater than $2R=.540518$. Thus both ordinary-foot orders between the moving patches satisfy the required radius. The previous .997 ppm certificate still covers the entire near patch on exactly its original clock. The material between these two regions and the two longitudinal end caps require additional controls.

[Actual world map and interval proof](../scripts/r940_change_the_full_planar_centerline_of_the_thin_Hu_back_and_certify_every_ordered_foot_to_the_near_cap.js) · [Coefficients and separate whole-annulus measurements](../computations/20261212-a-function-of-longitude-on-the-real-Hu-back-strip.json)
