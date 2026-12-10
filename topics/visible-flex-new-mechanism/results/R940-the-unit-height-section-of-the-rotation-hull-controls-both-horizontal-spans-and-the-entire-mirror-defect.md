# A unit-height slice, followed by all tilted lines, controls the missing mirror lengths

Use the [rotation hull theorem](R940-the-angular-rotation-field-on-a-positive-disk-obeys-a-component-hull-test-and-orders-the-two-mirror-crossings.md) on a supported positive radial disk, both standard material mirrors and north polar normal. Retain the entire three dimensional angular velocity $\omega$. Let $B_i$ be a compact convex set in the $(\omega_i,\omega_z)$ plane containing the projected values along the positive mirror $i=x,y$. A computable choice is the convex hull of the corresponding positive half-mouth plus the vertical segment $(0,[z_{\min},z_{\max}])$, where the two vertical extremes are those of $\omega_z$ on the full mouth. Indeed the dividing mirror has $\omega_i=0$, and we can first apply the hull theorem to the whole disk, then to this half. Here $z_{\min},z_{\max}$ are angular velocities, not coordinates of points.

Write $a_i$ for the horizontal intercept, $Z_i$ for its height, $H$ for the common polar height, $C_0,q$ for the initial circle radius and its derivative towards the pole. Let the outward normal latitude along this mirror be $\beta$, initially $\beta_0>-\pi/2$ and ending at $\pi/2$. Put
$$
 v=\tan\beta,\qquad f(v)=C'(s)\sec\beta+v,\qquad
 f_0=q\sec\beta_0+\tan\beta_0 .
$$
Then with $V=(-\sin\beta,\cos\beta)$, $C''=-Ckn$ and $d\beta/ds=n>0$ (circumferential, meridional curvatures $k,n$), direct differentiation gives
$$
 f'(v)=1-\omega_z,\qquad f(v)-vf'(v)=-\omega_i,
 \qquad a_i-C_0=\int_{Z_i}^H f\,dZ .
$$
Indeed $dC'/d\beta=-Ck$, and $dZ=\cos\beta\,ds$. No derivative of either curvature occurs. At the pole $C'\to-1$ and $1+C'=\int_\beta^{\pi/2} Ck\,d\beta=o(\cos\beta)$, so $f(\infty)=0$.

For $\sigma=\pm1$ put
$$
 M_\sigma=\max\{0,\sigma f_0,\ \max_{(w,1)\in B_i}(-\sigma w)\}.
$$
At any interior extremum of $\sigma f$ the actual rotation lies on the **unit-height slice**, regardless of the size of its horizontal component elsewhere. It follows that
$$
 \sigma(a_i-C_0)\le M_\sigma(H-Z_i).
$$
Both mirrors must admit the same $H$. In particular using just the extremal horizontal component of the whole mouth misses its correlation with vertical rotation.

## Boundary support lines and the unavoidable cost of turning

For any real $d$ set $m(d)=\max_{(w,z)\in B_i}\sigma[-w+d(1-z)]$. The exact differential inequality
$$
 \sigma f+(d-v)\sigma f'\le m(d)
$$
says $(\sigma f-m(d))/(d-v)$ is nonincreasing on either side of $d$. On $v>d$ compare with its zero limit at infinity, on $v<d$ compare with its initial value. Hence an upper bound for $\sigma f(v)$ is
$$
 U_d(v)=
 \begin{cases}
 m(d),&v\ge d,\\
 m(d)+(d-v)(\sigma f_0-m(d))/(d-v_0),&v<d .
 \end{cases}
$$
Take $U$ to be the minimum of $M_\sigma$ and any finite collection of such bounds. If the focal radius is at least $r$, $dZ\ge r\cos\beta\,d\beta$. Thus
$$
 \boxed{\quad \sigma(a_i-C_0)\le M_\sigma(H-Z_i)
  -r\int_{\beta_0}^{\pi/2}(M_\sigma-U(\tan\beta))\cos\beta\,d\beta .\quad}
$$
The subtracted cost can be evaluated by finite operations on straight lines in $v$: an affine segment $A+Bv$ has primitive $A\sin\beta-B\cos\beta$ against this measure. There is no assumed modulus of ellipticity at the parabolic entry. This is a necessary comparison for the exact positive filling; a second saddle requires a new argument, as does any finite tolerance in the metric.
