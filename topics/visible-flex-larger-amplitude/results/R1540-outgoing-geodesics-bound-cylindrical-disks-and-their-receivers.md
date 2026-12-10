# Outgoing geodesics at a bent cylindrical disk

Let a closed embedded $C^2$ surface at time zero contain the Euclidean material disk of radius $a$, placed up to rigid motion by
$$
 X(x,y)=(\sin(\kappa x)/\kappa,\ y,\ (\cos(\kappa x)-1)/\kappa).
$$
At another time suppose the same two edge labels $x=\pm a,y=0$ have Euclidean separation $2a$. This happens under a quarter material rotation of the disk. Write $A=\kappa a$, $b=\sin A/\kappa$ with $0<A<\pi$. Assume the initial surface has reach at least $\tau$. Suppose the two time metrics are within relative quadratic-form error $\epsilon<1$ of one positive material form. Their intrinsic distances then compare by a factor $c=\sqrt{(1-\epsilon)/(1+\epsilon)}$.

Extend a unit initial-surface geodesic outwards from each edge point. Its initial velocity is the derivative of $X(x,0)$ towards increasing $|x|$. Completeness gives existence over each specified interval. For a $C^2$ surface, the Christoffel symbols are continuous, unit-speed solutions extend by compactness, and their ambient accelerations have norm at most $1/\tau$. Uniqueness is immaterial. The initial difference in position and velocity between the two curves is $2b e_x$ and $2\cos A\,e_x$. At time $s\ge0$ the new chord has length at most $2|b+s\cos A|+s^2/\tau$. The intrinsic distance between these two new points is at least $2ac-2s$ by the triangle inequality and the spatial chord at the other time. For a surface of reach at least $\tau$, a chord of length $d<2\tau$ gives intrinsic distance at most $2\tau\arcsin(d/(2\tau))$. Thus the following inequalities cannot hold together:
$$
 2|b+s\cos A|+s^2/\tau<2\tau,\qquad 2ac-2s>\pi\tau .
$$
This argument applies to any completed shoulder geometry. The geodesics can leave the prescribed patch and cross its material latitudes.

## Six physical placements

Use the first six fine records printed by the finite-cylinder search (source e6e4b9aaf069ec69b2b78e241341e6755e2f1ed6, terminal receipt c8f01023d57fb8f819a398830071bc671bf91d7c). Here $a=1$. The upper placement rotates about the $y$ axis and translates by $(d_x,0,H)$. The fixed side has equatorial radius $w=R+b_s(1+.05\pi/2)$ and exterior radial normal at $z=0$. The cap tip $y=1,x=0$ has spatial $y=1,z=H$, and the $y$ component of its normal vanishes. The opposite static equatorial point has $y=-w,z=0$. Write $t=D/10$ for the target reach threshold at initial diameter $D$. Two interior tangent balls imply
$$
 D\ge 2t+\sqrt{(1+w-t)^2+(H-t)^2}
$$
provided $1+w-t$ and $H-t$ are positive. Their centers have $y$ separation $1+w-t$ and $z$ separation at least $H-t$. A bounded domain has the same diameter as its boundary. A limit of smaller tangent balls suffices.

Use $w>R+43b_s/40$. The rational kernel checks $(1+R+43b_s/40-\tau_0)^2+(H-\tau_0)^2>64\tau_0^2$ and $H>\tau_0$, $1>\tau_0$. If $t\le\tau_0$, the last diameter inequality contradicts $D-2t=8t$. Thus the actual reach must exceed $\tau_0$. In the original order these six radii are $.3026,.3095,.3038,.3138,.3152,.3073$. At $s=19/100$, $\epsilon=7/20$ and $\pi<22/7$, all six satisfy both contradictory geodesic inequalities. All physical inputs in the kernel are their exact binary64 dyadic values. The signed Taylor sums with terms indexed $0,\ldots,20$ and $0,\ldots,21$ bound sine and cosine at each input by the alternating remainder. The kernel returns integer lower bounds in units of $10^{-6}$ for four quantities: the preliminary squared diameter margin, the remaining chord margin, the squared intrinsic-distance margin, and $b+s\cos A$. All are positive.

Consequently these six words cannot satisfy initial reach together with common quadratic-form error at most $0.35$ at the two specified placements. In common orthonormal material frames the operator norm is at most twice the maximum componentwise error. Other chart conventions require their own normalization. This argument only uses these two labeled states and the specified rigid parts. The independently frozen sixteen Cartesian continuation tests remain diagnostics for their actual initial words.

## Fixed-receiver correction on a later five-marker screen

A later search (original 4289d0a5830c798cc7448136856c9b4e8c680fcd) printed six finite survivors. Its mask omitted a true lower-lobe curvature entry. In the actual lower support parametrization write $b_l$ for the lower radius scale, $\Delta>0$ for its absolute horizontal offset, and $\psi$ for the offset angle. At $\lambda=\pi/3,\ q=\psi$ the meridian/azimuth mixed component of the principal radius matrix vanishes. The meridian principal radius there is exactly
$$
 a_m=b_l\bigl(1+.10\sqrt{2/\sqrt 3}\bigr)-2\Delta <1.108 b_l-2\Delta .
$$
Indeed the meridian entry of the support-radius matrix is $b_l(1+.10/\sqrt{2\sin\lambda\cos\lambda})+2\Delta\cos\lambda(1-4\sin^2\lambda)\cos(q-\psi)$. The displacement parameter has length units. The easy numerical comparison follows from $(43/40)^4>4/3$ and holds also for the native binary64 coefficient nearest $.10$. The side equator has radius $w>R+43b_s/40$, hence the initial diameter is at least $2w$. Two of the six printed survivors, the $A=1.9983176656346768$ and $A=1.6866704754903912$ words, satisfy the exact strict comparison
$$
 (R+43b_s/40)/5 > 1.108 b_l-2\Delta .
$$
Consequently the required $D/10$ exceeds an actual principal radius at a specified fixed material point of each lower receiver. This rules out those two placements irrespective of any future shoulder or common metric. The companion where the lower mask was repaired used a different, thicker receiver and retains separate scope. These two later words are distinct from the six words in the first part of this result.
