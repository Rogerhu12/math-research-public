# R1659. Facing tangents require extra separation even with a common handle

Work on a connected closed embedded surface of reach at least $\rho$. Two material points are separated vertically by $2h>0$ and their tangent planes contain the vertical. At another phase their separation is $2H_f$. Suppose that the lengths of all material curves can change by at most a factor $B$. We first prove that for $\lambda=h/\rho<\sqrt3$ there is a joining path at the near phase with length at most
$$
       2\rho\left(\arctan\lambda+\arcsin(\sqrt{1+\lambda^2}-1)\right)
            <5\pi\rho/3.                                             \tag{1}
$$
In particular $2H_f$ is at most $B$ times this first bound. No assumption is made on the topology of the joining region.

## The path on the actual completion

Points at chord distance $d<2\rho$ can be joined with length at most $2\rho\arcsin(d/(2\rho))$. Indeed the distance $r$ from one of them has intrinsic gradient of norm at least $\sqrt{1-r^2/(4\rho^2)}$ for $0<r<2\rho$ by the two normal balls. Follow the negative unit gradient from the other. The differential inequality and compactness give convergence to the first point with the stated length bound. It is essential here to have the entire surface without boundary.

Take a geodesic from each mark pointing towards the other, of length $t\rho$ with $t=\arctan\lambda$. The bound on normal curvature bounds the angle of the tangent from its initial direction by $s/\rho$ in length $s$. Each advance towards the other mark lies between $\rho\sin t$ and $\rho t$. The transverse motion is at most $\rho(1-\cos t)$. Since $t<\lambda$ the vertical order has not reversed. The new endpoints have distance at most
$$
  2\rho\sqrt{(\lambda-\sin t)^2+(1-\cos t)^2}
                =2\rho(\sqrt{1+\lambda^2}-1)<2\rho.
$$
Use the gradient path between them. Concatenating proves (1).

## The full two-radius restriction for equal normals

If the near marks have the **same oriented normal** $N$ then
$$
            h<2\rho\quad\Longrightarrow\quad d_{\rm int}<6.83\rho .       \tag{2}
$$
Use units $\rho=1$ and take the midpoint as origin. By (1) it remains to treat $\sqrt3\le h<2$. Consider the horizontal segment $[-N,N]$ in the middle plane.

First bound the cost of reaching any point $W$ on the surface at horizontal distance at most one from a mark and vertical distance $1\le y\le2$ along the facing direction. Take the corresponding geodesic for time $t=\arctan(y/2)$. The remaining vertical separation is at most $y-\sin t$ and the horizontal at most $2-\cos t$. The remaining chord is at most $\sqrt{y^2+4}-1\le\sqrt8-1<2$. The total cost is at most
$$
 g(y)=\arctan(y/2)+2\arcsin((\sqrt{y^2+4}-1)/2)
           <1.84+1.38(y-1).
$$
Use concavity for the first term, with initial value below $.5$ and derivative $.4$ at one. The second term is convex as a composition of convex increasing functions with endpoint values below $1.34,2.32$. The latter bounds follow by the sine Taylor bounds through degree seven at $.67,1.16$.

If the segment meets the surface, apply this twice with $y=h$. Otherwise the entire segment belongs to one component of the complement. Choose the endpoint $J=\pm N$ so that the two open unit balls centered at the marks plus $J$ lie in the **other** component. Here we need equality of the two oriented normals. On the vertical line through $J$, from each center toward $J$ there is a first intersection with the surface. Its vertical distance $y_i$ from the corresponding mark lies in $[1,h]$. Connect each mark to its intersection as above. The intersections have distance $2h-y_1-y_2<2$, hence a joining path of length at most
$$
        2\arcsin((2h-y_1-y_2)/2)\le(\pi/2)(4-y_1-y_2).
$$
The sum including the previous affine estimates is maximal at $y_1=y_2=1$, at most $3.68+\pi<6.83$. This proves (2).

## No backing height suffices for the aligned opposite-copy witness

Mount opposite copies of one circular entrance on planes at heights $\pm H$. At the near phase the upper mark bends down and the lower up through common travel $Z$, at the same horizontal position. At the far phase interchange both signs, again with equal horizontal positions. Thus $h=H-Z>0$ and $H_f=H+Z$. Assume the two near tangents are vertical with equal outer normals, and likewise at the far configuration. The initial surface must contain such a far pair, possibly the other pair in the half-turn interchange. Take $\rho=.1D_0$ for the whole initial diameter and $B\le1.01$.

The two-chord witness needs $Z\ge\rho$. This forces $h\ge2\rho$. Indeed for $0<\lambda\le1$ the right side of (1) divided by two is at most $\rho(\pi/4+\arcsin(\sqrt2-1))<1.3\rho$, whereas $H_f=h+2Z\ge2\rho$. For $1\le\lambda<\sqrt3$ use $H_f\ge3\rho$ and $1.01(5\pi/6)<3$. For $\sqrt3\le\lambda<2$ the required intrinsic distance is at least $(2\sqrt3+4)\rho/1.01>6.83\rho$, contradicting (2).

The diameter of the surface is that of the enclosed solid by extending chords through interior points. At the initial far pair the two internal tangent balls have centers separated vertically by $2(H+Z)$. Thus
$$
                  10\rho=D_0\ge2(H+Z+\rho).
$$
This gives $H+Z\le4\rho$. Only $Z=\rho$, $H=3\rho$ remain. As a separate diameter constraint, if the outer normals of the two fixed faces are respectively up and down at radius $R_0$, opposite azimuths give $D_0\ge2(\sqrt{R_0^2+(H-\rho)^2}+\rho)$.

In the equality case write $P$ for the upper far mark, $N_f$ for its outer normal. The two internal balls attain the full diameter vertically. All highest points have horizontal position that of $P-\rho N_f$, by comparison with the lowest point of the lower ball. The surface geodesic starting at $P$ with upward vertical tangent gains at least $\rho$ by length $\pi\rho/2$. Equality throughout the turning comparison forces its tangent to be $\cos(s/\rho)e_z-\sin(s/\rho)N_f$. Indeed its vertical component must be exactly the cosine. Its horizontal part must integrate to $-\rho N_f$, the full possible integral of the magnitude. Its acceleration at $P$ is therefore $-N_f/\rho$.

On an upward rotational part of the [opposite folds](R1650-two-opposite-isometric-folds-from-one-flat-circular-collar.md) with $r''>0$ at the vertical tangent, the meridian has strictly **outward** acceleration $r''e_r$ with $N_f=e_r$. This is also the limiting acceleration at an end of that part by the second jet. The two accelerations are incompatible. This excludes the indicated witness at all heights even with arbitrary connecting topology. It does not identify the full Euclidean minimax motion with this particular witness.
