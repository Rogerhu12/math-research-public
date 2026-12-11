# Mean mixed strain on the embedded sphere motion and exact elimination of each latitude center

**Status: proved within the stated scope.** On each of the four original R1736 spheres, the embedded motion of R1780 can also realize the exact angular average of the mixed metric on every latitude at every time. Its angular metric remains exact pointwise and all three entries agree with the one fixed material metric on both polar disks and the spatial waist. The initial diameter, marked endpoint displacement and positive unlabelled image discrepancy still refer to these same surfaces. Separately, for any candidate closed latitude field of the correct angular speed, minimization of the true squared meridional and mixed strain over its three-dimensional center velocity reduces exactly to one scalar monotone equation, including the singular case. Four complete continuous-position numerical trials using that reduction retain meridional errors of order $10^{-2}$ at some of their checked times.

## A physical rotation matching the mean mixed metric

Use the preliminary sphere positions $F=(H,Z)$ of R1780 after angular closure and before the final latitude-dependent vertical translation. Every projected nonpolar latitude is a strictly convex positively oriented plane curve surrounding zero. Write $f=g_{xq}$ for the mixed term of the actual original fixed material metric. With the original angular coordinate and $\langle b\rangle=(2\pi)^{-1}\int b\,dq$, set
$$
 M(x,t)=\langle(e_z\times F)\cdot F_q\rangle,\qquad
 w(x,t)=\frac{\langle f-F_x\cdot F_q\rangle}{M(x,t)},\qquad
 \psi(x,t)=\int_0^x w(y,t)\,dy .
$$
Green's formula gives $2\pi M$ equal to twice the area enclosed by the projected latitude, hence strictly positive. All fields are smooth on the intervening compact annuli. The numerator vanishes identically on the protected two-sided waist and both protected polar caps. Define $w=0$ through the poles, so no division near a degenerate polar circle is needed. The numerator also vanishes on the entire sphere at both physical time endpoints.

Rotate the latitude by $\psi(x,t)$ about the vertical axis through the origin. If $\widehat F=R_\psi F$, then
$$
 \widehat F_x\cdot\widehat F_q=F_x\cdot F_q+w(e_z\times F)\cdot F_q .
$$
This proves $\langle\widehat F_x\cdot\widehat F_q\rangle=\langle f\rangle$ exactly at every latitude. The $qq$ coefficient is unchanged pointwise. The rotation is the identity on the waist and at both whole physical endpoints, and is constant as a function of position on each protected cap. All three metric entries there and the genuine nonplanar waist movement are therefore preserved.

The rotation preserves convexity of each horizontal projection and keeps zero inside. The strict inequalities for the weighted radial height derivative on the protected regions persist, since the rotation is constant on each such region including small open collars. The original endpoints still have their global strict weighted support. Apply R1780's monotone vertical translation construction to this rotated position. The extra mixed component is $A(t)T'(x)Z_q$, of zero angular integral by periodicity. As before the translation is zero on the waist and constant on each protected polar disk. This gives the claimed globally embedded path with uniformly positive qualitative reach. R1780's countable-ribbon argument applies without change because the original material waist is preserved. The remaining mixed modes and the transverse metric on the free annuli are open, as is the numerical all-time reach threshold.

## Optimize a genuine material center velocity

For any periodic $Q(x,q)$ with $\langle Q\rangle=0$ and $|Q|^2=G$, put $Y=\mathcal I_q Q$, the angular primitive of mean zero. Every physical position on this latitude with this angular derivative is $F=Y+C(x)$. For a time-dependent field use the same construction at each time. Put $U=Y_x$. For any trial value $p=C_x$ the remaining normalized errors are
$$
 e_E=\frac{|U+p|^2-E}{E},\qquad
 e_f=\frac{(U+p)\cdot Q-f}{\sqrt{EG}} .
$$
A translational velocity never changes the mean mixed metric because $\langle p\cdot Q\rangle=0$. Thus center optimization can also follow the exact mean-mixed rotation.

Here is the global minimum of $\langle e_E^2+e_f^2\rangle+\delta|p-p_0|^2$ for any $\delta\ge0$ and fixed $p_0$. A positive length rescaling may be applied first. Write $w=E^{-2}$, $a=\langle w\rangle$, $\mu=\langle wU\rangle/a$, $u=U-\mu$, $z=p+\mu$, $D=Q/\sqrt{EG}$, $k=f/\sqrt{EG}$, $c=|u|^2-E$. Up to an additive constant the objective is
$$
 J(z)=a|z|^4+z^TBz+2d\cdot z ,
$$
$$
 B=\langle4w\,u\otimes u+2wcI+D\otimes D\rangle+\delta I,\qquad
 d=\langle2wcu+(D\cdot u-k)D\rangle-\delta(p_0+\mu).
$$
Indeed the only possible cubic term has coefficient $\langle wu\rangle=0$. Diagonalize $B$ with eigenvalues $b_1\le b_2\le b_3$, and write $d_j$ in this basis. Seek
$$
 (B+\lambda I)z=-d,\qquad B+\lambda I\succeq0,\qquad \lambda=2a|z|^2.
$$
These equations suffice for a global minimum since for every $y$,
$$
 J(y)-J(z)= (y-z)^T(B+\lambda I)(y-z)+a(|y|^2-|z|^2)^2 .
$$
They always have a solution. Put $\lambda_0=\max(0,-b_1)$. For $\lambda>\lambda_0$ solve
$$
 \sum_j d_j^2/(b_j+\lambda)^2=\lambda/(2a).
$$
The left minus the right is strictly decreasing and tends to minus infinity. If its lower endpoint limit is positive, the unique interior root gives $z_j=-d_j/(b_j+\lambda)$. Otherwise the lower limit is finite, and any null eigenspace of $B+\lambda_0 I$ is orthogonal to $d$. Take $z_*=-(B+\lambda_0 I)^\dagger d$. If the matrix is nonsingular, the nonpositive endpoint limit forces $\lambda_0=0$ and $z_*=0$. In the singular case add any vector in its null space of length $\sqrt{\lambda_0/(2a)-|z_*|^2}$. This covers equality and repeated lowest eigenvalues. The difference identity also characterizes every other minimizer. Angular integrals may throughout be positive weighted sums on a finite set, provided the same weights are used consistently. A single optimum at a sampled latitude gives neither a continuous choice over the meridian nor a closed-surface certificate.

To use the reduction in a physical position, differentiate the stationary equations on a nondegenerate solution branch or recompute the one-dimensional root. The initial frozen physical metric, the closure of $Q$, and the actual meridional derivatives of this same director field must enter these comparisons. The companion calculations then interpolated the computed velocity corrections on fixed material and time grids, integrated them in $x$ based at the waist, and checked the Gram components and curvature of that one resulting position. The interpolation and ambient rotations are distinct operations. The four finite trials used center elimination and retained the existing director clock as their starting point; the mean-mixed rotation of the existence proof was not part of those trials.