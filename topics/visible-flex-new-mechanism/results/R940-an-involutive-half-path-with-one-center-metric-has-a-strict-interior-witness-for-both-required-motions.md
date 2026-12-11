# A half path with a single central metric and a strict interior witness

**Proved.** This reduction applies to new physical disks and to arbitrary interior fields obeying the specified symmetries. The initial and terminal images are congruent in this reduction. For a strictly positive half-chord margin the *same explicit interior time* satisfies both displacement requirements. The reduction does not prove that the disk equations have a solution.

## Geometric reduction

On the double of a marked disk put $S(v,\phi)=(v,\phi+\pi/2)$ with the corresponding rotation in the regular polar coordinates. Write $R$ for the positive quarter-turn about the spatial vertical axis. For an embedding $Y$ with $Y S^2=R^2Y$ put
$$
 \mathcal J Y = R^{-1}Y S .
$$
This is an involution. Let $Y_r$, $0\le r\le1$, be a $C^2$-continuous family of such embeddings with $\mathcal J Y_0=Y_0$. Extend by $Y_{-r}=\mathcal J Y_r$ and set $F_t=Y_{1-2t}$. Then this is a continuous family into $C^2$ on the doubled disk, with the same reach on opposite sides of $t=1/2$. The single central metric $g=Y_0^*e$ is invariant under $S$. Consequently
$$
 -\epsilon g\preceq Y_r^*e-g\preceq\epsilon g \quad(0\le r\le1)
$$
is equivalent to the full-time test against this $g$. These assertions follow from $R$ being orthogonal and the pullback identity for $\mathcal J$. At $r=0$ the two definitions use precisely the same map. No differentiability in time is needed. In a sequence of approximations the exact same argument works with a fixed $S$-invariant comparison, even if it differs from the induced central metric of the current iterate.

## Endpoint margin and a time that exhibits both motions

Assume the horizontal mirror is present and its only intersection with the image is a strictly saddle, simple planar waist at $v=0$. Use arclength $C\phi$, with $C>0$ independent of time. Require the two vertical coordinate mirrors as well, and take the waist at $r$ to be the centered, half-turn odd primitive of
$$
 X_r'(\phi)=C(-\sin\alpha_r,\cos\alpha_r),\qquad
 \alpha_r(\phi)=\phi+\sum_{j=1}^n b_j(r)\frac{\sin(2j\phi)}{2j}.
$$
Assume positive turning and $b_j(-r)=(-1)^j b_j(r)$. Indeed
$\alpha_r(\phi+\pi/2)=\pi/2+\alpha_{-r}(\phi)$, and the primitive is unique because of the half-turn condition. Hence $X_{-r}=R^{-1} X_r S$. The marked radius at $\phi=0$ is
$$
 P(r)=C\int_0^{\pi/2}\sin\alpha_r(\phi)\,d\phi .
$$
This follows by integrating the first component and using the vertical mirrors at the two ends of the quadrant.

Take $D_+\ge D(F_0)$, $G=P(1)-P(-1)-.3D_+>0$. Suppose the $b_j$ have Lipschitz constants $L_j$ on $[-1,1]$ and $b_1(1)\ne0$. Write $B=C\pi\sum_j L_j/(4j)$. Then $B>0$, and
$$
 \delta_{\rm mat}(t)\ \ge\ P(1)-P(1-2t)\ \ge\ .3D_++G/2
 \quad\text{whenever}\quad 1-\min(1/4,G/(4B))\le t\le1 .
$$
In fact $P$ has Lipschitz constant at most $B$ by the displayed integral. The two antipodal material points at angles zero and $\pi$ change their separation by twice the signed radius difference, which gives the first inequality for either sign of rigid alignment.

For $b_1(r)=r b_1(1)$ take $t_*=1-\min(1/4,G/(4B))$. More generally, for an odd polynomial $b_1$ of degree $d$ at least one of the $2d+1$ equally spaced times in the indicated interval **including its left endpoint and excluding 1** satisfies $|b_1(1-2t)|\ne |b_1(1)|$. Indeed the difference of the squares is a nonzero polynomial of degree at most $2d$. At such a time the magnitude of the first nonconstant arclength curvature harmonic differs. It is invariant under all Euclidean congruences of the waist, including changes in the arclength origin and orientation. Central inversion follows from the horizontal reflection and half-turn. The [saddle recovery argument](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) then gives noncongruent surface images. For compact surfaces this implies $\delta_{\rm E}(t)>0$ by compactness of the orthogonal group and boundedness of translations in any sequence with vanishing distance. This proves both requirements at the same time, without using the congruent endpoint as the image witness.

## Implementation on the quintic disks

Use the Hermite and spline fields of the [arclength construction](./R940-two-actual-arclength-end-spheres-have-a-complete-tube-and-a-common-full-tensor-below-135-ppm.md) in the **fixed material angle** $\theta=\phi$, with no sine curvature terms. Keep only its first parity, so $x,y$ have cosine and sine respectively at frequency $2j+1$, and $z$ has cosine at frequency $2j$. At every radial control the action on the three real coefficients is exactly
$$
 (x_j,y_j,z_j)\longmapsto(-1)^j(y_j,x_j,z_j).
$$
This follows from shifting the trigonometric arguments by $\pi/2$ and taking the spatial inverse quarter-turn. On the polar Hessian choose fixed determinant $K_p>0$, axes aligned with $x,y$ and positive eigenvalues. The pole height is even in $r$ and the free log eigenvalue goes to $\log K_p-\eta$. At the center the height remains free, $\eta=\frac12\log K_p$, $y_j=(-1)^j x_j$ and all odd-indexed $z_j$ vanish. The common constant saddle curvature on the waist and radial speed are unchanged. The same facts hold for a common quarter-periodic waist curvature prescribed in material angle.

One starting choice uses odd-indexed $b_j(r)=r b_j(1)$ and even-indexed $b_j(r)=b_j(1)+(1-r^2)c_j$. Taking the quadratic interpolant of the Cartesian coefficients through the two opposite ends and their independent central shape implements the involution exactly. Higher odd and even polynomials may be used independently. These symmetry identities hold for the actual disks.
