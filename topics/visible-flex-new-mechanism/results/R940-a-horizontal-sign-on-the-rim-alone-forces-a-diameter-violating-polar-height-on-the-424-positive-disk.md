# A single horizontal rotation sign implies a pole-height inequality

Use the [positive disk component principle](R940-the-angular-rotation-field-on-a-positive-disk-obeys-a-component-hull-test-and-orders-the-two-mirror-crossings.md). Only $\omega_y\ge0$ on the $y>0$ half of the mouth is assumed, with both material mirrors and $N_{\rm pole}=e_z$. Write $B=(a,0,z_0)$ for the positive $x$ mouth point, $\beta_0$ its outward normal latitude, $C_0$ the intrinsic orbit radius, $q=C'(0)$ in the inward arclength direction and $P=(0,0,H)$ the pole. Then necessarily
$$
 \boxed{\quad (a-C_0)\cos\beta_0\ \le\ (H-z_0)(q+\sin\beta_0).\quad}
$$
The conclusion is for the full positive radial realization, not the already constructed equal-length caps.

## The angular velocity along an entire mirror

Use Gauss coordinates $p=(1,u,v)$ with $u=N_y/N_x$ and $v=N_3/N_x$. Along the mirror $v=\tan\beta$ increases from $v_0=\tan\beta_0$ to infinity. Since $h=p\cdot\omega$ has $h_u=\omega_y$, the component principle and reflection imply $h(u,v)\ge h(0,v)$ locally at every point of this line. The function $h(0,v)$ is concave. Indeed if it lies strictly below a chord one can place a strictly convex quadratic below the chord, still above the function somewhere and strictly below at the endpoints. Translate this test downward to first tangency from below. It is an interior lower contact for $h(u,v)$ as well, impossible since the test has strictly positive elliptic operator. This last comparison uses the weak divergence equation in the component proof: subtract a sufficiently small positive multiple of squared distance from the test and then raise it slightly, retaining strict positivity of the operator and ordering on the boundary of a small ball. The positive part of test minus solution contradicts the energy inequality.

Thus $\omega_3=h_v$ is nonincreasing along this mirror. Put $d\mu=-d\omega_3\ge0$. Writing $\omega_x=h(0,v)-v h_v$ gives $d\omega_x=v\,d\mu$. These identities first hold locally; they extend to the full ray with finite mass and finite first absolute moment by continuity of both components at the pole and mouth and the fixed sign of $v$ beyond zero.

## Integration with a physical support plane

Write the position on the ray as $(x,0,z)$ and set $t=X_\phi-\omega\times X$. Along the mirror $dt_y=(x+v z)\,d\mu$ by the product rule and $dX_\phi=\omega\times dX$. The rim tangent plane and the pole tangent plane support the cap, hence
$$
 x+v z\le a+v_0 z_0+(v-v_0)H .
$$
By the pole data,
$$
 \int d\mu=\omega_3(B)-1,\qquad \int v\,d\mu=-\omega_x(B),\qquad
 \int (x+v z)\,d\mu=\omega_3(B)a-\omega_x(B)z_0-C_0.
$$
Inserting the support bound gives $a-C_0\le(H-z_0)[-\omega_x(B)-(\omega_3(B)-1)v_0]$. Finally $\omega_x(B)+v_0\omega_3(B)=-q/\cos\beta_0$, proving the claim. In particular the principal curvature at the mouth itself has disappeared from this test.

For the [4.24 mouth](R940-the-new-424-noncircular-shoulder-closes-to-a-thick-moving-sphere-with-equal-mirror-lengths-by-weighted-flow.md), even coarse strict bounds suffice. The initial long intercept exceeds 1.343; the outward horizontal displacement is nonnegative on the constant negative part and the remaining ramp costs at most $1/8192$. Thus $a>1.342$. The perimeter bound $P_{\rm waist}<6.18$ and $J<1.024$ give $C_0<1.008$, $q<.152$. The enclosed long-tip latitude lies between $-.050$ and $-.048$, so $\cos\beta_0>.998$ and $q+\sin\beta_0<.105$. It follows that
$$
 H-z_0>(1.342-1.008)(.998)/.105>3.17.
$$
This exceeds the whole diameter window $D_0\le.8845/.3$ using the original marked witness. Thus any such radial filling would require a **strictly negative** value of $\omega_y$ somewhere on the positive-$y$ half-rim. This is a necessary condition on the true continuous Cauchy development, not an exclusion based on the 3072-point sign table. It also does not preclude nonpositive interior strips, a different mouth, or a change of the material mechanism.
